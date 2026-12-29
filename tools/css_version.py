#!/usr/bin/env python3
"""Met l'empreinte du fichier dans l'adresse de icons.css (icons.css?v=…) : dès que la feuille change, les navigateurs chargent la nouvelle
au lieu de garder l'ancienne en mémoire. Idempotent. Lancé à la fin de postprocess.sh."""
import re, glob, os, hashlib
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
v = hashlib.sha1(open(R + 'assets/icons.css', 'rb').read()).hexdigest()[:8]
v2 = hashlib.sha1(open(R + 'assets/news.css', 'rb').read()).hexdigest()[:8]
V = {a: hashlib.sha1(open(R + 'assets/' + a, 'rb').read()).hexdigest()[:8] for a in ('site.css', 'nav.js', 'news.js', 'crs.js', 'crs.css', 'budget.js', 'budget.css', 'eval.js', 'eval.css', 'docs.js', 'docs.css', 'steps.css', 'pending.js', 'pending.css', 'questions.js', 'questions.css', 'rdv.js', 'rdv.css', 'fees.css')}
n = 0
for f in glob.glob(R + '**/index.html', recursive=True):
    if '/tools/' in f or '/social/' in f: continue
    s = open(f, encoding='utf-8').read(); t = re.sub(r'/assets/icons\.css(\?v=\w+)?"', f'/assets/icons.css?v={v}"', s)
    t = re.sub(r'/assets/news\.css(\?v=\w+)?"', f'/assets/news.css?v={v2}"', t)
    t = re.sub(r'/assets/([a-z]+\.(?:js|css))(?:\?v=\w+)?"', lambda m: f'/assets/{m[1]}?v={V[m[1]]}"' if m[1] in V else m[0], t)
    tag = f'<link rel="stylesheet" href="/assets/icons.css?v={v}">'
    while t.count(tag) > 1: i = t.index(tag); t = t[:i] + t[i + len(tag):].lstrip('\n')  # un seul appel, le dernier
    if t != s: open(f, 'w', encoding='utf-8').write(t); n += 1
print('css_version :', v, n, 'pages')
