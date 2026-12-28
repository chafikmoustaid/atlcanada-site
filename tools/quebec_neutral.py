#!/usr/bin/env python3
"""Québec : textes neutres (décision de Chafik, 28 déc. 2026). Le conseil payé sur une demande au Québec exige une reconnaissance du ministre, distincte du permis du CCIC.
Ne jamais écrire que nous conseillons ou représentons pour le CSQ, le PSTQ, le PEQ ou le CAQ. La résidence permanente (IRCC) après le CSQ, elle, est notre service. Idempotent."""
import re, os
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
S = {}  # pages Québec : textes neutres écrits dans build_quebec.py et build_csq.py
W = lambda t: r'[\s\u00a0\u202f]+'.join(re.escape(x) for x in re.split(r'\s+', re.sub(r' (?=[:;?!])', ' ', t))).replace("'", "(?:'|&\\#x27;|’)")
n = 0
for d, L in S.items():
    f = f'{R}{d}/index.html'; s = o = open(f, encoding='utf-8').read()
    for a, b in L:
        s, k = re.subn(W(a), lambda m: b, s)
        if not k and not re.search(W(b), s): raise SystemExit(f'quebec_neutral.py : phrase introuvable dans {d} : {a[:50]}')
    if s != o: open(f, 'w', encoding='utf-8').write(s); n += 1
print('quebec_neutral :', n, 'fichiers')
