#!/usr/bin/env python3
"""Typographie FR/EN : lie les mots très courts (à, de, le, la, les, un, et, ou, en, du, des, au, a, an, of, to, in, on, and, or, the…) au mot suivant par une espace insécable. Texte seulement. Idempotent. Lancé par postprocess.sh."""
import re, glob, os
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
NB = ' '
FR = r'à|a|y|de|du|le|la|les|un|une|et|ou|en|des|au|aux|ce|se|sa|son|ses|ma|mon|pour|par|sur|que|qui|ne|ni|si|ou|où|d|l|dès|vos|nos|ces'
EN = r'a|an|of|to|in|on|at|by|or|and|the|is|it|as|if|no|so|we|you|your|our|for|with|from|are|be'
W = re.compile(r'(?<![\wÀ-ɏ\'’-])(' + FR + '|' + EN + r')( )(?=[\wÀ-ɏ(«"“0-9])', re.I)
# Nombre et unité jamais séparés (« 18 ans », « 30 minutes ») : ajouté le 28 déc. 2026.
U = re.compile(r'(?<=\d) (?=(?:ans?|mois|jours?|semaines?|heures?|minutes?|points?|pages?|personnes?|enfants?|pays|years?|months?|days?|weeks?|hours?|people|children)\b)', re.I)
SKIP = re.compile(r'(<script.*?</script>|<style.*?</style>|<svg.*?</svg>|<!--.*?-->|<head.*?</head>)', re.S)
TAG = re.compile(r'(<[^>]+>)')
def fix(s):
    out = []
    for part in SKIP.split(s):
        if SKIP.fullmatch(part): out.append(part); continue
        out.append(''.join(t if t.startswith('<') else U.sub('\u00a0', W.sub(lambda m: m.group(1) + NB, t)) for t in TAG.split(part)))
    return ''.join(out)
files = [f for f in glob.glob(R + '**/*.html', recursive=True)
         if not any(x in f for x in ('/ar/', '/tools/', '/node_modules/', '/.git/', '/assets/'))]
n = 0
for f in files:
    s = open(f, encoding='utf-8').read(); t = fix(s)
    if t != s: open(f, 'w', encoding='utf-8').write(t); n += 1
print('fr_en_typo : modifié', n, 'fichiers')
