#!/usr/bin/env python3
"""Liens vers les pages par pays dans tous les pieds de page, la page Maroc et llms.txt. Idempotent. Lancé après seo_sections.py."""
import re, glob, os
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
S = {'fr': [('/immigrer-canada-algerie/', "Immigrer depuis l'Algérie"), ('/immigrer-canada-tunisie/', 'Immigrer depuis la Tunisie'), ('/immigrer-canada-senegal/', 'Immigrer depuis le Sénégal')],
     'en': [('/en/immigrate-from-algeria/', 'From Algeria'), ('/en/immigrate-from-tunisia/', 'From Tunisia'), ('/en/immigrate-from-senegal/', 'From Senegal')],
     'ar': [('/ar/immigrate-from-algeria/', 'الهجرة من الجزائر'), ('/ar/immigrate-from-tunisia/', 'الهجرة من تونس'), ('/ar/immigrate-from-senegal/', 'الهجرة من السنغال')]}
AFTER = {'fr': ('/maroc/', '/renouvellement-permis-travail-canada/'), 'en': ('/en/work-permit-renewal/',), 'ar': ('/ar/work-permit-renewal/',)}
n = 0; miss = []
for f in glob.glob(R + '**/index.html', recursive=True):
    rel = f[len(R):]
    if rel.startswith(('tools/', 'social/')): continue
    s = o = open(f, encoding='utf-8').read(); i = s.find('<footer'); l = rel[:2] if rel[:3] in ('en/', 'ar/') else 'fr'
    if i < 0: continue
    a, z = s[:i], s[i:]
    if S[l][0][0] not in z:
        for w in AFTER[l]:
            z, k = re.subn(r'<li><a [^>]*href="' + re.escape(w) + r'"[^>]*>[^<]*</a></li>', lambda m: m.group(0) + ''.join(f'\n          <li><a href="{u}">{t}</a></li>' for u, t in S[l]), z, count=1)
            if k: break
            z, k = re.subn(r'<a href="' + re.escape(w) + r'">[^<]*</a>', lambda m: m.group(0) + ''.join(f' · <a href="{u}">{t}</a>' for u, t in S[l]), z, count=1)
            if k: break
        else: miss.append(rel)
    if rel == 'maroc/index.html':
        a = re.sub(r'<!-- PAYS -->.*?<!-- /PAYS -->\n?', '', a, flags=re.S); j = a.index('<section class="sp" id="bureaux">')
        a = a[:j] + '<!-- PAYS --><section class="sp"><div class="wrap"><h2>Vous venez d\'un autre pays ?</h2><div class="related" style="display:flex;flex-wrap:wrap;gap:12px">' + ''.join(f'<a class="btn btn-outline" style="color:var(--ink);border-color:var(--ink)" href="{u}">{t}</a>' for u, t in S['fr']) + '</div></div></section><!-- /PAYS -->\n' + a[j:]
    if a + z != o: open(f, 'w', encoding='utf-8').write(a + z); n += 1
p = R + 'llms.txt'; ll = open(p, encoding='utf-8').read()
if S['fr'][0][0] not in ll:
    add = ''.join(f"- [{S['fr'][k][1]}](https://www.atlcanada.com{S['fr'][k][0]}): voies ouvertes, casier judiciaire, biométrie, études en français · [English](https://www.atlcanada.com{S['en'][k][0]}) · [العربية](https://www.atlcanada.com{S['ar'][k][0]})\n" for k in range(3))
    ll, k = re.subn(r'(- \[Renouvellement du permis de travail\][^\n]*\n)', lambda m: m.group(1) + add, ll, count=1)
    if not k: raise SystemExit('country_links.py : repère absent dans llms.txt')
    open(p, 'w', encoding='utf-8').write(ll)
print('country_links :', n, 'fichiers ; pieds de page courts (sans liste) :', len(miss))
