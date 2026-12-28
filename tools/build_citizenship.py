#!/usr/bin/env python3
"""« Citoyenneté canadienne » (FR/EN/AR), aux adresses existantes. Gabarit : build_study.gen. Idempotent. Honoraires lus sur la page Honoraires.
Vérifié le 28 déc. 2026 (canada.ca) : 1 095 jours en 5 ans dont 730 comme résident permanent, demi-journées avant (max. 365) ; impôts 3 ans sur 5 si exigé ; langue niveau 4 (parler, écouter) et examen de 18 à 54 ans, 20 questions, 15 bonnes, 45 min, 3 essais en 30 jours ;
frais 653 $ (530 + 123, rajustés chaque 31 mars), mineur 100 $, certificat 75 $ ; norme de service 12 mois ; loi C-3 en vigueur depuis déc. 2025 (lien de 1 095 jours pour les parents nés à l'étranger).
À REVOIR le 31 mars : droit de citoyenneté."""
from build_study import info, a_, gen
from build_docs import tb
from build_process import steps, prose
from build_choose import P, fr, en
AD, MI, CE = 653, 100, 75; H = P['cit']; FAM = 2 * AD + 2 * MI
ar = lambda n: f'<bdi dir="ltr">{fr(n)}</bdi>'
st = lambda x: '<link rel="stylesheet" href="/assets/steps.css"><div class="st-t">' + x + '</div>'
n_ = lambda *p: '<div class="ch-n">' + prose(*p) + '</div>'
X = {
'fr': dict(home=('/', 'Accueil'), crumb='Citoyenneté canadienne', title='Citoyenneté canadienne 2027 : êtes-vous prêt ? | ATL Canada',
  desc="Citoyenneté canadienne : comment compter vos 1 095 jours, impôts, preuve de français, examen, enfants, prix, délai et erreurs à éviter.",
  eb='Citoyenneté · Résidents permanents', h1='Citoyenneté canadienne : pouvez-vous faire la demande ?', lede='Vous êtes résident permanent depuis au moins deux ans ? Vérifiez vos jours, vos impôts et votre preuve de langue avant de déposer.',
  wa=('Vérifier mon dossier', "Bonjour ATL Canada, je veux demander la citoyenneté. Résident permanent depuis : . Jours passés hors du Canada : . Enfants : ."), rdv=('/rendez-vous/', 'Prendre rendez-vous'),
  body=[('Les conditions en un coup d\'œil', st(tb(('Condition', 'Ce qu\'il faut'), [('Statut', 'Résident permanent, sans mesure de renvoi'), ('Présence', '1 095 jours au Canada en cinq ans'), ('Impôts', 'Trois années déclarées sur cinq, si vous deviez les produire'), ('Langue, de 18 à 54 ans', 'Niveau 4 en français ou en anglais'), ('Examen, de 18 à 54 ans', '15 bonnes réponses sur 20')])) + prose('Une carte de résident permanent expirée ne bloque pas la demande. C\'est le statut qui compte.')),
   ('Comment compter vos jours', info([('Après la résidence permanente', 'Chaque jour passé au Canada compte pour un jour. Il en faut au moins 730.'), ('Avant la résidence permanente', 'Chaque jour comme étudiant, travailleur ou visiteur compte pour une demi-journée, jusqu\'à 365 jours.'), ('Les voyages', 'Les jours passés hors du Canada ne comptent pas. Notez chaque sortie, même courte.'), ('Gardez une marge', 'Une erreur de quelques jours suffit pour un refus. Mieux vaut déposer avec plusieurs semaines de plus.')]) + n_('Exemple : deux ans d\'études au Canada donnent 365 jours. Avec deux ans comme résident permanent sans voyage, vous atteignez 1 095 jours.')),
   ('Prouver votre français ou votre anglais', info([('Un diplôme suffit souvent', 'Des études secondaires ou postsecondaires suivies en français ou en anglais, au Canada ou ailleurs.'), ('Sinon, un test', 'Un test reconnu, de niveau 4 à l\'oral et à l\'écoute. Aucun test d\'écriture n\'est exigé.'), ('Un cours reconnu', 'Certains cours de langue payés par le gouvernement donnent aussi une preuve.'), ('55 ans et plus, moins de 18 ans', 'Aucune preuve de langue et aucun examen.')])),
   ('Les cinq étapes', steps('Vous', 'Nous', [
     ('Le calcul', 'Vous nous donnez vos dates de voyage et vos passeports.', 'Nous comptons vos jours et vous disons à partir de quand déposer.', ''),
     ('Les preuves', 'Vous réunissez impôts, preuve de langue, passeports et photos.', 'Nous vérifions que tout concorde.', ''),
     ('Le dépôt', 'Vous relisez, signez et payez les frais.', 'Nous préparons et déposons la demande.', f'À payer au gouvernement : {fr(AD)} par adulte'),
     ('L\'examen', 'Vous étudiez le guide « Découvrir le Canada » et passez l\'examen en ligne.', 'Nous vous expliquons le déroulement et suivons le dossier.', '45 minutes, trois essais en 30 jours'),
     ('Le serment', 'Vous prêtez serment et recevez votre certificat.', 'Nous vous expliquons la suite : passeport et vote.', '')])),
   ('Et vos enfants ?', info([('Moins de 18 ans, avec vous', 'S\'ils sont résidents permanents, ils peuvent faire la demande en même temps qu\'un parent, sans compter leurs jours.'), ('Sans parent qui demande', 'C\'est possible aussi, mais l\'enfant doit alors remplir la condition de présence.'), ('Nés au Canada', 'Ils sont citoyens de naissance, sauf rares exceptions. Aucune demande à faire.'), ('Nés à l\'étranger d\'un parent canadien', 'Ils sont peut-être déjà citoyens. Les règles ont été élargies en décembre 2025. On demande alors un certificat.')])),
   ('Combien ça coûte ?', st(tb(('Dépense', 'Montant'), [('Adulte', fr(AD)), ('Enfant de moins de 18 ans', fr(MI)), ('Couple avec deux enfants', fr(FAM)), ('Certificat de citoyenneté', fr(CE)), ('Nos honoraires', 'dès ' + fr(H))])) + prose('Pas de biométrie à payer. Une partie des frais est révisée chaque année à la fin de mars. Taxes en sus sur nos honoraires. Voir ' + a_('/frais-officiels-immigration-canada/', 'tous les frais officiels') + '.')),
   ('Les erreurs qui retardent', info([('Déposer trop tôt', 'S\'il manque un seul jour à la date de signature, la demande est refusée.'), ('Oublier un voyage', 'Vos passeports et les registres frontaliers seront comparés à votre liste.'), ('Une preuve de langue absente', 'La demande vous revient sans être traitée.'), ('Cacher un problème', 'Une accusation ou une condamnation, au Canada ou ailleurs, doit être examinée avant le dépôt.')]))],
  fh='Questions fréquentes', faq=[('Combien de temps faut-il pour devenir citoyen canadien ?', 'Il faut d\'abord 1 095 jours au Canada en cinq ans. Ensuite, IRCC vise un traitement en douze mois environ, mais certains dossiers prennent plus de temps.'),
   ('Le temps passé comme étudiant compte-t-il ?', 'Oui, pour moitié. Deux ans comme étudiant donnent un an, soit le maximum de 365 jours.'),
   ('Puis-je voyager pendant le traitement ?', 'Oui. Gardez votre carte de résident permanent valide pour revenir, et soyez présent pour l\'examen, l\'entrevue et la cérémonie.'),
   ('Combien coûte la citoyenneté canadienne ?', f"{fr(AD)} par adulte et {fr(MI)} par enfant en frais du gouvernement. Nos honoraires commencent à {fr(H)}, taxes en sus."),
   ('Puis-je garder ma nationalité actuelle ?', 'Le Canada accepte la double nationalité. Vérifiez seulement si votre pays l\'accepte aussi.'),
   ('L\'examen est-il difficile ?', 'Il comporte 20 questions sur l\'histoire, les lois et les symboles du Canada. Il faut 15 bonnes réponses. Tout vient du guide officiel gratuit.'),
   ('Ai-je besoin d\'un passeport canadien après le serment ?', 'Oui, pour revenir au Canada en avion. Votre carte de résident permanent n\'est plus valable une fois que vous êtes citoyen.'),
   ('Garantissez-vous la citoyenneté ?', 'Non, personne ne le peut : la décision appartient à IRCC. Nous vérifions que votre dossier est prêt avant de le déposer.')],
  rel=[('/documents-a-preparer-immigration-canada/#cit', 'Documents à préparer'), ('/residence-permanente-canada/', 'Résidence permanente'), ('/dossiers-en-attente-ircc/', 'Dossiers en attente')], upd='Dernière mise à jour : 28 décembre 2026.'),
'en': dict(home=('/en/', 'Home'), crumb='Canadian citizenship', title='Canadian citizenship 2027: are you ready? | ATL Canada',
  desc='Canadian citizenship: how to count your 1,095 days, taxes, language proof, the test, children, cost, timing and mistakes to avoid.',
  eb='Citizenship · Permanent residents', h1='Canadian citizenship: can you apply?', lede='Have you been a permanent resident for at least two years? Check your days, your taxes and your language proof before you apply.',
  wa=('Check my file', 'Hello ATL Canada, I want to apply for citizenship. Permanent resident since: . Days spent outside Canada: . Children: .'), rdv=('/en/book-consultation/', 'Book a consultation'),
  body=[('The requirements at a glance', st(tb(('Requirement', 'What you need'), [('Status', 'Permanent resident, with no removal order'), ('Presence', '1,095 days in Canada in five years'), ('Taxes', 'Three years filed out of five, if you had to file'), ('Language, ages 18 to 54', 'Level 4 in English or French'), ('Test, ages 18 to 54', '15 correct answers out of 20')])) + prose('An expired permanent resident card does not block the application. It is the status that counts.')),
   ('How to count your days', info([('After permanent residence', 'Each day spent in Canada counts as one day. You need at least 730 of them.'), ('Before permanent residence', 'Each day as a student, worker or visitor counts as half a day, up to 365 days.'), ('Trips', 'Days spent outside Canada do not count. Write down every trip, even a short one.'), ('Keep a margin', 'A mistake of a few days is enough for a refusal. It is better to apply with several extra weeks.')]) + n_('Example: two years of study in Canada give you 365 days. With two years as a permanent resident and no trips, you reach 1,095 days.')),
   ('Proving your English or French', info([('A diploma is often enough', 'Secondary or post-secondary studies completed in English or French, in Canada or elsewhere.'), ('Otherwise, a test', 'An approved test, at level 4 in speaking and listening. No writing test is required.'), ('A recognized course', 'Some government-funded language courses also give you proof.'), ('55 and over, under 18', 'No language proof and no test.')])),
   ('The five steps', steps('You', 'We', [
     ('The calculation', 'You give us your travel dates and passports.', 'We count your days and tell you when you can apply.', ''),
     ('The evidence', 'You gather taxes, language proof, passports and photos.', 'We check that everything matches.', ''),
     ('Filing', 'You review, sign and pay the fees.', 'We prepare and file the application.', f'To pay to the government: {en(AD)} per adult'),
     ('The test', 'You study the guide "Discover Canada" and take the test online.', 'We explain how it works and follow the file.', '45 minutes, three attempts in 30 days'),
     ('The oath', 'You take the oath and receive your certificate.', 'We explain what comes next: passport and voting.', '')])),
   ('What about your children?', info([('Under 18, with you', 'If they are permanent residents, they can apply at the same time as a parent, without counting their days.'), ('With no parent applying', 'This is also possible, but the child must then meet the presence requirement.'), ('Born in Canada', 'They are citizens by birth, with rare exceptions. No application is needed.'), ('Born abroad to a Canadian parent', 'They may already be citizens. The rules were widened in December 2025. You then apply for a certificate.')])),
   ('How much does it cost?', st(tb(('Expense', 'Amount'), [('Adult', en(AD)), ('Child under 18', en(MI)), ('Couple with two children', en(FAM)), ('Citizenship certificate', en(CE)), ('Our fees', 'from ' + en(H))])) + prose('There are no biometrics to pay. Part of the fee is revised every year at the end of March. Taxes on our fees are extra. See ' + a_('/en/official-fees/', 'all official fees') + '.')),
   ('Mistakes that cause delays', info([('Applying too early', 'If a single day is missing on the date you sign, the application is refused.'), ('Forgetting a trip', 'Your passports and border records will be compared with your list.'), ('Missing language proof', 'The application is returned to you without being processed.'), ('Hiding a problem', 'A charge, a conviction or trouble with the law outside Canada must be reviewed before you apply.')]))],
  fh='Frequently asked questions', faq=[('How long does it take to become a Canadian citizen?', 'First you need 1,095 days in Canada in five years. Then IRCC aims to process the application in about twelve months, but some files take longer.'),
   ('Does time spent as a student count?', 'Yes, by half. Two years as a student give you one year, which is the maximum of 365 days.'),
   ('Can I travel while my application is processed?', 'Yes. Keep your permanent resident card valid so you can return, and be present for the test, interview and ceremony.'),
   ('How much does Canadian citizenship cost?', f"{en(AD)} per adult and {en(MI)} per child in government fees. Our fees start at {en(H)}, plus taxes."),
   ('Can I keep my current nationality?', 'Canada accepts dual nationality. Just check whether your country does too.'),
   ('Is the test difficult?', 'It has 20 questions on the history, laws and symbols of Canada. You need 15 correct answers. Everything comes from the free official guide.'),
   ('Do I need a Canadian passport after the oath?', 'Yes, to return to Canada by air. Your permanent resident card is no longer valid once you are a citizen.'),
   ('Do you guarantee citizenship?', 'No, nobody can: the decision belongs to IRCC. We check that your file is ready before we submit it.')],
  rel=[('/en/documents-checklist/#cit', 'Documents to prepare'), ('/en/permanent-residence/', 'Permanent residence'), ('/en/pending-applications/', 'Pending applications')], upd='Last updated: December 28, 2026.'),
'ar': dict(home=('/ar/', 'الرئيسية'), crumb='الجنسية الكندية', title='الجنسية الكندية 2027: هل أنت جاهز؟ | ATL Canada',
  desc='الجنسية الكندية: كيف تحسب 1 095 يومًا، والضرائب، وإثبات اللغة، والاختبار، والأبناء، والسعر، والمدة، والأخطاء التي يجب تجنبها.',
  eb='الجنسية · المقيمون الدائمون', h1='الجنسية الكندية: هل يمكنك تقديم الطلب؟', lede='هل أنت مقيم دائم منذ سنتين على الأقل؟ تحقق من أيامك وضرائبك وإثبات لغتك قبل الإيداع.',
  wa=('تحقق من ملفي', 'مرحبا ATL Canada، أريد طلب الجنسية. مقيم دائم منذ: . الأيام خارج كندا: . الأبناء: .'), rdv=('/ar/book-consultation/', 'احجز موعدًا'),
  body=[('الشروط في لمحة', st(tb(('الشرط', 'المطلوب'), [('الوضع', 'مقيم دائم دون قرار ترحيل'), ('الحضور', '1 095 يومًا في كندا خلال خمس سنوات'), ('الضرائب', 'التصريح عن ثلاث سنوات من خمس إذا كان واجبًا عليك'), ('اللغة، من 18 إلى 54 سنة', 'المستوى 4 بالفرنسية أو الإنجليزية'), ('الاختبار، من 18 إلى 54 سنة', '15 إجابة صحيحة من 20')])) + prose('انتهاء صلاحية بطاقة الإقامة الدائمة لا يمنع الطلب. المهم هو الوضع نفسه.')),
   ('كيف تحسب أيامك', info([('بعد الإقامة الدائمة', 'كل يوم في كندا يُحسب يومًا كاملًا. ويلزم 730 يومًا على الأقل.'), ('قبل الإقامة الدائمة', 'كل يوم كطالب أو عامل أو زائر يُحسب نصف يوم، حتى 365 يومًا.'), ('الأسفار', 'لا تُحسب الأيام خارج كندا. سجّل كل خروج ولو كان قصيرًا.'), ('احتفظ بهامش', 'خطأ من بضعة أيام يكفي للرفض. من الأفضل الإيداع مع عدة أسابيع إضافية.')]) + n_('مثال: سنتان من الدراسة في كندا تمنحان 365 يومًا. ومع سنتين كمقيم دائم دون سفر، تبلغ 1 095 يومًا.')),
   ('إثبات الفرنسية أو الإنجليزية', info([('تكفي شهادة في الغالب', 'دراسة ثانوية أو جامعية بالفرنسية أو الإنجليزية، في كندا أو خارجها.'), ('وإلا فاختبار', 'اختبار معتمد بالمستوى 4 في التحدث والاستماع. ولا يُطلب اختبار في الكتابة.'), ('دورة معترف بها', 'بعض دورات اللغة الممولة من الحكومة تمنح إثباتًا أيضًا.'), ('55 سنة فأكثر، وأقل من 18 سنة', 'لا إثبات للغة ولا اختبار.')])),
   ('المراحل الخمس', steps('أنت', 'نحن', [
     ('الحساب', 'تعطينا تواريخ أسفارك وجوازات سفرك.', 'نحسب أيامك ونخبرك متى يمكنك الإيداع.', ''),
     ('الإثباتات', 'تجمع الضرائب وإثبات اللغة والجوازات والصور.', 'نتأكد من تطابق كل المعلومات.', ''),
     ('الإيداع', 'تراجع وتوقّع وتدفع الرسوم.', 'نُعدّ الطلب ونودعه.', f'تدفع للحكومة: {ar(AD)} لكل بالغ'),
     ('الاختبار', 'تدرس دليل Discover Canada وتجتاز الاختبار عبر الإنترنت.', 'نشرح لك كيف يجري ونتابع الملف.', '45 دقيقة وثلاث محاولات خلال 30 يومًا'),
     ('القَسَم', 'تؤدي القسم وتستلم شهادتك.', 'نشرح لك ما بعده: الجواز والتصويت.', '')])),
   ('وماذا عن أبنائك؟', info([('أقل من 18 سنة، معك', 'إذا كانوا مقيمين دائمين، يمكنهم تقديم الطلب مع أحد الوالدين دون حساب أيامهم.'), ('دون والد يقدّم الطلب', 'ممكن أيضًا، لكن يجب أن يستوفي الابن شرط الحضور.'), ('مولودون في كندا', 'هم مواطنون بالولادة مع استثناءات نادرة. ولا حاجة إلى أي طلب.'), ('مولودون في الخارج لوالد كندي', 'قد يكونون مواطنين أصلًا. فقد توسعت القواعد في ديسمبر 2025. وعندها تُطلب شهادة الجنسية.')])),
   ('كم التكلفة؟', st(tb(('المصروف', 'المبلغ'), [('بالغ', ar(AD)), ('ابن أقل من 18 سنة', ar(MI)), ('زوجان مع طفلين', ar(FAM)), ('شهادة الجنسية', ar(CE)), ('أتعابنا', 'من ' + ar(H))])) + prose('لا توجد رسوم بصمات. ويُراجَع جزء من الرسوم كل سنة في نهاية مارس. ودون احتساب الضرائب على أتعابنا. اطّلع على ' + a_('/ar/official-fees/', 'كل الرسوم الرسمية') + '.')),
   ('أخطاء تؤخر الملف', info([('الإيداع المبكر', 'إذا نقص يوم واحد في تاريخ التوقيع، يُرفض الطلب.'), ('نسيان سفر', 'تُقارن جوازاتك وسجلات الحدود بقائمتك.'), ('غياب إثبات اللغة', 'يُعاد إليك الطلب دون معالجة.'), ('إخفاء مشكلة', 'يجب دراسة أي تهمة أو إدانة أو مشكلة قضائية خارج كندا قبل الإيداع.')]))],
  fh='أسئلة شائعة', faq=[('كم يلزم من الوقت للحصول على الجنسية الكندية؟', 'يلزم أولًا 1 095 يومًا في كندا خلال خمس سنوات. ثم تهدف IRCC إلى معالجة الطلب في حوالي اثني عشر شهرًا، لكن بعض الملفات تستغرق وقتًا أطول.'),
   ('هل يُحسب الوقت الذي قضيته كطالب؟', 'نعم، بالنصف. سنتان كطالب تمنحان سنة واحدة، وهي الحد الأقصى أي 365 يومًا.'),
   ('هل يمكنني السفر خلال معالجة الطلب؟', 'نعم. حافظ على صلاحية بطاقة الإقامة الدائمة لتتمكن من العودة، وكن حاضرًا في الاختبار والمقابلة والحفل.'),
   ('كم تكلّف الجنسية الكندية؟', f"{ar(AD)} لكل بالغ و{ar(MI)} لكل طفل من رسوم الحكومة. وتبدأ أتعابنا من {ar(H)} دون الضرائب."),
   ('هل يمكنني الاحتفاظ بجنسيتي الحالية؟', 'تقبل كندا ازدواج الجنسية. تحقق فقط هل يقبله بلدك أيضًا.'),
   ('هل الاختبار صعب؟', 'يتضمن 20 سؤالًا عن تاريخ كندا وقوانينها ورموزها. وتلزم 15 إجابة صحيحة. وكل شيء مأخوذ من الدليل الرسمي المجاني.'),
   ('هل أحتاج إلى جواز سفر كندي بعد القسم؟', 'نعم، للعودة إلى كندا جوًا. فبطاقة الإقامة الدائمة لا تعود صالحة بعد أن تصبح مواطنًا.'),
   ('هل تضمنون الجنسية؟', 'لا، ولا أحد يستطيع ذلك: القرار يعود إلى IRCC. نحن نتأكد أن ملفك جاهز قبل إيداعه.')],
  rel=[('/ar/documents-checklist/#cit', 'الوثائق المطلوبة'), ('/ar/permanent-residence/', 'الإقامة الدائمة'), ('/ar/pending-applications/', 'الطلبات قيد الانتظار')], upd='آخر تحديث: 28 ديسمبر 2026.')}
if __name__ == '__main__':
    gen(X, {'fr': 'citoyennete-canadienne/', 'en': 'en/citizenship/', 'ar': 'ar/canadian-citizenship/'}, '2026-12-28')
    print('build_citizenship : 3 pages')
