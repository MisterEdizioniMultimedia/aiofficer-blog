# :: AI Officer ::

Sito www.aiofficer.blog: archivio della NewsLetter "Interferenze semantiche sull'AI nella Comunicazione Pubblica" di Martin Enrico Iglesias.

Pagine statiche pubblicate con GitHub Pages. Caratteri EB Garamond e Source Sans 3 (SIL Open Font License 1.1).

## Pubblicare una nuova puntata

1. Creare la cartella `puntate/NN-titolo/` con `index.html` e le immagini in `img/`, partendo da una puntata esistente.
2. Aggiungere la puntata all'indice (`indice/index.html`), alla home (`index.html`) e a `assets/ricerca.json`.
3. Dalla radice del repository lanciare `python3 strumenti/nuova-puntata.py NN "AAAA-MM-GG HH:MM"`, con la data e l'ora della prima uscita su LinkedIn. Lo script aggiunge data, dati strutturati, modulo di iscrizione e riquadro del libro, e rigenera `sitemap.xml`.
   Se la puntata ha un estratto audio, salvare nella sua cartella `audio/estratto.mp3` e `audio/trascrizione.txt` (paragrafi separati da una riga vuota) e aggiungere in coda al comando la durata: `python3 strumenti/nuova-puntata.py NN "AAAA-MM-GG HH:MM" 1:55`. Lo script inserisce il lettore con la trascrizione e il segnale «Audio» in home, indice e ricerca.
4. Pubblicare con un commit sul ramo `main`.

A ogni pubblicazione su `main` il flusso `.github/workflows/sitemap.yml` rigenera comunque `sitemap.xml`, così la mappa del sito resta allineata anche se il passo 3 viene saltato.
