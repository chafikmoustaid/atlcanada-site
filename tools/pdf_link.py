#!/usr/bin/env python3
"""Bandeau « liste à télécharger (PDF) » sous la première section des pages études et documents, trois langues.
Idempotent. Lancé par postprocess.sh après useful_links.py. Les PDF viennent de tools/pdf_listes.py."""
import os, re
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
T = {
 'fr': ('/telecharger/liste-permis-etudes-canada-atl-canada.pdf', "Permis d'études : la liste à imprimer", 'Les documents à cocher, les montants à prouver et les erreurs à éviter.', 'Télécharger la liste', 'PDF gratuit, 2 pages'),
 'en': ('/telecharger/canada-study-permit-checklist-atl-canada.pdf', 'Study permit: the printable checklist', 'The documents to tick, the money to prove and the mistakes to avoid.', 'Download the checklist', 'Free PDF, 2 pages'),
 'ar': ('/telecharger/canada-study-permit-checklist-arabic-atl-canada.pdf', 'تصريح الدراسة: قائمة جاهزة للطباعة', 'الوثائق التي تؤشّر عليها والمبالغ التي يجب إثباتها والأخطاء التي يجب تجنبها.', 'حمّل القائمة', 'ملف PDF مجاني من صفحتين')}
P = {'fr': ['permis-etudes-canada-maroc', 'etudier-au-canada-depuis-le-maroc', 'cout-permis-etudes-canada', 'documents-a-preparer-immigration-canada'],
     'en': ['en/study-permit', 'en/study-in-canada-from-morocco', 'en/study-permit-cost', 'en/documents-checklist'],
     'ar': ['ar/study-permit-morocco', 'ar/study-in-canada-from-morocco', 'ar/study-permit-cost', 'ar/documents-checklist']}
n = 0
for l, pages in P.items():
    u, h, d, b, s = T[l]
    if not os.path.exists(R + u[1:]): raise SystemExit('pdf_link : fichier introuvable ' + u)
    blk = f'<!--pdf--><div class="pdf-dl"><div><strong>{h}</strong><p>{d}</p></div><div class="pdf-b"><a href="{u}" target="_blank" rel="noopener">{b}</a><small>{s}</small></div></div><!--/pdf-->'
    for p in pages:
        f = R + p + '/index.html'; t = old = open(f, encoding='utf-8').read()
        t = re.sub(r'<!--pdf-->.*?<!--/pdf-->', '', t, flags=re.S)
        i = t.index('<section class="sp'); j = t.index('</div></section>', i)
        t = t[:j] + blk + t[j:]; n += 1
        if t != old: open(f, 'w', encoding='utf-8').write(t)
f = R + 'llms.txt'; t = open(f, encoding='utf-8').read()
if T['fr'][0] not in t:
    S = 'https://www.atlcanada.com'
    t = t.replace('\n## Pages en arabe', f"- [Liste à imprimer, permis d'études (PDF)]({S}{T['fr'][0]}) · [English]({S}{T['en'][0]}) · [العربية]({S}{T['ar'][0]})\n\n## Pages en arabe", 1)
    open(f, 'w', encoding='utf-8').write(t)
print('pdf_link :', n, 'pages')
