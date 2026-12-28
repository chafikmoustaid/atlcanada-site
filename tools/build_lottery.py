#!/usr/bin/env python3
"""« Loterie Canada : vrai ou faux ? » (FR/EN/AR). Choisi d'après Search Console (28 déc. 2026) : « loterie canadienne », « قرعة كندا 2027 ». Idempotent, lancé après build_study.py.
Faits vérifiés le 28 déc. 2026 : pas de loterie d'immigration (IRCC) ; personne ne peut garantir un visa (canada.ca, fraude) ; EIC réservé aux pays partenaires, le Maroc n'en est pas ; Entrée express = classement par points."""
from build_study import sec, info, a_, gen, llms, SITE
DST = {'fr': 'loterie-immigration-canada/', 'en': 'en/canada-visa-lottery/', 'ar': 'ar/canada-visa-lottery/'}
link = lambda u, t: '<br>' + a_(u, t)
X = {
'fr': dict(home=('/', 'Accueil'), crumb='Loterie Canada : vrai ou faux ?', title='Loterie visa Canada 2027 : vrai ou faux ? | ATL Canada',
  desc="Il n'existe pas de loterie pour immigrer au Canada. Voici d'où vient la confusion, comment repérer les faux sites et quelles sont les vraies voies en 2027.",
  eb='Vrai ou faux · 2027', h1='Loterie pour immigrer au Canada : vrai ou faux ?',
  lede="Faux. Le Canada n'organise aucune loterie de visas ni de résidence permanente, ni en 2026 ni en 2027. Il choisit les candidats selon leur profil et leur dossier.",
  wa=('Vérifier une offre reçue', "Bonjour ATL Canada, j'ai reçu une offre pour immigrer au Canada et je veux savoir si elle est sérieuse. Voici ce qu'on m'a proposé : "), rdv=('/evaluer-mon-dossier/', 'Évaluer mon dossier'),
  body=[("D'où vient la confusion ?", info([
     ('La loterie de la carte verte', "C'est un programme des États-Unis, pas du Canada. Une inscription à ce tirage ne donne aucun droit au Canada."),
     ('Les « tirages » d\'Entrée express', "Le mot trompe : il n'y a pas de hasard. Les candidats sont classés par points, et ceux qui dépassent le score demandé sont invités."),
     ('Le permis vacances-travail', "Ici, il y a bien un tirage au sort, mais seulement entre jeunes des pays partenaires. Le Maroc n'en fait pas partie, et ce permis est temporaire."),
     ('Le parrainage des parents', "Des invitations ont déjà été tirées au sort parmi les familles inscrites. Il faut avoir un enfant ou petit-enfant citoyen ou résident permanent au Canada.")])),
   ('Comment reconnaître un faux site ?', info([
     ('On vous annonce que vous avez gagné', "Aucun visa canadien ne se gagne. Un message de félicitations sans demande de votre part est une arnaque."),
     ('On vous garantit un visa ou un emploi', "Personne ne peut le garantir. Seuls les agents d'immigration du Canada décident."),
     ('On vous presse de payer', "Les frais officiels se paient sur le site du gouvernement du Canada, pas par transfert d'argent, carte-cadeau ou virement à un particulier."),
     ("L'adresse n'est pas officielle", "Les sites du gouvernement se terminent par canada.ca ou gc.ca. Une adresse courriel gratuite n'est jamais celle d'IRCC.")])),
   ('Les vraies voies pour le Canada', info([
     ('Résidence permanente', 'Entrée express, les provinces et le Québec choisissent selon l\'âge, le diplôme, l\'expérience et les langues.' + link('/entree-express-canada/', 'Voir Entrée express')),
     ('Études', 'Une admission, la preuve de vos fonds et un projet clair.' + link('/etudier-au-canada-depuis-le-maroc/', 'Voir le calendrier 2027')),
     ('Travail', 'Une vraie offre d\'emploi, d\'un employeur que l\'on peut vérifier.' + link('/permis-de-travail-canada/', 'Voir le permis de travail')),
     ('Famille', 'Un conjoint, un parent ou un enfant au Canada peut parfois vous parrainer.' + link('/parrainage-familial-canada/', 'Voir le parrainage'))])),
   ('Vous avez déjà donné votre argent ou vos papiers ?', '<div class="prose"><p>Arrêtez tout paiement, gardez les messages et les reçus, et prévenez votre banque et la police. Au Canada, le Centre antifraude reçoit aussi les signalements. Ne signez rien de plus avant d\'avoir fait vérifier le dossier : une fausse déclaration faite en votre nom peut vous nuire plus tard.</p><p>Avant de payer un consultant, vérifiez son numéro de permis dans le registre public du CCIC. Le nôtre est R705645.</p></div>')],
  fh='Questions fréquentes', faq=[
   ('Y a-t-il une loterie Canada en 2027 ?', "Non. Le Canada n'a pas de loterie d'immigration. Les sites qui proposent une inscription à la « loterie Canada 2027 » ne sont pas officiels."),
   ('Comment participer à la loterie canadienne ?', "Ce n'est pas possible, car elle n'existe pas. Pour immigrer, il faut répondre aux critères d'un programme : Entrée express, provinces, Québec, études, travail ou famille."),
   ("Un tirage Entrée express est-il une loterie ?", "Non. IRCC invite les candidats qui ont le plus de points, ou ceux d'une catégorie ciblée comme les francophones. Vous pouvez améliorer votre score."),
   ('Les Marocains peuvent-ils avoir un permis vacances-travail ?', "Pas avec un passeport marocain : le Maroc n'est pas un pays partenaire. Si vous avez aussi la nationalité d'un pays partenaire, comme la France, c'est à étudier."),
   ('Peut-on immigrer gratuitement au Canada ?', "Non. Il y a toujours des frais du gouvernement. Ils sont publics : nous les avons réunis sur notre page des frais officiels.")],
  rel=[('/calculateur-entree-express/', 'Calculer mes points'), ('/frais-officiels-immigration-canada/', 'Frais officiels'), ('/maroc/', 'Immigrer depuis le Maroc')], upd='Dernière mise à jour : 28 décembre 2026.'),
'en': dict(home=('/en/', 'Home'), crumb='Canada lottery: true or false?', title='Canada visa lottery 2027: true or false? | ATL Canada',
  desc='There is no lottery to immigrate to Canada. Here is where the confusion comes from, how to spot fake websites and the real pathways in 2027.',
  eb='True or false · 2027', h1='Canada immigration lottery: true or false?',
  lede='False. Canada does not hold any lottery for visas or permanent residence, in 2026 or in 2027. It selects candidates on their profile and their application.',
  wa=('Check an offer I received', 'Hello ATL Canada, I received an offer to immigrate to Canada and want to know if it is serious. Here is what I was offered: '), rdv=('/en/evaluate-my-case/', 'Assess my case'),
  body=[('Where does the confusion come from?', info([
     ('The green card lottery', 'It is a United States program, not a Canadian one. Entering that draw gives you no rights in Canada.'),
     ('Express Entry “draws”', 'The word is misleading: nothing is random. Candidates are ranked by points, and those above the required score are invited.'),
     ('The working holiday permit', 'Here there is a random draw, but only among young people from partner countries. Morocco is not one of them, and the permit is temporary.'),
     ('Sponsoring parents', 'Invitations have been drawn at random among registered families. You need a child or grandchild who is a citizen or permanent resident of Canada.')])),
   ('How do you spot a fake website?', info([
     ('You are told you have won', 'No Canadian visa can be won. A message of congratulations when you never applied is a scam.'),
     ('A visa or a job is guaranteed', 'No one can guarantee it. Only Canadian immigration officers decide.'),
     ('You are pressed to pay', 'Official fees are paid on the Government of Canada website, not by money transfer, gift card or payment to an individual.'),
     ('The address is not official', 'Government websites end in canada.ca or gc.ca. A free email address is never IRCC.')])),
   ('The real pathways to Canada', info([
     ('Permanent residence', 'Express Entry, the provinces and Quebec select on age, education, experience and languages.' + link('/en/express-entry/', 'See Express Entry')),
     ('Study', 'An admission, proof of funds and a clear plan.' + link('/en/study-in-canada-from-morocco/', 'See the 2027 calendar')),
     ('Work', 'A real job offer, from an employer that can be checked.' + link('/en/work-permit/', 'See work permits')),
     ('Family', 'A spouse, parent or child in Canada can sometimes sponsor you.' + link('/en/family-sponsorship/', 'See sponsorship'))])),
   ('Have you already given money or documents?', '<div class="prose"><p>Stop all payments, keep the messages and receipts, and tell your bank and the police. In Canada, the Canadian Anti-Fraud Centre also takes reports. Sign nothing more until the file has been checked: a false statement made in your name can harm you later.</p><p>Before paying a consultant, check the licence number in the public register of the CICC. Ours is R705645.</p></div>')],
  fh='Frequently asked questions', faq=[
   ('Is there a Canada lottery in 2027?', 'No. Canada has no immigration lottery. Websites that offer registration for the “Canada lottery 2027” are not official.'),
   ('How do I enter the Canadian visa lottery?', 'You cannot, because it does not exist. To immigrate, you must meet the criteria of a program: Express Entry, provinces, Quebec, study, work or family.'),
   ('Is an Express Entry draw a lottery?', 'No. IRCC invites the candidates with the most points, or those in a targeted category such as French speakers. You can improve your score.'),
   ('Can Moroccans get a working holiday permit?', 'Not with a Moroccan passport: Morocco is not a partner country. If you also hold the citizenship of a partner country, such as France, it is worth looking at.'),
   ('Can you immigrate to Canada for free?', 'No. There are always government fees. They are public: we have gathered them on our official fees page.')],
  rel=[('/en/express-entry-calculator/', 'Calculate my points'), ('/en/official-fees/', 'Official fees'), ('/en/immigrate-from-morocco/', 'Immigrate from Morocco')], upd='Last updated: December 28, 2026.'),
'ar': dict(home=('/ar/', 'الرئيسية'), crumb='قرعة كندا: صحيح أم خطأ؟', title='قرعة كندا 2027: صحيح أم خطأ؟ | ATL Canada',
  desc='لا توجد قرعة للهجرة إلى كندا. إليك مصدر هذا الخلط، وكيف تكتشف المواقع المزيفة، وما هي الطرق الحقيقية للهجرة في 2027.',
  eb='صحيح أم خطأ · 2027', h1='قرعة الهجرة إلى كندا 2027: صحيح أم خطأ؟',
  lede='خطأ. لا تنظم كندا أي قرعة للتأشيرات أو للإقامة الدائمة، لا في 2026 ولا في 2027. فهي تختار المرشحين حسب مؤهلاتهم وملفهم.',
  wa=('تحقق من عرض وصلني', 'مرحبا ATL Canada، وصلني عرض للهجرة إلى كندا وأريد أن أعرف هل هو جدي. هذا ما عُرض علي: '), rdv=('/ar/evaluate-my-case/', 'قيّم ملفك'),
  body=[('من أين يأتي هذا الخلط؟', info([
     ('قرعة البطاقة الخضراء', 'هي برنامج أمريكي وليس كنديًا. والتسجيل فيها لا يمنحك أي حق في كندا.'),
     ('«سحوبات» الدخول السريع', 'الكلمة مضللة، فلا مكان للحظ هنا. يُرتَّب المرشحون حسب النقاط، ويُدعى من يتجاوز الدرجة المطلوبة.'),
     ('تصريح عطلة-عمل', 'هنا توجد قرعة فعلًا، لكن بين شباب الدول الشريكة فقط. والمغرب ليس منها، كما أن هذا التصريح مؤقت.'),
     ('كفالة الوالدين', 'سبق أن أُرسلت الدعوات بالقرعة بين العائلات المسجلة. ويلزم أن يكون لك ابن أو حفيد مواطن أو مقيم دائم في كندا.')])),
   ('كيف تكتشف الموقع المزيف؟', info([
     ('يخبرونك بأنك فزت', 'لا تُربح أي تأشيرة كندية. ورسالة تهنئة دون أن تقدّم أي طلب هي عملية احتيال.'),
     ('يضمنون لك التأشيرة أو العمل', 'لا يمكن لأحد ضمان ذلك. فالقرار لموظفي الهجرة الكنديين وحدهم.'),
     ('يستعجلونك للدفع', 'تُدفع الرسوم الرسمية على موقع حكومة كندا، لا بتحويل الأموال ولا ببطاقات الهدايا ولا إلى حساب شخص عادي.'),
     ('العنوان غير رسمي', 'تنتهي مواقع الحكومة بـ canada.ca أو gc.ca. والبريد الإلكتروني المجاني لا يكون أبدًا بريد IRCC.')])),
   ('الطرق الحقيقية إلى كندا', info([
     ('الإقامة الدائمة', 'يختار الدخول السريع والمقاطعات وكيبيك المرشحين حسب السن والشهادة والخبرة واللغات.' + link('/ar/express-entry/', 'اطّلع على الدخول السريع')),
     ('الدراسة', 'قبول من مؤسسة، وإثبات للموارد المالية، ومشروع واضح.' + link('/ar/study-in-canada-from-morocco/', 'اطّلع على جدول 2027')),
     ('العمل', 'عرض عمل حقيقي من صاحب عمل يمكن التحقق منه.' + link('/ar/work-permit/', 'اطّلع على تصريح العمل')),
     ('العائلة', 'يمكن أحيانًا للزوج أو الوالد أو الابن المقيم في كندا أن يكفلك.' + link('/ar/family-sponsorship/', 'اطّلع على الكفالة'))])),
   ('هل سبق أن دفعت مالًا أو سلّمت وثائقك؟', '<div class="prose"><p>أوقف كل دفع، واحتفظ بالرسائل والإيصالات، وأخبر بنكك والشرطة. وفي كندا، يتلقى المركز الكندي لمكافحة الاحتيال البلاغات أيضًا. ولا توقّع أي شيء آخر قبل التحقق من الملف: فالتصريح الكاذب باسمك قد يضرك لاحقًا.</p><p>قبل أن تدفع لأي مستشار، تحقق من رقم ترخيصه في السجل العمومي للهيئة CCIC. ورقم ترخيصنا هو R705645.</p></div>')],
  fh='أسئلة شائعة', faq=[
   ('هل توجد قرعة كندا 2027؟', 'لا. ليس لدى كندا قرعة للهجرة. والمواقع التي تعرض التسجيل في «قرعة كندا 2027» ليست رسمية.'),
   ('كيف أسجّل في قرعة الهجرة إلى كندا؟', 'لا يمكن ذلك لأنها غير موجودة. للهجرة، يجب استيفاء شروط أحد البرامج: الدخول السريع أو المقاطعات أو كيبيك أو الدراسة أو العمل أو العائلة.'),
   ('هل سحب الدخول السريع قرعة؟', 'لا. تدعو IRCC المرشحين الأعلى نقاطًا، أو مرشحي فئة محددة مثل الناطقين بالفرنسية. ويمكنك تحسين درجتك.'),
   ('هل يمكن للمغاربة الحصول على تصريح عطلة-عمل؟', 'ليس بجواز سفر مغربي، لأن المغرب ليس من الدول الشريكة. وإذا كنت تحمل أيضًا جنسية دولة شريكة مثل فرنسا، فالأمر يستحق الدراسة.'),
   ('هل يمكن الهجرة إلى كندا مجانًا؟', 'لا. هناك دائمًا رسوم حكومية، وهي معلنة للجميع: جمعناها في صفحة الرسوم الرسمية.')],
  rel=[('/ar/express-entry-calculator/', 'احسب نقاطك'), ('/ar/official-fees/', 'الرسوم الرسمية'), ('/ar/immigrate-from-morocco/', 'الهجرة من المغرب')], upd='آخر تحديث: 28 ديسمبر 2026.')}
gen(X, DST, '2026-12-28')
llms(DST['fr'], f"- [Loterie Canada : vrai ou faux ?]({SITE}/{DST['fr']}): il n'existe pas de loterie d'immigration au Canada ; pièges et vraies voies · [English]({SITE}/{DST['en']}) · [العربية]({SITE}/{DST['ar']})\n")
print('build_lottery : 3 pages')
