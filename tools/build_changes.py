#!/usr/bin/env python3
"""« Ce qui change en immigration en 2027 » (FR/EN/AR), aux adresses existantes. Gabarit : build_study.gen. Idempotent.
Faits vérifiés le 28 déc. 2026 (quebec.ca, canada.ca) et repris des actualités du site. Tarifs du Québec : +3,15 % le 1er janvier 2027 (évaluation des études : 141 -> 192).
À revoir le 2 février 2027 (Plan d'immigration du Québec)."""
import re
from build_study import sec, info, cal, a_, gen, R
N = '\u00a0'
f = lambda v: f'{v:,}'.replace(',', N) + N + '$'; e = lambda v: f'${v:,}'
n = lambda v: f'{v:,}'.replace(',', N); ne = lambda v: f'{v:,}'
b = lambda t: f'<bdi dir="ltr">{t}</bdi>'
QC = [(940, 970), (201, 207), (135, 139), (233, 240), (335, 346), (141, 192)]  # travailleur, membre de la famille, CAQ études, CAQ travail, garant, évaluation comparative
def tb(th, rows):  # toutes les colonnes restent visibles sur téléphone (la classe px-t masque la troisième)
    c = 'style="text-align:end;padding-inline:8px 12px"'
    return '<div class="tbl-wrap"><table class="tbl" style="min-width:0;width:100%"><thead><tr>' + ''.join(f'<th{" " + c if k else ""}>{x}</th>' for k, x in enumerate(th)) + '</tr></thead><tbody>' + ''.join(f'<tr><td>{r[0]}</td><td {c}>{b(r[1])}</td><td {c}><strong>{b(r[2])}</strong></td></tr>' for r in rows) + '</tbody></table></div>'
fees = lambda names, th, m: tb(th, [(t, m(x), m(y)) for t, (x, y) in zip(names, QC)])
def bars(rows, m):
    top = max(v for _, v in rows)
    return '<div class="chg-b" style="display:grid;gap:18px;max-width:760px">' + ''.join(
        f'<div><div style="display:flex;justify-content:space-between;gap:16px;margin-bottom:6px"><span>{t}</span><strong>{b(m(v))}</strong></div><div style="height:14px;border-radius:7px;background:#E6EBF4"><div style="height:14px;border-radius:7px;background:{"#DF2029" if v == top else "#14213D"};width:{round(100 * v / top)}%"></div></div></div>' for t, v in rows) + '</div>'
