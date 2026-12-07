import json
import hashlib
from urllib.parse import urlencode
from pathlib import Path

from django.conf import settings
from django.contrib.staticfiles.storage import staticfiles_storage
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect
from django.template.loader import render_to_string
from django.views.decorators.http import require_http_methods

from .forms import DiscoveryForm, UserPreferenceForm
from .models import UserPreference
import os

from .place_service import GeminiPlaceProvider, OllamaPlaceProvider, OpenStreetMapPlaceProvider, LocalPlaceProvider, FallbackPlaceProvider, discover_places, geocode_ip_location, PlaceProvider
from .recommendation_service import rank_recommendations
from AI.ll_service import generate_general_summary


PWA_STATIC_ASSETS = (
    'css/style.css',
    'img/urban-architecture.webp',
    'img/icons/app-icon-maskable-192.png',
    'img/icons/app-icon-maskable-512.png',
    'img/icons/apple-touch-icon.png',
    'js/pwa.js',
)


def pwa_manifest(request):
    icon_192 = staticfiles_storage.url('img/icons/app-icon-maskable-192.png')
    icon_512 = staticfiles_storage.url('img/icons/app-icon-maskable-512.png')
    manifest = {
        'id': '/',
        'name': 'PathfinderAI — Day-trip finder for Nairobi',
        'short_name': 'PathfinderAI',
        'description': 'Find nearby places in and around Nairobi.',
        'start_url': '/',
        'scope': '/',
        'display': 'standalone',
        'background_color': '#F2F0EB',
        'theme_color': '#080808',
        'lang': 'en',
        'icons': [
            {'src': icon_192, 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any maskable'},
            {'src': icon_512, 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any maskable'},
        ],
    }
    response = JsonResponse(manifest, content_type='application/manifest+json')
    response['Cache-Control'] = 'public, max-age=3600'
    return response


def service_worker(request):
    worker_path = Path(settings.BASE_DIR) / 'static' / 'js' / 'service-worker.js'
    worker_source = worker_path.read_text(encoding='utf-8')
    asset_urls = [staticfiles_storage.url(path) for path in PWA_STATIC_ASSETS]
    offline_html = render_to_string('core/offline.html', request=request)
    cache_digest = hashlib.sha256()
    for asset_path, asset_url in zip(PWA_STATIC_ASSETS, asset_urls):
        cache_digest.update(asset_url.encode('utf-8'))
        cache_digest.update((Path(settings.BASE_DIR) / 'static' / asset_path).read_bytes())
    cache_digest.update(offline_html.encode('utf-8'))
    cache_version = cache_digest.hexdigest()[:12]
    worker_source = worker_source.replace('__PRECACHE_ASSET_URLS__', json.dumps(asset_urls))
    worker_source = worker_source.replace('__CACHE_VERSION__', cache_version)
    response = HttpResponse(worker_source, content_type='application/javascript; charset=utf-8')
    response['Cache-Control'] = 'no-cache'
    response['Service-Worker-Allowed'] = '/'
    return response


def offline_page(request):
    return HttpResponse(
        render_to_string('core/offline.html', request=request),
        content_type='text/html; charset=utf-8',
    )

provider_name = os.getenv('PLACES_PROVIDER', 'local').lower()
if provider_name == 'gemini':
    place_provider = GeminiPlaceProvider()
elif provider_name == 'ollama':
    place_provider = OllamaPlaceProvider()
elif provider_name == 'osm':
    place_provider = OpenStreetMapPlaceProvider()
else:
    place_provider = LocalPlaceProvider()

# The offline catalog covers Nairobi only; anywhere else falls back to live
# OpenStreetMap results before the search gives up.
if isinstance(place_provider, LocalPlaceProvider):
    place_provider = FallbackPlaceProvider(place_provider, OpenStreetMapPlaceProvider())

def home(request):
    form = DiscoveryForm(request.POST or None)
    places = []
    summary = None
    ai_status = None
    map_data = None
    if request.method == 'POST' and form.is_valid():
        data = form.cleaned_data
        latitude = data.get('latitude')
        longitude = data.get('longitude')
        location_name = data.get('location_name', '').strip()

        if latitude is None or longitude is None:
            if location_name.lower() == 'current location':
                form.add_error(None, 'We need your device location before searching. Please allow location access in the browser or enter latitude and longitude manually.')
                return render(request, 'core/home.html', {
                    'form': form,
                    'places': places,
                    'summary': summary,
                    'ai_status': ai_status,
                    'map_data': map_data,
                })
            form.add_error(None, 'Enter a place name, use "Use my location", or enter both latitude and longitude.')
            return render(request, 'core/home.html', {
                'form': form,
                'places': places,
                'summary': summary,
                'ai_status': ai_status,
                'map_data': map_data,
            })

        preferences = getattr(request.user, 'preferences', None)
        raw_places = place_provider.nearby(latitude, longitude)
        places = rank_recommendations(
            raw_places,
            latitude,
            longitude,
            preferences.interests if preferences else [],
            data['budget'],
            data['available_time_minutes'],
            data['category'],
        )
        summary, ai_status = generate_general_summary(data, places)
        map_data = {
            'latitude': latitude,
            'longitude': longitude,
            'places': places,
            'iframe_url': 'https://www.openstreetmap.org/export/embed.html?' + urlencode({
                'bbox': ','.join([
                    str(longitude - 0.03),
                    str(latitude - 0.03),
                    str(longitude + 0.03),
                    str(latitude + 0.03),
                ]),
                'layer': 'mapnik',
                'marker': f"{latitude},{longitude}",
            }),
        }
        matches_area = bool(raw_places)
    else:
        matches_area = True
    return render(request, 'core/home.html', {
        'form': form,
        'places': places,
        'summary': summary,
        'ai_status': ai_status,
        'map_data': map_data,
        'matches_area': matches_area,
    })


def health(request):
    return JsonResponse({'status': 'ok'})


def answer(request):
    return JsonResponse({'error': 'The AI assistant is not configured yet.'}, status=503)


@require_http_methods(['POST'])
def nearby_places_api(request):
    try:
        payload = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Request body must be valid JSON.'}, status=400)

    form = DiscoveryForm(payload)
    if not form.is_valid():
        return JsonResponse({'errors': form.errors.get_json_data()}, status=400)

    data = form.cleaned_data
    places = discover_places(
        place_provider,
        data['latitude'],
        data['longitude'],
        data['budget'],
        data['available_time_minutes'],
        data['category'],
    )
    return JsonResponse({'places': places})


@require_http_methods(['GET'])
def ip_geolocation_api(request):
    latitude, longitude = geocode_ip_location()
    if latitude is not None and longitude is not None:
        return JsonResponse({'latitude': latitude, 'longitude': longitude})
    return JsonResponse({'error': 'Could not determine location from IP'}, status=503)


@login_required
@require_http_methods(['POST'])
def recommendations_api(request):
    try:
        payload = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Request body must be valid JSON.'}, status=400)

    form = DiscoveryForm(payload)
    if not form.is_valid():
        return JsonResponse({'errors': form.errors.get_json_data()}, status=400)

    data = form.cleaned_data
    preferences, _ = UserPreference.objects.get_or_create(user=request.user)
    recommendations = rank_recommendations(
        place_provider.nearby(data['latitude'], data['longitude']),
        data['latitude'],
        data['longitude'],
        preferences.interests,
        data['budget'],
        data['available_time_minutes'],
        data['category'],
    )
    summary, ai_status = generate_general_summary(data, recommendations)
    return JsonResponse({'recommendations': recommendations, 'ai_summary': summary, 'ai_status': ai_status})


@login_required
def profile_preferences(request):
    preference, _ = UserPreference.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = UserPreferenceForm(request.POST, instance=preference)
        if form.is_valid():
            form.save()
            return redirect('core:profile-preferences')
    else:
        form = UserPreferenceForm(instance=preference)
    return render(request, 'core/preferences.html', {'form': form})


@login_required
@require_http_methods(['GET', 'PUT'])
def preferences_api(request):
    preference, _ = UserPreference.objects.get_or_create(user=request.user)
    if request.method == 'PUT':
        try:
            payload = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Request body must be valid JSON.'}, status=400)

        form = UserPreferenceForm(payload, instance=preference)
        if not form.is_valid():
            return JsonResponse({'errors': form.errors.get_json_data()}, status=400)
        form.save()

    return JsonResponse({
        'interests': preference.interests,
        'budget_preference': preference.budget_preference,
        'preferred_transport': preference.preferred_transport,
        'available_time_minutes': preference.available_time_minutes,
        'travel_companions': preference.travel_companions,
        'dietary_preferences': preference.dietary_preferences,
        'mobility_preferences': preference.mobility_preferences,
    })
