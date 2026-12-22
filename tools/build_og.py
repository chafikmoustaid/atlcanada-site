#!/usr/bin/env python3
"""Images d'aperçu des liens partagés (WhatsApp, LinkedIn, Facebook), 1200 × 630, en FR/EN/AR :
assets/og-image.png, og-image-en.png, og-image-ar.png. À lancer à la main après un changement de texte, puis augmenter V dans tools/og_lang.py."""
import os, re, base64
from PIL import Image
from playwright.sync_api import sync_playwright
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
rd = lambda p: open(R + p, encoding='utf-8').read()
logo = rd('assets/logo-b-dark.svg')
m = rd('assets/monde.svg').replace('#B4BDCD', '#4A5D84').replace('<g fill="#16233D">', '<g fill="#fff">').replace('stroke-opacity=".75"', 'stroke-opacity=".9"')
m = re.sub(r'<style>.*?</style>', '', m, flags=re.S).replace('stroke-width="1.8"', 'stroke-width="2.2"')
ff = ''.join("@font-face{font-family:CairoA;font-weight:%d;src:url(data:font/woff2;base64,%s)}" % (w, base64.b64encode(open(R + f'tools/actu_img/fonts/cairo-arabic-{w}-normal.woff2', 'rb').read()).decode()) for w in (600, 700))
T = {
 'og-image.png': ('fr', 'ltr', 'Immigrer au Canada<br>avec un consultant<br>réglementé', 'Clients du monde entier', 'Français · English · <span class="a">العربية</span>', 'Membre du CCIC · Permis'),
 'og-image-en.png': ('en', 'ltr', 'Immigrate to Canada<br>with a regulated<br>consultant', 'Clients worldwide', 'English · Français · <span class="a">العربية</span>', 'CICC member · Licence'),
 'og-image-ar.png': ('ar', 'rtl', 'الهجرة إلى كندا<br>مع مستشار مرخَّص', 'زبناء من جميع أنحاء العالم', 'العربية · <bdi>Français</bdi> · <bdi>English</bdi>', 'عضو في <bdi>CCIC</bdi> · ترخيص رقم'),
}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1200, 'height': 630})
    for f, (l, d, h, w, g, c) in T.items():
        ar = l == 'ar'
        pg.set_content(f'''<html lang="{l}" dir="{d}"><style>{ff}*{{box-sizing:border-box}}html{{overflow:hidden}}body{{margin:0;width:1200px;height:630px;overflow:hidden;position:relative;color:#fff;background:linear-gradient(120deg,#0E1930,#1B2B4D);font-family:{"CairoA," if ar else ""}'Source Sans 3',CairoA,sans-serif}}
.a{{font-family:CairoA}}.map{{position:absolute;top:{150 if ar else 140}px;left:{16 if ar else 424}px;width:760px;-webkit-mask-image:linear-gradient({'270deg' if ar else '90deg'},transparent {0 if ar else 2}%,#000 {30 if ar else 16}%)}}.map svg{{width:100%;height:auto;display:block}}
.c{{position:absolute;inset:0;padding:52px 66px 50px;display:flex;flex-direction:column;align-items:flex-start}}.logo svg{{width:380px;height:auto;display:block}}
h1{{font:600 {56 if ar else 51}px/{1.45 if ar else 1.18} {"CairoA" if ar else "Lora"},serif;font-weight:{700 if ar else 600};margin:{34 if ar else 40}px 0 0;white-space:nowrap;text-shadow:0 2px 18px #0E1930,0 0 6px #0E1930}}
.w{{margin-top:auto;font-size:38px;font-weight:700;color:#FF6A70;line-height:1.25}}.g{{font-size:28px;font-weight:600;color:#DDE4F0;margin:6px 0 22px}}
.p{{background:#E1232B;padding:10px 20px;font-size:27px;font-weight:700;border-radius:3px;line-height:1.3}}</style>
<div class="map">{m}</div><div class="c"><div class="logo">{logo}</div><h1>{h}</h1><div class="w">{w}</div><div class="g">{g}</div><div class="p">{c} <bdi>R705645</bdi></div></div></html>''')
        pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300); pg.screenshot(path=R + 'assets/' + f)
        Image.open(R + 'assets/' + f).convert('RGB').quantize(256, dither=Image.Dither.FLOYDSTEINBERG).save(R + 'assets/' + f)  # fichier léger pour WhatsApp
    b.close()
