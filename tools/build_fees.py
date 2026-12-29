#!/usr/bin/env python3
"""« Nos honoraires » (FR/EN/AR), aux adresses existantes. Gabarit : build_study.gen. Idempotent.
SOURCE UNIQUE DES HONORAIRES : le dictionnaire H ci-dessous. Tout le site relit ensuite la page française (build_choose.P, price_faq, budget_page, etc.). Après un changement : lancer build_news.py DEUX fois.
Contraintes pour ces lecteurs : 13 lignes dans cet ordre, libellés français inchangés et sans balise, honoraires dans la première case class="num".
Frais du gouvernement lus sur la page Frais officiels (28 lignes). Prolongation : 155 $ (permis lié) ou 255 $ (permis ouvert ou postdiplôme), biométrie déjà donnée en général."""
import re, html, json
from build_study import R, SITE, info, a_, gen
from build_process import prose
H = [50, 900, 650, 2500, 450, 800, 2150, 3000, 2200, 2500, 500, 600, 400]
DUO = 300  # super visa : rabais pour le 2e parent
H += [3500, 2 * H[5] - DUO, 2100]  # lignes 13 à 15, ajoutées le 29 déc. 2026 : permis avec EIMT, super visa pour deux parents, province avec Entrée express
ORD = [0, 1, 2, 3, 13, 4, 5, 14, 6, 7, 15, 8, 9, 10, 11, 12]  # ordre d'affichage ; les lignes 13 et plus portent class="num x" et ne sont pas relues par numéro
G = [float(re.sub(r'[^\d.]', '', html.unescape(x).replace(',', '.'))) for x in re.findall(r'<tr><td>[^<]*</td><td class="num">([^<]*)</td>', open(R + 'frais-officiels-immigration-canada/index.html', encoding='utf-8').read())]
if len(G) != 28: raise SystemExit(f'build_fees.py : tableau des frais officiels changé ({len(G)} lignes)')
VI, ST, WP, OP, BI, PR, KID, SP, CARD, CIT = (int(G[i]) for i in (0, 5, 6, 7, 10, 12, 17, 19, 22, 24))
GV = [None, ST + BI, (WP, WP + OP), WP + BI, VI + BI, VI + BI, PR + BI, PR + BI, SP + BI, 'p', CIT, CARD, (KID, PR), WP + BI, 2 * (VI + BI), PR + BI]
N = '\u00a0'
def mon(l):
    n = lambda v: f'{v:,}' if l == 'en' else f'{v:,}'.replace(',', N)
    one = lambda v: '$' + n(v) if l == 'en' else n(v) + N + '$'
    def f(v):
        t = one(v) if not isinstance(v, tuple) else (f'{one(v[0])}–{one(v[1])}' if l == 'en' else f'{n(v[0])}{N}{"à" if l == "fr" else "–"}{N}{one(v[1])}')
        return f'<bdi dir="ltr">{t}</bdi>' if l == 'ar' else t
    return f
fr, en, ar = mon('fr'), mon('en'), mon('ar')
CUT = {0: 0, 1: 1, 4: 2, 6: 3, 8: 4, 10: 5, 12: 6}  # ligne où commence chaque groupe
def grid(l, th, groups, labels, pause):
    m = mon(l); out = ''
    for i in ORD:
        t, h, g = labels[i], H[i], GV[i]
        if i in CUT: out += f'<tr class="g"><th colspan="4" scope="rowgroup">{groups[CUT[i]]}</th></tr>'
        tot = pause if g == 'p' else m(h) if g is None else m((h + g[0], h + g[1])) if isinstance(g, tuple) else m(h + g)
        out += f'<tr><td>{t}</td><td class="{"num" if i < 13 else "num x"}">{m(h)}</td><td class="gv">{"–" if g in (None, "p") else m(g)}</td><td class="tt">{tot}</td></tr>'
    v = ';'.join(f"--{k}:'{x}'" for k, x in zip('abc', th[1:]))
    return f'<link rel="stylesheet" href="/assets/fees.css"><div class="tbl-wrap"><table class="tbl fg" style="{v}"><thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in th) + f'</tr></thead><tbody>{out}</tbody></table></div>'
