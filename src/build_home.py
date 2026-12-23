#!/usr/bin/env python3
"""Costruisce index.html: grafica approvata il 23/12 (home-grafica.html) + modulo d'ordine (ordine-home.html, script-home.html, stile dal template)."""
import re,base64,json,pathlib,html,sys
Q=pathlib.Path(__file__).parent;R=Q.parent
S=(Q/'home-grafica.html').read_text(encoding='utf-8')
def sub(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90]);return s.replace(a,b)
# 1. immagini e video fuori dalla pagina
EST={'video/mp4':'mp4','image/jpeg':'jpg','image/svg+xml':'svg','image/png':'png'};visti={}
def fuori(m):
    mime,b=m.group(2),m.group(3)
    if b not in visti:
        n=f'home-{len(visti)+1}.{EST[mime]}';(R/'assets/home'/n).write_bytes(base64.b64decode(b));visti[b]=n
    return f'{m.group(1)}="/assets/home/{visti[b]}"'
S=re.sub(r'(src|poster)="data:([\w/+]+);base64,([^"]+)"',fuori,S)
# 2. stili e corpo
stili=re.findall(r'<style>(.*?)</style>',S,re.S)[1:]
corpo=S[S.index('<header class="e-top">'):S.rindex('</body>')]
# 3. collegamenti
corpo=sub(corpo,'<a href="#" class="lg">','<a href="/" class="lg" aria-label="HUB-card, inizio">')
corpo=corpo.replace('href="#ordina">Scegli Standard','href="?livello=standard#ordine" data-livello="standard">Scegli Standard')
corpo=corpo.replace('href="#ordina">Scegli Solo Wallet','href="?livello=wallet#ordine" data-livello="wallet">Scegli Solo Wallet')
corpo=corpo.replace('href="#ordina">Scegli Personalizzata','href="https://hubff.cloud/crea/?livello=personalizzata" data-crea="personalizzata">Scegli Personalizzata')
corpo=corpo.replace('href="#ordina">Scegli Pro','href="https://hubff.cloud/crea/?livello=pro" data-crea="pro">Scegli Pro')
corpo=sub(corpo,'href="#ordina">Scegli la Pro','href="https://hubff.cloud/crea/?livello=pro" data-crea="pro">Scegli la Pro')
corpo=sub(corpo,'href="#">Prepara la tua Pro','href="https://hubff.cloud/crea/?livello=pro" data-crea="pro">Prepara la tua Pro')
corpo=sub(corpo,'href="#">Ordina la Standard','href="?livello=standard#ordine" data-livello="standard">Ordina la Standard')
corpo=sub(corpo,'href="#">Ordina Solo Wallet','href="?livello=wallet#ordine" data-livello="wallet">Ordina Solo Wallet')
for n,u in(('Privacy','privacy'),('Cookie','cookie'),('Condizioni del servizio','condizioni')):corpo=sub(corpo,f'<a href="#">{n}',f'<a href="/{u}/">{n}')
corpo=sub(corpo,'<u>HUB Team</u>','<a href="https://hubff.cloud/hub/#ric">HUB Team</a>')
corpo=sub(corpo,'<span>P.IVA e C.F. 05885710482</span>','<span>P.IVA e C.F. 05885710482</span><span>REA FI-583043</span><span>Capitale sociale 10.000,00 € i.v.</span><span>PEC locandasrl@arubapec.it</span><span><a href="mailto:info@hub-card.it">info@hub-card.it</a></span>')
corpo=sub(corpo,'<div class="barra"><div><b>Da 49','<div class="barra" id="barra"><div><b>Da 49')
# ogni tasto «Ordina» apre subito il modulo (prima scorreva soltanto)
corpo=sub(corpo,'<a class="e-btn" href="#prezzi">Ordina','<a class="e-btn" href="?livello=standard#ordine" data-livello="standard">Ordina')
corpo=sub(corpo,'<a class="btn oro" href="#ordina">Ordina</a>','<a class="btn oro" href="?livello=standard#ordine" data-livello="standard">Ordina</a>')
corpo=sub(corpo,'<a href="#ordina">Ordina</a>','<a href="#ordina" data-livello="standard">Ordina</a>')
assert 'href="#"' not in corpo
# 4. modulo d'ordine, chiuso finché non si sceglie
T=(R/'src/template.html').read_text(encoding='utf-8')
css=T[T.index('/* ordine (stile'):];css=css[:css.index('.conferma .pagax{')];css+='.conferma .pagax{font-size:15px}\n'
base='.nascosto{display:none!important}\n'+'\n'.join(re.findall(r'^\.b(?:\.oro|:hover)?\{.*$',T,re.M))
def scopa(c):
    out='';i=0
    while i<len(c):
        m=re.compile(r'\s*(/\*.*?\*/\s*)*',re.S).match(c,i);i=m.end()
        if i>=len(c):break
        j=c.index('{',i);sel=c[i:j].strip();d=1;k=j+1
        while d:d+={'{':1,'}':-1}.get(c[k],0);k+=1
        corpo_=c[j+1:k-1]
        out+=f'{sel}{{{scopa(corpo_)}}}\n' if sel.startswith('@') else ','.join('#ordine '+x.strip() for x in sel.split(','))+f'{{{corpo_}}}\n'
        i=k
    return out
