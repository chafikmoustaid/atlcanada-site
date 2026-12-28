#!/usr/bin/env python3
"""Liens vers les pages par pays dans tous les pieds de page, la page Maroc et llms.txt. Idempotent. Lancé après seo_sections.py."""
import re, glob, os
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
S = {'fr': [('/maroc/', 'Immigrer depuis le Maroc'), ('/immigrer-canada-tunisie/', 'Immigrer depuis la Tunisie'), ('/immigrer-canada-senegal/', 'Immigrer depuis le Sénégal')],
     'en': [('/en/immigrate-from-morocco/', 'From Morocco'), ('/en/immigrate-from-tunisia/', 'From Tunisia'), ('/en/immigrate-from-senegal/', 'From Senegal')],
     'ar': [('/ar/immigrate-from-morocco/', 'الهجرة من المغرب'), ('/ar/immigrate-from-tunisia/', 'الهجرة من تونس'), ('/ar/immigrate-from-senegal/', 'الهجرة من السنغال')]}
U = {'fr': [('/etudier-au-canada-depuis-le-maroc/', 'Étudier depuis le Maroc'), ('/loterie-immigration-canada/', 'Loterie Canada : vrai ou faux ?'), ('/tirages-entree-express/', 'Tirages Entrée express'), ('/frais-residence-permanente-canada/', 'Frais de résidence permanente'), ('/documents-a-preparer-immigration-canada/', 'Documents à préparer'), ('/demande-refusee-immigration-canada/', 'Demande refusée')],
     'en': [('/en/study-in-canada-from-morocco/', 'Study from Morocco'), ('/en/canada-visa-lottery/', 'Canada lottery: true or false?'), ('/en/express-entry-draws/', 'Express Entry draws'), ('/en/permanent-residence-fees/', 'Permanent residence fees'), ('/en/documents-checklist/', 'Documents to prepare'), ('/en/refused-application/', 'Refused application')],
     'ar': [('/ar/study-in-canada-from-morocco/', 'الدراسة من المغرب'), ('/ar/canada-visa-lottery/', 'قرعة كندا: صحيح أم خطأ؟'), ('/ar/express-entry-draws/', 'سحوبات الدخول السريع'), ('/ar/permanent-residence-fees/', 'رسوم الإقامة الدائمة'), ('/ar/documents-checklist/', 'الوثائق المطلوبة'), ('/ar/refused-application/', 'طلب مرفوض')]}
AFTER = {'fr': '/renouvellement-permis-travail-canada/', 'en': '/en/work-permit-renewal/', 'ar': '/ar/work-permit-renewal/'}
AFTER_U = {'fr': '/deroulement-dossier-immigration/', 'en': '/en/case-process/', 'ar': '/ar/case-process/'}
N = {'fr': [('/permis-etudes-canada-maroc/', "Permis d'études"), ('/permis-de-travail-canada/', 'Permis de travail'), ('/entree-express-canada/', 'Entrée express'), ('/parrainage-familial-canada/', 'Parrainage familial'), ('/visa-visiteur-super-visa-canada/', 'Visiteur et super visa')],
     'en': [('/en/study-permit/', 'Study permit'), ('/en/work-permit/', 'Work permit'), ('/en/express-entry/', 'Express Entry'), ('/en/family-sponsorship/', 'Family sponsorship'), ('/en/visitor-visa/', 'Visitor and super visa')],
     'ar': [('/ar/study-permit-morocco/', 'تصريح الدراسة'), ('/ar/work-permit/', 'تصريح العمل'), ('/ar/express-entry/', 'الدخول السريع'), ('/ar/family-sponsorship/', 'كفالة العائلة'), ('/ar/visitor-visa-super-visa/', 'الزيارة والتأشيرة الممتازة')]}
