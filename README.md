# hub-card.it

Sito di vendita della HUB-card (HUB by Fan Fidelity · Locanda S.r.l.).

- `index.html` è la pagina pubblicata. Si genera da `src/template.html` con `python3 src/build.py`.
- Netlify pubblica da questo repository a ogni modifica del ramo `main`.
- Ciò che non c'è qui (configuratore, tessere, condizioni, privacy) arriva da hubff.cloud: vedi `_redirects`.
- `anteprima.html` serve solo per l'anteprima: non va pubblicata.
