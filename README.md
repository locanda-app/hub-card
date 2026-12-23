# hub-card.it

Sito di vendita della HUB-card (HUB by Fan Fidelity · Locanda S.r.l.).

- `index.html` è la pagina pubblicata. Si genera con `python3 src/build_home.py` da `src/home-grafica.html` (grafica approvata il 23/12/2026), `src/ordine-home.html` (modulo d'ordine) e `src/script-home.html`.
- Link di pagamento: in `src/script-home.html`, blocco `PAGA`. Il Solo Wallet aspetta il suo link.
- `src/build.py`, `ordine.html`, `script.html` e `template.html` sono la versione precedente (lo stile del modulo si legge ancora da `template.html`).
- Netlify pubblica da questo repository a ogni modifica del ramo `main`.
- Ciò che non c'è qui (tessere, condizioni, privacy) arriva da hubff.cloud: vedi `_redirects`.
