#!/usr/bin/env python3
"""Pages « Calculateur de budget » (FR/EN/AR) : totaux par famille, argent à prouver, quand payer, FAQ. Ajouté sous le calculateur. Idempotent. Lancé après price_faq.py.
Vérifié le 28 déc. 2026. Preuve de fonds Entrée express : canada.ca (15 263 / 19 001 / 28 362, inchangée depuis juillet 2025 ; revoir chaque juillet).
Autonomie financière du Québec : barème 2026 (3 957 / 5 803 / 7 016), indexé de 3,15 % le 1er janv. 2027 ; remplacer FQ et le libellé dès que le barème 2027 est publié. Études : 23 448 hors Québec, 24 617 au Québec (2026)."""
import re, json, html
from price_pages import R, PR, CH, B1, B2, ST, VI
H = {k: int(re.sub(r'\D', '', v)) for k, v in re.findall(r'<td>([^<]+)</td><td[^>]*>\s*([\d\s\u00a0]+?)[\s\u00a0]*\$', open(R + 'honoraires/index.html', encoding='utf-8').read())}
g = lambda s: next(v for k, v in H.items() if html.unescape(k).replace('\u00a0', ' ').startswith(s))
EE, FAM, HST, HVI = g('Entrée express'), g('Membre de la famille'), g("Permis d'études"), g('Visa de visiteur')
PR, CH, B1, B2, ST, VI = map(int, (PR, CH, B1, B2, ST, VI)); Q, QF, CAQ = 970, 207, 139
N = '\u00a0'; FE, FQ = (15263, 19001, 28362), (3957, 5803, 7016)
gov = (PR + B1, 2 * PR + B2, 2 * PR + 2 * CH + B2); hon = (EE, EE + FAM, EE + 3 * FAM); tot = tuple(a + b for a, b in zip(gov, hon))
qc = (Q, Q + QF, Q + 3 * QF); qt = tuple(a + b for a, b in zip(qc, gov))
if (gov, tot, qt) != ((1675, 3350, 3890), (3825, 5900, 7240), (2645, 4527, 5481)): raise SystemExit(f'budget_page.py : un tarif a changé, revoir les textes {gov} {tot} {qt}')
fr = lambda v: f'<bdi dir="ltr">{v:,}{N}$</bdi>'.replace(',', N); en = lambda v: f'${v:,}'
C = 'style="text-align:end;padding-inline:4px 10px;white-space:nowrap"'
def tb(th, rows, m, strong=()):
    st = lambda k, x: f'<strong>{x}</strong>' if k in strong else x
    return '<style>@media (max-width:620px){.tbl.bud-t th,.tbl.bud-t td{font-size:.93rem;padding-block:12px}.tbl.bud-t td:first-child{padding-inline:12px 4px}}</style><div class="tbl-wrap"><table class="tbl bud-t" style="min-width:0;width:100%"><thead><tr>' + ''.join(f'<th{" " + C.replace("nowrap", "normal") if k else ""}>{x}</th>' for k, x in enumerate(th)) + '</tr></thead><tbody>' + ''.join(f'<tr><td>{r[0]}</td>' + ''.join(f'<td {C}>{st(k, m(v))}</td>' for v in r[1]) + '</tr>' for k, r in enumerate(rows)) + '</tbody></table></div>'
def bars(rows, m, leg):
    top = max(a + b for _, a, b in rows)
    seg = lambda v, c: f'<div style="height:18px;background:{c};width:{100 * v / top:.1f}%"></div>'
    key = lambda c, t: f'<span style="display:inline-flex;align-items:center;gap:8px"><i style="width:14px;height:14px;border-radius:4px;background:{c}"></i>{t}</span>'
    return f'<div style="display:flex;flex-wrap:wrap;gap:8px 24px;margin:26px 0 16px">{key("#14213D", leg[0])}{key("#DF2029", leg[1])}</div><div style="display:grid;gap:16px;max-width:820px">' + ''.join(f'<div><div style="display:flex;justify-content:space-between;gap:16px;margin-bottom:6px"><span>{t}</span><strong>{m(a + b)}</strong></div><div style="display:flex;border-radius:9px;overflow:hidden;background:#E6EBF4">{seg(a, "#14213D")}{seg(b, "#DF2029")}</div></div>' for t, a, b in rows) + '</div>'
