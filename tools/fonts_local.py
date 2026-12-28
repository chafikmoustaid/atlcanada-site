#!/usr/bin/env python3
"""Remplace les liens Google Fonts par les polices du site (assets/fonts, @font-face en tête d'icons.css) et les précharge. Idempotent."""
import re, os, glob
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
n = 0
for f in glob.glob(R + '**/index.html', recursive=True):
    rel = f[len(R):]
    if rel.startswith(('tools/', 'social/')): continue
    s = o = open(f, encoding='utf-8').read(); ar = rel.startswith('ar/')
    pre = ''.join(f'<link rel="preload" href="/assets/fonts/{x}-wght-normal.woff2" as="font" type="font/woff2" crossorigin>' for x in (('cairo-arabic', 'source-sans-3-latin') if ar else ('source-sans-3-latin', 'lora-latin')))
    s = re.sub(r'<link rel="preload" href="/assets/fonts/[^>]*>\n?', '', s)
    s = re.sub(r'<link rel="preconnect" href="https://fonts\.(?:googleapis|gstatic)\.com"[^>]*>\n?', '', s)
    s = re.sub(r'<link [^>]*href="https://fonts\.googleapis\.com/[^>]*>\n?', '', s)
    s = re.sub(r'(<link [^>]*rel="stylesheet"[^>]*>|<style)', lambda m: pre + '\n' + m.group(1), s, count=1)
    if s != o: open(f, 'w', encoding='utf-8').write(s); n += 1
print('fonts_local :', n, 'fichiers')
