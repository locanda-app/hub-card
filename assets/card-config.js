/* HUB-card · configurazione
   Incolla qui sotto, al posto di INCOLLA-QUI-URL-EXEC, l'URL dell'app web «HUB Card» (quello che finisce con /exec).
   Finché resta il segnaposto, le pagine /card/ e /c/ funzionano in modalità dimostrazione: dati di prova, nessun invio. */
window.HUB_CARD = { api: 'https://script.google.com/macros/s/AKfycbxLdjsFayQ-Ka7FI9ORbbpuRPmkQBQW1u1-sUg_9otvwChBfYMqt8f_kbX2pfCyiWLp/exec', sito: 'https://hubff.cloud',
  /* Tessere che mostrano il riquadro «Come funziona questo biglietto?»: la tua e quelle dei venditori.
     Aggiungi il codice di 6 caratteri tra apici, separato da una virgola, es. 'DEMO01', 'ABC234'.
     Tutte le altre (chi acquista) mostrano solo «Powered by» in fondo. */
  venditori: ['DEMO01'],
  /* Tessere date in prova (deciso il 5/12/2026): codice della tessera e ultimo giorno di prova, es. 'ABC234': '2027-01-10'.
     Dal giorno dopo, al tocco compare «La prova di questa HUB-card è terminata» con il tasto per attivarla.
     Per prolungare la prova cambia la data; quando il cliente paga, togli la riga. */
  prove: {} };
