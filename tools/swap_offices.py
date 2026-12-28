#!/usr/bin/env python3
"""Place Montréal avant Casablanca dans les blocs « bureaux » (toutes langues). Idempotent."""
import re, glob, os
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
P = re.compile(r'(<div class="offices">)(<div class="office">(?:(?!</div>).)*</div>)(<div class="office">(?:(?!</div>).)*</div>)(</div>)', re.S)
def sw(m):
    a, b = m.group(2), m.group(3)
    if 'Casablanca' in a[:80] or 'الدار البيضاء' in a[:80]:
        return m.group(1) + b + a + m.group(4)
    return m.group(0)
NOTE = {'fr': 'Consultations à distance seulement.', 'en': 'Remote consultations only.', 'ar': 'استشارات عن بُعد فقط.'}
n = 0
for f in glob.glob(R + '**/*.html', recursive=True):
    if '/tools/' in f or '/.git/' in f: continue
    s = open(f, encoding='utf-8').read(); t = P.sub(sw, s)
    t = re.sub(r'<p class="of-n">.*?</p>', '', t)  # pas de rendez-vous sur place à Casablanca (28 déc. 2026)
    k = 'en' if '<html lang="en' in t[:400] else 'ar' if '<html lang="ar' in t[:400] else 'fr'
    t = re.sub(r'(<div class="office"><h3>(?:Casablanca|الدار[ \u00a0]البيضاء)</h3>(?:(?!</div>).)*?)(</div>)', lambda m: m[1] + '<p class="of-n">' + NOTE[k] + '</p>' + m[2], t, flags=re.S)
    if t != s: open(f, 'w', encoding='utf-8').write(t); n += 1
print('swap_offices : modifié', n, 'fichiers')
