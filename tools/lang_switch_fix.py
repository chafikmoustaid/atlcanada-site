#!/usr/bin/env python3
"""Sélecteur de langue : chaque lien vers une autre langue mène à la page traduite.

Quand un lien du sélecteur (balise <a> avec hreflang ou lang) pointe vers l'accueil d'une
langue alors que la page déclare une traduction (<link rel="alternate" hreflang>),
le lien prend l'adresse de la traduction. Idempotent.
"""
import glob, os, re

R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
ACCUEILS = {'fr': {'/', '/maroc/'}, 'en': {'/en/'}, 'ar': {'/ar/'}}
total = 0
for p in glob.glob(os.path.join(R, '**', 'index.html'), recursive=True):
    if os.sep + 'tools' + os.sep in p:
        continue
    h = open(p, encoding='utf-8').read()
    alt = {l: u.replace('https://www.atlcanada.com', '') for l, u in
           re.findall(r'<link rel="alternate" hreflang="(fr|en|ar)" href="([^"]+)"', h)}

    def repl(m):
        global total
        tag = m.group(0)
        lang = re.search(r'hreflang="(fr|en|ar)"', tag) or re.search(r'\blang="(fr|en|ar)"', tag)
        href = re.search(r'href="([^"]+)"', tag)
        if not lang or not href:
            return tag
        l, u = lang.group(1), href.group(1)
        cible = alt.get(l)
        if cible and u in ACCUEILS[l] and cible not in ACCUEILS[l]:
            total += 1
            tag = tag.replace(f'href="{u}"', f'href="{cible}"', 1)
            return tag.replace('hreflang="fr-MA"', 'hreflang="fr"')
        return tag

    n = re.sub(r'<a\b[^>]*\b(?:hreflang|lang)="(?:fr|en|ar)"[^>]*>', repl, h)
    if n != h:
        open(p, 'w', encoding='utf-8').write(n)
print(f'lang_switch_fix : {total} liens corrigés')
