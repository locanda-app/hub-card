"""Prende il configuratore /crea di hubff.cloud (SITO_52) e lo migliora per hub-card.it:
logo che si adatta a ogni forma, controllo della qualità, istruzioni chiare, tessera in più a 19 €."""
import pathlib, sys
R = pathlib.Path(__file__).resolve().parent.parent
src = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')
s = src

def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (old[:60], c)
    s = s.replace(old, new)

# --- dominio ufficiale
rep('<link rel="canonical" href="https://hubff.cloud/crea/">', '<link rel="canonical" href="https://hub-card.it/crea/">')
rep('<meta property="og:url" content="https://hubff.cloud/crea/">', '<meta property="og:url" content="https://hub-card.it/crea/">')

# --- tessera in più a 19 € e formula del canone in vigore
rep('Tessere in più · 29 € + IVA l’una', 'Tessere in più · 19 € + IVA l’una')
rep('t += n * 29;', 't += n * 19;')
rep('totale:(pro?149:99)+extra*29,', 'totale:(pro?149:99)+extra*19,')
rep('Canone 9,90 €/mese: durata 12 mesi, poi disdetta con due mesi di preavviso.',
    'Canone 9,90 €/mese, valido 12 mesi e rinnovabile tacitamente; disdici con due mesi di preavviso.')
rep('href="/card/?livello=standard#ordine"', 'href="/?livello=standard#ordine"')

# --- istruzioni chiare sul logo
old_hint = '<div class="hint">Meglio un PDF o un SVG vettoriale, che in stampa resta nitido; vanno bene anche PNG e JPG. Al massimo 5 MB. Senza logo usiamo le tue iniziali.</div></div>\n    </div>'
new_hint = '''<div class="hint">PDF, SVG, PNG o JPG, al massimo 5 MB. Senza logo usiamo le tue iniziali.</div><div class="hint lq" id="logo-info" hidden></div></div>
    </div>
    <details class="guida-logo">
      <summary>Come preparare il logo per la stampa</summary>
      <ul>
        <li><b>Il formato migliore</b> è un PDF o un SVG vettoriale: in stampa resta nitido a ogni grandezza.</li>
        <li><b>Se hai solo un’immagine</b> (PNG o JPG), serve almeno 1.000 pixel sul lato lungo. Le immagini prese da un sito o da WhatsApp di solito sono troppo piccole.</li>
        <li><b>Lo sfondo trasparente</b> (PNG o SVG) è l’ideale. Se il logo ha uno sfondo colorato, puoi usare quel colore per tutta la tessera.</li>
        <li><b>Qualunque forma va bene</b>: largo, alto o quadrato. L’anteprima lo adatta da sola; tu scegli la cornice e la grandezza.</li>
        <li><b>I colori esatti</b>: se conosci i codici del tuo marchio (Pantone o HEX), scrivili nella casella qui sotto e li rispettiamo in stampa.</li>
        <li><b>La tessera</b> misura 85,6 × 54 mm e la stampiamo a 600 dpi. Scritte molto piccole o linee sottilissime potrebbero non leggersi.</li>
        <li><b>Prima della stampa</b> ti mandiamo la bozza da approvare, con due revisioni.</li>
        <li><b>Carica solo un logo che hai il diritto di usare</b>, come previsto dalle <a href="/condizioni/" target="_blank" rel="noopener">condizioni del servizio</a>.</li>
      </ul>
      <button type="button" class="chiudi-guida" onclick="var d=this.closest('details');d.open=false;d.scrollIntoView({block:'nearest',behavior:'smooth'})">✕ Chiudi</button>
    </details>
    <label for="colori_marchio">Codici dei colori del tuo marchio <small style="font-weight:500;color:var(--mut)">(facoltativo)</small></label>
    <input type="text" id="colori_marchio" name="colori_marchio" maxlength="80" placeholder="Per esempio: Pantone 476 C, #483628">'''
rep(old_hint, new_hint)
rep('<div class="hint">Trascina il cursore e guarda come cambia sulla tessera e nella pagina. Nome e cognome restano sempre visibili. Nell’anteprima definitiva rifiniamo noi i dettagli a mano.</div>',
    '<div class="hint">Trascina il cursore e guarda come cambia sulla tessera e nella pagina. Nome e cognome restano sempre visibili. Nella bozza definitiva rifiniamo noi i dettagli a mano.</div>')

