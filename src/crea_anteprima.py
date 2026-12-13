"""Anteprima autonoma del configuratore per l'artefatto di prova (nessun invio)."""
import re, sys
s=open('/home/claude/hub-card-it/crea/index.html',encoding='utf-8').read()
gf='<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Manrope:wght@400;500;600;700&family=Playfair+Display:wght@600&family=Montserrat:wght@600&display=swap" rel="stylesheet">'
s=re.sub(r'<link href="/assets/fonts\.css"[^>]*>',gf,s,count=1)
s=re.sub(r'<link href="/assets/fonts-(400|crea)\.css"[^>]*>','',s)
s=s.replace('<script src="/crea/pdf.min.js"','<script src="https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js"').replace('"/crea/pdf.worker.min.js"','"https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js"')
col=open(sys.argv[1],encoding='utf-8').read()
s=re.sub(r'<script src="/assets/hub-colori\.js"[^>]*></script>',lambda m:'<script>'+col+'</script>',s)
s=re.sub(r'<script src="/assets/(card-config|hubref)\.js"[^>]*></script>','',s)
s=s.replace('<link rel="apple-touch-icon" href="/icona-hub.png">','')
banner='<div style="background:#a8875a;color:#17202b;font:700 13px Manrope,sans-serif;padding:8px 14px;text-align:center">Anteprima di prova: niente viene inviato. Carica un logo e guarda come si adatta.</div>'
s=re.sub(r'(<body[^>]*>)',lambda m:m.group(1)+banner,s,count=1)
s=s.replace('</title>','</title>\n<meta name="claude:search" content="Anteprima di prova del configuratore HUB-card: si carica un logo e si vede come si adatta alla tessera e alla pagina, con guida alla preparazione del logo per la stampa.">',1)
s=s.replace('</body>','<script>document.addEventListener("submit",function(e){e.preventDefault();e.stopImmediatePropagation()},true)</script></body>')
open('/home/claude/crea-anteprima.html','w',encoding='utf-8').write(s); print('ok')
