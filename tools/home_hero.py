#!/usr/bin/env python3
"""Accueil (FR/EN/AR) : haut de page avec la carte du monde animée et les six services en tuiles. Remplace l'ancien encadré
« Nous prenons en charge » et la photo ; la section carte séparée n'existe plus. Idempotent. Lancé par postprocess.sh après worldwide.py."""
import re, os
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
ALT = {'': 'Carte du monde : des trajets de plusieurs continents mènent au Canada', 'en/': 'World map: routes from several continents lead to Canada',
       'ar/': 'خريطة العالم: مسارات من عدة قارات نحو كندا'}
CA = {'': 'Canada', 'en/': 'Canada', 'ar/': 'كندا'}
IC = {'etudiants': '<path d="M12 4 2 9l10 5 10-5z"/><path d="M6 11.5V16c0 1.4 2.7 3 6 3s6-1.6 6-3v-4.5M22 9v6"/>',
      'travailleurs': '<rect x="3" y="8" width="18" height="12" rx="2"/><path d="M9 8V6a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/>',
      'residence': '<path d="M3 11.5 12 4l9 7.5"/><path d="M5.5 10v10h13V10M10 20v-5.5h4V20"/>',
      'parrainage': '<circle cx="8.5" cy="8" r="3.2"/><circle cx="16.8" cy="9.2" r="2.5"/><path d="M2.5 20c0-3.6 2.6-6 6-6s6 2.4 6 6M16 14.2c3.2-.4 5.5 1.8 5.5 5.3"/>',
      'visiteurs': '<rect x="4" y="3" width="16" height="18" rx="2"/><circle cx="12" cy="10.5" r="3.6"/><path d="M8.5 17.5h7"/>',
      'affaires': '<path d="M4 20V10M10 20V4M16 20v-7M21 20H3"/>'}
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