# --- stili: logo libero che segue la sua forma, guida, avvisi
css = '''
.guida-logo{margin:12px 0 4px;border:1.5px solid var(--line);border-radius:12px;background:#fff;padding:0 14px}
.guida-logo summary{cursor:pointer;min-height:46px;display:flex;align-items:center;font-weight:700;font-size:14px}
.guida-logo ul{margin:0 0 12px;padding-left:18px;font-size:13.5px;line-height:1.5;color:var(--mut)}
.guida-logo li{margin:6px 0}.guida-logo b{color:var(--ink,#1f2a37)}
.hint.lq{color:#1f2a37;background:#fbf6ee;border:1px solid #e3d3b6;border-radius:10px;padding:8px 10px;margin-top:8px}
.hint.lq.warn{background:#fbe9e5;border-color:#efc2b8;color:#7a2e14}
.hint.lq button{margin-top:6px;border:0;border-radius:999px;padding:8px 14px;font:inherit;font-weight:700;font-size:13px;cursor:pointer;display:inline-flex;align-items:center;gap:8px}
.hint.lq button i{width:16px;height:16px;border-radius:50%;border:1px solid rgba(0,0,0,.25);display:inline-block}
.chiudi-guida{display:flex;margin:0 auto 14px;align-items:center;gap:6px;min-height:44px;padding:0 20px;border-radius:999px;border:1.5px solid #1f2a37;background:transparent;color:#1f2a37;font:inherit;font-weight:700;font-size:14px;cursor:pointer}
.prev-tg{display:none}
@media(min-width:860px){.prev{max-height:calc(100vh - 32px);overflow:auto;scrollbar-width:thin}}
@media(max-width:859px){
  .prev{position:sticky;top:0;z-index:30;background:var(--bg,#f6f3ee);margin:0 -16px;padding:10px 16px 12px;box-shadow:0 10px 18px rgba(31,42,55,.12)}
  .prev h2{display:none}
  .prev .tess{max-width:250px;border-radius:12px;box-shadow:0 8px 18px rgba(31,42,55,.22)}
  .prev .cap{display:none}
  .prev .tess h3{font-size:clamp(18px,7vw,26px);white-space:normal;line-height:1}
  .prev .tess .tag{font-size:7px}
  .prev .phone{display:none;max-height:60vh;overflow:auto}
  .prev.apri .phone{display:block;margin-top:12px}
  .prev-tg{display:flex;margin:8px auto 0;align-items:center;justify-content:center;min-height:36px;padding:0 16px;border-radius:999px;border:1.5px solid #1f2a37;background:#fff;color:#1f2a37;font:inherit;font-weight:700;font-size:13px;cursor:pointer}
}
.tess .mono.l-libero.forma{aspect-ratio:auto;height:auto}
.tess .mono.l-libero.forma img{width:100%;height:auto;max-height:none}
.phone .pm.l-libero.forma{height:auto!important}
.phone .pm.l-libero.forma img{width:100%;height:auto}
'''
rep('.tess .mono.c-bianco img,.phone .pm.c-bianco img{filter:brightness(0) invert(1)}',
    css.strip() + '\n.tess .mono.c-bianco img,.phone .pm.c-bianco img{filter:brightness(0) invert(1)}')

# --- grandezza: per i loghi liberi segue la forma del logo
rep("""    $('t-mono').style.width=sz+'%';
    var pw=Math.round(64*sz/15);$('p-mono').style.width=Math.min(pw,150)+'px';$('p-mono').style.height=(st==='libero'&&logoSrc)?'auto':Math.min(pw,150)+'px';""",
"""    var forma=(st==='libero'&&logoSrc);
    ['t-mono','p-mono'].forEach(function(id){$(id).classList.toggle('forma',forma)});
    if(forma){
      /* logo senza cornice: la grandezza è l'area, la forma la decide il logo */
      var k=Math.sqrt(logoRatio);
      $('t-mono').style.width=Math.min(sz*1.35*k,60)+'%';
      $('p-mono').style.width=Math.min(Math.round(64*sz/15*k),250)+'px';$('p-mono').style.height='auto';
    } else {
      $('t-mono').style.width=sz+'%';
      var pw=Math.round(64*sz/15);$('p-mono').style.width=Math.min(pw,150)+'px';$('p-mono').style.height=Math.min(pw,150)+'px';
    }""")

