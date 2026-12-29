#!/usr/bin/env python3
"""« Frais officiels » (FR/EN/AR), aux adresses existantes. Gabarit : build_study.gen. Idempotent.
SOURCE UNIQUE DES FRAIS D'IRCC : F ci-dessous (28 montants, ordre fixe, lus ensuite par price_pages, price_faq et build_fees dans les cases class="num"). Les autres lignes portent class="num x" et ne sont pas lues.
Vérifié le 28 déc. 2026 sur la liste complète d'IRCC (fees.asp) et la page des changements : aucun changement annoncé pour 2027. Dates habituelles : 31 mars (citoyenneté), 30 avril tous les deux ans (résidence permanente, prochaine en 2028), 1er décembre (statut, retour, EIC).
Après un changement : corriger F ou les constantes, les textes, seo_meta.json et les contrôles de price_pages.py, puis lancer build_news.py DEUX fois."""
import html, re
from build_study import info, a_, gen
from build_process import prose
F = [100, 500, 100, 250.5, 7, 150, 155, 100, 230, 187.75, 85, 170, 1590, 990, 2495, 1895, 1590, 270, 600, 1260, 660, 180, 50, 50, 653, 100, 75, 501]
RE, DOC, CR, CG = (250.5, 400.5, 405.5), 30, 250.5, 1252
def m(v, l):
    n = f'{v:,.2f}' if v != int(v) else f'{int(v):,}'
    if l == 'en': return '$' + n
    n = n.replace(',', '\u00a0').replace('.', ',') + '\u00a0$'
    return f'<bdi dir="ltr">{n}</bdi>' if l == 'ar' else n
def full(l, th, groups):  # groupe : (titre, [libellé d'une ligne lue | (libellé, montant) d'une ligne ajoutée])
    k = 0; out = ''
    for t, rows in groups:
        out += f'<tr class="g"><th colspan="2" scope="rowgroup">{t}</th></tr>'
        for r in rows:
            if isinstance(r, tuple): out += f'<tr><td>{r[0]}</td><td class="num x">{m(r[1], l)}</td></tr>'
            else: out += f'<tr><td>{r}</td><td class="num">{m(F[k], l)}</td></tr>'; k += 1
    if k != 28: raise SystemExit(f'build_official.py : {k} lignes lues au lieu de 28 ({l})')
    return f'<div class="tbl-wrap"><table class="tbl fl"><thead><tr><th scope="col">{th[0]}</th><th scope="col">{th[1]}</th></tr></thead><tbody>{out}</tbody></table></div>'
def tot(l, th, names):
    V, S, W, O, B, B2, P, K, FA, C = F[0], F[5], F[6], F[7], F[10], F[11], F[12], F[17], F[19], F[24]
    v = [(V, B), (4 * V, B2), (S, B), (W, B), (W + O, B), (P, B), (2 * P, B2), (2 * P + 2 * K, B2), (FA, B), (C, 0)]
    s = ';'.join(f"--{k}:'{x}'" for k, x in zip('abc', th[1:]))
    return (f'<link rel="stylesheet" href="/assets/fees.css"><div class="tbl-wrap"><table class="tbl fg" style="{s}"><thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in th) + '</tr></thead><tbody>'
        + ''.join(f'<tr><td>{n}</td><td class="num x">{m(a, l)}</td><td class="gv">{m(b, l) if b else "–"}</td><td class="tt">{m(a + b, l)}</td></tr>' for n, (a, b) in zip(names, v)) + '</tbody></table></div>')