note = lambda t: f'<p class="note">{t}</p>'
X = {
'fr': dict(home=('/', 'Accueil'), crumb='Ce qui change en 2027', title='Immigration Canada 2027 : ce qui change | ATL Canada',
  desc="Les changements en immigration au Canada et au Québec en 2027, date par date : nouveaux frais, programme rural, études, travail et programmes en pause.",
  eb='Canada et Québec · année 2027', h1='Immigration au Canada en 2027 : ce qui change, date par date',
  lede="Nouveaux frais au Québec, programme rural permanent, règles d'Entrée express : voici ce qui compte vraiment pour votre projet cette année.",
  wa=('Est-ce que ça me concerne ?', "Bonjour ATL Canada, j'ai lu la page sur les changements de 2027. Mon projet : . Je vis à : ."), rdv=('/rendez-vous/', 'Prendre rendez-vous'),
  body=[('Les dates à retenir', cal([
      ('1er janvier', 'Les frais du Québec augmentent', "La hausse est de 3,15 % pour la plupart des demandes. Les montants d'argent à prouver augmentent aussi."),
      ('1er janvier', 'Le programme rural devient permanent', "Il offre la résidence permanente avec une offre d'emploi dans l'une des communautés participantes, hors Québec."),
      ('12 et 13 janvier', 'La Saskatchewan ouvre ses secteurs plafonnés', "Camionnage, commerce de détail, hébergement et restauration. C'est l'employeur qui dépose. D'autres périodes suivent en mai et en septembre."),
      ('2 février', "Le Québec dépose son plan d'immigration 2027", "Il dira combien de personnes le Québec veut accueillir cette année, et dans quels programmes."),
      ('25 août', 'Fin de la période du pilote pour étudiants francophones', "Il vise les études en français hors Québec, et mène à la résidence permanente après le diplôme. Le nombre de demandes est limité."),
      ('31 décembre', 'Fin de deux mesures pour les travailleurs', "Le permis prolongé pour les travailleurs invités par le Québec (PSTQ), et le gel des emplois payés moins de 36 $ de l'heure à Montréal et à Laval.")])),
    ('Les nouveaux frais du Québec', fees(('Résidence permanente : travailleur qualifié', 'Résidence permanente : conjoint ou enfant, par personne', 'CAQ pour études', 'CAQ pour travail', 'Parrainage : première personne parrainée', 'Évaluation comparative des études'), ('Demande', '2026', 'Dès janv. 2027'), f)
      + note(f"Nouveaux montants à partir du 1er janvier. Les frais du gouvernement du Canada s'ajoutent. Ils sont détaillés dans notre page {a_('/frais-officiels-immigration-canada/', 'Frais officiels')}.")),
    ('Déjà en vigueur : ce qui a changé fin 2026', info([
      ('Entrée express', f"Depuis le 3 novembre 2026, une offre d'emploi ou une expérience canadienne dans un métier bien payé donne plus de points. Refaites votre calcul avec notre {a_('/calculateur-entree-express/', 'calculateur')}."),
      ('Statut perdu', f"Depuis le 1er décembre 2026, rétablir son statut coûte {f(405).replace('405', '405,50')} avec un permis de travail et {f(400).replace('400', '400,50')} avec un permis d'études."),
      ("Permis d'études", f"Pour une demande déposée en 2027, l'attestation de la province doit aussi dater de 2027. Hors Québec, il faut prouver {f(23448)} pour une personne seule, en plus des droits de scolarité."),
      ('Québec', f"Le Programme de l'expérience québécoise (PEQ) ne reçoit plus de demandes. La voie principale est le PSTQ, qui mène au {a_('/csq-certificat-selection-quebec/', 'CSQ')}.")])),
    ('Les places prévues en 2027', bars([('Nouveaux résidents permanents', 380000), ('Nouveaux travailleurs temporaires', 220000), ('Nouveaux étudiants', 150000)], n)
      + note("Ce sont les objectifs du gouvernement du Canada pour l'année. Hors Québec, 9,5 % des nouveaux résidents permanents devraient être francophones, puis 12 % en 2029.")),
    ('En pause ou fermés', info([
      ('Parrainage des parents et grands-parents', f"Aucune nouvelle demande pour le moment. Le {a_('/visa-visiteur-super-visa-canada/', 'super visa')} permet à vos parents de rester jusqu'à 5 ans par séjour."),
      ("Visa pour démarrage d'entreprise", f"Fermé aux nouvelles demandes. Voyez les autres options pour les {a_('/gens-affaires-immigration-canada/', 'gens d’affaires')}."),
      ('Parrainage de réfugiés par un groupe de cinq', "Pause prolongée jusqu'au 31 décembre 2027.")])),
    ('Annoncé, mais pas encore appliqué', info([
      ("Jusqu'à 200 000 personnes déjà au Canada", "Une mesure doit les aider à devenir résidents permanents en 2027. Les critères ne sont pas publiés : méfiez-vous de ceux qui vendent déjà des places."),
      ('Une seule catégorie dans Entrée express', "Le gouvernement étudie la fusion de ses trois programmes. Pour l'instant, les règles actuelles restent les bonnes."),
      ('Une nouvelle liste des métiers', "La CNP 2026 est publiée, mais votre dossier se prépare encore avec la CNP 2021.")])),
    ('Que faire maintenant ?', info([
      ('Vous vivez hors du Canada', "Passez votre test de langue et faites évaluer vos diplômes tôt. Ces deux étapes prennent du temps et servent à presque tous les programmes."),
      ('Vous êtes déjà au Canada', f"Vérifiez la date de fin de votre permis et déposez la {a_('/renouvellement-permis-travail-canada/', 'prolongation')} avant cette date."),
      ('Vous visez la rentrée de septembre', "Commencez par l'admission dès l'hiver, puis l'attestation de la province et la preuve de fonds.")]))],
  fh='Questions fréquentes', faq=[
    ('Les frais du gouvernement du Canada augmentent-ils en janvier 2027 ?', "Aucune hausse n'est annoncée pour janvier. Plusieurs frais ont déjà augmenté le 1er décembre 2026. La hausse du 1er janvier touche les frais du Québec."),
    ('Combien coûte la demande de sélection au Québec en 2027 ?', f'{f(970)} pour le travailleur qualifié et {f(207)} pour chaque membre de sa famille, à partir du 1er janvier 2027. En 2026, c\'était {f(940)} et {f(201)}.'),
    ('Peut-on parrainer ses parents en 2027 ?', "Pas pour le moment : le programme est en pause. Le super visa reste ouvert et permet des séjours allant jusqu'à 5 ans."),
    ('Le PEQ va-t-il rouvrir ?', "Le Québec a annoncé qu'il n'y aura pas de deuxième période de réception. Comparez plutôt le PSTQ et, si vous parlez bien français, Entrée express."),
    ('Est-il plus difficile d\'immigrer au Canada en 2027 ?', "L'objectif de résidents permanents reste le même qu'en 2026, soit 380 000. Il y a moins de places pour les étudiants et les travailleurs temporaires qu'il y a quelques années : un dossier complet et bien préparé compte encore plus.")],
  rel=[('/frais-officiels-immigration-canada/', 'Frais officiels'), ('/tirages-entree-express/', 'Dernier tirage Entrée express'), ('/actualites/', 'Actualités')], upd='Dernière mise à jour : 28 décembre 2026.'),
'en': dict(home=('/en/', 'Home'), crumb="What's changing in 2027", title='Canada immigration changes in 2027 | ATL Canada',
  desc='Canada and Quebec immigration changes in 2027, date by date: new fees, the rural program, studies, work, and the programs that are paused.',
  eb='Canada and Quebec · 2027', h1='Canada immigration in 2027: what changes, date by date',
  lede='New Quebec fees, a permanent rural program, Express Entry rules: here is what really matters for your project this year.',
  wa=('Does this affect me?', 'Hello ATL Canada, I read the page about the 2027 changes. My project: . I live in: .'), rdv=('/en/book-consultation/', 'Book a consultation'),
  body=[('Dates to remember', cal([
      ('January 1', 'Quebec fees go up', 'The increase is 3.15% for most applications. The amounts of money you must prove also go up.'),
      ('January 1', 'The rural program becomes permanent', 'It offers permanent residence with a job offer in one of the participating communities, outside Quebec.'),
      ('January 12 and 13', 'Saskatchewan opens its capped sectors', 'Trucking, retail, accommodation and food service. The employer applies. Other periods follow in May and September.'),
      ('February 2', 'Quebec tables its 2027 immigration plan', 'It will say how many people Quebec wants to welcome this year, and in which programs.'),
      ('August 25', 'The Francophone student pilot period ends', 'It is for studies in French outside Quebec, and leads to permanent residence after graduation. The number of applications is limited.'),
      ('December 31', 'Two measures for workers end', 'The extended permit for workers invited by Quebec (PSTQ), and the freeze on jobs paid under $36 an hour in Montreal and Laval.')])),
    ('New Quebec fees', fees(('Permanent residence: skilled worker', 'Permanent residence: spouse or child, per person', 'CAQ for studies', 'CAQ for work', 'Sponsorship: first person sponsored', 'Comparative evaluation of studies'), ('Application', '2026', 'From Jan. 2027'), e)
      + note(f"New amounts from January 1. Government of Canada fees are extra. They are listed on our {a_('/en/official-fees/', 'Official fees')} page.")),
    ('Already in force: what changed in late 2026', info([
      ('Express Entry', f"Since November 3, 2026, a job offer or Canadian experience in a well-paid occupation gives more points. Redo your score with our {a_('/en/express-entry-calculator/', 'calculator')}."),
      ('Lost status', 'Since December 1, 2026, restoring your status costs $405.50 with a work permit and $400.50 with a study permit.'),
      ('Study permits', f'For an application made in 2027, the provincial attestation must also be from 2027. Outside Quebec, you must prove {e(23448)} for one person, on top of tuition.'),
      ('Quebec', f"The Quebec Experience Program (PEQ) no longer accepts applications. The main route is the PSTQ, which leads to a {a_('/en/csq-quebec-selection-certificate/', 'CSQ')}.")])),
    ('Places planned for 2027', bars([('New permanent residents', 380000), ('New temporary workers', 220000), ('New students', 150000)], ne)
      + note('These are the Government of Canada\'s targets for the year. Outside Quebec, 9.5% of new permanent residents should be French-speaking, rising to 12% in 2029.')),
    ('Paused or closed', info([
      ('Sponsoring parents and grandparents', f"No new applications for now. The {a_('/en/visitor-visa/', 'super visa')} lets your parents stay up to 5 years per visit."),
      ('Start-up Visa', f"Closed to new applications. See the other options for {a_('/en/business-immigration/', 'business people')}."),
      ('Refugee sponsorship by a group of five', 'The pause is extended to December 31, 2027.')])),
    ('Announced, but not applied yet', info([
      ('Up to 200,000 people already in Canada', 'A measure should help them become permanent residents in 2027. The criteria are not published: beware of anyone already selling places.'),
      ('A single Express Entry class', 'The government is studying a merger of its three programs. For now, the current rules still apply.'),
      ('A new list of occupations', 'NOC 2026 is published, but your application is still prepared with NOC 2021.')])),
    ('What to do now', info([
      ('You live outside Canada', 'Take your language test and have your diplomas assessed early. Both steps take time and are used in almost every program.'),
      ('You are already in Canada', f"Check when your permit ends and apply for the {a_('/en/work-permit-renewal/', 'extension')} before that date."),
      ('You are aiming for September', 'Start with your admission this winter, then the provincial attestation and proof of funds.')]))],
  fh='Frequently asked questions', faq=[
    ('Are Government of Canada fees going up in January 2027?', 'No increase has been announced for January. Several fees already went up on December 1, 2026. The January 1 increase applies to Quebec fees.'),
    ('How much does Quebec selection cost in 2027?', f'{e(970)} for the skilled worker and {e(207)} for each family member, from January 1, 2027. In 2026, it was {e(940)} and {e(201)}.'),
    ('Can I sponsor my parents in 2027?', 'Not for now: the program is paused. The super visa is still open and allows stays of up to 5 years.'),
    ('Will the PEQ reopen?', 'Quebec has announced that there will be no second intake period. Compare the PSTQ and, if you speak French well, Express Entry.'),
    ('Is it harder to immigrate to Canada in 2027?', 'The target for permanent residents is the same as in 2026: 380,000. There are fewer places for students and temporary workers than a few years ago, so a complete, well-prepared application matters even more.')],
  rel=[('/en/official-fees/', 'Official fees'), ('/en/express-entry-draws/', 'Latest Express Entry draw'), ('/en/news/', 'News')], upd='Last updated: December 28, 2026.'),
'ar': dict(home=('/ar/', 'الرئيسية'), crumb='مستجدات 2027', title='الهجرة إلى كندا 2027: ما الذي يتغير؟ | ATL Canada',
  desc='تغييرات الهجرة إلى كندا وكيبيك في 2027 حسب التاريخ: الرسوم الجديدة والبرنامج القروي والدراسة والعمل والبرامج المتوقفة.',
  eb='كندا وكيبيك · سنة 2027', h1='الهجرة إلى كندا في 2027: ما الذي يتغير ومتى؟',
  lede='رسوم جديدة في كيبيك، وبرنامج قروي دائم، وقواعد الدخول السريع: إليك ما يهم مشروعك فعلًا هذه السنة.',
  wa=('هل يعنيني هذا؟', 'مرحبا ATL Canada، قرأت صفحة تغييرات 2027. مشروعي: . أعيش في: .'), rdv=('/ar/book-consultation/', 'احجز موعدًا'),
  body=[('تواريخ يجب تذكرها', cal([
      ('1 يناير', 'ارتفاع رسوم كيبيك', f"تبلغ الزيادة {b('3,15 %')} لأغلب الطلبات. وترتفع أيضًا المبالغ المالية التي يجب إثباتها."),
      ('1 يناير', 'البرنامج القروي يصبح دائمًا', 'يمنح الإقامة الدائمة لمن لديه عرض عمل في إحدى البلدات المشاركة خارج كيبيك.'),
      ('12 و13 يناير', 'ساسكاتشوان تفتح القطاعات المحدودة', 'النقل بالشاحنات وتجارة التجزئة والفنادق والمطاعم. صاحب العمل هو من يقدّم الطلب. وتليها فترات أخرى في مايو وسبتمبر.'),
      ('2 فبراير', 'كيبيك تقدّم خطة الهجرة لسنة 2027', 'ستحدد كم شخصًا تريد كيبيك استقباله هذه السنة وفي أي برامج.'),
      ('25 أغسطس', 'نهاية فترة البرنامج التجريبي للطلبة الناطقين بالفرنسية', 'يخص الدراسة بالفرنسية خارج كيبيك، ويؤدي إلى الإقامة الدائمة بعد التخرج. وعدد الطلبات محدود.'),
      ('31 ديسمبر', 'نهاية إجراءين يخصان العمال', f"التصريح الممدد للعمال الذين دعتهم كيبيك (PSTQ)، وتجميد الوظائف التي يقل أجرها عن {b('36' + N + '$')} في الساعة في مونتريال ولافال.")])),
    ('رسوم كيبيك الجديدة', fees(('الإقامة الدائمة: العامل المؤهل', 'الإقامة الدائمة: الزوج أو الطفل، للشخص', 'شهادة CAQ للدراسة', 'شهادة CAQ للعمل', 'الكفالة: أول شخص مكفول', 'التقييم المقارن للدراسات'), ('الطلب', '2026', 'من يناير 2027'), f)
      + note(f"تسري المبالغ الجديدة ابتداءً من 1 يناير. وتُضاف إليها رسوم حكومة كندا، وهي مفصّلة في صفحة {a_('/ar/official-fees/', 'الرسوم الرسمية')}.")),
    ('ساري المفعول: ما تغيّر في نهاية 2026', info([
      ('الدخول السريع', f"منذ 3 نوفمبر 2026، يمنح عرض العمل أو الخبرة الكندية في مهنة ذات أجر مرتفع نقاطًا أكثر. أعد حساب نقاطك بواسطة {a_('/ar/express-entry-calculator/', 'الحاسبة')}."),
      ('فقدان الوضع القانوني', f"منذ 1 ديسمبر 2026، تكلف استعادة الوضع {b('405,50' + N + '$')} مع تصريح العمل و{b('400,50' + N + '$')} مع تصريح الدراسة."),
      ('تصريح الدراسة', f'إذا قدّمت الطلب في 2027، فيجب أن تكون رسالة التصديق من المقاطعة صادرة في 2027 أيضًا. وخارج كيبيك، يجب إثبات {b(f(23448))} لشخص واحد، إضافةً إلى رسوم الدراسة.'),
      ('كيبيك', f"لم يعد برنامج التجربة الكيبيكية (PEQ) يستقبل الطلبات. والطريق الرئيسي هو برنامج PSTQ الذي يؤدي إلى {a_('/ar/csq-quebec-selection-certificate/', 'شهادة CSQ')}.")])),
    ('الأماكن المقررة في 2027', bars([('المقيمون الدائمون الجدد', 380000), ('العمال المؤقتون الجدد', 220000), ('الطلبة الجدد', 150000)], n)
      + note(f"هذه أهداف حكومة كندا لهذه السنة. وخارج كيبيك، يُفترض أن يمثل الناطقون بالفرنسية {b('9,5 %')} من المقيمين الدائمين الجدد، ثم {b('12 %')} في 2029.")),
    ('برامج متوقفة أو مغلقة', info([
      ('كفالة الوالدين والأجداد', f"لا تُقبل طلبات جديدة حاليًا. وتسمح {a_('/ar/visitor-visa-super-visa/', 'التأشيرة الممتازة')} لوالديك بالبقاء حتى 5 سنوات في كل زيارة."),
      ('تأشيرة الشركات الناشئة', f"مغلقة أمام الطلبات الجديدة. اطّلع على الخيارات الأخرى في صفحة {a_('/ar/business-immigration/', 'رجال الأعمال')}."),
      ('كفالة اللاجئين من طرف مجموعة من خمسة أشخاص', 'مُدّد التوقف إلى غاية 31 ديسمبر 2027.')])),
    ('أُعلن عنه ولم يُطبَّق بعد', info([
      (f"حتى {b(n(200000))} شخص موجودين في كندا", 'يُنتظر أن يساعدهم إجراء خاص على الحصول على الإقامة الدائمة في 2027. لم تُنشر الشروط بعد، فاحذر ممن يبيع الأماكن من الآن.'),
      ('فئة واحدة في الدخول السريع', 'تدرس الحكومة دمج برامجها الثلاثة. وحاليًا تبقى القواعد الحالية هي المعمول بها.'),
      ('قائمة جديدة للمهن', 'نُشر تصنيف المهن 2026، لكن ملفك يُحضَّر حاليًا وفق تصنيف 2021.')])),
    ('ماذا تفعل الآن؟', info([
      ('تعيش خارج كندا', 'اجتز اختبار اللغة وقيّم شهاداتك مبكرًا. تستغرق هاتان الخطوتان وقتًا، وتحتاجهما أغلب البرامج.'),
      ('أنت موجود في كندا', f"تحقق من تاريخ انتهاء تصريحك وقدّم طلب {a_('/ar/work-permit-renewal/', 'التجديد')} قبل ذلك التاريخ."),
      ('تستهدف الدراسة في سبتمبر', 'ابدأ بالقبول هذا الشتاء، ثم رسالة التصديق من المقاطعة وإثبات المال.')]))],
  fh='أسئلة شائعة', faq=[
    ('هل ترتفع رسوم حكومة كندا في يناير 2027؟', 'لم يُعلن عن أي زيادة في يناير. وقد ارتفعت عدة رسوم في 1 ديسمبر 2026. أما زيادة 1 يناير فتخص رسوم كيبيك.'),
    ('كم يكلف طلب الاختيار في كيبيك سنة 2027؟', f'{b(f(970))} للعامل المؤهل و{b(f(207))} لكل فرد من عائلته، ابتداءً من 1 يناير 2027. وفي 2026 كان المبلغ {b(f(940))} و{b(f(201))}.'),
    ('هل يمكن كفالة الوالدين في 2027؟', 'ليس حاليًا، فالبرنامج متوقف. وتبقى التأشيرة الممتازة متاحة، وتسمح بإقامة تصل إلى 5 سنوات.'),
    ('هل سيُفتح برنامج PEQ من جديد؟', 'أعلنت كيبيك أنه لن تكون هناك فترة استقبال ثانية. قارن بين برنامج PSTQ والدخول السريع إذا كنت تتقن الفرنسية.'),
    ('هل أصبحت الهجرة إلى كندا أصعب في 2027؟', f'يبقى هدف المقيمين الدائمين كما كان في 2026، أي {b(n(380000))}. لكن الأماكن المخصصة للطلبة والعمال المؤقتين أقل مما كانت عليه قبل بضع سنوات، ولذلك تزداد أهمية الملف الكامل والمحضّر جيدًا.')],
  rel=[('/ar/official-fees/', 'الرسوم الرسمية'), ('/ar/express-entry-draws/', 'آخر سحب في الدخول السريع'), ('/ar/actualites/', 'الأخبار')], upd='آخر تحديث: 28 ديسمبر 2026.')}
