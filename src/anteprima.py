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
