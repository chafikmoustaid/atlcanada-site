#!/usr/bin/env python3
"""Prévient les moteurs du réseau IndexNow (Bing et autres, pas Google) des pages dont le TEXTE a changé. Lancé par .github/workflows/indexnow.yml après chaque dépôt.
python3 tools/indexnow.py <commit avant> <commit après>, ou --tout pour tout le plan du site ; --essai n'envoie rien."""
import sys, re, json, glob, os, subprocess, urllib.request
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
SITE = 'https://www.atlcanada.com'
KEY = next(k for k in (os.path.basename(f)[:-4] for f in glob.glob(R + '*.txt')) if re.fullmatch(r'[0-9a-f]{32}', k))
ALL = re.findall(r'<loc>(.*?)</loc>', open(R + 'sitemap.xml', encoding='utf-8').read())
git = lambda *a: subprocess.run(['git', '-C', R, *a], capture_output=True, text=True).stdout
def text(s):
    m = re.search(r'<title>.*?</title>', s, re.S); i, j = s.find('<main'), s.find('</main>')
    return re.sub(r'\s+', ' ', re.sub(r'<(script|style)[^>]*>.*?</\1>|<[^>]+>', ' ', (m.group(0) if m else '') + s[i:j], flags=re.S))
if '--tout' in sys.argv: urls = ALL
else:
    a, b = sys.argv[1:3]
    files = [f for f in git('diff', '--name-only', a, b).split('\n') if f.endswith('index.html')]
    urls = [SITE + '/' + f[:-len('index.html')] for f in files if text(git('show', f'{a}:{f}')) != text(git('show', f'{b}:{f}'))]
    urls = [u for u in urls if u in ALL]
if not urls: print('IndexNow : aucune page à signaler'); sys.exit()
if '--essai' in sys.argv: print(len(urls), *urls[:40], sep='\n'); sys.exit()
d = json.dumps(dict(host='www.atlcanada.com', key=KEY, keyLocation=f'{SITE}/{KEY}.txt', urlList=urls)).encode()
r = urllib.request.urlopen(urllib.request.Request('https://api.indexnow.org/indexnow', d, {'Content-Type': 'application/json; charset=utf-8'}), timeout=60)
print('IndexNow : code', r.status, '·', len(urls), 'pages signalées')
