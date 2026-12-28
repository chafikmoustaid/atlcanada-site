#!/usr/bin/env python3
"""Parrainage des parents et grands-parents : programme en pause depuis le 15 juillet 2026 (canada.ca, revu le 28 déc. 2026).
Retire les phrases qui laissent croire qu'on peut déposer. À retirer du postprocess si le programme rouvre. Idempotent."""
import os, re
rx = lambda a: re.compile(r'\s*'.join(re.escape(w) for w in re.split(r'\s+', a)).replace(r'\s*', r'\s+'))  # espaces insécables comprises
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
T = {
 'index.html': [('Conjoint, conjoint de fait, parents ou grands-parents : nous vérifions', 'Conjoint, conjoint de fait ou enfants : nous vérifions')],
 'en/index.html': [('Spouse, common-law partner, parents or grandparents: we check', 'Spouse, common-law partner or children: we check')],
 'ar/index.html': [('الزوج أو الزوجة، الشريك، الوالدان أو الأجداد: نتحقق', 'الزوج أو الزوجة أو الشريك أو الأبناء: نتحقق')],
 'maroc/index.html': [('Conjoint, enfants, parents et grands-parents : dépôt', 'Conjoint et enfants à charge : dépôt')],
}
for l, a, b in (('', "Conjoint, conjoint de fait, enfants à charge, parents ou grands-parents.", 'Conjoint, conjoint de fait et enfants à charge.'),
                ('en/', 'Spouse, common-law partner, dependent children, parents or grandparents.', 'Spouse, common-law partner and dependent children.'),
                ('ar/', 'الزوج أو الزوجة، الشريك، الأبناء المعالون، الوالدان أو الأجداد.', 'الزوج أو الزوجة، الشريك، الأبناء المعالون.')):
    for d in os.listdir(R + l):
        f = l + d + '/index.html'
        if os.path.isfile(R + f) and rx(a).search(open(R + f, encoding='utf-8').read()): T.setdefault(f, []).append((a, b))
T.update({'honoraires/index.html': [('Parrainage de parents ou de grands-parents</td>', 'Parrainage de parents ou de grands-parents (programme en pause)</td>')], 'en/fees/index.html': [('Sponsorship of parents or grandparents</td>', 'Sponsorship of parents or grandparents (program paused)</td>')],
 'ar/fees/index.html': [('كفالة الوالدين أو الأجداد</td>', 'كفالة الوالدين أو الأجداد (البرنامج متوقف مؤقتًا)</td>')]})
n = 0
for f, reps in T.items():
    s = o = open(R + f, encoding='utf-8').read()
    for a, b in reps:
        if not rx(a).search(s) and not rx(b).search(s): print('pgp_pause : phrase introuvable', f)
        s = rx(a).sub(lambda m: b, s)
    if s != o: open(R + f, 'w', encoding='utf-8').write(s); n += 1
print('pgp_pause :', n, 'pages')
