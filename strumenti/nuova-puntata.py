#!/usr/bin/env python3
"""Completa una puntata appena aggiunta a www.aiofficer.blog.

Da lanciare dalla radice del repository dopo aver creato la cartella della puntata
(puntate/NN-titolo/index.html) e averla aggiunta a indice, home e assets/ricerca.json:

    python3 strumenti/nuova-puntata.py 54 "2026-12-21 08:15"

La data è quella della prima uscita su LinkedIn, ora di Roma. Lo script, senza toccare
ciò che è già a posto:
  1. aggiunge la data all'etichetta della puntata, nella pagina, nell'indice e in home;
  2. aggiunge og:type article, article:published_time, autore e il blocco JSON-LD BlogPosting;
  3. aggiunge il modulo di iscrizione e il riquadro del libro;
  4. aggiunge data e data in parole alla voce di assets/ricerca.json;
  5. rigenera sitemap.xml.
"""
import html as htmllib
import json
import os
import re
import subprocess
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blocchi import aggiungi_iscrizione_puntata, aggiungi_libro  # noqa: E402

BASE = "https://www.aiofficer.blog/"
MESI = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto",
        "settembre", "ottobre", "novembre", "dicembre"]
PERSONA = {
    "@type": "Person",
    "@id": BASE + "chi-sono/#martin-enrico-iglesias",
    "name": "Martin Enrico Iglesias",
    "url": BASE + "chi-sono/",
    "description": "Giornalista professionista e comunicatore pubblico, studioso delle dinamiche "
                   "comunicative e dell'incarico AI Officer nella PA",
    "sameAs": ["https://www.linkedin.com/in/iglesiasmartinenrico",
               "https://aiofficer.substack.com", "https://www.misteredizioni.it/"],
}
BLOG = {"@type": "Blog", "@id": BASE + "#newsletter",
        "name": ":: AI Officer :: Interferenze semantiche sull'AI nella Comunicazione Pubblica",
        "url": BASE, "inLanguage": "it"}


def leggi(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def scrivi(p, s):
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)


def etichetta(n, s, giorno, parole):
    vecchia = f'<p class="label">NewsLetter <b>#{n}</b></p>'
    nuova = (f'<p class="label">NewsLetter <b>#{n}</b> <span class="label__d">· '
             f'<time datetime="{giorno}">{parole}</time></span></p>')
    return s.replace(vecchia, nuova)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    n = int(sys.argv[1])
    d = datetime.strptime(sys.argv[2], "%Y-%m-%d %H:%M").replace(tzinfo=ZoneInfo("Europe/Rome"))
    iso, giorno, parole = d.isoformat(), d.date().isoformat(), f"{d.day} {MESI[d.month-1]} {d.year}"

    cartelle = [c for c in os.listdir("puntate") if c.split("-")[0] == str(n)]
    if len(cartelle) != 1:
        sys.exit(f"Cartella della puntata #{n} non trovata in puntate/ (trovate: {cartelle})")
    cartella = cartelle[0]
    p = os.path.join("puntate", cartella, "index.html")
    s = etichetta(n, leggi(p), giorno, parole)

    if "article:published_time" not in s:
        s = s.replace('<meta property="og:type" content="website">',
                      '<meta property="og:type" content="article">\n'
                      f'<meta property="article:published_time" content="{iso}">\n'
                      '<meta name="author" content="Martin Enrico Iglesias">', 1)
    if "application/ld+json" not in s:
        titolo = htmllib.unescape(re.search(r'<h1 class="ep__t">(.*?)</h1>', s, re.S).group(1)).strip()
        descr = htmllib.unescape(re.search(r'<meta name="description" content="([^"]*)"', s).group(1))
        url = BASE + f"puntate/{cartella}/"
        img = "img/01.webp" if os.path.exists(os.path.join("puntate", cartella, "img", "01.webp")) else "img/thumb.webp"
        dati = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": titolo,
                "description": descr, "datePublished": iso, "inLanguage": "it", "url": url,
                "mainEntityOfPage": url, "image": url + img, "author": PERSONA, "isPartOf": BLOG}
        blocco = ('<script type="application/ld+json">\n'
                  + json.dumps(dati, ensure_ascii=False, indent=1) + '\n</script>\n')
        s = s.replace("</head>", blocco + "</head>", 1)
    s = aggiungi_libro(aggiungi_iscrizione_puntata(s))
    scrivi(p, s)

    for rel in ["index.html", "indice/index.html"]:
        scrivi(rel, etichetta(n, leggi(rel), giorno, parole))

    voci = json.loads(leggi("assets/ricerca.json"))
    for v in voci:
        if v.get("n") == n:
            v["d"], v["dt"] = giorno, parole
    scrivi("assets/ricerca.json", json.dumps(voci, ensure_ascii=False, separators=(",", ":")))

    subprocess.run([sys.executable, os.path.join("strumenti", "sitemap.py")], check=True)
    print(f"Puntata #{n} completata: {parole}")


if __name__ == "__main__":
    main()
