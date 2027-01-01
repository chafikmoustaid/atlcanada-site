#!/usr/bin/env python3
"""Règles de sécurité du navigateur (Content-Security-Policy) dans vercel.json. Lancé à la toute fin de postprocess.sh ; idempotent.
Seuls les scripts écrits dans nos pages (reconnus par leur empreinte) et ceux du dossier /assets peuvent s'exécuter : un script ajouté par un tiers est bloqué.
ATTENTION : toute adresse externe appelée par nos scripts (fetch) doit être dans connect-src, sinon l'appel est bloqué en ligne. Le script s'arrête si une adresse manque."""
import re, glob, os, json, hashlib, base64
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
CONNECT = []  # aucune adresse externe : les formulaires passent par /api/contact
H = set()
for f in glob.glob(R + '**/*.html', recursive=True):
    if '/tools/' in f or '/social/' in f: continue
    s = open(f, encoding='utf-8', newline='').read()
    for a, b in re.findall(r'<script\b([^>]*)>(.*?)</script>', s, re.S):
        t = re.search(r'type="([^"]*)"', a)
        if 'src=' in a or (t and t[1] not in ('text/javascript', 'module')): continue
        H.add("'sha256-" + base64.b64encode(hashlib.sha256(b.replace('\r\n', '\n').encode()).digest()).decode() + "'")
    m = re.search(r'<[a-z][^>]*\son(click|submit|change|input|load|error|focus|blur|key\w+|mouse\w+)\s*=\s*"', s)
    if m: raise SystemExit(f'csp : {f} contient un attribut {m[0][-12:]} qui serait bloqué, à passer dans un fichier de /assets')
for f in glob.glob(R + 'assets/*.js') + [R + x + 'index.html' for x in ('', 'en/', 'ar/')]:
    for u in re.findall(r"fetch\(\s*['\"](https?://[^/'\"]+)", open(f, encoding='utf-8').read()):
        if u not in CONNECT: raise SystemExit(f'csp : {f} appelle {u}, absent de connect-src')
csp = ("default-src 'self'; script-src 'self' " + ' '.join(sorted(H)) + "; style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self' data: https://images.pexels.com; "
       f"connect-src {' '.join([chr(39) + 'self' + chr(39)] + CONNECT)}; form-action 'self'; frame-src 'none'; frame-ancestors 'none'; base-uri 'self'; object-src 'none'; upgrade-insecure-requests")
p = R + 'vercel.json'; o = open(p, encoding='utf-8').read(); v = json.loads(o); n = 0
for r in v['headers']:
    for h in r['headers']:
        if h['key'] == 'Content-Security-Policy': n += 1; o = o.replace(json.dumps(h['value'], ensure_ascii=False), json.dumps(csp, ensure_ascii=False))
if n != 1: raise SystemExit('csp : règle introuvable dans vercel.json')
open(p, 'w', encoding='utf-8').write(o)
print('csp :', len(H), 'scripts reconnus')
