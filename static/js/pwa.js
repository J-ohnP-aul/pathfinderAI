let pendingInstallPrompt = null;
const installNotice = document.getElementById('install-notice');
const installAction = document.getElementById('install-notice-action');
const installDismiss = document.getElementById('install-notice-dismiss');

function wasInstallNoticeDismissed() {
  try {
    return sessionStorage.getItem('pathfinder-install-notice-dismissed') === '1';
  } catch (error) {
    return false;
  }
}

function hideInstallNotice() {
  if (installNotice) installNotice.hidden = true;
}

window.addEventListener('beforeinstallprompt', event => {
  // A visible notice gives the user the required gesture for the native prompt.
  event.preventDefault();
  pendingInstallPrompt = event;
  if (installNotice && !wasInstallNoticeDismissed()) installNotice.hidden = false;
});

installAction?.addEventListener('click', async () => {
  if (!pendingInstallPrompt) return;
  const prompt = pendingInstallPrompt;
  pendingInstallPrompt = null;
  hideInstallNotice();
  await prompt.prompt();
});

installDismiss?.addEventListener('click', () => {
  hideInstallNotice();
  try {
    sessionStorage.setItem('pathfinder-install-notice-dismissed', '1');
  } catch (error) {
    // The notice can still be dismissed for this page if storage is unavailable.
  }
});

window.addEventListener('appinstalled', () => {
  pendingInstallPrompt = null;
  hideInstallNotice();
});

if ('serviceWorker' in navigator) {
  window.addEventListener('load', () => {
    navigator.serviceWorker.register('/sw.js', { scope: '/' }).catch(() => {
      // The app remains usable if the browser or host blocks service workers.
    });
  });
}
