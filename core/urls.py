from django.urls import path

from .views import answer, health, home, ip_geolocation_api, nearby_places_api, offline_page, pwa_manifest, preferences_api, profile_preferences, recommendations_api, service_worker

app_name = 'core'

urlpatterns = [
  path('manifest.webmanifest', pwa_manifest, name='pwa-manifest'),
  path('sw.js', service_worker, name='service-worker'),
  path('offline/', offline_page, name='offline'),
  path('', home, name='home'),
  path('health/', health, name='health'),
  path('answer/', answer, name='answer'),
  path('api/places/nearby', nearby_places_api, name='nearby-places-api'),
  path('api/recommendations', recommendations_api, name='recommendations-api'),
  path('api/geolocation/ip', ip_geolocation_api, name='ip-geolocation-api'),
  path('profile/preferences/', profile_preferences, name='profile-preferences'),
  path('api/profile/preferences', preferences_api, name='preferences-api'),
]
