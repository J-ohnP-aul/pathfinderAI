# PathfinderAI progressive web app

## Intent

Make the existing Django site installable as a PWA and give visitors a useful public offline screen when they open it without a connection. Searches, maps, authentication, and preference changes remain online tasks.

## Approaches considered

1. **Installable shell with offline screen (selected):** add a web app manifest, root-scoped service worker, app icons, and a cached public offline page. Cache only explicitly listed static assets; always fetch page navigations from the server. This supports installation and safe offline recovery without storing personal search data.
2. **Offline recent search:** also persist the most recent search and results locally. This can show stale place data and introduces local privacy, invalidation, and data-retention decisions that are outside the current request.

## Goals

- Allow supported browsers to install PathfinderAI with its current black, off-white, and red identity.
- Show a clear offline page if a navigation cannot reach the server.
- Cache only versioned, public static assets and the offline page.
- Keep Django routes, authentication, CSRF, geolocation, Leaflet, and discovery behavior unchanged while online.

## Constraints and non-goals

- Preserve the existing Django templates, static CSS/JavaScript, and deployment setup; no new framework or dependency.
- Do not cache authenticated HTML, login/registration responses, preference pages, search results, or any CSRF-bearing response.
- Do not queue or replay form submissions, save searches locally, or claim that search/maps work offline.
- The browser provides installation controls; no custom install prompt is required.
- Service workers require a secure context in deployed environments; local development uses localhost.

## Implementation scope

Add manifest metadata and install icons, a root-scoped worker registration, a public offline route/page, and a service worker with an explicit static asset allowlist and network-only navigation handling. Derive the icon artwork from the uploaded architectural photograph: grayscale crop, signal-red block, and off-white P mark; keep the mark inside the safe area in the maskable version. Include update-safe cache versioning and an accessible retry/home action. Keep all service worker responses same-origin.

## Acceptance

- Manifest and icons are reachable and valid; the browser recognizes the app as installable where supported.
- A disconnected navigation displays the cached offline page, and reconnecting returns the user to the live app.
- The worker caches only its explicit public asset allowlist; it never serves a saved authenticated page, search result, or CSRF token.
- Existing Django system checks and template compilation remain clean.