# --- analisi del logo: toglie i margini vuoti, misura la forma, legge lo sfondo, controlla la risoluzione
rep("  function mostraLogo(src){logoSrc=src;$('pv').innerHTML='<img src=\"'+src+'\" alt=\"\">';$('lcol-box').style.display='block';applyLogo();}",
"""  var logoRatio=1,logoInfo='',autoLibero=false;
  function hex2(n){return ('0'+n.toString(16)).slice(-2)}
  function analizza(src,raster,cb){
    var im=new Image();im.onload=function(){
      var w=im.naturalWidth||0,h=im.naturalHeight||0;
      if(!w||!h){cb({src:src,ratio:1,w:0,h:0,bg:null});return}
      var M=Math.min(1,900/Math.max(w,h)),cw=Math.max(1,Math.round(w*M)),ch=Math.max(1,Math.round(h*M));
      var c=document.createElement('canvas');c.width=cw;c.height=ch;var x=c.getContext('2d');x.drawImage(im,0,0,cw,ch);
      var d;try{d=x.getImageData(0,0,cw,ch).data}catch(err){cb({src:src,ratio:w/h,w:w,h:h,bg:null});return}
      function px(i,j){var o=(j*cw+i)*4;return [d[o],d[o+1],d[o+2],d[o+3]]}
      var co=[px(0,0),px(cw-1,0),px(0,ch-1),px(cw-1,ch-1)];
      var trasp=co.every(function(p){return p[3]<20});
      var uni=!trasp&&co.every(function(p){return Math.abs(p[0]-co[0][0])+Math.abs(p[1]-co[0][1])+Math.abs(p[2]-co[0][2])<24&&p[3]>240});
      var bg=co[0];
      function vuoto(p){return trasp?p[3]<20:(uni?Math.abs(p[0]-bg[0])+Math.abs(p[1]-bg[1])+Math.abs(p[2]-bg[2])<30:false)}
      var x0=cw,y0=ch,x1=-1,y1=-1;
      if(trasp||uni){for(var j=0;j<ch;j+=2)for(var i=0;i<cw;i+=2){if(!vuoto(px(i,j))){if(i<x0)x0=i;if(i>x1)x1=i;if(j<y0)y0=j;if(j>y1)y1=j}}}
      var out=src,rw=w,rh=h;
      if(x1>x0&&y1>y0&&((x1-x0)<cw*0.96||(y1-y0)<ch*0.96)){
        var pad=Math.round(Math.max(x1-x0,y1-y0)*0.04);x0=Math.max(0,x0-pad);y0=Math.max(0,y0-pad);x1=Math.min(cw-1,x1+pad);y1=Math.min(ch-1,y1+pad);
        var tw=x1-x0+1,th=y1-y0+1,c2=document.createElement('canvas');c2.width=Math.round(tw/M);c2.height=Math.round(th/M);
        c2.getContext('2d').drawImage(im,x0/M,y0/M,tw/M,th/M,0,0,c2.width,c2.height);
        out=c2.toDataURL('image/png');rw=c2.width;rh=c2.height;
      }
      cb({src:out,ratio:rw/rh,w:w,h:h,bg:uni?'#'+hex2(bg[0])+hex2(bg[1])+hex2(bg[2]):null,raster:raster});
    };im.onerror=function(){cb({src:src,ratio:1,w:0,h:0,bg:null})};im.src=src;
  }
  function scegliStile(v){document.querySelectorAll('#lstile .stile').forEach(function(l){var i=l.querySelector('input');var on=i.value===v;i.checked=on;l.classList.toggle('on',on)})}
  function mostraLogo(src,raster){
    analizza(src,raster,function(a){
      logoSrc=a.src;logoRatio=Math.max(0.25,Math.min(6,a.ratio||1));
      $('pv').innerHTML='<img src="'+a.src+'" alt="">';$('lcol-box').style.display='block';
      var lato=Math.max(a.w,a.h),box=$('logo-info'),msg=[],warn=false;
      var forma=logoRatio>1.35?'largo':(logoRatio<0.75?'alto':'quadrato');
      if(forma==='quadrato'&&autoLibero){scegliStile('cerchio');autoLibero=false;}
      if(forma!=='quadrato'){scegliStile('libero');autoLibero=true;msg.push('Il tuo logo è '+(forma==='largo'?'più largo che alto':'più alto che largo')+': l’abbiamo messo «Senza cornice», così si vede per intero. Puoi cambiarlo qui sotto.');}
      if(a.raster&&lato&&lato<600){warn=true;msg.push('Il logo è piccolo ('+a.w+' × '+a.h+' pixel): in stampa potrebbe uscire sgranato. Se puoi, carica un file più grande (almeno 1.000 pixel sul lato lungo) oppure un PDF o un SVG.');}
      else if(a.raster&&lato&&lato<1000){msg.push('Il logo misura '+a.w+' × '+a.h+' pixel: va bene per la pagina, per la stampa sarebbe meglio un file più grande o vettoriale.');}
      box.innerHTML='';box.classList.toggle('warn',warn);
      msg.forEach(function(t){var p=document.createElement('div');p.textContent=t;box.appendChild(p)});
      if(a.bg){var b=document.createElement('button');b.type='button';b.style.background=a.bg;var dark=lum(a.bg)<.5;b.style.color=dark?'#fff':'#1f2a37';b.innerHTML='<i style="background:'+a.bg+'"></i>';b.appendChild(document.createTextNode((chiaro?'Tessera chiara come lo sfondo del logo':'Usa lo sfondo del logo per la tessera')+' ('+a.bg+')'));b.addEventListener('click',function(){setBg(a.bg);var cp=$('cpick');if(cp)cp.value=a.bg});var chiaro=lum(a.bg)>.85;var p2=document.createElement('div');p2.textContent=chiaro?'Il logo ha lo sfondo bianco, che sulla tessera colorata si vede come un rettangolo. Se puoi, carica la versione con lo sfondo trasparente (PNG o SVG); altrimenti puoi fare la tessera chiara:':'Il logo ha uno sfondo pieno: puoi usare lo stesso colore per tutta la tessera, così logo e tessera si fondono.';box.appendChild(p2);box.appendChild(b);}
      box.hidden=!box.childNodes.length;
      logoInfo='Logo: '+(a.w?a.w+'×'+a.h+' px, ':'')+forma+(a.bg?', sfondo '+a.bg:'');
      applyLogo();
    });
  }""")

