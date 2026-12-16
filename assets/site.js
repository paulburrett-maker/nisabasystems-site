// Nisaba Systems site script: menu, help search, support ticket form. No tracking, no cookies.
(function () {
  // Mobile menu
  var btn = document.querySelector('.menu-btn');
  var nav = document.querySelector('nav.main');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // Help guide: search, expand/collapse all, open the topic named in the address (#topic-id)
  var search = document.getElementById('help-search');
  if (search) {
    var topics = Array.prototype.slice.call(document.querySelectorAll('details.topic'));
    var sections = Array.prototype.slice.call(document.querySelectorAll('.help-section'));
    var none = document.querySelector('.no-results');
    search.addEventListener('input', function () {
      var q = search.value.trim().toLowerCase();
      var shown = 0;
      topics.forEach(function (t) {
        var hit = !q || t.textContent.toLowerCase().indexOf(q) !== -1;
        t.style.display = hit ? '' : 'none';
        if (q && hit) t.open = true;
        if (!q) t.open = false;
        if (hit) shown++;
      });
      sections.forEach(function (s) {
        var any = s.querySelector('details.topic:not([style*="none"])');
        s.style.display = any ? '' : 'none';
      });
      if (none) none.style.display = shown ? 'none' : 'block';
    });
    var all = document.getElementById('help-toggle');
    if (all) all.addEventListener('click', function () {
      var open = all.getAttribute('data-open') !== '1';
      topics.forEach(function (t) { if (t.style.display !== 'none') t.open = open; });
      all.setAttribute('data-open', open ? '1' : '0');
      all.textContent = open ? 'Close all' : 'Open all';
    });
    if (location.hash) {
      var el = document.getElementById(location.hash.slice(1));
      if (el && el.tagName === 'DETAILS') { el.open = true; el.scrollIntoView(); }
    }
  }

  // Support ticket form
  var form = document.getElementById('ticket-form');
  if (!form) return;
  var email = form.getAttribute('data-email');
  var endpoint = form.getAttribute('data-endpoint');
  var params = new URLSearchParams(location.search);
  ['app', 'version', 'device', 'type'].forEach(function (k) {
    var v = params.get(k);
    if (v && form.elements[k]) form.elements[k].value = v;
  });

  function ticketRef() {
    var d = new Date();
    var ymd = String(d.getFullYear()).slice(2) + ('0' + (d.getMonth() + 1)).slice(-2) + ('0' + d.getDate()).slice(-2);
    var chars = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', r = '';
    var buf = new Uint8Array(4);
    (window.crypto || window.msCrypto).getRandomValues(buf);
    for (var i = 0; i < 4; i++) r += chars[buf[i] % chars.length];
    return 'NS-' + ymd + '-' + r;
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (!form.reportValidity()) return;
    var f = form.elements;
    var ref = ticketRef();
    var subject = '[' + ref + '] ' + f.app.value + ': ' + f.subject.value;
    var body =
      'Ticket: ' + ref + '\n' +
      'Name: ' + f.name.value + '\n' +
      'Reply to: ' + f.email.value + '\n' +
      'App: ' + f.app.value + '\n' +
      'Type: ' + f.type.value + '\n' +
      'App version: ' + (f.version.value || 'not given') + '\n' +
      'Phone and Android version: ' + (f.device.value || 'not given') + '\n\n' +
      f.details.value + '\n' +
      (f.log.value ? '\n--- Problem report from the app ---\n' + f.log.value + '\n' : '');

    var result = document.getElementById('ticket-result');
    document.getElementById('ticket-ref').textContent = ref;
    document.getElementById('ticket-copy').textContent = 'To: ' + email + '\nSubject: ' + subject + '\n\n' + body;

    function showDone(sent) {
      form.style.display = 'none';
      result.classList.add('show');
      document.getElementById('sent-online').style.display = sent ? 'block' : 'none';
      document.getElementById('sent-email').style.display = sent ? 'none' : 'block';
      result.scrollIntoView();
    }

    if (endpoint) {
      // Optional form service (for example Formspree). Set FORM_ENDPOINT in build.py to turn it on.
      var data = new FormData(form);
      data.append('ticket', ref);
      data.append('_subject', subject);
      fetch(endpoint, { method: 'POST', body: data, headers: { Accept: 'application/json' } })
        .then(function (r) { if (!r.ok) throw new Error(r.status); showDone(true); })
        .catch(function () { openMail(); showDone(false); });
    } else {
      openMail();
      showDone(false);
    }

    function openMail() {
      var max = 1800; // keep within what email apps accept in a link
      var b = body.length > max ? body.slice(0, max) + '\n[cut short: please paste the rest]' : body;
      location.href = 'mailto:' + email + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(b);
    }
  });

  var copyBtn = document.getElementById('copy-ticket');
  if (copyBtn) copyBtn.addEventListener('click', function () {
    var text = document.getElementById('ticket-copy').textContent;
    navigator.clipboard.writeText(text).then(function () { copyBtn.textContent = 'Copied'; });
  });
})();
