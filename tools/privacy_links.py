#!/usr/bin/env python3
"""Fait pointer les liens de confidentialité des pages EN et AR vers /en/privacy/ et /ar/privacy/ (au lieu de la version française) ; idempotent. Lancé par postprocess.sh."""
import re, glob, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
n = 0
for f in glob.glob(R + 'en/**/*.html', recursive=True) + glob.glob(R + 'ar/**/*.html', recursive=True) + [R + 'tools/ar_ref.html']:
    rel = f[len(R):]
    ar = rel.startswith('ar/') or rel == 'tools/ar_ref.html'
    s = open(f, encoding='utf-8').read(); o = s
    tgt = '/ar/privacy/' if ar else '/en/privacy/'
    # pied de page et listes : libellé + attributs de langue
    s = re.sub(r'<a href="/confidentialite/"([^>]*?)(?: lang="fr" hreflang="fr")?([^>]*)>(?:Privacy \(French\)|Confidentialité)</a>',
               lambda m: f'<a href="{tgt}"{m.group(1)}{m.group(2)}>' + ('الخصوصية' if ar else 'Privacy') + '</a>', s)
    # case de consentement
    s = re.sub(r'<a href="/confidentialite/" target="_blank">', f'<a href="{tgt}" target="_blank">', s)
    s = s.replace('</a> (in French)', '</a>').replace('</a> (بالفرنسية)', '</a>')
    # doublons dans le pied de page (anciennes versions de site_extras.py en ajoutaient un à chaque passage)
    s = re.sub(r'(<a href="(?:/en/privacy/|/ar/privacy/)" style="color:inherit">[^<]*</a> )\1+', r'\1', s)
    if s != o:
        open(f, 'w', encoding='utf-8').write(s); n += 1
rj = R + 'assets/rdv.js'
t = open(rj, encoding='utf-8').read(); o = t
t = t.replace('<a href="/confidentialite/" target="_blank">privacy policy</a> (in French)', '<a href="/en/privacy/" target="_blank">privacy policy</a>')
t = t.replace('<a href="/confidentialite/" target="_blank">سياسة الخصوصية</a>', '<a href="/ar/privacy/" target="_blank">سياسة الخصوصية</a>')
if t != o: open(rj, 'w', encoding='utf-8').write(t); n += 1
print('privacy_links : modifié', n, 'fichiers')
