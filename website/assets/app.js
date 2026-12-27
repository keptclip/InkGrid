/* InkGrid website — App Store badge behaviour. */
(function () {
  // Live App Store listing. Apple redirects to the visitor's own storefront;
  // InkGrid 1.0 is live in US/GB/CA/AU/JP/KR/HK/TW/SG (not mainland China yet).
  var APP_STORE_URL = 'https://apps.apple.com/app/id6851988059';

  function isChinese() {
    return (document.documentElement.lang || '').toLowerCase().indexOf('zh') === 0;
  }

  document.addEventListener('DOMContentLoaded', function () {
    var links = document.querySelectorAll('[data-app-store]');
    for (var i = 0; i < links.length; i++) {
      (function (link) {
        if (APP_STORE_URL) {
          link.setAttribute('href', APP_STORE_URL);
          link.setAttribute('target', '_blank');
          link.setAttribute('rel', 'noopener');
        } else {
          link.setAttribute('href', '#download');
          link.addEventListener('click', function (event) {
            event.preventDefault();
            showToast(isChinese() ? '即将上架 App Store，敬请期待' : 'Coming soon to the App Store');
          });
        }
      })(links[i]);
    }
  });

  var toastTimer = null;
  function showToast(message) {
    var el = document.getElementById('toast');
    if (!el) {
      el = document.createElement('div');
      el.id = 'toast';
      el.className = 'toast';
      el.setAttribute('role', 'status');
      document.body.appendChild(el);
    }
    el.textContent = message;
    el.classList.add('is-visible');
    if (toastTimer) { clearTimeout(toastTimer); }
    toastTimer = setTimeout(function () { el.classList.remove('is-visible'); }, 2400);
  }
})();
