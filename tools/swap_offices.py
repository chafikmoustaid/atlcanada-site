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
NOTE = {'fr': 'Adresse à titre indicatif. Consultations à distance.', 'en': 'Address for reference only. Remote consultations.', 'ar': 'العنوان للاستئناس فقط. الاستشارات عن بُعد.'}
MTL = {'fr': 'Consultations par téléphone ou WhatsApp.', 'en': 'Consultations by phone or WhatsApp.', 'ar': 'الاستشارات بالهاتف أو واتساب.'}
SHORT = {'fr': 'à titre indicatif', 'en': 'for reference only', 'ar': 'للاستئناس فقط'}
n = 0
for f in glob.glob(R + '**/*.html', recursive=True):
    if '/tools/' in f or '/.git/' in f: continue
    s = open(f, encoding='utf-8').read(); t = P.sub(sw, s)
    t = re.sub(r'<p class="of-n">.*?</p>', '', t)  # pas de rendez-vous sur place à Casablanca (28 déc. 2026)
    k = 'en' if '<html lang="en' in t[:400] else 'ar' if '<html lang="ar' in t[:400] else 'fr'
    t = re.sub(r'(<div class="office"><h3>(?:Casablanca|الدار[ \u00a0]البيضاء)</h3>(?:(?!</div>).)*?)(</div>)', lambda m: m[1] + '<p class="of-n">' + NOTE[k] + '</p>' + m[2], t, flags=re.S)
    t = re.sub(r'(<div class="office"><h3>(?:Montréal|مونتريال)</h3>(?:(?!</div>).)*?)(</div>)', lambda m: m[1] + '<p class="of-n">' + MTL[k] + '</p>' + m[2], t, flags=re.S)
    t = re.sub(r'<span class="of-s">.*?</span>', '', t)  # bloc Contact de l'accueil et page À propos
    t = re.sub(r'(<br>(?:Casablanca|الدار[ \u00a0]البيضاء)[ \u00a0]?:[ \u00a0](?:<bdi dir="ltr">)?325[ \u00a0]Emile[ \u00a0]Zola(?:</bdi>)?)', lambda m: m[1] + '<span class="of-s"> (' + SHORT[k] + ')</span>', t)
    t = re.sub(r'\(325([ \u00a0])Emile([ \u00a0])Zola\)', lambda m: f'(325{m[1]}Emile{m[2]}Zola{"،" if k == "ar" else ","} {SHORT[k]})', t)
    if t != s: open(f, 'w', encoding='utf-8').write(t); n += 1
print('swap_offices : modifié', n, 'fichiers')