tiles = lambda l, n: '<div class="px">' + ''.join(f'<div><span>{t}</span><strong><bdi dir="ltr">{re.sub("<[^>]+>", "", m(v, l))}</bdi></strong></div>' for t, v in zip(n, (F[0], F[5], F[6], F[12]))) + '</div>'
n_ = lambda *p: '<div style="margin-top:18px">' + prose(*p) + '</div>'
def lede(l, t): return t.format(*(m(v, l) for v in (F[0], F[5], F[6], F[12], F[10])))
X = {
'fr': dict(home=('/', 'Accueil'), crumb='Frais officiels', title='Liste des frais IRCC : visa 100 $, études 150 $ | ATL Canada',
  desc="Frais IRCC à jour : visa de visiteur 100 $, permis d'études 150 $, permis de travail 155 $, résidence permanente 1 590 $, citoyenneté 653 $. Totaux par famille.",
  eb='Vérifiés le 28 décembre 2026', h1='Frais IRCC 2027 : la liste complète', lede=lede('fr', "Un visa de visiteur coûte {0}, un permis d'études {1}, un permis de travail {2} et la résidence permanente par Entrée express {3}. La biométrie s'ajoute : {4} par personne."),
  wa=('Poser ma question sur WhatsApp', "Bonjour ATL Canada, j'ai une question sur les frais officiels. Mon projet : "), rdv=('/rendez-vous/', 'Prendre rendez-vous'),
  body=[('Combien allez-vous payer au total ?', tiles('fr', ('Visa de visiteur', "Permis d'études", 'Permis de travail', 'Résidence permanente')) + tot('fr', ('Votre demande', 'Demande', 'Biométrie', 'Total'), ('Visa de visiteur, une personne', 'Visa de visiteur, famille de quatre', "Permis d'études", 'Permis de travail lié à un employeur', 'Permis de travail ouvert', 'Entrée express, une personne', 'Entrée express, couple', 'Entrée express, couple et deux enfants', "Parrainage d'un conjoint", 'Citoyenneté, un adulte'))
      + n_('Frais du gouvernement seulement, en dollars canadiens. Si vous avez donné vos empreintes dans les dix dernières années, vous ne les payez pas toujours de nouveau.')),
   ('La liste complète des frais', full('fr', ('Demande', 'Frais'), [
      ('Visiter', ['Visa de visiteur ou super visa, par personne', 'Visa de visiteur, maximum pour une famille de 5 ou plus', 'Prolonger un séjour de visiteur', 'Permis de séjour temporaire', 'Autorisation de voyage électronique (AVE)']),
      ('Étudier ou travailler', ["Permis d'études, prolongation comprise", 'Permis de travail, prolongation comprise', "Supplément pour un permis de travail ouvert", "Frais de conformité, payés par l'employeur", 'Expérience internationale Canada']),
      ('Biométrie', ['Une personne', 'Une famille de deux ou plus, au maximum']),
      ('Résidence permanente', ['Entrée express ou province, demandeur principal', 'Le même, sans le droit de résidence permanente', "Gens d'affaires, demandeur principal", 'Le même, sans le droit de résidence permanente', 'Conjoint qui accompagne', 'Enfant à charge qui accompagne', 'Droit de résidence permanente seul, par adulte']),
      ('Parrainage', ['Conjoint, parent ou grand-parent parrainé', 'Le même, sans le droit de résidence permanente', 'Enfant à charge, adopté ou orphelin']),
      ('Statut perdu au Canada', [('Rétablir le statut de visiteur', RE[0]), ("Rétablir le statut d'étudiant, avec un nouveau permis", RE[1]), ('Rétablir le statut de travailleur, avec un nouveau permis', RE[2])]),
      ('Documents et citoyenneté', ['Carte de résident permanent', 'Titre de voyage de résident permanent', 'Citoyenneté, adulte', 'Citoyenneté, moins de 18 ans', 'Certificat de citoyenneté', ]),
      ('Retour et casier judiciaire', ['Autorisation de revenir au Canada', ('Réadaptation, criminalité', CR), ('Réadaptation, grande criminalité', CG)])])
      + n_('Les montants de résidence permanente comprennent les 600 $ du droit de résidence permanente, sauf indication contraire. Le parrainage des parents et grands-parents est en pause. Pour rétablir un statut, il faut agir dans les 90 jours.')),
   ('Peut-on être remboursé ?', info([('Le traitement', 'En général, non, une fois que l\'étude du dossier a commencé, même en cas de refus.'), ('Le droit de résidence permanente', f'Oui. Les {m(F[18], "fr")} sont rendus si la demande est refusée ou retirée.'), ('Il manque un paiement', 'La demande peut vous être renvoyée sans être étudiée. Vérifiez le montant avant l\'envoi.'), ('Payer plus tard', f'Les {m(F[18], "fr")} peuvent attendre, mais il faut les payer avant de devenir résident permanent.')])),
   ('Quand les frais changent', info([('Le 31 mars', 'Le droit de citoyenneté est ajusté chaque année.'), ('Le 30 avril', 'La résidence permanente est ajustée tous les deux ans. La dernière hausse date de 2026.'), ('Le 1er décembre', 'Le rétablissement du statut, le permis de séjour temporaire et Expérience internationale Canada augmentent souvent.'), ('Et en 2027 ?', 'Aucun nouveau montant n\'est annoncé pour le moment.')])),
   ('Ce qui n\'est pas dans la liste', info([('Le Québec', 'Le CAQ et la sélection ont leurs propres tarifs. Voir ' + a_('/immigration-quebec-canada/', 'les montants du Québec') + '.'), ('Les provinces', 'Certaines demandent leurs propres frais pour une désignation.'), ('Avant le dépôt', 'Le test de langue, l\'évaluation des diplômes, les traductions et l\'examen médical.'), ('Notre travail', 'Nos honoraires sont à part. Voir ' + a_('/honoraires/', 'les prix par projet') + ', avec le total.')])),
   ('Payer sans se tromper', info([('Sur le site officiel seulement', 'L\'adresse se termine par canada.ca ou cic.gc.ca. Des sites privés imitent IRCC et facturent plus cher.'), ('Le bon montant', 'Comptez chaque membre de la famille, puis la biométrie.'), ('Le reçu', 'Téléchargez-le tout de suite : il se joint à la demande.'), ('Votre famille', 'Pour un total sur mesure, utilisez ' + a_('/budget-immigration-canada/', 'le calculateur de budget') + '.')]))],
  fh='Questions fréquentes', faq=[('Ces frais s\'ajoutent-ils à vos honoraires ?', 'Oui. Les frais du gouvernement se paient directement aux autorités. Nos honoraires rémunèrent notre travail.'),
   ('Quand ces frais changent-ils ?', 'La citoyenneté change le 31 mars, la résidence permanente le 30 avril tous les deux ans, et plusieurs autres frais le 1er décembre. La dernière hausse de la résidence permanente date du 30 avril 2026.'),
   ('Qu\'est-ce que le droit de résidence permanente ?', f'Ce sont {m(F[18], "fr")} par adulte, qui s\'ajoutent au traitement de la demande. Les enfants à charge ne les paient pas.')],
  rel=[('/honoraires/', 'Nos honoraires'), ('/budget-immigration-canada/', 'Calculer mon budget'), ('/rendez-vous/', 'Prendre rendez-vous')], upd='Dernière mise à jour : 28 décembre 2026.'),
'en': dict(home=('/en/', 'Home'), crumb='Official fees', title='IRCC fees list: visa $100, study permit $150 | ATL Canada',
  desc='Current IRCC fees: visitor visa $100, study permit $150, work permit $155, permanent residence $1,590, citizenship $653. Totals for couples and families.',
  eb='Checked on December 28, 2026', h1='IRCC fees 2027: the complete list', lede=lede('en', 'A visitor visa costs {0}, a study permit {1}, a work permit {2} and permanent residence through Express Entry {3}. Biometrics are extra: {4} per person.'),
  wa=('Ask my question on WhatsApp', 'Hello ATL Canada, I have a question about the official fees. My plans: '), rdv=('/en/book-consultation/', 'Book a consultation'),
  body=[('How much will you pay in total?', tiles('en', ('Visitor visa', 'Study permit', 'Work permit', 'Permanent residence')) + tot('en', ('Your application', 'Application', 'Biometrics', 'Total'), ('Visitor visa, one person', 'Visitor visa, family of four', 'Study permit', 'Employer-specific work permit', 'Open work permit', 'Express Entry, one person', 'Express Entry, couple', 'Express Entry, couple with two children', 'Sponsoring a spouse', 'Citizenship, one adult'))
      + n_('Government fees only, in Canadian dollars. If you gave your fingerprints in the last ten years, you do not always pay for them again.')),
   ('The complete fee list', full('en', ('Application', 'Fee'), [
      ('Visiting', ['Visitor visa or super visa, per person', 'Visitor visa, maximum for a family of 5 or more', 'Extending a visitor stay', 'Temporary resident permit', 'Electronic travel authorization (eTA)']),
      ('Studying or working', ['Study permit, extension included', 'Work permit, extension included', 'Extra for an open work permit', 'Compliance fee, paid by the employer', 'International Experience Canada']),
      ('Biometrics', ['One person', 'A family of two or more, at most']),
      ('Permanent residence', ['Express Entry or province, principal applicant', 'The same, without the right of permanent residence fee', 'Business, principal applicant', 'The same, without the right of permanent residence fee', 'Accompanying spouse', 'Accompanying dependent child', 'Right of permanent residence fee alone, per adult']),
      ('Sponsorship', ['Sponsored spouse, parent or grandparent', 'The same, without the right of permanent residence fee', 'Dependent, adopted or orphaned child']),
      ('Status lost in Canada', [('Restoring visitor status', RE[0]), ('Restoring student status, with a new permit', RE[1]), ('Restoring worker status, with a new permit', RE[2])]),
      ('Documents and citizenship', ['Permanent resident card', 'Permanent resident travel document', 'Citizenship, adult', 'Citizenship, under 18', 'Citizenship certificate']),
      ('Return and criminal record', ['Authorization to return to Canada', ('Rehabilitation, criminality', CR), ('Rehabilitation, serious criminality', CG)])])
      + n_('Permanent residence amounts include the $600 right of permanent residence fee, unless stated otherwise. Sponsorship of parents and grandparents is paused. To restore a status, you must act within 90 days.')),
   ('Can you get a refund?', info([('Processing', 'Usually not, once the review of the file has started, even after a refusal.'), ('The right of permanent residence fee', f'Yes. The {m(F[18], "en")} is returned if the application is refused or withdrawn.'), ('A payment is missing', 'The application can be sent back to you without being reviewed. Check the amount before you submit.'), ('Paying later', f'The {m(F[18], "en")} can wait, but it must be paid before you become a permanent resident.')])),
   ('When fees change', info([('March 31', 'The right of citizenship fee is adjusted every year.'), ('April 30', 'Permanent residence fees are adjusted every two years. The last increase was in 2026.'), ('December 1', 'Restoration of status, the temporary resident permit and International Experience Canada often go up.'), ('What about 2027?', 'No new amount has been announced for now.')])),
   ('What is not on the list', info([('Quebec', 'The CAQ and selection have their own fees. See ' + a_('/en/immigrate-to-quebec/', 'the Quebec amounts') + '.'), ('The provinces', 'Some charge their own fees for a nomination.'), ('Before you apply', 'The language test, the credential assessment, translations and the medical exam.'), ('Our work', 'Our fees are separate. See ' + a_('/en/fees/', 'our prices by project') + ', with the total.')])),
   ('Paying without mistakes', info([('Only on the official website', 'The address ends in canada.ca or cic.gc.ca. Private sites imitate IRCC and charge more.'), ('The right amount', 'Count each family member, then biometrics.'), ('The receipt', 'Download it right away: it goes with the application.'), ('Your family', 'For a tailored total, use ' + a_('/en/budget-calculator/', 'the budget calculator') + '.')]))],
  fh='Frequently asked questions', faq=[('Are these fees added to your fees?', 'Yes. Government fees are paid directly to the authorities. Our fees pay for our work.'),
   ('When do these fees change?', 'Citizenship changes on March 31, permanent residence on April 30 every two years, and several other fees on December 1. The last increase for permanent residence was on April 30, 2026.'),
   ('What is the right of permanent residence fee?', f'It is {m(F[18], "en")} per adult, on top of the processing of the application. Dependent children do not pay it.')],
  rel=[('/en/fees/', 'Our fees'), ('/en/budget-calculator/', 'Calculate my budget'), ('/en/book-consultation/', 'Book a consultation')], upd='Last updated: December 28, 2026.'),
'ar': dict(home=('/ar/', 'الرئيسية'), crumb='الرسوم الرسمية', title='لائحة رسوم IRCC: التأشيرة 100 $ والدراسة 150 $ | ATL Canada',
  desc='رسوم IRCC المحدّثة: تأشيرة الزيارة 100 $، تصريح الدراسة 150 $، تصريح العمل 155 $، الإقامة الدائمة 1 590 $، الجنسية 653 $. مع المجموع حسب العائلة.',
  eb='محدّثة في 28 ديسمبر 2026', h1='رسوم IRCC لسنة 2027: اللائحة الكاملة', lede=lede('ar', 'تكلفة تأشيرة الزيارة {0}، وتصريح الدراسة {1}، وتصريح العمل {2}، والإقامة الدائمة عبر الدخول السريع {3}. وتُضاف البصمات: {4} للشخص.'),
  wa=('اطرح سؤالك عبر واتساب', 'مرحبا ATL Canada، لدي سؤال حول الرسوم الرسمية. مشروعي: '), rdv=('/ar/book-consultation/', 'احجز موعدًا'),
  body=[('كم ستدفع في المجموع؟', tiles('ar', ('تأشيرة الزيارة', 'تصريح الدراسة', 'تصريح العمل', 'الإقامة الدائمة')) + tot('ar', ('طلبك', 'الطلب', 'البصمات', 'المجموع'), ('تأشيرة الزيارة، شخص واحد', 'تأشيرة الزيارة، عائلة من أربعة', 'تصريح الدراسة', 'تصريح عمل مرتبط بصاحب عمل', 'تصريح عمل مفتوح', 'الدخول السريع، شخص واحد', 'الدخول السريع، زوجان', 'الدخول السريع، زوجان وطفلان', 'كفالة الزوج أو الزوجة', 'الجنسية، شخص بالغ'))
      + n_('رسوم الحكومة فقط، بالدولار الكندي. وإذا أعطيت بصماتك خلال السنوات العشر الأخيرة، فقد لا تدفعها من جديد.')),
   ('اللائحة الكاملة للرسوم', full('ar', ('الطلب', 'الرسوم'), [
      ('الزيارة', ['تأشيرة الزيارة أو التأشيرة الفائقة، للشخص', 'تأشيرة الزيارة، الحد الأقصى لعائلة من 5 أفراد فأكثر', 'تمديد إقامة الزائر', 'تصريح الإقامة المؤقتة', 'إذن السفر الإلكتروني (eTA)']),
      ('الدراسة أو العمل', ['تصريح الدراسة، والتمديد كذلك', 'تصريح العمل، والتمديد كذلك', 'إضافة لتصريح العمل المفتوح', 'رسوم الامتثال، يدفعها صاحب العمل', 'برنامج التجربة الدولية كندا']),
      ('البصمات', ['شخص واحد', 'عائلة من شخصين فأكثر، كحد أقصى']),
      ('الإقامة الدائمة', ['الدخول السريع أو مقاطعة، مقدّم الطلب الرئيسي', 'نفسه دون رسم حق الإقامة الدائمة', 'رجال الأعمال، مقدّم الطلب الرئيسي', 'نفسه دون رسم حق الإقامة الدائمة', 'الزوج أو الزوجة المرافق', 'الطفل المعال المرافق', 'رسم حق الإقامة الدائمة وحده، للبالغ']),
      ('الكفالة', ['كفالة الزوج أو أحد الوالدين أو الأجداد', 'نفسها دون رسم حق الإقامة الدائمة', 'طفل معال أو متبنّى أو يتيم']),
      ('فقدان الوضع القانوني في كندا', [('استعادة وضع الزائر', RE[0]), ('استعادة وضع الطالب مع تصريح جديد', RE[1]), ('استعادة وضع العامل مع تصريح جديد', RE[2])]),
      ('الوثائق والجنسية', ['بطاقة الإقامة الدائمة', 'وثيقة سفر للمقيم الدائم', 'الجنسية، للبالغ', 'الجنسية، لمن دون 18 سنة', 'شهادة الجنسية']),
      ('العودة والسجل الجنائي', ['إذن العودة إلى كندا', ('إعادة التأهيل، جريمة', CR), ('إعادة التأهيل، جريمة خطيرة', CG)])])
      + n_('تشمل مبالغ الإقامة الدائمة رسم حق الإقامة الدائمة، وهو 600 $، ما لم يُذكر غير ذلك. وكفالة الوالدين والأجداد متوقفة مؤقتًا. ولاستعادة الوضع القانوني يجب التصرف خلال 90 يومًا.')),
   ('هل يمكن استرداد الرسوم؟', info([('رسوم المعالجة', 'عمومًا لا، بعد بدء دراسة الملف، حتى عند الرفض.'), ('رسم حق الإقامة الدائمة', f'نعم. يُعاد مبلغ {m(F[18], "ar")} إذا رُفض الطلب أو سُحب.'), ('دفعة ناقصة', 'قد يُعاد إليك الطلب دون دراسته. تحقق من المبلغ قبل الإرسال.'), ('الدفع لاحقًا', f'يمكن تأجيل مبلغ {m(F[18], "ar")}، لكن يجب دفعه قبل أن تصبح مقيمًا دائمًا.')])),
   ('متى تتغير الرسوم؟', info([('31 مارس', 'يُعدَّل رسم الجنسية كل سنة.'), ('30 أبريل', 'تُعدَّل رسوم الإقامة الدائمة كل سنتين. وكانت آخر زيادة في 2026.'), ('1 ديسمبر', 'ترتفع غالبًا رسوم استعادة الوضع القانوني وتصريح الإقامة المؤقتة وبرنامج التجربة الدولية كندا.'), ('وفي 2027؟', 'لم يُعلن عن أي مبلغ جديد إلى حد الآن.')])),
   ('ما لا تشمله اللائحة', info([('كيبيك', 'لشهادة CAQ وللاختيار رسوم خاصة. اطّلع على ' + a_('/ar/immigrate-to-quebec/', 'مبالغ كيبيك') + '.'), ('المقاطعات', 'بعضها يطلب رسومًا خاصة للترشيح.'), ('قبل الإيداع', 'اختبار اللغة وتقييم الشهادات والترجمة والفحص الطبي.'), ('عملنا', 'أتعابنا منفصلة. اطّلع على ' + a_('/ar/fees/', 'الأسعار حسب المشروع') + ' مع المجموع.')])),
   ('كيف تدفع دون أخطاء', info([('على الموقع الرسمي فقط', 'ينتهي العنوان بـ canada.ca أو cic.gc.ca. وهناك مواقع خاصة تقلّد IRCC وتطلب مبالغ أعلى.'), ('المبلغ الصحيح', 'احسب كل فرد من العائلة، ثم البصمات.'), ('الإيصال', 'حمّله فورًا، لأنه يُرفق بالطلب.'), ('عائلتك', 'لمعرفة المجموع حسب وضعك، استعمل ' + a_('/ar/budget-calculator/', 'حاسبة الميزانية') + '.')]))],
  fh='أسئلة شائعة', faq=[('هل تُضاف هذه الرسوم إلى أتعابكم؟', 'نعم. تُدفع رسوم الحكومة مباشرة إلى السلطات، أما أتعابنا فمقابل عملنا.'),
   ('متى تتغير هذه الرسوم؟', 'تتغير رسوم الجنسية في 31 مارس، ورسوم الإقامة الدائمة في 30 أبريل كل سنتين، وعدة رسوم أخرى في 1 ديسمبر. وكانت آخر زيادة في رسوم الإقامة الدائمة في 30 أبريل 2026.'),
   ('ما هو رسم حق الإقامة الدائمة؟', f'هو {m(F[18], "ar")} لكل بالغ، تُضاف إلى رسوم معالجة الطلب. ولا يدفعه الأطفال المعالون.')],
  rel=[('/ar/fees/', 'أتعابنا'), ('/ar/budget-calculator/', 'احسب ميزانيتي'), ('/ar/book-consultation/', 'احجز موعدًا')], upd='آخر تحديث: 28 ديسمبر 2026.')}
if __name__ == '__main__':
    gen(X, {'fr': 'frais-officiels-immigration-canada/', 'en': 'en/official-fees/', 'ar': 'ar/official-fees/'}, '2026-12-28')
    print('build_official : 3 pages')
