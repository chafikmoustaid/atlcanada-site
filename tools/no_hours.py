#!/usr/bin/env python3
"""Retire les horaires d'ouverture de toutes les pages (FR/EN/AR) : blocs visibles, bandeau de contact, pied de page, FAQ et JSON-LD.
Lancé en dernier par postprocess.sh ; idempotent. (Les plages de rendez-vous du formulaire, assets/rdv.js, ne sont pas des horaires d'ouverture.)"""
import re, glob, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
HEAD = r'(?:Horaires|Opening hours|ساعات العمل)'
RULES = [
    (r'<div class="cb-h">.*?</div>', ''),
    (r'[ \t]*<div class="info-block">\s*<h3>' + HEAD + r'</h3>.*?</div>[ \t]*\n?', ''),
    (r'[ \t]*<div>\s*<h4>' + HEAD + r'</h4>\s*<ul>.*?</ul>\s*</div>[ \t]*\n?', ''),
    (r'<p>(?:Horaires du bureau|Office hours|ساعات المكتب)[^<]*</p>', ''),
    (r',\s*"openingHoursSpecification":\s*\[(?:[^\[\]]|\[[^\[\]]*\])*\]', ''),
    (r' ?Nous sommes ouverts du lundi au vendredi de 10 h à 18 h et le samedi de 10 h à 12 h 30\.', ''),
    (r' ?نعمل من الاثنين إلى الجمعة من 10:00 إلى 18:00، والسبت من 10:00 إلى 12:30\.', ''),
]
n = 0
for f in glob.glob(R + '**/*.html', recursive=True) + [R + 'tools/ar_ref.html', R + 'tools/home_ar_head.html']:
    if '/node_modules/' in f: continue
    s = open(f, encoding='utf-8').read(); o = s
    for pat, rep in RULES:
        s = re.sub(pat, rep, s, flags=re.S)
    if s != o:
        open(f, 'w', encoding='utf-8').write(s); n += 1
ll = R + 'llms.txt'
if os.path.exists(ll):
    t = open(ll, encoding='utf-8').read()
    t2 = re.sub(r'^- Horaires :.*\n', '', t, flags=re.M)
    if t2 != t: open(ll, 'w', encoding='utf-8').write(t2); n += 1
print('no_hours : modifié', n, 'fichiers')