# il PDF arriva già vettoriale: non va segnalato come piccolo
rep("if(f.type==='application/pdf'||/\\.pdf$/i.test(f.name)){pdfToPng(f,mostraLogo);return}",
    "if(f.type==='application/pdf'||/\\.pdf$/i.test(f.name)){pdfToPng(f,function(u){mostraLogo(u,false)});return}")
rep("var r=new FileReader();r.onload=function(e){mostraLogo(e.target.result)};r.readAsDataURL(f);",
    "var svg=/svg/i.test(f.type)||/\\.svg$/i.test(f.name);var r=new FileReader();r.onload=function(e){mostraLogo(e.target.result,!svg)};r.readAsDataURL(f);")

# il riepilogo inviato con la richiesta riporta forma, misura e codici dei colori
rep("+' · Grandezza: '+$('lsize').value;}",
    "+' · Grandezza: '+$('lsize').value+(logoSrc&&logoInfo?' · '+logoInfo:'')+(($('colori_marchio')&&$('colori_marchio').value.trim())?' · Colori del marchio: '+$('colori_marchio').value.trim():'');}")
rep("  $('lsize').addEventListener('input',applyLogo);",
    "  $('lsize').addEventListener('input',applyLogo);\n  if($('colori_marchio'))$('colori_marchio').addEventListener('input',function(){riassunto()});")

# anteprima sul telefono: tasto per vedere anche la pagina
rep('  <p class="cap">Fronte della tessera · sul retro «Restiamo in contatto»</p>\n',
    '  <p class="cap">Fronte della tessera · sul retro «Restiamo in contatto»</p>\n  <button type="button" class="prev-tg" id="prev-tg" aria-expanded="false" onclick="var a=this.parentNode.classList.toggle(\'apri\');this.setAttribute(\'aria-expanded\',a);this.textContent=a?\'Nascondi la pagina\':\'Vedi anche la pagina\'">Vedi anche la pagina</button>\n')

# testi più naturali (stesso metodo della pagina di vendita)
rep('Compila i campi: tessera e pagina prendono forma mentre scrivi. Alla stampa, al chip e alla configurazione pensa HUB by Fan Fidelity.',
    'Compila i campi e guarda la tua tessera e la tua pagina cambiare mentre scrivi. Alla stampa e al chip pensiamo noi.')
rep('Due tessere identiche', '2 tessere identiche', 2)

out = R / 'crea' / 'index.html'
out.parent.mkdir(exist_ok=True)
out.write_text(s, encoding='utf-8')
print('crea ok', len(src), '->', len(s))
