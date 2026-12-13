"""Costruisce index.html (sito) e anteprima.html (artefatto con caratteri incorporati)."""
import base64, json, pathlib, re, sys

R = pathlib.Path(__file__).resolve().parent.parent
SRC = R / 'src'
HUB = 'https://hubff.cloud'

t = (SRC / 'template.html').read_text(encoding='utf-8')
logo = pathlib.Path('/home/claude/frag_logo.svg').read_text(encoding='utf-8') if pathlib.Path('/home/claude/frag_logo.svg').exists() else (SRC / 'logo.svg').read_text(encoding='utf-8')
ordine = (SRC / 'ordine.html').read_text(encoding='utf-8')
script = (SRC / 'script.html').read_text(encoding='utf-8')

def svg(path, w=18, sw=2.2, cls='ok-ic'):
    return f'<svg class="{cls}" width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{path}"/></svg>'

OK = svg('m5 12.5 4.5 4.5L19 7.5')
NO = svg('M7 7l10 10M17 7 7 17', cls='')
PIU = svg('M12 5v14M5 12h14')
PIU2 = svg('M12 5v14M5 12h14', w=20, sw=2)
GIU = svg('m6 9 6 6 6-6', w=20, sw=2, cls='')
SHARE = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.6 13.5 6.8 4M15.4 6.5l-6.8 4"/></svg>'
RUBRICA = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9" cy="8" r="3.6"/><path d="M2.5 20.5c0-3.7 2.9-6.5 6.5-6.5s6.5 2.8 6.5 6.5"/><path d="M19 8v6M16 11h6"/></svg>'
MAPPA = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h10"/></svg>'
SU = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 15 6-6 6 6"/></svg>'
NFC = '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M8.5 8.5a5 5 0 0 1 0 7"/><path d="M11.5 6a8.5 8.5 0 0 1 0 12"/><path d="M14.5 3.5a12 12 0 0 1 0 17"/><circle cx="5.5" cy="12" r="1.2" fill="currentColor"/></svg>'

faq = [
 ("Serve un’app?", "No. Basta avvicinare la tessera al telefono sbloccato: la tua pagina si apre nel browser. Non devi installare nulla, e nemmeno chi riceve il biglietto."),
 ("Funziona con iPhone?", "Sì, con iPhone e con i telefoni Android dotati di NFC. Chi ha un telefono senza NFC apre la tua pagina dal link, che puoi mandare anche su WhatsApp o per email."),
 ("Posso cambiare i dati?", "Sì, e la tessera resta la stessa. Con Standard e Personalizzata aggiorni da solo i tuoi dati quando vuoi: dalla tua pagina chiedi un codice, lo ricevi per email e modifichi. Con la Pro, in più, facciamo noi quattro modifiche al mese, entro due giorni lavorativi, non cumulabili."),
 ("Posso averla nel Wallet del telefono?", "Sì, con la Personalizzata e con la Pro: ti prepariamo il biglietto per il Wallet di Apple e di Google. Se un giorno non hai la tessera con te, mostri il biglietto dal telefono: chi ti incontra inquadra il codice e apre la tua pagina."),
 ("Cosa succede se perdo la tessera?", "Ce lo segnali dal modulo di contatto: disattiviamo la tessera persa, che smette subito di funzionare, e spostiamo la tua pagina su una tessera nuova. La ristampa costa 19 € più 10 € di spedizione, IVA esclusa."),
 ("Come pago?", "Il pagamento è anticipato e si fa online con carta, Apple Pay, Satispay o Klarna. Per la Standard, appena invii l’ordine trovi il tasto per pagare: la spediamo entro 5 giorni lavorativi dal pagamento. Per Personalizzata e Pro ti scriviamo entro due giorni lavorativi con la bozza; quando la approvi ti mandiamo il link per pagare. Stampiamo e spediamo entro 10 giorni lavorativi dall’approvazione."),
 ("Posso disdire la Pro?", "Sì. Il canone è valido 12 mesi e poi si rinnova tacitamente: puoi disdire quando vuoi, con due mesi di preavviso. Alla fine le tessere e la pagina restano tue e continuano a funzionare con i dati di quel momento, ma non puoi più cambiarli."),
]
def offerta(nome, prezzo, url):
    return {"@type": "Offer", "name": nome, "price": prezzo, "priceCurrency": "EUR", "url": url,
            "availability": "https://schema.org/InStock", "eligibleCustomerType": "https://schema.org/Business",
            "priceSpecification": {"@type": "UnitPriceSpecification", "price": prezzo, "priceCurrency": "EUR", "valueAddedTaxIncluded": False}}
