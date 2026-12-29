#!/usr/bin/env python3
"""Donne à chaque page du sitemap la date de sa dernière vraie modification.

La date vient de l'historique git : le dernier commit qui a changé la page,
sans compter les commits qui touchent plus de 40 pages d'un coup (gabarit,
pied de page, coordonnées), ou la date « dateModified » de la page si elle
est plus récente. Idempotent. Sur un clone superficiel, l'historique
manque : on garde la date déjà publiée ou « dateModified », la plus récente.
"""
import os, re, subprocess, sys

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(R)
SEUIL = 40

court = subprocess.run(['git', 'rev-parse', '--is-shallow-repository'],
                       capture_output=True, text=True).stdout.strip() == 'true'
DEJA = {}
if court:
    print('sitemap_dates: historique git incomplet, dates publiées + dateModified')
    DEJA = dict(re.findall(r'<loc>https://www\.atlcanada\.com(/[^<]*)</loc>\s*<lastmod>([^<]*)',
                subprocess.run(['git', 'show', 'HEAD:sitemap.xml'], capture_output=True, text=True).stdout))

log = subprocess.run(['git', 'log', '--format=@%h %ad', '--date=short', '--name-only'],
                     capture_output=True, text=True).stdout
commits, cur = [], None
for l in log.splitlines():
    if l.startswith('@'):
        h, d = l[1:].split()
        cur = (h, d, set())
        commits.append(cur)
    elif l.strip() and cur:
        cur[2].add(l.strip())
pages = [c for c in commits if sum(f.endswith('index.html') for f in c[2]) <= SEUIL]

sm = open('sitemap.xml', encoding='utf-8').read()

def date_de(u):
    f = 'index.html' if u == '/' else u.strip('/') + '/index.html'
    d = DEJA.get(u) if court else next((d for h, d, fs in pages if f in fs), None)
    # la date « dateModified » de la page compte aussi, si elle est plus récente
    try:
        m = re.search(r'"dateModified": "(\d{4}-\d{2}-\d{2})', open(f, encoding='utf-8').read())
    except OSError:
        m = None
    if m and (d is None or m.group(1) > d):
        d = m.group(1)
    return d

def repl(m):
    d = date_de(m.group(1))
    if court and d:
        d = max(d, re.search(r'<lastmod>([^<]*)', m.group(0)).group(1))
    return m.group(0) if not d else re.sub(r'<lastmod>[^<]*</lastmod>', f'<lastmod>{d}</lastmod>', m.group(0))

new = re.sub(r'<url>\s*<loc>https://www\.atlcanada\.com(/[^<]*)</loc>.*?</url>', repl, sm, flags=re.S)
if new != sm:
    open('sitemap.xml', 'w', encoding='utf-8').write(new)