ORD='''body.ordina>*:not(#ordine):not(.e-top):not(footer){display:none!important}
body.ordina .e-top{position:static}
body.ordina .e-top nav,body.ordina .e-top .w>a:not(.lg){display:none!important}
body.ordina #ordine{padding-top:20px}
#ordine .indietro{border:0;background:none;padding:0;margin:0 0 10px;min-height:44px;font:700 15px var(--sans);color:var(--ink);cursor:pointer}
#ordine .largo{grid-column:1/-1}
#ordine .altri summary{cursor:pointer;font-weight:700;font-size:15px;min-height:28px}
#ordine .altri summary small{font-weight:500;color:var(--mut)}
@media(min-width:960px){body.ordina #ordine .riep{top:24px}}
'''
var=re.search(r'^:root\{(.*)\}$',T,re.M).group(1)
css='#ordine.nascosto{display:none}\n#ordine{'+var+';--font:var(--serif);--testo:var(--sans);scroll-margin-top:96px;padding:56px 0 72px}\n@media(max-width:760px){#ordine{padding:40px 0 56px}}\n#ordine h2{font-size:clamp(36px,6vw,56px)}\n#ordine .intro{margin-top:12px;color:var(--mut)}\n#ordine .chiudi-ord{margin-top:18px;border:0;background:none;font:700 15px var(--sans);color:var(--ink);min-height:44px;cursor:pointer;text-decoration:underline}\n.barra.via-b{display:none}\n'+ORD+'#ordine .blocco h3,#ordine .riep h3{font-family:var(--sans);line-height:1.4}\n#ordine .b{font-family:var(--sans)}\n#ordine:has(#conferma:not(.nascosto)) .chiudi-ord,#ordine:has(#conferma:not(.nascosto)) .intro{display:none}\n.legali a,.dati a{color:inherit}\n'+scopa(base+'\n'+css)+'#ordine .cons input{width:24px;height:24px}\n#ordine .campo label{font-size:14px}\n@media(max-width:559px){#ordine .blocco{padding:18px 16px}#ordine .g3{grid-template-columns:1fr 1fr}#ordine .g3 .campo:first-child{grid-column:1/-1}}\n@media(min-width:560px){#ordine .g3{grid-template-columns:1fr 110px 110px}}\n'
form=(Q/'ordine-home.html').read_text(encoding='utf-8');scr=(Q/'script-home.html').read_text(encoding='utf-8')
testa=re.search(r'<!doctype html>.*?<link href="/assets/fonts.css" rel="stylesheet">',(Q/'testa.html').read_text(encoding='utf-8'),re.S).group(0)
faq=[(html.unescape(a),html.unescape(b)) for a,b in re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>',corpo)]
assert len(faq)==6
def off(n,p,u):return{"@type":"Offer","name":n,"price":p,"priceCurrency":"EUR","url":u if u.startswith("http") else "https://hub-card.it/"+u,"availability":"https://schema.org/InStock","eligibleCustomerType":"https://schema.org/Business","priceSpecification":{"@type":"UnitPriceSpecification","price":p,"priceCurrency":"EUR","valueAddedTaxIncluded":False}}
ld=[{"@context":"https://schema.org","@type":"Product","name":"HUB-card","description":"Biglietto da visita NFC: avvicini la tessera al telefono e si apre la tua pagina con contatti, listino e «Salva in rubrica». Senza app. Da 49 € IVA esclusa.","image":"https://hub-card.it/assets/og-hub-card.jpg","brand":{"@type":"Brand","name":"HUB by Fan Fidelity"},"category":"Biglietto da visita NFC","offers":[off("Solo Wallet","19.90","?livello=wallet#ordine"),off("HUB-card Standard","49.00","?livello=standard#ordine"),off("HUB-card Personalizzata","99.00","https://hubff.cloud/crea/?livello=personalizzata"),off("HUB-card Pro","149.00","https://hubff.cloud/crea/?livello=pro")]},
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in faq]},
{"@context":"https://schema.org","@type":"Organization","name":"HUB by Fan Fidelity","legalName":"Locanda S.r.l.","url":"https://hub-card.it/","logo":"https://hub-card.it/assets/hub-logo.svg","email":"info@hub-card.it","vatID":"IT05885710482","address":{"@type":"PostalAddress","streetAddress":"Via delle Cantine 27","postalCode":"50041","addressLocality":"Calenzano","addressRegion":"FI","addressCountry":"IT"}}]
i=corpo.index('<footer>')
corpo='<div id="top"></div>'+corpo[:i]+form+corpo[i:]
P=testa+'\n<style>'+'\n'.join(stili)+'\n'+css+'</style>\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(x,ensure_ascii=False)+'</script>' for x in ld)+'\n</head>\n<body>\n'+corpo+scr+'\n</body>\n</html>\n'
(R/'index.html').write_text(P,encoding='utf-8');print(len(P),visti.values())
