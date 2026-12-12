"""Dopo build.py: prepara anteprima.html per l'artefatto (foto del telefono, niente ordini veri, selettore dei caratteri)."""
import base64, pathlib, re
R = pathlib.Path(__file__).resolve().parent.parent
p = (R / 'anteprima.html').read_text(encoding='utf-8')
b = base64.b64encode((R / 'src' / 'demo-small.jpg').read_bytes()).decode()
p = re.sub(r'<iframe src="[^"]*"[^>]*></iframe>', '<img src="data:image/jpeg;base64,' + b + '" alt="" style="width:100%;height:100%;object-fit:cover;object-position:top">', p)
p = p.replace('</title>', '</title>\n<meta name="claude:search" content="Anteprima della nuova pagina di vendita HUB-card per hub-card.it: biglietto da visita NFC con racconto, prezzi, domande e modulo d\'ordine, con un selettore per provare diversi caratteri. Pagina in crema, blu notte e oro.">', 1)
p = p.replace('<script src="https://hubff.cloud/assets/card-config.js"></script>', '').replace('<script src="https://hubff.cloud/assets/hubref.js" defer></script>', '')

FONTS = [
  ('Attuale · Cormorant + Manrope', "'Cormorant Garamond',Georgia,serif", "Manrope,system-ui,sans-serif", 'Elegante e leggero, lo stile di marca di oggi'),
  ('Playfair Display + Inter', "'Playfair Display',Georgia,serif", "Inter,system-ui,sans-serif", 'Classico, più contrasto: sembra una rivista'),
  ('Fraunces + Manrope', "Fraunces,Georgia,serif", "Manrope,system-ui,sans-serif", 'Morbido e caldo, più contemporaneo'),
  ('DM Serif Display + DM Sans', "'DM Serif Display',Georgia,serif", "'DM Sans',system-ui,sans-serif", 'Editoriale, deciso, molto leggibile'),
  ('Bodoni Moda + Manrope', "'Bodoni Moda',Georgia,serif", "Manrope,system-ui,sans-serif", 'Lusso all’italiana, alta moda'),
  ('Sora + Manrope', "Sora,system-ui,sans-serif", "Manrope,system-ui,sans-serif", 'Tutto senza grazie: tecnologico e pulito'),
]
gf = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
      '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,600&family=Inter:wght@400;500;600;700'
      '&family=Fraunces:ital,opsz,wght@0,9..144,600;1,9..144,600&family=DM+Serif+Display:ital@0;1&family=DM+Sans:wght@400;500;600;700'
      '&family=Bodoni+Moda:ital,opsz,wght@0,6..96,600;1,6..96,600&family=Sora:wght@500;600&display=swap" rel="stylesheet">')
p = p.replace('</head>', gf + '\n</head>', 1)
opts = ''.join('<button type="button" data-t="%s" data-x="%s"%s><b style="font-family:%s">%s</b><small>%s</small></button>'
               % (t, x, ' aria-pressed="true"' if i == 0 else ' aria-pressed="false"', t.replace('"', "'"), n, d)
               for i, (n, t, x, d) in enumerate(FONTS))
sel = '''<style>
.fsel{position:fixed;left:16px;bottom:20px;z-index:40;font-family:Manrope,system-ui,sans-serif}
.fsel>button{height:48px;padding:0 18px;border-radius:999px;border:0;background:#f6f3ee;color:#1f2a37;font-weight:700;font-size:14px;box-shadow:0 12px 26px rgba(17,22,29,.3);cursor:pointer}
.fsel .pan{position:absolute;left:0;bottom:58px;width:min(330px,calc(100vw - 32px));padding:10px;border-radius:20px;background:#fff;color:#1f2a37;box-shadow:0 20px 44px rgba(17,22,29,.35)}
.fsel .pan p{margin:6px 10px 8px;font-size:12px;color:#6b6257}
.fsel .pan button{display:block;width:100%;text-align:left;padding:10px 12px;border-radius:12px;border:1.5px solid transparent;background:none;cursor:pointer;color:inherit}
.fsel .pan button b{display:block;font-size:20px;font-weight:600;line-height:1.15}
.fsel .pan button small{font-size:12.5px;color:#6b6257}
.fsel .pan button[aria-pressed="true"]{border-color:#a8875a;background:#fbf6ee}
@media(max-width:760px){.fsel{bottom:84px;left:14px}}
</style>
<div class="fsel" id="fsel"><button type="button" id="fsel-b" aria-expanded="false">Aa · Caratteri</button><div class="pan nascosto" id="fsel-p"><p>Prova i caratteri sulla pagina (solo in anteprima)</p>''' + opts + '''</div></div>
<script>
{
  const b=document.getElementById('fsel-b'), pn=document.getElementById('fsel-p');
  b.addEventListener('click',e=>{e.stopPropagation(); const h=pn.classList.toggle('nascosto'); b.setAttribute('aria-expanded',String(!h));});
  document.addEventListener('click',e=>{ if(!e.target.closest('#fsel')) pn.classList.add('nascosto'); });
  pn.querySelectorAll('[data-t]').forEach(x=>x.addEventListener('click',()=>{
    const r=document.documentElement.style; r.setProperty('--font',x.dataset.t); r.setProperty('--testo',x.dataset.x);
    pn.querySelectorAll('[data-t]').forEach(y=>y.setAttribute('aria-pressed',String(y===x)));
    b.textContent='Aa · '+x.querySelector('b').textContent;
  }));
}
</script>
'''
p = p.replace('</body>', sel + '</body>', 1)
(R / 'anteprima.html').write_text(p, encoding='utf-8')
print('anteprima ok', len(p))

