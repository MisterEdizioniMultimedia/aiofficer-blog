#!/usr/bin/env python3
"""Rigenera sitemap.xml di www.aiofficer.blog.

Elenca la home, le pagine fisse e tutte le cartelle in puntate/ che contengono un index.html.
La data lastmod di ogni pagina è quella dell'ultimo commit che l'ha modificata; se git non è
disponibile, si usa la data di oggi.

Uso: python3 strumenti/sitemap.py   (dalla radice del repository)
"""
import os
import subprocess
from datetime import date

BASE = "https://www.aiofficer.blog/"
FISSE = ["", "indice/", "chi-sono/", "contatti/"]


def lastmod(percorso):
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", percorso],
                             capture_output=True, text=True, check=True).stdout.strip()
        if out:
            return out
    except (OSError, subprocess.CalledProcessError):
        pass
    return date.today().isoformat()


def numero(cartella):
    try:
        return int(cartella.split("-")[0])
    except ValueError:
        return 10**6


def main():
    pagine = [(rel, os.path.join(rel, "index.html") if rel else "index.html") for rel in FISSE]
    puntate = sorted((c for c in os.listdir("puntate")
                      if os.path.isfile(os.path.join("puntate", c, "index.html"))), key=numero)
    pagine += [(f"puntate/{c}/", f"puntate/{c}/index.html") for c in puntate]
    righe = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for url, file in pagine:
        righe.append(f"  <url><loc>{BASE}{url}</loc><lastmod>{lastmod(file)}</lastmod></url>")
    righe.append("</urlset>")
    with open("sitemap.xml", "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(righe) + "\n")
    print(f"sitemap.xml: {len(pagine)} indirizzi")


if __name__ == "__main__":
    main()
