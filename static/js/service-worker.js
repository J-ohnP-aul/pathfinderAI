const CACHE_NAME = `pathfinder-public-${'__CACHE_VERSION__'}`;
const PRECACHE_URLS = __PRECACHE_ASSET_URLS__;

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then(cache => cache.addAll([...PRECACHE_URLS, '/offline/']))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys
        .filter(key => key.startsWith('pathfinder-public-') && key !== CACHE_NAME)
        .map(key => caches.delete(key))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', event => {
  const request = event.request;
  if (request.method !== 'GET') return;

  const url = new URL(request.url);
  if (url.origin !== self.location.origin) return;

  if (request.mode === 'navigate') {
    event.respondWith(fetch(request).catch(async () => {
      const cache = await caches.open(CACHE_NAME);
      return (await cache.match('/offline/')) || Response.error();
    }));
    return;
  }

  const requested = `${url.pathname}${url.search}`;
  const cachedAsset = PRECACHE_URLS.find(asset => {
    const assetUrl = new URL(asset, self.location.origin);
    return assetUrl.pathname === url.pathname;
  });
  if (!cachedAsset) return;

  event.respondWith(caches.open(CACHE_NAME).then(async cache => {
    const cached = await cache.match(cachedAsset) || await cache.match(requested, { ignoreSearch: true });
    if (cached) return cached;
    return fetch(request);
  }));
});