sec = lambda alt, t, b: f'<section class="sp{" alt" if alt else ""}"><div class="wrap"><h2>{t}</h2>\n{b}\n</div></section>\n'
cal = lambda it: '<ol class="cal-t">' + ''.join(f'<li><strong>{a}</strong><div><h3>{b}</h3><p>{c}</p></div></li>' for a, b, c in it) + '</ol>'
info = lambda it: '<div class="info-grid">' + ''.join(f'<div class="info"><h3>{a}</h3><p>{b}</p></div>' for a, b in it) + '</div>'
note = lambda t: f'<p class="note" style="margin-top:14px">{t}</p>'
a_ = lambda u, t: f'<a href="{u}" style="text-decoration:underline">{t}</a>'
X = {
'fr': dict(d='budget-immigration-canada/', t='Budget pour immigrer au Canada en 2027 | ATL Canada', ds="Combien coûte l'immigration au Canada en 2027 ? Calculateur gratuit et totaux pour une personne, un couple et une famille : frais, honoraires, argent à prouver.",
  h1='Budget pour immigrer au Canada en 2027', eb='Outil gratuit · tarifs 2027', lede='Calculez le coût de votre dossier, puis comparez les totaux pour une personne, un couple et une famille. Rien n\'est envoyé ni enregistré.',
  up=('24 novembre 2026', '28 décembre 2026'),
  body=[('Entrée express : le total pour votre famille', tb(('', 'Seul', 'Couple', 'Famille de 4'), [('Frais officiels', gov), ('Nos honoraires, à partir de', hon), ('Total de départ', tot)], fr, (2,))
      + bars([('Une personne', gov[0], hon[0]), ('Couple', gov[1], hon[1]), ('Couple et deux enfants', gov[2], hon[2])], fr, ('Frais du gouvernement', 'Nos honoraires'))
      + note('Biométrie comprise. Les taxes sur les honoraires, le test de langue, les diplômes, l\'examen médical et les traductions s\'ajoutent.')),
    ('Québec : les frais des deux gouvernements', tb(('', 'Seul', 'Couple', 'Famille de 4'), [('Frais du Québec', qc), ('Frais du Canada', gov), ('Total', qt)], fr, (2,))
      + note(f"Travailleur qualifié (PSTQ), tarif du Québec dès le 1er janvier 2027. Le premier paiement sert à obtenir le {a_('/csq-certificat-selection-quebec/', 'CSQ')}, le second à demander la résidence permanente. Nos honoraires sont fixés par écrit après la consultation.")),
    ("L'argent à prouver n'est pas une dépense", '<div class="prose"><p>Pour certains programmes, vous devez montrer que vous pouvez vivre au Canada en arrivant. Cet argent reste à vous.</p></div>' + tb(('', 'Seul', 'Couple', 'Famille de 4'), [('Entrée express', FE), ('Québec, barème 2026', FQ)], fr)
      + note("Le barème du Québec augmente de 3,15 % en 2027. Pour Entrée express, cette preuve n'est pas demandée aux candidats de l'Expérience canadienne, ni à ceux qui peuvent déjà travailler au Canada et ont une offre d'emploi valide.")),
    ('Études et visite : combien prévoir ?', info([
      ("Étudiant seul, hors Québec", f"{fr(HST + ST + B1)} au départ : {fr(HST)} d'honoraires, {fr(ST)} de permis et {fr(B1)} de biométrie. Il faut aussi prouver {fr(23448)} pour vivre un an, en plus des droits de scolarité."),
      ('Étudiant seul, au Québec', f"{fr(HST + ST + B1 + CAQ)} au départ, avec le CAQ à {fr(CAQ)}. L'argent à prouver était de {fr(24617)} en 2026 et augmente de 3,15 % en 2027."),
      ('Visiteur seul', f"{fr(HVI + VI + B1)} au départ : {fr(HVI)} d'honoraires, {fr(VI)} de visa et {fr(B1)} de biométrie.")])),
    ('Quand allez-vous payer ?', cal([
      ('Avant le dépôt', 'Tests et diplômes', "Le test de langue et l'évaluation des diplômes viennent en premier. Créer un profil Entrée express est gratuit."),
      ('Au dépôt', 'Frais du gouvernement et biométrie', 'Ils se paient en ligne quand vous envoyez la demande.'),
      ('Pendant le traitement', 'Examen médical et pièces', "Certaines pièces sont demandées au dépôt, d'autres en cours de route. Gardez une petite réserve."),
      ('Avant la réponse finale', 'Droit de résidence permanente', f"Il est de {fr(600)} par adulte, déjà compris dans nos totaux. Vous pouvez le payer dès le départ ou attendre qu'on vous le demande.")]))],
  faq=[("Combien coûte l'immigration au Canada en 2027 ?", "Avec Entrée express, comptez à partir de 3 825 $ pour une personne, 5 900 $ pour un couple et 7 240 $ pour un couple avec deux enfants. Ces totaux comprennent les frais du gouvernement et nos honoraires de départ, avant taxes."),
       ("Combien d'argent faut-il avoir pour Entrée express ?", "15 263 $ pour une personne, 19 001 $ pour un couple et 28 362 $ pour une famille de quatre. Cet argent doit être disponible, mais vous ne le dépensez pas pour la demande."),
       ("Peut-on emprunter l'argent à prouver ?", "Non. Pour Entrée express, l'argent ne peut pas être emprunté à une autre personne. Vous devez pouvoir l'utiliser librement pour votre installation.")]),
'en': dict(d='en/budget-calculator/', t='Cost to immigrate to Canada in 2027 | ATL Canada', ds='How much does it cost to immigrate to Canada in 2027? Free calculator and totals for one person, a couple and a family: fees, our prices, proof of funds.',
  h1='Your budget to immigrate to Canada in 2027', eb='Free tool · 2027 rates', lede='Calculate the cost of your case, then compare the totals for one person, a couple and a family. Nothing is sent or saved.',
  up=('November 24, 2026', 'December 28, 2026'),
  body=[('Express Entry: the total for your family', tb(('', 'Single', 'Couple', 'Family of 4'), [('Government fees', gov), ('Our fees, starting from', hon), ('Starting total', tot)], en, (2,))
      + bars([('One person', gov[0], hon[0]), ('Couple', gov[1], hon[1]), ('Couple with two children', gov[2], hon[2])], en, ('Government fees', 'Our fees'))
      + note('Biometrics included. Taxes on our fees, the language test, diploma assessment, medical exam and translations are extra.')),
    ('Quebec: fees for both governments', tb(('', 'Single', 'Couple', 'Family of 4'), [('Quebec fees', qc), ('Canada fees', gov), ('Total', qt)], en, (2,))
      + note(f"Skilled worker (PSTQ), Quebec rate from January 1, 2027. The first payment is for the {a_('/en/csq-quebec-selection-certificate/', 'CSQ')}, the second for permanent residence. Our fees are set in writing after the consultation.")),
    ('Proof of funds is not an expense', '<div class="prose"><p>For some programs, you must show that you can support yourself when you arrive in Canada. This money remains yours.</p></div>' + tb(('', 'Single', 'Couple', 'Family of 4'), [('Express Entry', FE), ('Quebec, 2026 scale', FQ)], en)
      + note('The Quebec scale goes up by 3.15% in 2027. For Express Entry, this proof is not required from Canadian Experience Class candidates, or from people who can already work in Canada and have a valid job offer.')),
    ('Studying or visiting: how much to plan?', info([
      ('One student, outside Quebec', f'{en(HST + ST + B1)} to start: {en(HST)} for our fees, {en(ST)} for the permit and {en(B1)} for biometrics. You must also prove {en(23448)} to live for one year, on top of tuition.'),
      ('One student, in Quebec', f'{en(HST + ST + B1 + CAQ)} to start, including the CAQ at {en(CAQ)}. The proof of funds was {en(24617)} in 2026 and goes up by 3.15% in 2027.'),
      ('One visitor', f'{en(HVI + VI + B1)} to start: {en(HVI)} for our fees, {en(VI)} for the visa and {en(B1)} for biometrics.')])),
    ('When will you pay?', cal([
      ('Before applying', 'Tests and diplomas', 'The language test and diploma assessment come first. Creating an Express Entry profile is free.'),
      ('When you apply', 'Government fees and biometrics', 'They are paid online when you submit the application.'),
      ('During processing', 'Medical exam and documents', 'Some documents are required when you apply, others along the way. Keep a small reserve.'),
      ('Before the final answer', 'Right of permanent residence fee', f'It is {en(600)} per adult, already included in our totals. You can pay it at the start or wait until you are asked.')]))],
  faq=[('How much does it cost to immigrate to Canada in 2027?', 'With Express Entry, plan from $3,825 for one person, $5,900 for a couple and $7,240 for a couple with two children. These totals include government fees and our starting fees, before taxes.'),
       ('How much money do I need for Express Entry?', '$15,263 for one person, $19,001 for a couple and $28,362 for a family of four. This money must be available, but you do not spend it on the application.'),
       ('Can I borrow the money for proof of funds?', 'No. For Express Entry, the money cannot be borrowed from another person. You must be free to use it to settle in Canada.')]),
'ar': dict(d='ar/budget-calculator/', t='تكلفة الهجرة إلى كندا 2027 وحاسبة الميزانية | ATL Canada', ds='كم تكلف الهجرة إلى كندا في 2027؟ حاسبة مجانية والمجموع لشخص واحد أو لزوجين أو لعائلة: الرسوم والأتعاب والمال الذي يجب إثباته.',
  h1='ميزانية الهجرة إلى كندا في 2027', eb='أداة مجانية · تعرفة 2027', lede='احسب تكلفة ملفك، ثم قارن المجموع لشخص واحد أو لزوجين أو لعائلة. لا يُرسَل شيء ولا يُحفَظ.',
  up=('24 نوفمبر 2026', '28 ديسمبر 2026'),
  body=[('الدخول السريع: المجموع حسب عائلتك', tb(('', 'فرد', 'زوجان', 'عائلة من 4'), [('رسوم الحكومة', gov), ('أتعابنا الابتدائية', hon), ('المجموع الأولي', tot)], fr, (2,))
      + bars([('شخص واحد', gov[0], hon[0]), ('زوجان', gov[1], hon[1]), ('زوجان وطفلان', gov[2], hon[2])], fr, ('رسوم الحكومة', 'أتعابنا'))
      + note('تشمل البيانات البيومترية. وتُضاف الضرائب على الأتعاب واختبار اللغة وتقييم الشهادات والفحص الطبي والترجمة.')),
    ('كيبيك: رسوم الحكومتين', tb(('', 'فرد', 'زوجان', 'عائلة من 4'), [('رسوم كيبيك', qc), ('رسوم كندا', gov), ('المجموع', qt)], fr, (2,))
      + note(f"العامل المؤهل (PSTQ)، تعرفة كيبيك ابتداءً من 1 يناير 2027. الدفعة الأولى للحصول على {a_('/ar/csq-quebec-selection-certificate/', 'شهادة CSQ')}، والثانية لطلب الإقامة الدائمة. وتُحدَّد أتعابنا كتابةً بعد الاستشارة.")),
    ('المال الذي تثبته ليس مصروفًا', '<div class="prose"><p>في بعض البرامج، يجب أن تُظهر أنك قادر على العيش في كندا عند وصولك. يبقى هذا المال ملكًا لك.</p></div>' + tb(('', 'فرد', 'زوجان', 'عائلة من 4'), [('الدخول السريع', FE), ('كيبيك، جدول 2026', FQ)], fr)
      + note('يرتفع جدول كيبيك بنسبة <bdi dir="ltr">3,15 %</bdi> في 2027. وفي الدخول السريع، لا يُطلب هذا الإثبات من مرشحي فئة الخبرة الكندية، ولا ممن يحق لهم العمل في كندا ولديهم عرض عمل صالح.')),
    ('الدراسة والزيارة: كم تجهّز؟', info([
      ('طالب واحد خارج كيبيك', f'{fr(HST + ST + B1)} في البداية: {fr(HST)} للأتعاب و{fr(ST)} للتصريح و{fr(B1)} للبيانات البيومترية. ويجب أيضًا إثبات {fr(23448)} لمصاريف العيش لسنة، إضافةً إلى رسوم الدراسة.'),
      ('طالب واحد في كيبيك', f'{fr(HST + ST + B1 + CAQ)} في البداية، مع شهادة CAQ بمبلغ {fr(CAQ)}. وكان المال المطلوب إثباته {fr(24617)} في 2026، ويرتفع بنسبة <bdi dir="ltr">3,15 %</bdi> في 2027.'),
      ('زائر واحد', f'{fr(HVI + VI + B1)} في البداية: {fr(HVI)} للأتعاب و{fr(VI)} للتأشيرة و{fr(B1)} للبيانات البيومترية.')])),
    ('متى تدفع؟', cal([
      ('قبل التقديم', 'الاختبارات والشهادات', 'يأتي اختبار اللغة وتقييم الشهادات أولًا. وإنشاء ملف في الدخول السريع مجاني.'),
      ('عند التقديم', 'رسوم الحكومة والبيانات البيومترية', 'تُدفع عبر الإنترنت عند إرسال الطلب.'),
      ('أثناء معالجة الطلب', 'الفحص الطبي والوثائق', 'تُطلب بعض الوثائق عند التقديم وأخرى لاحقًا. احتفظ بمبلغ احتياطي.'),
      ('قبل الجواب النهائي', 'رسم حق الإقامة الدائمة', f'يبلغ {fr(600)} لكل بالغ، وهو محسوب في مجموعنا. يمكنك دفعه من البداية أو انتظار طلبه منك.')]))],
  faq=[('كم تكلف الهجرة إلى كندا في 2027؟', f'مع الدخول السريع، ابتداءً من {fr(3825)} لشخص واحد و{fr(5900)} لزوجين و{fr(7240)} لزوجين وطفلين. يشمل المجموع رسوم الحكومة وأتعابنا الابتدائية، قبل الضرائب.'),
       ('كم من المال يلزم للدخول السريع؟', f'{fr(15263)} لشخص واحد و{fr(19001)} لزوجين و{fr(28362)} لعائلة من أربعة أفراد. يجب أن يكون هذا المال متوفرًا، لكنك لا تنفقه على الطلب.'),
       ('هل يمكن اقتراض المال المطلوب إثباته؟', 'لا. في الدخول السريع، لا يمكن اقتراض هذا المال من شخص آخر. ويجب أن تستطيع استعماله بحرية للاستقرار في كندا.')])}
