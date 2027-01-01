// Runs only in the iOS app. It connects the pages with iOS: links, sharing, vibration and a message without internet.
(() => {
  const SITE = 'https://errajat060.github.io/energy-modelling-projects/', P = (window.Capacitor && window.Capacitor.Plugins) || {};
  const T = {
    en: ['No internet connection', 'This page is outside the app and needs internet. The studies in the app still work.', 'Try again', 'Close', 'You are using the app. It contains a copy of the website.'],
    de: ['Keine Internetverbindung', 'Diese Seite liegt außerhalb der App und braucht Internet. Die Studien in der App funktionieren weiter.', 'Erneut versuchen', 'Schließen', 'Sie nutzen die App. Sie enthält eine Kopie der Website.'],
    it: ['Nessuna connessione a Internet', 'Questa pagina è fuori dall’app e richiede Internet. Gli studi nell’app funzionano comunque.', 'Riprova', 'Chiudi', 'State usando l’app. Contiene una copia del sito.'],
    pa: ['ਇੰਟਰਨੈੱਟ ਨਹੀਂ ਚੱਲਦਾ', 'ਇਹ ਪੰਨਾ ਐਪ ਤੋਂ ਬਾਹਰ ਆ, ਇਹਦੇ ਲਈ ਇੰਟਰਨੈੱਟ ਚਾਹੀਦਾ। ਐਪ ਵਾਲੇ ਅਧਿਐਨ ਚੱਲਦੇ ਰਹਿਣਗੇ।', 'ਫਿਰ ਕੋਸ਼ਿਸ਼ ਕਰੋ', 'ਬੰਦ ਕਰੋ', 'ਤੁਸੀਂ ਐਪ ਵਰਤ ਰਹੇ ਹੋ। ਇਹਦੇ ਵਿੱਚ ਵੈੱਬਸਾਈਟ ਦੀ ਨਕਲ ਆ।'],
  }[(document.documentElement.lang || 'en').slice(0, 2)] || null;
  const words = T || ['No internet connection', 'This page needs internet.', 'Try again', 'Close', ''];
  const call = (name, method, options) => { try { return Promise.resolve(P[name] && P[name][method] ? P[name][method](options) : undefined); } catch (e) { return Promise.reject(e); } };
  const quiet = p => p.catch(() => {});

  // Addresses inside the app are only valid on this phone. Shared links get the public address.
  const outside = s => String(s).split(location.origin + '/').join(SITE).replace(/index\.html(?=$|[?#\s])/g, '');
  const share = d => call('Share', 'share', { title: d.title, text: d.text && outside(d.text), url: d.url && outside(new URL(d.url, location.href).href), dialogTitle: d.title });
  if (P.Share) Object.defineProperty(navigator, 'share', { configurable: true, value: d => share(d || {}) });
  if (navigator.clipboard && navigator.clipboard.writeText) {
    const write = navigator.clipboard.writeText.bind(navigator.clipboard);
    try { Object.defineProperty(navigator.clipboard, 'writeText', { configurable: true, value: s => write(outside(s)) }); } catch (e) { /* the page keeps its own version */ }
  }

  const box = url => {
    const old = document.getElementById('app-offline'); if (old) old.remove();
    const d = document.createElement('dialog'), add = (tag, text, run) => { const x = document.createElement(tag); x.textContent = text; if (run) { x.type = 'button'; x.onclick = run; } d.append(x); return x; };
    d.id = 'app-offline';
    const h = add('h2', words[0]); h.id = 'app-offline-h'; d.setAttribute('aria-labelledby', h.id);
    add('p', words[1]); add('button', words[2], () => { if (navigator.onLine) { d.close(); open(url); } else quiet(call('Haptics', 'notification', { type: 'WARNING' })); }); add('button', words[3], () => d.close());
    d.addEventListener('close', () => d.remove());
    document.body.append(d); d.showModal();
  };
  const open = url => { if (!navigator.onLine) return box(url); if (P.Browser) call('Browser', 'open', { url }).catch(() => window.open(url, '_blank')); else window.open(url, '_blank'); };

  // iOS answers a folder address with the first page, so links to a folder get its index.html. This also covers links made by scripts.
  const local = u => { if (u.pathname.endsWith('/')) u.pathname += 'index.html'; return u.href; };
  window.addEventListener('click', e => {
    const a = e.target.closest && e.target.closest('a[href]');
    if (!a || e.defaultPrevented) return;
    let u; try { u = new URL(a.href); } catch (x) { return; }
    const site = u.href.startsWith(SITE) && a.id !== 'url';
    if (site && !/\.(pdf|png|svg|xml)$/i.test(u.pathname)) { u = new URL(u.href.slice(SITE.length), location.origin + '/'); }
    if (u.origin === location.origin && u.protocol === location.protocol) {
      if (/\.pdf$/i.test(u.pathname)) { e.preventDefault(); return open(outside(u.href)); }
      if (u.pathname === location.pathname && u.hash) return;
      const to = local(u);
      if (to !== a.href || a.target) { e.preventDefault(); location.href = to; }
    } else if (/^https?:$/.test(u.protocol)) { e.preventDefault(); open(u.href); }
  });

  // A light tap on buttons, a softer one on the steps of an animation and on other choices.
  document.addEventListener('click', e => {
    const b = e.target.closest && e.target.closest('button,summary,[role="button"],[role="tab"]');
    if (!b || b.disabled) return;
    const step = b.closest('#mv-steps,[role="tablist"],[role="radiogroup"],[data-stage]') || b.hasAttribute('aria-pressed');
    quiet(step ? call('Haptics', 'selectionStart').then(() => call('Haptics', 'selectionChanged')).then(() => call('Haptics', 'selectionEnd')) : call('Haptics', 'impact', { style: 'LIGHT' }));
  }, true);

  // The copy check of the website compares the page with GitHub. In the app it says what the app is.
  const check = document.getElementById('chk'), result = document.getElementById('chr');
  if (check && result) check.addEventListener('click', e => { e.stopImmediatePropagation(); result.className = 'yes'; result.textContent = words[4]; }, true);
})();
