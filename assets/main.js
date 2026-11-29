(function () {
  var root = document.documentElement;
  var toggle = document.getElementById('theme-toggle');
  if (toggle) {
    toggle.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem('theme', next); } catch (e) {}
    });
  }
  var menuBtn = document.getElementById('menu-btn');
  var links = document.getElementById('nav-links');
  if (menuBtn && links) {
    menuBtn.addEventListener('click', function () {
      var open = links.classList.toggle('open');
      menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }
  var top = document.getElementById('to-top');
  if (top) {
    window.addEventListener('scroll', function () {
      top.classList.toggle('show', window.scrollY > 600);
    }, { passive: true });
    top.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: 'smooth' }); });
  }
  var bar = document.getElementById('scroll-progress');
  var dots = document.querySelectorAll('.section-dots a');
  var targets = [];
  for (var d = 0; d < dots.length; d++) {
    var el = document.getElementById(dots[d].getAttribute('href').slice(1));
    if (el) targets.push([el, dots[d]]);
  }
  function onScroll() {
    var h = document.documentElement.scrollHeight - window.innerHeight;
    if (bar) bar.style.width = (h > 0 ? (window.scrollY / h) * 100 : 0) + '%';
    if (targets.length) {
      var mid = window.scrollY + window.innerHeight / 2, current = targets[0][1];
      for (var t = 0; t < targets.length; t++) {
        if (targets[t][0].offsetTop <= mid) current = targets[t][1];
      }
      for (var k = 0; k < targets.length; k++) targets[k][1].classList.toggle('active', targets[k][1] === current);
    }
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  onScroll();
  var year = document.querySelectorAll('[data-year]');
  for (var i = 0; i < year.length; i++) year[i].textContent = new Date().getFullYear();
})();
