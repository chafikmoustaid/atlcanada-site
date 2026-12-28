#!/usr/bin/env python3
"""À CHAQUE MISE À JOUR DES DÉLAIS, reprendre aussi les mêmes chiffres dans build_residence.py (tableau des délais), build_provinces.py (tableau avec ou sans Entrée express), build_quebec.py (question « Combien de temps faut-il ? »), build_express.py (question « Combien de temps ») et build_family.py (section « Combien de temps ? »), en FR, EN et AR.
« Dossiers en attente chez IRCC » (FR/EN/AR) : graphique, délais, suivi, recours. Gabarit : build_study.gen. Idempotent.
MISE À JOUR : changer V (demandes non finalisées, page « Les rouages du système de traitement » de canada.ca, publiée vers le 15 du mois), SPACE, PREV, les dates et DEL (délais affichés par IRCC).
Chiffres : au 31 oct. 2026, page du 15 déc. 2026. Délais : au 7 déc. 2026. Statut maintenu, rétablissement 90 jours, accès au dossier en 30 jours : vérifiés le 28 déc. 2026."""
import json, re
from build_study import R, info, a_, gen
from build_docs import tb
V = dict(visiteur=287450, travail=25700, etudes=26990, eco=236955, fam=166980, prot=286025, citg=322860, citp=139175)
G = dict(visiteur='temp', travail='temp', etudes='temp', eco='pr', fam='pr', prot='pr', citg='cit', citp='cit')
SPACE = dict(eco=19, fam=12, prot=42)   # % en attente d'une place dans les cibles annuelles
PREV = 1508675                          # total au 30 septembre 2026
ST = {g: sum(v for k, v in V.items() if G[k] == g) for g in ('temp', 'pr', 'cit')}; ST['all'] = sum(V.values())
DEL = [6, 9, 7, 13, 11, 18, 34]
prose = lambda *p: '<div class="prose">' + ''.join(f'<p>{x}</p>' for x in p) + '</div>'
note = lambda t: f'<p class="note" style="margin-top:14px">{t}</p>'
def chart(c):
    f = lambda n: re.sub(r'(?<=\d)(?=(\d{3})+$)', c['sep'], str(n))
    D = [dict(id=k, l=c['n'][k][0], g=G[k], v=V[k], d=c['n'][k][1]) for k in V]
    J = json.dumps(dict(d=D, g=c['g'], s=c['sub'], t=ST, sep=c['sep'], tap=c['tap'], part=c['part']), ensure_ascii=False)
    btn = lambda a, L: ''.join(f'<button type="button" data-{a}="{k}" aria-pressed="{"true" if i == 0 else "false"}">{t}</button>' for i, (k, t) in enumerate(L))
    rows = [(c['n'][k][0], f'<bdi>{f(V[k])}</bdi>') for k in sorted(V, key=lambda k: -V[k])] + [(c['tot'], f'<strong><bdi>{f(ST["all"])}</bdi></strong>')]
    return ('<link rel="stylesheet" href="/assets/pending.css"><link rel="stylesheet" href="/assets/steps.css"><div class="gx" id="gx"><div class="gx-top">'
        f'<div class="gx-total"><b id="gx-n" dir="ltr">{f(ST["all"])}</b><span id="gx-sub">{c["sub"]["all"]}</span></div><div class="gx-tabs" role="group" aria-label="{c["lab"][0]}">{btn("f", [("all", c["all"])] + list(c["g"].items()))}</div></div>'
        f'<div class="gx-mode" role="group" aria-label="{c["lab"][1]}">{btn("m", [("n", c["mode"][0]), ("p", c["mode"][1])])}</div><div class="gx-stack" id="gx-stack" aria-hidden="true"></div><div class="gx-chart" id="gx-chart"></div>'
        '<div class="gx-legend">' + ''.join(f'<span><i style="background:{x}"></i>{t}</span>' for x, t in zip(('#16233D', '#E1232B', '#6B7A99'), c['g'].values())) + f'</div><div class="gx-detail" id="gx-detail" aria-live="polite"><b>{c["tap"][0]}</b><p>{c["tap"][1]}</p></div></div>'
        f'<script type="application/json" id="gx-data">{J}</script><script src="/assets/pending.js" defer></script>'
        + note(c['note'].replace('#', f(PREV - ST['all']))) + f'<details class="faq-item"><summary>{c["see"]}</summary>{tb(c["th"], rows)}</details>')