c = 0
for l, x in X.items():
    p = R + x['d'] + 'index.html'; s = o = open(p, encoding='utf-8').read()
    s = re.sub(r'<!-- BUDX -->.*?<!-- /BUDX -->\n?', '', s, flags=re.S); s = re.sub(r'<!-- BUDQ -->.*?<!-- /BUDQ -->', '', s, flags=re.S)
    ot = re.search(r'<title>(.*?)</title>', s)[1]; od = re.search(r'<meta name="description" content="(.*?)"', s)[1]
    for a, b in ((ot, x['t']), (od, x['ds'])): s = s.replace(f'content="{a}"', f'content="{html.escape(b)}"').replace(f'<title>{a}</title>', f'<title>{html.escape(b)}</title>')
    s = re.sub(r'<h1>.*?</h1>', f"<h1>{x['h1']}</h1>", s, count=1); s = re.sub(r'<p class="eyebrow">.*?</p>', f'<p class="eyebrow">{x["eb"]}</p>', s, count=1); s = re.sub(r'<p class="lede">.*?</p>', f'<p class="lede">{x["lede"]}</p>', s, count=1)
    def ld(m):
        try: j = json.loads(m[1])
        except ValueError: return m[0]
        for n in j.get('@graph', [j]):
            if n.get('@type') in ('WebPage', 'WebApplication') and 'budget' in n.get('url', ''): n['dateModified'] = '2026-12-28'; n['description'] = x['ds']; n['name'] = x['t'] if n['@type'] == 'WebPage' else n['name']
            if n.get('@type') == 'FAQPage':
                qs = [q for q, _ in x['faq']]; n['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a)}} for q, a in x['faq']] + [e for e in n['mainEntity'] if e['name'] not in qs]
        return 'ld+json">' + json.dumps(j, ensure_ascii=False) + '</script>'
    s = re.sub(r'ld\+json">(.*?)</script>', ld, s, flags=re.S)
    k = s.index('</section>', s.index('id="budget-app"')) + len('</section>'); k += s[k:k + 1] == '\n'
    s = s[:k] + '<!-- BUDX -->' + ''.join(sec((i + 1) % 2, t, b) for i, (t, b) in enumerate(x['body'])) + '<!-- /BUDX -->\n' + s[k:]
    s = s.replace('<details class="faq-item" open>', '<details class="faq-item">')
    s = s.replace('<div class="faq-list">', '<div class="faq-list"><!-- BUDQ -->' + ''.join(f'<details class="faq-item"{" open" if k == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for k, (q, a) in enumerate(x['faq'])) + '<!-- /BUDQ -->', 1)
    s = s.replace(*x['up'])
    if s != o: open(p, 'w', encoding='utf-8').write(s); c += 1
print('budget_page :', c, 'fichiers')
