/* InkGrid website — App Store badge behaviour. */
(function () {
  // Set this to the live App Store URL once InkGrid is available, e.g.
  // 'https://apps.apple.com/app/id1234567890'
  var APP_STORE_URL = '';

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
