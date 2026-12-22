#!/usr/bin/env python3
"""Image d'aperçu des liens partagés selon la langue de la page (FR, EN, AR). Augmenter V après chaque nouvelle image, pour que
WhatsApp, Facebook et LinkedIn ne reprennent pas l'ancienne. Idempotent. Lancé par postprocess.sh."""
import re, glob, os
V = 3
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
n = 0
for f in glob.glob(R + '**/index.html', recursive=True):
    rel = os.path.relpath(f, R)
    if rel.startswith(('tools/', 'social/')): continue
    x = '-' + rel[:2] if rel[:3] in ('en/', 'ar/') else ''
    s = open(f, encoding='utf-8').read()
    t = re.sub(r'/assets/og-image(?:-en|-ar)?\.png(?:\?v=\d+)?', f'/assets/og-image{x}.png?v={V}', s)
    if t != s: open(f, 'w', encoding='utf-8').write(t); n += 1
print('og_lang :', n, 'pages')
