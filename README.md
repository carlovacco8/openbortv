# OpenBOR TV

OpenBOR (Android v4.0, build 7533) modificato per **NVIDIA Shield / Android TV**, da usare solo col joypad.

## Modifiche rispetto all'APK originale

- **Home Android TV**: l'app compare nella home della Shield, con un banner suo.
- **Ricerca automatica dei pak**: a ogni avvio l'app cerca i `.pak` in tutta la memoria interna e nelle chiavette USB, anche nelle sottocartelle, e copia quelli nuovi. Al primo avvio va concesso il permesso di accesso alla memoria.
- **Schermata iniziale**: dopo la ricerca dei pak, un tasto qualsiasi del joypad avvia OpenBOR (Indietro per uscire). Il gioco si sceglie dal menu di OpenBOR, col joypad. La schermata mostra anche le ultime righe del log di OpenBOR.
- **Joypad pronto all'uso**: il controller viene convertito nei tasti di OpenBOR.
  - Croce direzionale e levetta sinistra: movimento
  - A: attacco
  - B: salto
  - X: speciale
  - Y: attacco 2
  - L1 / L2: attacco 3
  - R1 / R2: attacco 4
  - Start: Start
  - Select / Indietro: Esc
- **Niente tasti touch a schermo**: il motore non disegna più i tasti virtuali.
- **Firma APK v2**: si installa su Android 11 e versioni successive.

## Installazione e aggiornamenti con Obtainium

1. Installa [Obtainium](https://github.com/ImranR98/Obtainium/releases) sulla Shield.
2. Scegli **Add App** e inserisci `https://github.com/carlovacco8/openbortv`.
3. Obtainium scarica l'APK dalle [Releases](https://github.com/carlovacco8/openbortv/releases) e ti avvisa quando ne esce una nuova.

Le versioni sono tutte firmate con la stessa chiave, quindi ogni aggiornamento si installa sopra la versione precedente e i pak copiati restano.

## Contenuto del repository

- `tools/`: gli script Python usati per creare l'APK modificato (modifica del manifest, nuova schermata di avvio, firma).

OpenBOR è un progetto open source: https://github.com/DCurrent/openbor
