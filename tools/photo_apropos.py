#!/usr/bin/env python3
"""Portrait de Chafik Moustaid sur les pages À propos (FR/EN/AR) et dans les données structurées. Idempotent, lancé par postprocess.sh.
Pour changer de photo : remplacer assets/chafik-moustaid.jpg et .webp (mêmes proportions 4:5)."""
import re, os, glob
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
W, H = 760, 950
T = {'a-propos': ('Chafik Moustaid, consultant réglementé en immigration canadienne', 'Chafik Moustaid', 'Consultant réglementé (CRIC)', 'Permis\u00a0R705645'),
     'en/about': ('Chafik Moustaid, regulated Canadian immigration consultant', 'Chafik Moustaid', 'Regulated consultant (RCIC)', 'Licence\u00a0R705645'),
     'ar/about': ('شفيق مستعد، مستشار مرخَّص في الهجرة إلى كندا', 'شفيق مستعد', 'مستشار مرخَّص (CRIC)', 'الترخيص\u00a0<bdi>R705645</bdi>')}
for d, (alt, n, r, p) in T.items():
    f = f'{R}{d}/index.html'; s = o = open(f, encoding='utf-8').read()
    s = re.sub(r'<div class="qui"><!-- PHOTO -->.*?<!-- /PHOTO -->(.*?)<!-- /QUI --></div>', r'\1', s, flags=re.S)
    i = s.index('<section class="sp"><div class="wrap">') + len('<section class="sp"><div class="wrap">'); j = s.index('</div></section>', i)
    fig = (f'<figure class="qui-ph"><img src="/assets/chafik-moustaid.webp" alt="{alt}" width="{W}" height="{H}" decoding="async">'
           f'<figcaption><strong>{n}</strong><span>{r}</span><span>{p}</span></figcaption></figure>')
    s = s[:i] + '<div class="qui"><!-- PHOTO -->' + fig + '<!-- /PHOTO -->' + s[i:j] + '<!-- /QUI --></div>' + s[j:]
    s = re.sub(r'<section class="sp(?: alt)?"[^>]*><div class="wrap"><div class="trustbox">.*?</section>\n?', '', s, flags=re.S)  # doublon de « Qui nous sommes », retiré à sa demande le 28 déc. 2026
    if s != o: open(f, 'w', encoding='utf-8').write(s)
k = 0
for f in glob.glob(R + '**/index.html', recursive=True):
    s = o = open(f, encoding='utf-8').read()
    s = re.sub(r'("@type": ?"Person", ?"@id": ?"https://www\.atlcanada\.com/#chafik-moustaid"[^{}]*?"url": ?"[^"]*")(?!, ?"image")', r'\1, "image": "https://www.atlcanada.com/assets/chafik-moustaid.jpg"', s) if '"jobTitle"' in s else s
    if s != o: open(f, 'w', encoding='utf-8').write(s); k += 1
print('photo_apropos : 3 pages, données structurées :', k)
