#!/usr/bin/env python3
"""Accueil arabe (ar/index.html) : met à jour la section « الأخبار » (3 dernières actualités traduites, hors tirages)
et le bandeau « آخر السحوبات » (3 derniers tirages Entrée express), directement dans ar/index.html,
comme build_news.py le fait pour l'accueil français. Le reste de la page n'est pas touché.

Lancé automatiquement par build_news.py, puis tools/ar_typo.py (via postprocess.sh) lie les petits mots arabes.
Seules les actualités présentes dans data/actualites_ar.json apparaissent. Idempotent.

Historique : l'ancienne version regénérait toute la page à partir de l'accueil français par des remplacements de texte.
Elle plantait (assertion sur la FAQ) depuis que la typographie française a changé, et aurait remis du français dans la page.
Elle reste consultable dans l'historique git (commit 9022329, tools/build_home_ar.py)."""
import re, os, sys, json, html
from datetime import date
T = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(T, '..') + '/'
sys.path.insert(0, T)
from news_common import home_news, latest_draws, news_url

e = html.escape
raw = json.load(open(R + 'data/actualites.json', encoding='utf-8'))
items = [it for _, it in sorted(enumerate(raw), key=lambda t: (t[1]['date'], t[0]), reverse=True)]
ar = json.load(open(R + 'data/actualites_ar.json', encoding='utf-8'))
items_ar = [dict(it, tag_ar=ar[it['id']]['tag'], title_ar=ar[it['id']]['title'], summary_ar=ar[it['id']]['summary']) for it in items if it['id'] in ar]
MO = ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر']


def fd(iso):
    d = date.fromisoformat(iso)
    return f'{d.day} {MO[d.month - 1]} {d.year}'


def img(src):
    w = src[:-4] + '.webp' if src.lower().endswith('.png') else src
    return w if os.path.exists(R + w.lstrip('/')) else src


def card(it):
    th = ''
    if it.get('visuels'):
        v = it['visuels'][0]
        s = v['src']
        s2 = s[:-4] + '-ar.png' if s.lower().endswith('.png') else s
        if os.path.exists(R + s2.lstrip('/')):
            s = s2
        w, h = v.get('width'), v.get('height')
        try:
            from PIL import Image
            with Image.open(R + s.lstrip('/')) as im:
                w, h = im.size
        except Exception:
            pass
        th = (f'<a href="{news_url(it["id"], "ar")}" tabindex="-1" aria-hidden="true"><img class="news-thumb" src="{e(img(s))}" alt="" '
              f'width="{w}" height="{h}" loading="lazy" decoding="async"></a>')
    return (f'<article class="news-card reveal">{th}<p class="news-meta"><span class="news-tag">{e(it["tag_ar"])}</span><time datetime="{it["date"]}">{fd(it["date"])}</time></p>'
            f'<h3>{e(it["title_ar"])}</h3><p>{e(it["summary_ar"])}</p><a class="more" href="{news_url(it["id"], "ar")}">اقرأ المزيد ←</a></article>')


NEWS = ('<!-- NEWS:START (généré par tools/build_home_ar.py) -->\n  <section class="news-section" id="actualites">\n    <div class="wrap">\n      <div class="section-head reveal">\n        <p class="eyebrow">الأخبار</p>\n'
        '        <h2>أخبار الهجرة إلى كندا</h2>\n        <p>الأخبار التي تهم المرشحين، مشروحة ببساطة.</p>\n      </div>\n'
        '      <div class="news-grid">\n        ' + '\n        '.join(card(i) for i in home_news(items_ar)) + '\n      </div>\n'
        '      <p class="news-all reveal"><a href="/ar/actualites/">كل الأخبار ←</a></p>\n    </div>\n  </section>\n  <!-- NEWS:END -->\n')
once = ''.join(f'<a class="ls-item" href="{news_url(i["id"], "ar")}">{e(i["title_ar"])}<span class="ls-date">{fd(i["date"])}</span></a>' for i in latest_draws(items_ar))
dup = once.replace('<a ', '<a tabindex="-1" ')
STRIP = ('<!-- LIVE:START -->\n  <section class="live-strip" aria-label="آخر سحوبات الدخول السريع"><div class="ls-inner"><span class="ls-tag"><span class="live-dot" aria-hidden="true"></span>آخر السحوبات</span>'
         f'<div class="ls-track"><div class="ls-move">{once}<span class="ls-dup" aria-hidden="true">{dup}</span></div></div></div></section>\n  <!-- LIVE:END -->\n')

path = R + 'ar/index.html'
t = open(path, encoding='utf-8').read()
t, a = re.subn(r'<!-- NEWS:START.*?<!-- NEWS:END -->\n', lambda m: NEWS, t, count=1, flags=re.S)
if not a:
    raise SystemExit('ar/index.html : bloc <!-- NEWS:START --> introuvable')
t, b = re.subn(r'<!-- LIVE:START.*?<!-- LIVE:END -->\n', lambda m: STRIP, t, count=1, flags=re.S)
if not b and once:
    t = t.replace('  <section class="hero">', STRIP + '\n  <section class="hero">', 1)
open(path, 'w', encoding='utf-8').write(t)
print('ar/index.html mis à jour (actualités et tirages)')