# --- correzione dei testi direttamente sulla pagina ---
p = (R / 'anteprima.html').read_text(encoding='utf-8')
corr = r'''<style>
.cor-b{position:fixed;left:50%;transform:translateX(-50%);top:78px;z-index:41;height:44px;padding:0 18px;border-radius:999px;border:0;background:#a8875a;color:#17202b;font:700 14px Manrope,system-ui,sans-serif;box-shadow:0 10px 24px rgba(17,22,29,.3);cursor:pointer}
body.cor [data-ed]{outline:1.5px dashed rgba(168,135,90,.7);outline-offset:3px;border-radius:4px;cursor:text}
body.cor [data-ed]:focus{outline:2px solid #a8875a;background:rgba(255,248,232,.6)}
body.cor [data-ed].mod{outline:2px solid #2f7d4f;background:rgba(47,125,79,.08)}
.cor-p{position:fixed;right:16px;top:132px;z-index:42;width:min(360px,calc(100vw - 32px));max-height:calc(100vh - 160px);overflow:auto;padding:16px;border-radius:20px;background:#fff;color:#1f2a37;box-shadow:0 20px 44px rgba(17,22,29,.35);font:14px/1.45 Manrope,system-ui,sans-serif}
.cor-p h4{margin:0 0 6px;font-size:16px}
.cor-p .aiuto{margin:0 0 12px;color:#6b6257;font-size:13px}
.cor-p ol{margin:0 0 12px;padding-left:20px;display:flex;flex-direction:column;gap:8px}
.cor-p li small{display:block;color:#8a857c;text-decoration:line-through}
.cor-p textarea{width:100%;min-height:80px;border-radius:12px;border:1.5px solid #e3dccf;padding:10px;font:inherit;font-size:16px}
.cor-p .az{display:flex;gap:8px;margin-top:10px;flex-wrap:wrap}
.cor-p .az button{flex:1;min-height:44px;border-radius:12px;border:0;font:700 14px Manrope,system-ui,sans-serif;cursor:pointer}
.cor-p .copia{background:#1f2a37;color:#f6f3ee}
.cor-p .annulla{background:#efe9df;color:#1f2a37}
.cor-p .esito{margin:8px 0 0;font-size:13px;color:#2f7d4f;font-weight:700}
.cor-p pre{white-space:pre-wrap;font-size:12px;background:#f6f3ee;padding:10px;border-radius:10px;user-select:all}
@media(max-width:760px){.cor-b{top:74px}.cor-p{top:auto;bottom:150px;right:12px;max-height:45vh}}
</style>
<button type="button" class="cor-b" id="cor-b">✎ Correggi i testi</button>
<div class="cor-p nascosto" id="cor-p" role="dialog" aria-label="Le tue correzioni">
  <h4>Le tue correzioni</h4>
  <p class="aiuto">Tocca una frase con il bordo tratteggiato e riscrivila. Quando hai finito premi «Copia le correzioni» e incollale in chat.</p>
  <ol id="cor-l"></ol>
  <label for="cor-n" style="font-weight:700;font-size:13px">Altre note (cosa non ti piace, cosa manca)</label>
  <textarea id="cor-n" placeholder="Per esempio: il titolo in alto è troppo lungo"></textarea>
  <div class="az"><button type="button" class="copia" id="cor-c">Copia le correzioni</button><button type="button" class="annulla" id="cor-x">Annulla tutto</button></div>
  <p class="esito" id="cor-e" hidden></p>
  <pre id="cor-t" hidden></pre>
</div>
<script>
{
  const SEL='main h1,main h2,main h3,main h4,main p,main li,main summary,main .kick,main .badge,main .chip,main .b,main .apri-ord b,main .apri-ord span span,.barra span,.piede small,blockquote footer';
  const els=[...document.querySelectorAll(SEL)].filter(e=>!e.closest('form,.conferma,.telefono,#cor-p,.fsel,.mappa')&&!e.parentElement.closest(SEL));
  const orig=new Map(), K='hubcard-correzioni';
  const lista=document.getElementById('cor-l'), nota=document.getElementById('cor-n'), pan=document.getElementById('cor-p'), btn=document.getElementById('cor-b');
  const pulito=t=>t.replace(/\s+/g,' ').trim();
  els.forEach((e,i)=>{ e.dataset.ed=i; orig.set(e,pulito(e.innerText)); });
  const zona=e=>{ const s=e.closest('section,header,footer'); const t=s&&s.querySelector('h1,h2,.kick'); return t?pulito(t.innerText).slice(0,40):''; };
  function salva(){ const d={n:nota.value,m:{}}; els.forEach(e=>{ if(e.classList.contains('mod')) d.m[e.dataset.ed]=e.innerText; }); try{localStorage.setItem(K,JSON.stringify(d));}catch(_){} }
  function disegna(){
    lista.innerHTML='';
    els.filter(e=>e.classList.contains('mod')).forEach(e=>{
      const li=document.createElement('li'); const s=document.createElement('small'); s.textContent=orig.get(e);
      li.append(s, document.createTextNode(pulito(e.innerText)||'(da togliere)')); lista.append(li);
    });
    if(!lista.children.length){ const li=document.createElement('li'); li.style.listStyle='none'; li.style.marginLeft='-20px'; li.style.color='#8a857c'; li.textContent='Nessuna correzione per ora.'; lista.append(li); }
  }
  function segna(e){ e.classList.toggle('mod', pulito(e.innerText)!==orig.get(e)); disegna(); salva(); }
  els.forEach(e=>{ e.addEventListener('input',()=>segna(e)); e.addEventListener('blur',()=>segna(e)); });
  try{ const d=JSON.parse(localStorage.getItem(K)||'null'); if(d){ nota.value=d.n||''; Object.entries(d.m||{}).forEach(([i,t])=>{ const e=els[+i]; if(e){ e.innerText=t; e.classList.add('mod'); } }); } }catch(_){}
  nota.addEventListener('input',salva);
  disegna();
  let on=false;
  btn.addEventListener('click',()=>{ on=!on; document.body.classList.toggle('cor',on); pan.classList.toggle('nascosto',!on);
    els.forEach(e=>{ if(on) e.setAttribute('contenteditable','true'); else e.removeAttribute('contenteditable'); });
    btn.textContent=on?'✓ Fine correzioni':'✎ Correggi i testi'; });
  document.addEventListener('click',ev=>{ if(on&&ev.target.closest('[data-ed]')&&ev.target.closest('a,summary,button:not(#cor-b)')) ev.preventDefault(); },true);
  document.getElementById('cor-x').addEventListener('click',()=>{ els.forEach(e=>{ if(e.classList.contains('mod')){ e.innerText=orig.get(e); e.classList.remove('mod'); } }); nota.value=''; salva(); disegna(); });
  document.getElementById('cor-c').addEventListener('click',async()=>{
    const m=els.filter(e=>e.classList.contains('mod'));
    let t='CORREZIONI AI TESTI DI hub-card.it\n\n';
    m.forEach((e,i)=>{ t+=(i+1)+'. ['+zona(e)+']\n   PRIMA: '+orig.get(e)+'\n   DOPO:  '+(pulito(e.innerText)||'(togliere)')+'\n\n'; });
    if(nota.value.trim()) t+='NOTE:\n'+nota.value.trim()+'\n';
    if(!m.length&&!nota.value.trim()) t+='(nessuna correzione)';
    const es=document.getElementById('cor-e'), pre=document.getElementById('cor-t');
    try{ await navigator.clipboard.writeText(t); es.textContent='Copiato. Ora incollalo nella chat.'; es.hidden=false; pre.hidden=true; }
    catch(_){ es.textContent='Non riesco a copiare da solo: seleziona il testo qui sotto e copialo.'; es.hidden=false; pre.textContent=t; pre.hidden=false; }
  });
}
</script>
'''
p = p.replace('</body>', corr + '</body>', 1)
(R / 'anteprima.html').write_text(p, encoding='utf-8')
print('correzioni ok')
