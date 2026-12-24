"""Blocchi ricorrenti di www.aiofficer.blog: riquadro del libro nella colonna laterale
modulo di iscrizione alla NewsLetter ed estratto audio. Le funzioni non fanno nulla se il blocco è già presente."""
import html as htmllib

LIBRO = '''  <div class="side__block side__book">
    <h2 class="side__h">:: Il libro ::</h2>
    <p><i>Autofagia Informativa. Le intelligenze artificiali generative e la deriva del senso nella Comunicazione Pubblica</i>, con la prefazione di Marco Magheri. MisterEdizioni Multimedia, 2026.</p>
    <a class="pill pill--dark" href="https://www.misteredizioni.it/autofagia-informativa/">Il libro e il termine</a>
    <a class="pill" href="https://www.amazon.it/dp/B0HPS4X58M" rel="noopener" target="_blank">Su Amazon</a>
  </div>
'''

ISCRIZIONE = '''<section class="iscriviti" aria-label="Iscrizione alla NewsLetter">
  <h2 class="iscriviti__h">Ricevi la NewsLetter</h2>
  <p>Una puntata a settimana, gratuita, nella tua casella email. Su LinkedIn la trovi come <a href="https://www.linkedin.com/newsletters/ai-officer-newsletter-7402362836275875841" rel="noopener" target="_blank">:: AI Officer :: NewsLetter</a>.</p>
  <iframe class="iscriviti__f" src="https://aiofficer.substack.com/embed" title="Iscrizione alla NewsLetter su Substack" width="480" height="320" loading="lazy" frameborder="0" scrolling="no"></iframe>
</section>
'''

ASIDE = '<aside class="side" aria-label="Informazioni sulla NewsLetter">'


def aggiungi_libro(html):
    """Inserisce il riquadro del libro nella colonna laterale, dopo la presentazione."""
    if "side__book" in html or ASIDE not in html:
        return html
    i = html.index(ASIDE)
    testa, coda = html[:i], html[i:]
    ancora = '  <div class="side__block side__note">'
    if ancora not in coda:
        ancora = '</aside>'
    return testa + coda.replace(ancora, LIBRO + ancora, 1)


def aggiungi_iscrizione_puntata(html):
    """Inserisce il modulo di iscrizione in fondo all'articolo di una puntata."""
    if 'class="iscriviti"' in html or "</article>" not in html:
        return html
    return html.replace("</article>", ISCRIZIONE + "</article>", 1)


def aggiungi_iscrizione_home(html):
    """Inserisce il modulo di iscrizione in home, sotto l'ultima puntata."""
    if 'class="iscriviti"' in html:
        return html
    ancora = '</a></article>\n'
    if ancora not in html:
        return html
    return html.replace(ancora, ancora + ISCRIZIONE, 1)


ICONA_AUDIO = ('<svg class="ico" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false">'
               '<path d="M3 9v6h4l5 5V4L7 9H3z" fill="currentColor"/>'
               '<path d="M15.5 8.5a5 5 0 0 1 0 7M18.2 5.8a9 9 0 0 1 0 12.4" fill="none" '
               'stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>')


def durata_in_parole(durata):
    """«1:55» diventa «1 minuto e 55 secondi»."""
    m, s = (int(x) for x in durata.split(":"))
    parti = []
    if m:
        parti.append("1 minuto" if m == 1 else f"{m} minuti")
    if s:
        parti.append("1 secondo" if s == 1 else f"{s} secondi")
    return " e ".join(parti)


def segnale_audio(durata):
    """Etichetta «Audio» da mettere accanto alla data in home, indice e pagina della puntata."""
    return (f' <span class="label__a">{ICONA_AUDIO}<span class="sr">Con estratto audio, durata '
            f'{durata_in_parole(durata)}</span><span aria-hidden="true">Audio {durata}</span></span>')


def aggiungi_segnale_audio(html, n, durata):
    """Aggiunge il segnale audio all'etichetta della puntata n, dopo la data."""
    i = html.find(f'<p class="label">NewsLetter <b>#{n}</b>')
    if i < 0:
        return html
    j = html.index("</p>", i)
    if "label__a" in html[i:j]:
        return html
    return html[:j] + segnale_audio(durata) + html[j:]


def aggiungi_lettore_audio(html, durata, trascrizione):
    """Inserisce il lettore dell'estratto audio, con la trascrizione, sopra il testo della puntata."""
    if 'class="ascolta"' in html:
        return html
    par = "\n".join(f"    <p>{htmllib.escape(p.strip(), quote=False)}</p>"
                    for p in trascrizione.split("\n\n") if p.strip())
    blocco = f'''<section class="ascolta" aria-labelledby="ascolta-t">
  <h2 class="ascolta__h" id="ascolta-t">{ICONA_AUDIO}Ascolta l’estratto audio <span class="ascolta__d">{durata}</span></h2>
  <audio class="ascolta__f" controls preload="none" src="audio/estratto.mp3" aria-label="Estratto audio della puntata">
    <a href="audio/estratto.mp3">Scarica l’estratto audio (mp3)</a>
  </audio>
  <p class="ascolta__n">Voce sintetica generata con ElevenLabs. Testo di Martin Enrico Iglesias.</p>
  <details>
    <summary>Leggi la trascrizione</summary>
{par}
  </details>
</section>
'''
    return html.replace('  <div class="prose">', blocco + '  <div class="prose">', 1)
