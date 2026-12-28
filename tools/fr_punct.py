#!/usr/bin/env python3
"""Espace insécable avant : ; ? ! » et après « dans le texte des pages françaises : jamais de ponctuation seule en début de ligne. Texte visible seulement. Idempotent. Lancé en dernier par postprocess.sh."""
import re, os, glob
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
N = '\u00a0'; n = 0
for p in glob.glob(R + '**/index.html', recursive=True):
    s = open(p, encoding='utf-8').read()
    if '<html lang="fr' not in s[:600] or '<main' not in s: continue
    i, j = s.index('<main'), s.index('</main>'); m = s[i:j]
    parts = re.split(r'(<script.*?</script>|<style.*?</style>|<svg.*?</svg>|<[^>]+>)', m, flags=re.S)
    t = ''.join(x if x.startswith('<') else re.sub(r'(?<=«) ', N, re.sub(r'(?<=\S) (?=[:;?!»](?:\s|$))', N, x)) for x in parts)
    if t != m: open(p, 'w', encoding='utf-8').write(s[:i] + t + s[j:]); n += 1
print('fr_punct :', n, 'fichiers')
