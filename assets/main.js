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
  var form = document.getElementById('book-form');
  if (form) {
    var tz = document.getElementById('tz-field');
    try { if (tz && !tz.value) tz.value = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var ok = true, fields = form.querySelectorAll('[required]');
      for (var i = 0; i < fields.length; i++) {
        var bad = !fields[i].value.trim() || (fields[i].type === 'email' && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(fields[i].value.trim()));
        fields[i].classList.toggle('invalid', bad);
        if (bad) ok = false;
      }
      document.getElementById('form-error').hidden = ok;
      if (!ok) return;
      var v = function (n) { return (form.elements[n].value || '').trim() || '-'; };
      var text = 'Hello Truquill team,\n\nI would like to book a free consultation.\n\n' +
        'Name: ' + v('name') + '\nEmail: ' + v('email') + '\nCompany: ' + v('company') +
        '\nService: ' + v('service') + '\nBudget: ' + v('budget') +
        '\nPreferred date: ' + v('date') + '\nPreferred time: ' + v('time') + '\nTime zone: ' + v('tz') +
        '\n\nAbout the project:\n' + v('message') + '\n';
      var subject = 'Consultation request: ' + v('name');
      var btn = form.querySelector('button[type=submit]'), err = document.getElementById('send-error');
      btn.disabled = true; btn.style.opacity = '.6'; err.hidden = true;
      fetch('https://formsubmit.co/ajax/' + form.getAttribute('data-email'), {
        method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify({ _subject: subject, _template: 'box', _captcha: 'false', name: v('name'), email: v('email'),
          company: v('company'), service: v('service'), budget: v('budget'), date: v('date'), time: v('time'),
          timezone: v('tz'), message: v('message'), _replyto: v('email') })
      }).then(function (r) { return r.json(); }).then(function (d) {
        if (!d || String(d.success) !== 'true') throw new Error(d && d.message);
        document.getElementById('done-when').textContent = (form.elements.date.value || 'Date to be confirmed') + (form.elements.time.value ? ' · ' + form.elements.time.value : '');
        document.getElementById('done-tz').textContent = v('tz');
        var kids = form.children;
        for (var k = 0; k < kids.length; k++) if (kids[k].id !== 'form-done') kids[k].style.display = 'none';
        document.getElementById('form-done').hidden = false;
        form.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }).catch(function () {
        err.hidden = false; btn.disabled = false; btn.style.opacity = '';
      });
    });
  }
  var year = document.querySelectorAll('[data-year]');
  for (var i = 0; i < year.length; i++) year[i].textContent = new Date().getFullYear();
})();