DST = {'fr': 'ce-qui-change-immigration-canada/', 'en': 'en/whats-changing/', 'ar': 'ar/whats-changing/'}
gen(X, DST, '2026-12-28')
def tidy(t):  # pas de ponctuation ni de petit mot seul sur une ligne
    t = re.sub(r' (?=[:?!;»])', N, t)
    t = re.sub(r'(\d|1er) (?=(?:janvier|février|août|décembre|novembre|décembre|ans\b|يناير|فبراير|ديسمبر|نوفمبر|أغسطس|سنوات))', r'\1' + N, t)
    t = re.sub(r'(CNP|NOC|décembre|December|ديسمبر|novembre|نوفمبر|janvier|January 1,|December 1,|December 31,|November 3,) (?=\d)', r'\1' + N, t)
    t = t.replace('Entrée express', 'Entrée' + N + 'express').replace('gens d’affaires', 'gens' + N + 'd’affaires')
    return re.sub(r' (\S{1,9})$', N + r'\1', t) if len(t) > 24 else t
for d in DST.values():
    p = R + d + 'index.html'; s = open(p, encoding='utf-8').read(); i, j = s.index('<main>'), s.index('id="bureaux"')
    open(p, 'w', encoding='utf-8').write(s[:i] + re.sub(r'>([^<]+)(?=<)', lambda q: '>' + tidy(q.group(1)), s[i:j]) + s[j:])
print('build_changes : 3 pages')