def body(x): return [(x['t1'], chart(x['c'])), (x['t2'], '<div class="st-t">' + tb(x['dh'], [(a, b) for a, b in zip(x['dl'], x['dv'])]) + '</div>' + prose(*x['dp'])), (x['t3'], info(x['i3'])), (x['t4'], info(x['i4']) + '<div class="pd-n">' + prose(x['p4']) + '</div>'), (x['t5'], info(x['i5']))]
X = {
'fr': dict(home=('/', 'Accueil'), crumb='Dossiers en attente', title='Demande en attente chez IRCC : délais et quoi faire | ATL Canada',
  desc="Délais actuels, nombre de dossiers en attente chez IRCC, comment suivre votre demande et quoi faire quand le délai est dépassé.",
  eb='Chiffres de décembre 2026', h1='Votre demande est en attente chez IRCC', lede='Combien de dossiers attendent, combien de temps ça prend et ce que vous pouvez faire en attendant.',
  wa=('Parler de mon dossier', "Bonjour ATL Canada, ma demande est en attente. Programme : . Date de dépôt : ."), rdv=('/rendez-vous/', 'Prendre rendez-vous'),
  c=dict(sep='\u00a0', g=dict(temp='Séjours temporaires', pr='Résidence permanente', cit='Citoyenneté'), all='Toutes', lab=('Catégorie', 'Affichage'), mode=('Nombre', 'Part du total'), tap=['Touchez une barre', "Le détail s'affiche ici."], part='Soit #1 de la sélection et #2 du total.', tot='Total',
    sub=dict(all='demandes non finalisées, toutes catégories', temp='demandes de séjour temporaire', pr='demandes de résidence permanente', cit='demandes de citoyenneté'), see='Voir tous les chiffres', th=('Catégorie', 'Demandes'),
    note="Demandes non finalisées au 31 octobre 2026. C'est # de moins qu'un mois plus tôt. Ce total compte aussi les dossiers qui sont dans les délais normaux.",
    n=dict(visiteur=('Visas de visiteur', 'Tourisme, visite à des proches, affaires et super visa.'), travail=('Permis de travail', 'Premiers permis et prolongations.'), etudes=('Permis d\'études', 'Premiers permis et prolongations.'),
      eco=('RP : économie', f"Entrée express et candidats des provinces, entre autres. {SPACE['eco']} % attendent une place dans les cibles de l'année."), fam=('RP : famille', f"Parrainage. {SPACE['fam']} % attendent une place dans les cibles de l'année."), prot=('RP : protection', f"Réfugiés et personnes protégées. {SPACE['prot']} % attendent une place dans les cibles de l'année."),
      citg=('Citoyenneté : demandes', 'Résidents permanents qui demandent à devenir citoyens.'), citp=('Citoyenneté : preuves', 'Certificats de citoyenneté.'))),
  t1='Combien de dossiers attendent ?', t2='Combien de temps faut-il attendre ?', dh=('Programme', 'Délai affiché'), dl=('Catégorie de l\'expérience canadienne', 'Travailleurs qualifiés (fédéral)', 'Candidats des provinces, Entrée express', 'Candidats des provinces, hors Entrée express', 'Travailleurs qualifiés du Québec', 'Conjoint à l\'étranger, hors Québec', 'Conjoint à l\'étranger, Québec'), dv=[f'{a} mois' for a in DEL],
  dp=['Délais affichés au 7 décembre 2026. Ce sont des estimations : votre dossier peut aller plus vite ou plus lentement.', 'Pour un visa, un permis d\'études ou un permis de travail, le délai change selon votre pays. Écrivez-nous et nous vous donnons celui du moment.'],
  t3='Comment suivre votre demande', i3=[('Gardez deux numéros', 'Votre identifiant client (IUC) et votre numéro de demande. Ils sont sur l\'accusé de réception.'), ('Regardez votre compte en ligne', 'C\'est là que les messages et les lettres d\'IRCC arrivent en premier.'), ('Surveillez vos courriels', 'Vérifiez aussi les indésirables. Une demande de document a une date limite.'), ('Vous avez un représentant ?', 'Les messages lui parviennent. Demandez-lui une copie de chaque lettre.')],
  t4='Le délai est dépassé : que faire ?', i4=[('1. Vérifiez le délai du jour', 'Il change souvent. Comparez-le avec la date de votre accusé de réception.'), ('2. Cherchez un message oublié', 'Biométrie, examen médical ou document demandé : un oubli bloque tout le dossier.'), ('3. Écrivez une seule fois à IRCC', 'Utilisez le formulaire Web d\'IRCC. Un deuxième envoi ne fait pas aller plus vite.'), ('4. Demandez une copie de votre dossier', 'Vous y avez droit, où que vous viviez. IRCC a en principe 30 jours pour répondre.')],
  p4='Ces notes montrent souvent ce qui bloque. Nous pouvons les lire avec vous et préparer la réponse. Si l\'attente devient déraisonnable, un avocat peut s\'adresser à la Cour fédérale : c\'est rare, et nous vous disons quand y penser.',
  t5='Pendant l\'attente, protégez votre statut', i5=[('Votre permis expire bientôt', 'Déposez la prolongation avant la date de fin. Vous pouvez alors rester au Canada jusqu\'à la décision.'), ('Vous pouvez souvent continuer à travailler', 'Si vous prolongez un permis de travail, gardez le même emploi et les mêmes conditions, sans quitter le Canada.'), ('Votre permis est déjà expiré', 'Vous avez 90 jours pour demander le rétablissement du statut. Vous ne pouvez pas travailler pendant ce temps.'), ('Votre situation change', 'Adresse, passeport, emploi, mariage ou naissance : informez IRCC sans attendre.')],
  fh='Questions fréquentes', faq=[('Pourquoi IRCC n\'a pas encore répondu ?', 'Le plus souvent, elle suit simplement son cours. Sinon, il peut manquer un document, une vérification de sécurité peut être en cours, ou votre programme peut avoir atteint sa cible de l\'année.'),
    ('Ma demande n\'avance plus depuis des mois. Est-ce mauvais signe ?', 'Non. L\'état affiché en ligne peut rester le même très longtemps, puis changer d\'un coup.'),
    ('Peut-on payer pour aller plus vite ?', 'Non. Aucun consultant ni avocat ne peut acheter un traitement prioritaire. Méfiez-vous de toute personne qui le propose.'),
    ('Puis-je voyager pendant que ma demande est en cours ?', 'Cela dépend de votre statut et de votre visa. Si vous attendez une prolongation au Canada, parlez-nous avant de partir : vous pourriez perdre le droit de travailler à votre retour.'),
    ('Pouvez-vous suivre une demande que j\'ai déposée seul ?', 'Oui, dans la plupart des cas. Vous signez un formulaire qui nous autorise à communiquer avec IRCC pour vous.')],
  rel=[('/deroulement-dossier-immigration/', "Déroulement d'un dossier"), ('/demande-refusee-immigration-canada/', 'Demande refusée'), ('/actualites/', 'Actualités')], upd='Dernière mise à jour : 28 décembre 2026.'),
'en': dict(home=('/en/', 'Home'), crumb='Pending applications', title='Application pending at IRCC: times and what to do | ATL Canada',
  desc='Current processing times, number of applications pending at IRCC, how to track yours and what to do when the time has passed.',
  eb='December 2026 figures', h1='Your application is pending at IRCC', lede='How many applications are waiting, how long it takes and what you can do in the meantime.',
  wa=('Talk about my case', 'Hello ATL Canada, my application is pending. Program: . Date filed: .'), rdv=('/en/book-consultation/', 'Book a consultation'),
  c=dict(sep=',', g=dict(temp='Temporary stays', pr='Permanent residence', cit='Citizenship'), all='All', lab=('Category', 'Display'), mode=('Number', 'Share of total'), tap=['Tap a bar', 'The details appear here.'], part='That is #1 of the selection and #2 of the total.', tot='Total',
    sub=dict(all='applications not yet finalized, all categories', temp='temporary stay applications', pr='permanent residence applications', cit='citizenship applications'), see='See all the figures', th=('Category', 'Applications'),
    note='Applications not yet finalized on October 31, 2026. That is # fewer than a month earlier. This total also counts files that are within normal times.',
    n=dict(visiteur=('Visitor visas', 'Tourism, visiting relatives, business and super visa.'), travail=('Work permits', 'First permits and extensions.'), etudes=('Study permits', 'First permits and extensions.'),
      eco=('PR: economic', f"Express Entry and provincial nominees, among others. {SPACE['eco']}% are waiting for a space in this year's targets."), fam=('PR: family', f"Sponsorship. {SPACE['fam']}% are waiting for a space in this year's targets."), prot=('PR: protection', f"Refugees and protected persons. {SPACE['prot']}% are waiting for a space in this year's targets."),
      citg=('Citizenship: grants', 'Permanent residents applying to become citizens.'), citp=('Citizenship: proof', 'Citizenship certificates.'))),
  t1='How many applications are waiting?', t2='How long does it take?', dh=('Program', 'Time shown'), dl=('Canadian Experience Class', 'Federal Skilled Workers', 'Provincial nominees, Express Entry', 'Provincial nominees, outside Express Entry', 'Quebec skilled workers', 'Spouse abroad, outside Quebec', 'Spouse abroad, Quebec'), dv=[f'{a} months' for a in DEL],
  dp=['Times shown on December 7, 2026. These are estimates: your file may move faster or slower.', 'For a visa, a study permit or a work permit, the time depends on your country. Write to us and we will give you the current one.'],
  t3='How to track your application', i3=[('Keep two numbers', 'Your client identifier (UCI) and your application number. They are on the acknowledgement of receipt.'), ('Check your online account', 'Messages and letters from IRCC arrive there first.'), ('Watch your email', 'Check the junk folder too. A document request has a deadline.'), ('Do you have a representative?', 'The messages go to them. Ask for a copy of every letter.')],
  t4='The time has passed: what to do?', i4=[('1. Check today\'s processing time', 'It changes often. Compare it with the date of your acknowledgement of receipt.'), ('2. Look for a missed message', 'Biometrics, medical exam or a document request: one oversight blocks the whole file.'), ('3. Write to IRCC only once', 'Use the IRCC web form. Sending it a second time does not speed things up.'), ('4. Ask for a copy of your file', 'You have the right to it, wherever you live. IRCC normally has 30 days to answer.')],
  p4='These notes often show what is blocking the file. We can read them with you and prepare the reply. If the wait becomes unreasonable, a lawyer can go to the Federal Court: it is rare, and we tell you when to consider it.',
  t5='While you wait, protect your status', i5=[('Your permit expires soon', 'File the extension before the end date. You can then stay in Canada until the decision.'), ('You can often keep working', 'If you are extending a work permit, keep the same job and the same conditions, without leaving Canada.'), ('Your permit has already expired', 'You have 90 days to apply to restore your status. You cannot work in the meantime.'), ('Your situation changes', 'Address, passport, job, marriage or birth: tell IRCC without delay.')],
  fh='Frequently asked questions', faq=[('Why is my application still pending?', "Most often, it is simply following its course. Otherwise a document may be missing, a security check may be under way, or your program may have reached its target for the year."),
    ('My application has not moved for months. Is that a bad sign?', 'No. The status shown online can stay the same for a very long time, then change all at once.'),
    ('Can I pay to go faster?', 'No. No consultant or lawyer can buy priority processing. Be wary of anyone who offers it.'),
    ('Can I travel while my application is in progress?', 'It depends on your status and your visa. If you are waiting for an extension in Canada, talk to us before you leave: you could lose the right to work when you return.'),
    ('Can you follow an application I filed on my own?', 'Yes, in most cases. You sign a form that authorizes us to deal with IRCC for you.')],
  rel=[('/en/case-process/', 'How a case works'), ('/en/refused-application/', 'Refused application'), ('/en/news/', 'News')], upd='Last updated: December 28, 2026.'),
'ar': dict(home=('/ar/', 'الرئيسية'), crumb='الطلبات قيد الانتظار', title='طلبك قيد الانتظار لدى IRCC: المدة وماذا تفعل | ATL Canada',
  desc='آجال المعالجة الحالية، وعدد الطلبات قيد الانتظار لدى IRCC، وكيف تتابع طلبك، وماذا تفعل إذا تجاوز المدة.',
  eb='أرقام ديسمبر 2026', h1='طلبك قيد الانتظار لدى IRCC', lede='كم عدد الطلبات المنتظرة، وكم تستغرق، وماذا يمكنك أن تفعل خلال الانتظار.',
  wa=('تحدث معنا عن ملفك', 'مرحبا ATL Canada، طلبي قيد الانتظار. البرنامج: . تاريخ الإيداع: .'), rdv=('/ar/book-consultation/', 'احجز موعدًا'),
  c=dict(sep='\u00a0', g=dict(temp='إقامة مؤقتة', pr='إقامة دائمة', cit='الجنسية'), all='الكل', lab=('الفئة', 'العرض'), mode=('العدد', 'النسبة'), tap=['المس أحد الأعمدة', 'تظهر التفاصيل هنا.'], part='أي #1 من الاختيار و#2 من المجموع.', tot='المجموع',
    sub=dict(all='طلبًا لم يصدر قرار نهائي بشأنه، كل الفئات', temp='طلبًا للإقامة المؤقتة', pr='طلبًا للإقامة الدائمة', cit='طلبًا للجنسية'), see='اطّلع على كل الأرقام', th=('الفئة', 'الطلبات'),
    note='الطلبات التي لم تكتمل معالجتها في 31 أكتوبر 2026، أي أقل بـ <bdi>#</bdi> من الشهر السابق. يشمل المجموع أيضًا الملفات التي ما زالت ضمن الآجال العادية.',
    n=dict(visiteur=('تأشيرات الزيارة', 'السياحة وزيارة الأقارب والأعمال والتأشيرة الفائقة.'), travail=('تصاريح العمل', 'التصاريح الأولى والتمديدات.'), etudes=('تصاريح الدراسة', 'التصاريح الأولى والتمديدات.'),
      eco=('الإقامة الدائمة: اقتصاد', f"منها الدخول السريع ومرشحو المقاطعات. <bdi dir='ltr'>{SPACE['eco']}%</bdi> ينتظرون مكانًا ضمن أهداف السنة."), fam=('الإقامة الدائمة: عائلة', f"الكفالة. <bdi dir='ltr'>{SPACE['fam']}%</bdi> ينتظرون مكانًا ضمن أهداف السنة."), prot=('الإقامة الدائمة: حماية', f"اللاجئون والأشخاص المحميون. <bdi dir='ltr'>{SPACE['prot']}%</bdi> ينتظرون مكانًا ضمن أهداف السنة."),
      citg=('الجنسية: الطلبات', 'المقيمون الدائمون الذين يطلبون الجنسية.'), citp=('الجنسية: الإثبات', 'شهادات الجنسية.'))),
  t1='كم عدد الطلبات المنتظرة؟', t2='كم تستغرق المعالجة؟', dh=('البرنامج', 'المدة المعلنة'), dl=('فئة الخبرة الكندية', 'العمال المهرة (الفدرالي)', 'مرشحو المقاطعات، الدخول السريع', 'مرشحو المقاطعات، خارج الدخول السريع', 'العمال المهرة في كيبيك', 'الزوج في الخارج، خارج كيبيك', 'الزوج في الخارج، كيبيك'), dv=['6 أشهر', '9 أشهر', '7 أشهر', '13 شهرًا', '11 شهرًا', '18 شهرًا', '34 شهرًا'],
  dp=['المدد المعلنة في 7 ديسمبر 2026. إنها تقديرات، وقد يسير ملفك أسرع أو أبطأ.', 'بالنسبة للتأشيرة وتصريح الدراسة أو العمل، تختلف المدة حسب بلدك. راسلنا لنعطيك المدة الحالية.'],
  t3='كيف تتابع طلبك؟', i3=[('احتفظ برقمين', 'رقم الزبون (UCI) ورقم الطلب. تجدهما في إشعار الاستلام.'), ('راجع حسابك على الإنترنت', 'هناك تصل رسائل IRCC أولًا.'), ('راقب بريدك الإلكتروني', 'تحقق من البريد غير المرغوب أيضًا، فلكل طلب وثيقة أجل محدد.'), ('هل لديك ممثل؟', 'تصل الرسائل إليه. اطلب منه نسخة من كل رسالة.')],
  t4='تجاوز طلبك المدة: ماذا تفعل؟', i4=[('1. تحقق من مدة اليوم', 'تتغير كثيرًا. قارنها بتاريخ إشعار الاستلام.'), ('2. ابحث عن رسالة فاتتك', 'البصمات أو الفحص الطبي أو وثيقة مطلوبة: سهو واحد يوقف الملف كله.'), ('3. راسل IRCC مرة واحدة فقط', 'استعمل استمارة IRCC الإلكترونية. الإرسال مرة ثانية لا يسرّع الرد.'), ('4. اطلب نسخة من ملفك', 'هذا حقك أينما كنت. ولدى IRCC مبدئيًا 30 يومًا للرد.')],
  p4='غالبًا ما تبيّن هذه الملاحظات سبب التأخير. يمكننا قراءتها معك وتحضير الرد. وإذا أصبح الانتظار غير معقول، يمكن لمحامٍ اللجوء إلى المحكمة الفدرالية. هذا نادر، ونخبرك متى يستحق التفكير فيه.',
  t5='خلال الانتظار، احمِ وضعك القانوني', i5=[('تصريحك ينتهي قريبًا', 'قدّم طلب التمديد قبل تاريخ الانتهاء، فيمكنك البقاء في كندا حتى صدور القرار.'), ('يمكنك غالبًا مواصلة العمل', 'إذا كنت تمدد تصريح العمل، فاحتفظ بالعمل نفسه وبالشروط نفسها دون مغادرة كندا.'), ('انتهى تصريحك', 'لديك 90 يومًا لطلب استعادة الوضع. ولا يمكنك العمل خلال هذه الفترة.'), ('تغيّر وضعك', 'العنوان أو الجواز أو العمل أو الزواج أو الولادة: أخبر IRCC دون تأخير.')],
  fh='أسئلة شائعة', faq=[('لماذا ما زال طلبي قيد الانتظار؟', 'في الغالب يسير طلبك بشكل عادي. وقد تنقصه وثيقة، أو يكون التحقق الأمني جاريًا، أو يكون البرنامج قد بلغ هدفه السنوي.'),
    ('لم يتحرك طلبي منذ أشهر. هل هذه علامة سيئة؟', 'لا. قد تبقى الحالة المعروضة على الإنترنت كما هي مدة طويلة ثم تتغير دفعة واحدة.'),
    ('هل يمكن الدفع لتسريع الطلب؟', 'لا. لا يستطيع أي مستشار أو محامٍ شراء معالجة ذات أولوية. احذر من كل من يعرض ذلك.'),
    ('هل يمكنني السفر خلال معالجة طلبي؟', 'يتوقف ذلك على وضعك وتأشيرتك. إذا كنت تنتظر تمديدًا داخل كندا، فتحدث معنا قبل السفر، فقد تفقد حق العمل عند عودتك.'),
    ('هل يمكنكم متابعة طلب أودعته بنفسي؟', 'نعم في أغلب الحالات. توقّع استمارة تسمح لنا بالتواصل مع IRCC باسمك.')],
  rel=[('/ar/case-process/', 'مراحل الملف'), ('/ar/refused-application/', 'طلب مرفوض'), ('/ar/actualites/', 'الأخبار')], upd='آخر تحديث: 28 ديسمبر 2026.')}
for x in X.values(): x['body'] = body(x)
if __name__ == '__main__':
    gen(X, {'fr': 'dossiers-en-attente-ircc/', 'en': 'en/pending-applications/', 'ar': 'ar/pending-applications/'}, '2026-12-28')
    print('build_pending : 3 pages')
