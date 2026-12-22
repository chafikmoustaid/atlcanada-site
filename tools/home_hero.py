#!/usr/bin/env python3
"""Accueil (FR/EN/AR) : haut de page avec la carte du monde animée et les six services en tuiles. Remplace l'ancien encadré
« Nous prenons en charge » et la photo ; la section carte séparée n'existe plus. Idempotent. Lancé par postprocess.sh après worldwide.py."""
import re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from home_icons import IC
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
ALT = {'': 'Carte du monde : des trajets de plusieurs continents mènent au Canada', 'en/': 'World map: routes from several continents lead to Canada',
       'ar/': 'خريطة العالم: مسارات من عدة قارات نحو كندا'}
CA = {'': 'Canada', 'en/': 'Canada', 'ar/': 'كندا'}
for p in ('', 'en/', 'ar/'):
    f = R + p + 'index.html'; s = o = open(f, encoding='utf-8').read()
    s = re.sub(r' *<!-- WORLD:START -->.*?<!-- WORLD:END -->\n', '', s, flags=re.S)
    m = re.search(r'<aside class="hero-side">.*?</aside>', s, re.S)
    if m:
        a = re.findall(r'<a href="#(\w+)">(.*?)</a>', m.group(0)); t = re.search(r'<h2>(.*?)</h2>', m.group(0)).group(1)
        if len(a) != 6: raise SystemExit('home_hero.py : liste des services inattendue')
        tiles = ('<nav class="hero-tiles" aria-label="' + re.sub('<.*?>', '', t).replace('\u00a0', ' ') + '">' + ''.join(
                 f'<a href="#{i}"><span class="ht-ico"><svg viewBox="0 0 24 24" aria-hidden="true">{IC[i]}</svg></span><span class="ht-t">{n}</span></a>' for i, n in a) + '</nav>')
        mp = (f'<div class="hero-globe"><img src="/assets/monde-sombre.svg" alt="{ALT[p]}" width="1000" height="431" fetchpriority="high" decoding="async"><span class="hg-ca" aria-hidden="true">{CA[p]}</span></div>')
        s = s.replace(m.group(0), mp, 1)
        s = re.sub(r'(<section class="hero">.*?)(\n    </div>\n  </section>)', lambda k: k.group(1) + '\n      ' + tiles + k.group(2), s, count=1, flags=re.S)
    # Titre en haut de bloc (ni trait ni surtitre) ; accès rapide sorti du bloc de texte, sur toute la largeur au-dessus des tuiles
    i = s.index('<section class="hero">'); j = s.index('</section>', i); h = s[i:j]
    h = re.sub(r' *(?:<p class="eyebrow">.*?</p>|<span class="hero-bar"[^>]*></span>)\n', '', h, count=1)
    q = re.search(r'<p class="hero-quick">.*?</p>(?=<!-- /HCTA -->)', h, re.S)
    if q:
        h = re.sub(r' *<!-- HQ -->.*?<!-- /HQ -->\n', '', h.replace(q.group(0) + '<!-- /HCTA -->', '<!-- /HCTA -->', 1), flags=re.S)
        h = h.replace('      <nav class="hero-tiles"', f'      <!-- HQ -->{q.group(0)}<!-- /HQ -->\n      <nav class="hero-tiles"', 1)
    s = s[:i] + h + s[j:]
    if '<section class="hero">' not in s or 'hero-tiles' not in s: raise SystemExit('home_hero.py : haut de page inattendu ' + p)
    if s != o: open(f, 'w', encoding='utf-8').write(s)
print('home_hero : ok')