ld = [
 {"@context": "https://schema.org", "@type": "Product", "name": "HUB-card",
  "description": "Biglietto da visita NFC: avvicini la tessera al telefono e si apre la tua pagina con contatti, listino e «Salva in rubrica». Senza app. Da 49 € IVA esclusa.",
  "image": "https://hub-card.it/assets/og-hub-card.jpg", "brand": {"@type": "Brand", "name": "HUB by Fan Fidelity"},
  "category": "Biglietto da visita NFC",
  "offers": {"@type": "AggregateOffer", "priceCurrency": "EUR", "lowPrice": "49.00", "highPrice": "149.00", "offerCount": 3,
   "offers": [offerta("HUB-card Standard", "49.00", "https://hub-card.it/#ordine"),
              offerta("HUB-card Personalizzata", "99.00", HUB + "/crea/?livello=personalizzata"),
              offerta("HUB-card Pro (attivazione, più canone di 9,90 € al mese)", "149.00", HUB + "/crea/?livello=pro")]}},
 {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
   {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
 {"@context": "https://schema.org", "@type": "Organization", "name": "HUB by Fan Fidelity", "legalName": "Locanda S.r.l.",
  "url": "https://hub-card.it/", "logo": "https://hub-card.it/assets/hub-logo.svg", "vatID": "IT05885710482",
  "address": {"@type": "PostalAddress", "streetAddress": "Via delle Cantine 27", "postalCode": "50041", "addressLocality": "Calenzano", "addressRegion": "FI", "addressCountry": "IT"}},
]
jsonld = '\n'.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld)

ITALIC = """<style>
@font-face{font-family:'Cormorant Garamond';font-style:italic;font-weight:600;font-display:swap;src:url(/assets/fonts/cormorant-garamond-latin-600-italic.woff2) format('woff2')}
@font-face{font-family:'Manrope';font-style:normal;font-weight:400;font-display:swap;src:url(/assets/fonts/manrope-latin-400-normal.woff2) format('woff2')}
</style>"""

def render(fonts, hub):
    s = t
    for k, v in {'{{ORDINE}}': ordine, '{{SCRIPT}}': script, '{{JSONLD}}': jsonld, '{{LOGO}}': logo,
                 '{{FONTS}}': fonts, '{{OK}}': OK, '{{NO}}': NO, '{{PIU}}': PIU, '{{PIU2}}': PIU2,
                 '{{GIU}}': GIU, '{{SHARE}}': SHARE, '{{RUBRICA}}': RUBRICA, '{{MAPPA}}': MAPPA, '{{SU}}': SU, '{{NFC}}': NFC}.items():
        s = s.replace(k, v)
    s = s.replace('{{HUB}}', hub)
    left = re.findall(r'\{\{[A-Z0-9]+\}\}', s)
    assert not left, left
    return s

site = render('<link href="/assets/fonts.css" rel="stylesheet">\n' + ITALIC, HUB)
(R / 'index.html').write_text(site, encoding='utf-8')

# anteprima: caratteri incorporati, link assoluti
F = R / 'assets' / 'fonts'
faces = [('Cormorant Garamond', 'normal', 600, 'cormorant-garamond-latin-600-normal'),
         ('Cormorant Garamond', 'italic', 600, 'cormorant-garamond-latin-600-italic'),
         ('Manrope', 'normal', 400, 'manrope-latin-400-normal'), ('Manrope', 'normal', 500, 'manrope-latin-500-normal'),
         ('Manrope', 'normal', 600, 'manrope-latin-600-normal'), ('Manrope', 'normal', 700, 'manrope-latin-700-normal')]
css = ''.join("@font-face{font-family:'%s';font-style:%s;font-weight:%d;font-display:swap;src:url(data:font/woff2;base64,%s) format('woff2')}"
              % (f, st, w, base64.b64encode((F / (n + '.woff2')).read_bytes()).decode()) for f, st, w, n in faces)
prev = render('<style>' + css + '</style>', HUB)
prev = prev.replace('src="/assets/card-config.js"', 'src="' + HUB + '/assets/card-config.js"').replace('src="/assets/hubref.js" defer', 'src="' + HUB + '/assets/hubref.js" defer')
prev = prev.replace('href="/"', 'href="#"')
(R / 'anteprima.html').write_text(prev, encoding='utf-8')
print('ok', len(site), len(prev))
