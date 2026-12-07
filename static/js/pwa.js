// Leave installation UI to the browser so its native install affordance remains available.
if ('serviceWorker' in navigator) {
  window.addEventListener('load', () => {
    navigator.serviceWorker.register('/sw.js', { scope: '/' }).catch(() => {
      // The app remains usable if the browser or host blocks service workers.
    });
  });
}
