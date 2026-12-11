// Small enhancements; every page also works without JavaScript.
(function () {
  var header = document.querySelector('.site-header');
  var toggle = document.querySelector('.menu-toggle');
  if (header && toggle) {
    toggle.addEventListener('click', function () {
      var open = header.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // Remember the language a visitor picks, so the home page stops redirecting.
  document.querySelectorAll('a[data-lang]').forEach(function (link) {
    link.addEventListener('click', function () {
      try { localStorage.setItem('pdx-lang', link.dataset.lang); } catch (e) {}
    });
  });

  // Close the language menu when clicking elsewhere or pressing Escape.
  var menu = document.querySelector('.lang-menu');
  if (menu) {
    document.addEventListener('click', function (event) {
      if (!menu.contains(event.target)) menu.removeAttribute('open');
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape') {
        menu.removeAttribute('open');
        if (header) header.classList.remove('open');
      }
    });
  }

  // Download page opened from a "Download" button: start the download and say thanks.
  var button = document.getElementById('download-button');
  if (button && /[?&]start\b/.test(location.search)) {
    var thanks = document.querySelector('.thanks');
    if (thanks) thanks.hidden = false;
    setTimeout(function () { location.href = button.href; }, 400);
    if (history.replaceState) history.replaceState(null, '', location.pathname + location.hash);
  }

  // Highlight the current section in "On this page".
  var toc = document.querySelectorAll('.toc a');
  if (toc.length && 'IntersectionObserver' in window) {
    var links = {};
    toc.forEach(function (a) { links[a.getAttribute('href').slice(1)] = a; });
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          toc.forEach(function (a) { a.classList.remove('active'); });
          var link = links[entry.target.id];
          if (link) link.classList.add('active');
        }
      });
    }, { rootMargin: '-20% 0px -70% 0px' });
    Object.keys(links).forEach(function (id) {
      var target = document.getElementById(id);
      if (target) observer.observe(target);
    });
  }
})();