def bars(l, names, leg):
    m = mon(l); rows = [(nm, H[i], GV[i]) for nm, i in zip(names, (1, 4, 6, 8, 10))]; top = max(a + b for _, a, b in rows); C = ('#DF2029', '#14213D')
    return '<div class="fb-k">' + ''.join(f'<span><i style="background:{c}"></i>{t}</span>' for c, t in zip(C, leg)) + '</div><div class="fb">' + ''.join(f'<div><div class="fb-h"><span>{t}</span><strong>{m(a + b)}</strong></div><div class="fb-b" style="width:{100 * (a + b) / top:.1f}%"><i style="background:{C[0]};width:{100 * a / (a + b):.1f}%"></i><i style="background:{C[1]};flex:1"></i></div></div>' for t, a, b in rows) + '</div>'
n_ = lambda *p: '<div style="margin-top:18px">' + prose(*p) + '</div>'
LFR = ['Consultation initiale (30 min), déduite du prix si vous retenez nos services', "Permis d'études", 'Permis de travail : prolongation ou permis postdiplôme', "Permis de travail exempté d'EIMT", 'Visa de visiteur', 'Super visa (par demandeur)', 'Entrée express : profil et demande de résidence permanente', 'Candidats des provinces, hors Entrée express', "Parrainage d'un époux ou conjoint", 'Parrainage de parents ou de grands-parents (programme en pause)', 'Citoyenneté canadienne', 'Renouvellement de la carte de résident permanent', 'Membre de la famille en plus dans une demande de résidence permanente', 'Permis de travail avec EIMT', 'Super visa, deux parents', 'Candidats des provinces, avec Entrée express']
LEN = ['Initial consultation (30 min), deducted from the price if you hire us', 'Study permit', 'Work permit: extension or post-graduation work permit', 'LMIA-exempt work permit', 'Visitor visa', 'Super visa (per applicant)', 'Express Entry: profile and permanent residence application', 'Provincial nominee, outside Express Entry', 'Sponsorship of a spouse or partner', 'Sponsorship of parents or grandparents (program paused)', 'Canadian citizenship', 'Permanent resident card renewal', 'Extra family member in a permanent residence application', 'Work permit with an LMIA', 'Super visa, two parents', 'Provincial nominee, with Express Entry']
LAR = ['استشارة أولية (30 دقيقة)، تُخصم من السعر إذا كلّفتنا بملفك', 'تصريح الدراسة', 'تصريح العمل: التمديد أو تصريح ما بعد التخرج', 'تصريح عمل معفى من دراسة تأثير سوق العمل (LMIA)', 'تأشيرة الزيارة', 'التأشيرة الفائقة (لكل مقدِّم طلب)', 'الدخول السريع: الملف وطلب الإقامة الدائمة', 'برامج المقاطعات خارج الدخول السريع', 'كفالة الزوج أو الزوجة', 'كفالة الوالدين أو الأجداد (البرنامج متوقف مؤقتًا)', 'الجنسية الكندية', 'تجديد بطاقة الإقامة الدائمة', 'فرد إضافي من العائلة في طلب الإقامة الدائمة', 'تصريح عمل مع دراسة تأثير سوق العمل (LMIA)', 'التأشيرة الفائقة، الوالدان معًا', 'برامج المقاطعات مع الدخول السريع']
X = {
'fr': dict(home=('/', 'Accueil'), crumb='Honoraires', title='Honoraires 2027 : prix par projet, frais compris | ATL Canada',
  desc="Combien coûte votre projet au Canada ? Nos prix de départ, les frais du gouvernement et le total : études, travail, visite, résidence, famille.",
  eb='Prix clairs · Clients du monde entier', h1='Nos honoraires : combien coûte votre projet ?', lede='Pour chaque projet, notre prix de départ, les frais du gouvernement et le total. Votre prix final est écrit avant tout paiement.',
  wa=('Poser ma question sur WhatsApp', "Bonjour ATL Canada, j'ai une question sur vos honoraires. Mon projet : "), rdv=('/rendez-vous/', 'Prendre rendez-vous'),
  body=[('Les prix par projet', grid('fr', ('Service', 'Honoraires, dès', 'Gouvernement', 'Total, dès'), ('Pour commencer', 'Étudier ou travailler', 'Visiter le Canada', 'S\'installer pour de bon', 'Réunir sa famille', 'Déjà résident permanent', 'Votre famille vous accompagne'), LFR, 'En pause')
      + n_('En dollars canadiens, pour une personne, taxes en sus sur nos honoraires. Les frais du gouvernement comprennent la biométrie quand elle est habituellement demandée. Pour les candidats des provinces, les frais de la province s\'ajoutent.', f'Super visa : si vos deux parents demandent ensemble, le deuxième paie {fr(DUO)} de moins. Pour un permis avec EIMT, les frais de l\'EIMT sont payés par l\'employeur, jamais par le travailleur.')),
   ('Où va votre argent ?', bars('fr', ('Permis d\'études', 'Visa de visiteur', 'Entrée express', 'Parrainage d\'un conjoint', 'Citoyenneté'), ('Nos honoraires', 'Frais du gouvernement')) + n_('Les frais du gouvernement se paient directement aux autorités. Voir ' + a_('/frais-officiels-immigration-canada/', 'tous les frais officiels') + ' ou ' + a_('/budget-immigration-canada/', 'calculer le budget de votre famille') + '.')),
   ('Ce qui est compris', info([('Votre liste de documents', 'Une liste faite pour votre dossier, pas une liste générale.'), ('La vérification', 'Nous contrôlons chaque pièce et remplissons la demande.'), ('Le dépôt', 'Nous déposons la demande et vous remettons la preuve d\'envoi.'), ('Le suivi', 'Nous suivons le dossier, préparons les réponses et vous expliquons la décision.')])),
   ('Ce qui s\'ajoute', info([('Les taxes', 'Les taxes applicables, sur nos honoraires seulement.'), ('Les tests et les diplômes', 'Le test de langue et l\'évaluation des diplômes, selon le programme.'), ('Les pièces', 'Les traductions, les certificats de police et l\'examen médical, s\'ils sont demandés.'), ('Le Québec', 'Le CAQ ou les frais de sélection, si votre projet est au Québec. Voir ' + a_('/immigration-quebec-canada/', 'les montants') + '.')])),
   ('Comment votre prix final est fixé', info([('Le prix de départ', 'Il correspond à un dossier simple.'), ('Ce qui peut l\'augmenter', 'Un refus antérieur, une situation particulière ou beaucoup de pièces à traiter.'), ('Un devis avant de commencer', 'Vous le recevez par écrit après la consultation, et vous décidez librement.'), ('Une entente signée', 'Elle indique les services, le prix, les taxes et les conditions de remboursement.')])),
   ('Comment payer', info([('Au Maroc', 'Par virement instantané, depuis votre banque.'), ('Au Canada', 'Par virement Interac.'), ('Dans un autre pays', 'Nous choisissons avec vous le moyen le plus simple.'), ('Les frais du gouvernement', 'En ligne, par carte, sur le site officiel. Vous gardez le reçu.')]) + n_('Aucun résultat n\'est garanti : la décision appartient aux autorités.'))],
  fh='Questions fréquentes', faq=[('Pourquoi « à partir de » ?', 'Chaque dossier est différent. Le prix de départ vise un dossier simple. Le prix final est fixé après la consultation et écrit dans l\'entente.'),
   ('Les frais du gouvernement sont-ils inclus ?', 'Non, pas dans nos honoraires. Le tableau les affiche à côté, avec le total. Vous les payez directement aux autorités.'),
   ('Que se passe-t-il si ma demande est refusée ?', 'Les honoraires rémunèrent notre travail, pas le résultat, que personne ne peut garantir. Les conditions précises figurent dans l\'entente de services.'),
   ('La consultation initiale est-elle déduite ?', f'Oui. Si vous nous confiez votre dossier, les {fr(H[0])} de la consultation sont déduits de son prix.'),
   ('Les taxes sont-elles incluses ?', 'Non. Les taxes applicables s\'ajoutent à nos honoraires, mais pas aux frais du gouvernement.'),
   ('Puis-je avoir un prix exact avant la consultation ?', 'Le prix de départ donne l\'ordre de grandeur. Le prix exact dépend de votre situation, et nous vous le remettons par écrit après la consultation.'),
   ('Puis-je payer en plusieurs versements ?', 'Les modalités de paiement sont écrites dans l\'entente de services. Parlez-en avec nous pendant la consultation.')],
  rel=[('/deroulement-dossier-immigration/', 'Déroulement d\'un dossier'), ('/consultant-immigration-canada/', 'Choisir un consultant'), ('/documents-a-preparer-immigration-canada/', 'Documents à préparer')], upd='Dernière mise à jour : 29 décembre 2026.'),
'en': dict(home=('/en/', 'Home'), crumb='Fees', title='Our fees 2027: price per project, total cost | ATL Canada',
  desc='How much will your project in Canada cost? Our starting prices, the government fees and the total: study, work, visit, residence, family.',
  eb='Clear prices · Clients worldwide', h1='Our fees: how much will your project cost?', lede='For each project, our starting price, the government fees and the total. Your final price is in writing before any payment.',
  wa=('Ask my question on WhatsApp', 'Hello ATL Canada, I have a question about your fees. My plans: '), rdv=('/en/book-consultation/', 'Book a consultation'),
  body=[('Prices by project', grid('en', ('Service', 'Our fee, from', 'Government', 'Total, from'), ('To get started', 'Study or work', 'Visit Canada', 'Settle for good', 'Reunite your family', 'Already a permanent resident', 'Your family comes with you'), LEN, 'Paused')
      + n_('In Canadian dollars, for one person, plus taxes on our fees. Government fees include biometrics where they are usually required. For provincial nominees, the province\'s own fees are extra.', f'Super visa: if both your parents apply together, the second pays {en(DUO)} less. For a permit with an LMIA, the employer pays the LMIA fee, never the worker.')),
   ('Where does your money go?', bars('en', ('Study permit', 'Visitor visa', 'Express Entry', 'Sponsoring a spouse', 'Citizenship'), ('Our fees', 'Government fees')) + n_('Government fees are paid directly to the authorities. See ' + a_('/en/official-fees/', 'all official fees') + ' or ' + a_('/en/budget-calculator/', 'calculate your family\'s budget') + '.')),
   ('What is included', info([('Your document list', 'A list made for your case, not a general one.'), ('The checks', 'We review every document and complete the application.'), ('The filing', 'We submit the application and give you proof of submission.'), ('The follow-up', 'We follow the case, prepare the replies and explain the decision to you.')])),
   ('What is extra', info([('Taxes', 'Applicable taxes, on our fees only.'), ('Tests and diplomas', 'The language test and the credential assessment, depending on the program.'), ('Documents', 'Translations, police certificates and the medical exam, if they are required.'), ('Quebec', 'The CAQ or selection fees, if your project is in Quebec. See ' + a_('/en/immigrate-to-quebec/', 'the amounts') + '.')])),
   ('How your final price is set', info([('The starting price', 'It is for a simple case.'), ('What can raise it', 'A previous refusal, a special situation or many documents to process.'), ('A quote before we start', 'You receive it in writing after the consultation, and you decide freely.'), ('A signed agreement', 'It sets out the services, the price, the taxes and the refund terms.')])),
   ('How to pay', info([('In Morocco', 'By instant transfer from your bank.'), ('In Canada', 'By Interac e-Transfer.'), ('In another country', 'We choose the simplest method with you.'), ('Government fees', 'Online, by card, on the official website. You keep the receipt.')]) + n_('No result is guaranteed: the decision belongs to the authorities.'))],
  fh='Frequently asked questions', faq=[('Why “from” prices?', 'Every case is different. The starting price is for a simple case. The final price is set after the consultation and written in the agreement.'),
   ('Are government fees included?', 'Not in our fees. The table shows them alongside, with the total. You pay them directly to the authorities.'),
   ('What happens if my application is refused?', 'Our fees pay for our work, not for the result, which nobody can guarantee. The exact terms are in the service agreement.'),
   ('Is the initial consultation deducted?', f'Yes. If you entrust us with your case, the {en(H[0])} consultation is deducted from its price.'),
   ('Are taxes included?', 'No. Applicable taxes are added to our fees, but not to government fees.'),
   ('Can I get an exact price before the consultation?', 'The starting price gives you the order of magnitude. The exact price depends on your situation, and we give it to you in writing after the consultation.'),
   ('Can I pay in several instalments?', 'Payment terms are written in the service agreement. Talk to us about it during the consultation.')],
  rel=[('/en/case-process/', 'How a case works'), ('/en/canadian-immigration-consultant/', 'Choosing a consultant'), ('/en/documents-checklist/', 'Documents to prepare')], upd='Last updated: December 29, 2026.'),
'ar': dict(home=('/ar/', 'الرئيسية'), crumb='الأتعاب', title='أتعابنا 2027: السعر حسب المشروع والمجموع | ATL Canada',
  desc='كم يكلّف مشروعك في كندا؟ أسعارنا الابتدائية والرسوم الحكومية والمجموع: الدراسة والعمل والزيارة والإقامة والعائلة.',
  eb='أسعار واضحة · زبناء من كل أنحاء العالم', h1='أتعابنا: كم يكلّف مشروعك؟', lede='لكل مشروع: سعرنا الابتدائي والرسوم الحكومية والمجموع. ونكتب لك السعر النهائي قبل أي دفع.',
  wa=('اطرح سؤالك عبر واتساب', 'مرحبا ATL Canada، لدي سؤال حول أتعابكم. مشروعي: '), rdv=('/ar/book-consultation/', 'احجز موعدًا'),
  body=[('الأسعار حسب المشروع', grid('ar', ('الخدمة', 'أتعابنا، من', 'رسوم الحكومة', 'المجموع، من'), ('للبداية', 'الدراسة أو العمل', 'زيارة كندا', 'الاستقرار نهائيًا', 'لمّ شمل العائلة', 'أنت مقيم دائم', 'عائلتك ترافقك'), LAR, 'متوقف')
      + n_('المبالغ بالدولار الكندي لشخص واحد، وتُضاف الضرائب إلى أتعابنا. وتشمل رسوم الحكومة البصمات عندما تُطلب عادةً. وبالنسبة إلى مرشحي المقاطعات، تُضاف رسوم المقاطعة.', f'التأشيرة الفائقة: إذا قدّم والداك الطلب معًا، يدفع الثاني {ar(DUO)} أقل. وفي التصريح مع LMIA، يدفع صاحب العمل رسوم LMIA، لا العامل.')),
   ('أين يذهب مالك؟', bars('ar', ('تصريح الدراسة', 'تأشيرة الزيارة', 'الدخول السريع', 'كفالة الزوج أو الزوجة', 'الجنسية'), ('أتعابنا', 'رسوم الحكومة')) + n_('تُدفع رسوم الحكومة مباشرة إلى السلطات. اطّلع على ' + a_('/ar/official-fees/', 'كل الرسوم الرسمية') + ' أو ' + a_('/ar/budget-calculator/', 'احسب ميزانية عائلتك') + '.')),
   ('ما الذي تشمله الأتعاب', info([('قائمة وثائقك', 'قائمة خاصة بملفك، وليست قائمة عامة.'), ('التدقيق', 'نراجع كل وثيقة ونملأ الطلب.'), ('الإيداع', 'نودع الطلب ونسلّمك إثبات الإرسال.'), ('المتابعة', 'نتابع الملف ونُعدّ الردود ونشرح لك القرار.')])),
   ('ما الذي يُضاف', info([('الضرائب', 'الضرائب المطبّقة، على أتعابنا فقط.'), ('الاختبارات والشهادات', 'اختبار اللغة وتقييم الشهادات، حسب البرنامج.'), ('الوثائق', 'الترجمة وشهادات الشرطة والفحص الطبي، إذا كانت مطلوبة.'), ('كيبيك', 'شهادة CAQ أو رسوم الاختيار، إذا كان مشروعك في كيبيك. اطّلع على ' + a_('/ar/immigrate-to-quebec/', 'المبالغ') + '.')])),
   ('كيف يُحدَّد سعرك النهائي', info([('السعر الابتدائي', 'يخص ملفًا بسيطًا.'), ('ما قد يرفعه', 'رفض سابق، أو وضع خاص، أو وثائق كثيرة.'), ('عرض سعر قبل البدء', 'تتسلّمه كتابةً بعد الاستشارة، ثم تقرر بكل حرية.'), ('عقد موقَّع', 'يحدد الخدمات والسعر والضرائب وشروط الاسترداد.')])),
   ('كيف تدفع', info([('في المغرب', 'بتحويل فوري من بنكك.'), ('في كندا', 'بتحويل Interac.'), ('في بلد آخر', 'نختار معك أبسط وسيلة.'), ('رسوم الحكومة', 'عبر الإنترنت بالبطاقة على الموقع الرسمي، وتحتفظ بالإيصال.')]) + n_('لا نتيجة مضمونة: القرار يعود إلى السلطات.'))],
  fh='أسئلة شائعة', faq=[('لماذا «ابتداءً من»؟', 'لكل ملف خصوصيته. السعر الابتدائي يخص ملفًا بسيطًا، ويُحدَّد السعر النهائي بعد الاستشارة ويُكتب في العقد.'),
   ('هل الرسوم الحكومية مشمولة؟', 'لا، ليست ضمن أتعابنا. يعرضها الجدول بجانبها مع المجموع، وتدفعها مباشرة إلى السلطات.'),
   ('ماذا لو رُفض طلبي؟', 'الأتعاب مقابل عملنا لا مقابل النتيجة التي لا يضمنها أحد. وتفاصيل الشروط مكتوبة في عقد الخدمات.'),
   ('هل تُخصم الاستشارة الأولية؟', f'نعم. إذا كلّفتنا بملفك، يُخصم ثمن الاستشارة، وهو {ar(H[0])}، من سعره.'),
   ('هل الضرائب مشمولة؟', 'لا. تُضاف الضرائب المطبّقة إلى أتعابنا، لا إلى رسوم الحكومة.'),
   ('هل يمكنني معرفة السعر الدقيق قبل الاستشارة؟', 'يعطيك السعر الابتدائي فكرة عن التكلفة. أما السعر الدقيق فيتوقف على وضعك، ونسلّمه لك كتابةً بعد الاستشارة.'),
   ('هل يمكنني الدفع على دفعات؟', 'طريقة الدفع مكتوبة في عقد الخدمات. تحدّث معنا عنها في الاستشارة.')],
  rel=[('/ar/case-process/', 'سير الملف'), ('/ar/immigration-consultant-canada/', 'اختيار مستشار'), ('/ar/documents-checklist/', 'الوثائق المطلوبة')], upd='آخر تحديث: 29 ديسمبر 2026.')}
DST = {'fr': 'honoraires/', 'en': 'en/fees/', 'ar': 'ar/fees/'}
if __name__ == '__main__':
    gen(X, DST, '2026-12-29')
    for l, L in (('fr', LFR), ('en', LEN), ('ar', LAR)):  # prix de départ lisibles par les moteurs et les IA (parents : en pause, donc absents)
        f = R + DST[l] + 'index.html'; s = open(f, encoding='utf-8').read(); m = re.search(r'(ld\+json">)(.*?)(</script>)', s, re.S); g = json.loads(m.group(2))
        g['@graph'].append({'@type': 'OfferCatalog', '@id': SITE + '/' + DST[l] + '#prix', 'name': X[l]['h1'], 'inLanguage': l, 'itemListElement': [
            {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': t, 'provider': {'@id': SITE + '/#organization'}}, 'priceSpecification': {'@type': 'PriceSpecification', 'minPrice': h, 'priceCurrency': 'CAD', 'valueAddedTaxIncluded': False}} for i, (t, h) in enumerate(zip(L, H)) if i != 9]})
        s = s[:m.start(2)] + json.dumps(g, ensure_ascii=False) + s[m.end(2):]; open(f, 'w', encoding='utf-8').write(s)
    print('build_fees : 3 pages')
