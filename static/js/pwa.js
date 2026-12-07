let pendingInstallPrompt = null;

const installButton = document.getElementById('install-app');
const installHelp = document.getElementById('install-help');

function isInstalled() {
  return window.matchMedia('(display-mode: standalone)').matches || navigator.standalone === true;
}

function showInstallHelp(message) {
  if (!installHelp) return;
  installHelp.textContent = message;
  installHelp.hidden = false;
}

if (isInstalled() && installButton) {
  installButton.textContent = 'App installed';
  installButton.disabled = true;
}

window.addEventListener('beforeinstallprompt', event => {
  event.preventDefault();
  pendingInstallPrompt = event;
});

window.addEventListener('appinstalled', () => {
  pendingInstallPrompt = null;
  if (installButton) {
    installButton.textContent = 'App installed';
    installButton.disabled = true;
  }
  if (installHelp) installHelp.hidden = true;
});

installButton?.addEventListener('click', async () => {
  if (pendingInstallPrompt) {
    pendingInstallPrompt.prompt();
    const choice = await pendingInstallPrompt.userChoice;
    pendingInstallPrompt = null;
    if (choice.outcome === 'accepted') {
      showInstallHelp('Installing PathfinderAI…');
    } else {
      showInstallHelp('Install was dismissed. You can try again from this button.');
    }
    return;
  }

  const isAppleMobile = /iphone|ipad|ipod/i.test(navigator.userAgent) && !window.MSStream;
  if (isAppleMobile) {
    showInstallHelp('To install: tap Share, then “Add to Home Screen.”');
  } else {
    showInstallHelp('Open your browser menu and choose “Install app” or “Add to Home screen.”');
  }
});

if ('serviceWorker' in navigator) {
  window.addEventListener('load', () => {
    navigator.serviceWorker.register('/sw.js', { scope: '/' }).catch(() => {
      // The app remains usable if the browser or host blocks service workers.
    });
  });
}
