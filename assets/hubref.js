/* HUB · invito «Crea il tuo» e codice di provenienza (src)
   - Sulle pagine dei clienti: aggiunge sopra «Powered by» l'invito a creare il proprio biglietto/pagina,
     con il link che porta il codice della pagina (?src=<slug>).
   - Sulle pagine /crea/ e /hub/: legge ?src, lo ricorda sul telefono e lo scrive nel campo nascosto
     «provenienza» dei moduli, così arriva nel foglio e nella mail «HUB · Nuova richiesta». */
(function () {
  var ESCLUSE = ['hub', 'crea', 'cassa', 'volantini', 'visite', 'preventivo', 'privacy', 'pdf', 'attivita', 'ordina', 'come-funziona', 'card', 'c', ''];
  var slug = (location.pathname.split('/')[1] || '').toLowerCase();
  var SENZA_INVITO = ['tasca', 'fanfidelity'];
  var KEY = 'hub_src';

  // La provenienza vale 30 giorni dall'ultima volta che il telefono è arrivato da una pagina con ?src=...:
  // dopo, la richiesta risulta senza provenienza (prima restava per sempre e finiva su ordini che non c'entravano).
  var GIORNI = 30, KEY_T = 'hub_src_t';
  function leggiSrc() {
    var m = location.search.match(/[?&]src=([a-z0-9_-]{1,40})/i);
    if (m) { try { localStorage.setItem(KEY, m[1].toLowerCase()); localStorage.setItem(KEY_T, String(Date.now())); } catch (e) {} return m[1].toLowerCase(); }
    try {
      // Il sito aperto da un altro dominio nostro (per esempio hub-card.it): la provenienza è quel dominio.
      var host = String(location.hostname || '').toLowerCase().replace(/^www\./, '');
      if (host && host !== 'hubff.cloud' && host !== 'hub-card.it' && host !== 'localhost' && !/netlify\.app$/.test(host)) {
        var d = host.replace(/[^a-z0-9]+/g, '-').slice(0, 40);
        localStorage.setItem(KEY, d); localStorage.setItem(KEY_T, String(Date.now())); return d;
      }
      // Arrivo da un altro sito senza codice: è una visita nuova, la provenienza vecchia non vale più.
      var ref = String(document.referrer || '');
      if (ref && !/^https?:\/\/([a-z0-9-]+\.)*(hubff\.cloud|hub-card\.it)(\/|$)/i.test(ref) && ref.indexOf(location.origin) !== 0) {
        localStorage.removeItem(KEY); localStorage.removeItem(KEY_T); return '';
      }
      var v = localStorage.getItem(KEY) || '', t = Number(localStorage.getItem(KEY_T)) || 0;
      if (v && (!t || Date.now() - t > GIORNI * 86400000)) { localStorage.removeItem(KEY); localStorage.removeItem(KEY_T); return ''; }
      return v;
    } catch (e) { return ''; }
  }

  function riempiCampi() {
    var src = leggiSrc();
    if (!src) return;
    var campi = document.querySelectorAll('input[name="provenienza"]');
    for (var i = 0; i < campi.length; i++) campi[i].value = src;
  }

  function aggiungiInvito() {
    var links = document.querySelectorAll('a[href*="hubff.cloud"]');
    var pw = null;
    for (var i = 0; i < links.length; i++) {
      if (/Powered by/i.test(links[i].textContent)) { pw = links[i]; break; }
    }
    if (!pw || document.getElementById('hub-crea-cta')) return;
    var tipo = (window.HUB_CTA === 'pagina') ? 'pagina' : 'biglietto';
    var href = (tipo === 'pagina' ? '/attivita/' : '/come-funziona/') + '?src=' + encodeURIComponent(slug);
    var domanda = tipo === 'pagina' ? 'Come funziona questa pagina?' : 'Come funziona questo biglietto?';

    if (SENZA_INVITO.indexOf(slug) < 0) {
    // colori presi dalla pagina stessa: il riquadro resta in palette
    var radice = getComputedStyle(document.documentElement);
    var corpo = getComputedStyle(document.body);
    var vicino = getComputedStyle(pw.parentNode && pw.parentNode.tagName !== 'BODY' ? pw.parentNode.parentNode || document.body : document.body);
    function v(n) { return (radice.getPropertyValue(n) || '').trim(); }
    var testo = v('--ink') || vicino.color || corpo.color || '#1f2a37';
    var accento = v('--acc') || testo;
    var fondo = v('--bg') || '';
    if (!fondo) {
      var el = pw.parentNode;
      while (el && el.nodeType === 1) {
        var bg = getComputedStyle(el).backgroundColor;
        if (bg && bg !== 'transparent' && !/rgba\(\s*\d+\s*,\s*\d+\s*,\s*\d+\s*,\s*0\s*\)/.test(bg)) { fondo = bg; break; }
        el = el.parentNode;
      }
      if (!fondo) fondo = '#ffffff';
    }
    if (!v('--ink')) testo = vicino.color || testo;
    var box = document.createElement('a');
    box.id = 'hub-crea-cta';
    box.href = href;
    box.setAttribute('style', 'display:flex;align-items:center;justify-content:space-between;gap:10px;margin:14px auto 10px;padding:8px 10px 8px 14px;max-width:320px;box-sizing:border-box;border-radius:11px;border:1px solid ' + accento + ';background:transparent;text-decoration:none;text-align:left;font-family:inherit');
    var t = document.createElement('span');
    t.textContent = domanda;
    t.setAttribute('style', 'font-size:13px;font-weight:600;line-height:1.3;color:' + testo);
    var f = document.createElement('span');
    f.setAttribute('aria-hidden', 'true');
    f.textContent = '→';
    f.setAttribute('style', 'flex:none;width:24px;height:24px;font-size:13px;border-radius:50%;background:' + accento + ';color:' + fondo + ';display:flex;align-items:center;justify-content:center;font-weight:700');
    box.appendChild(t); box.appendChild(f);

    var blocco = pw.parentNode && pw.parentNode.tagName !== 'BODY' ? pw.parentNode : pw;
    blocco.parentNode.insertBefore(box, blocco);
    }

    // anche «Powered by» porta il codice della pagina
    try {
      var u = new URL(pw.href);
      u.searchParams.set('src', slug);
      pw.href = u.toString();
    } catch (e) {}
  }

  function avvia() {
    riempiCampi();
    if (ESCLUSE.indexOf(slug) < 0) aggiungiInvito();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', avvia);
  else avvia();
})();
