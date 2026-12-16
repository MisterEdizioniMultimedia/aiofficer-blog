"""Blocchi ricorrenti di www.aiofficer.blog: riquadro del libro nella colonna laterale
e modulo di iscrizione alla NewsLetter. Le funzioni non fanno nulla se il blocco è già presente."""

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