H = {'fr': ('/honoraires/', 'Honoraires'), 'en': ('/en/fees/', 'Fees'), 'ar': ('/ar/fees/', 'الأتعاب')}
def place(z, links, w):
    """Retire puis remet les liens juste après le lien w, en liste (<li>) ou en ligne (séparés par ·)."""
    for u, _ in links:
        z = re.sub(r'\n?[ \t]*<li><a [^>]*href="' + re.escape(u) + r'"[^>]*>[^<]*</a></li>', '', z)
        z = re.sub(r' · <a href="' + re.escape(u) + r'">[^<]*</a>', '', z)
    z, k = re.subn(r'<li><a [^>]*href="' + re.escape(w) + r'"[^>]*>[^<]*</a></li>', lambda m: m.group(0) + ''.join(f'\n          <li><a href="{u}">{t}</a></li>' for u, t in links), z, count=1)
    if not k: z, k = re.subn(r'<a href="' + re.escape(w) + r'">[^<]*</a>', lambda m: m.group(0) + ''.join(f' · <a href="{u}">{t}</a>' for u, t in links), z, count=1)
    return z, k
n = 0; miss = []
for f in glob.glob(R + '**/index.html', recursive=True):
    rel = f[len(R):]
    if rel.startswith(('tools/', 'social/')): continue
    s = o = open(f, encoding='utf-8').read(); i = s.find('<footer'); l = rel[:2] if rel[:3] in ('en/', 'ar/') else 'fr'
    if i < 0: continue
    a, z = s[:i], s[i:]
    z = re.sub(r'<!-- NL -->.*?<!-- /NL -->', '', z, flags=re.S)
    if '<footer><div class="wrap"><!-- FS -->' in z:  # pages de nouvelles : le pied n'avait aucun lien vers les services
        z = z.replace('<!-- FS -->', '<!-- NL --><p style="margin:0 0 12px;font-size:.9rem">' + ' · '.join(f'<a href="{u}">{t}</a>' for u, t in N[l] + S[l][:1] + U[l] + [H[l]]) + '</p><!-- /NL --><!-- FS -->', 1)
        if a + z != o: open(f, 'w', encoding='utf-8').write(a + z); n += 1
        continue
    for links, w in ((S[l], AFTER[l]), (U[l], AFTER_U[l])):
        y, k = place(z, links, w)
        if k: z = y
        else: miss.append(rel + ' ' + w)
    if rel == 'maroc/index.html':
        a = re.sub(r'<!-- PAYS -->.*?<!-- /PAYS -->\n?', '', a, flags=re.S); j = a.index('<section class="sp" id="bureaux">')
        a = a[:j] + '<!-- PAYS --><section class="sp"><div class="wrap"><h2>Vous venez d\'un autre pays ?</h2><div class="related" style="display:flex;flex-wrap:wrap;gap:12px">' + ''.join(f'<a class="btn btn-outline" style="color:var(--ink);border-color:var(--ink)" href="{u}">{t}</a>' for u, t in S['fr'][1:]) + '</div></div></section><!-- /PAYS -->\n' + a[j:]
    if a + z != o: open(f, 'w', encoding='utf-8').write(a + z); n += 1
p = R + 'llms.txt'; ll = open(p, encoding='utf-8').read()
if S['en'][0][0] not in ll:
    a = f"- [Immigrer au Canada depuis le Maroc](https://www.atlcanada.com/maroc/): visa ou AVE, fiche anthropométrique, biométrie, consultation à distance · [English](https://www.atlcanada.com{S['en'][0][0]}) · [العربية](https://www.atlcanada.com{S['ar'][0][0]})\n"
    ll = re.sub(r'- \[[^\]]*\]\(https://www\.atlcanada\.com/maroc/\)[^\n]*\n', '', ll)
    ll, k = re.subn(r'(- \[Immigrer depuis la Tunisie\][^\n]*\n)', lambda m: a + m.group(1), ll, count=1)
    if not k: raise SystemExit('country_links.py : repère absent dans llms.txt')
    open(p, 'w', encoding='utf-8').write(ll)
print('country_links :', n, 'fichiers ; repères absents :', len(miss), miss[:6])
