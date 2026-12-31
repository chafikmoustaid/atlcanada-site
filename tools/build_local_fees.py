#!/usr/bin/env python3
"""Deux pages FR/EN/AR choisies d'après Search Console (28 déc. 2026) : « Frais de résidence permanente » et « Consultant en immigration à Casablanca ».
Gabarit : build_study.gen. Montants : liste d'IRCC (1er déc. 2026) ; honoraires : page Honoraires. Idempotent, lancé après build_lottery.py."""
from build_study import sec, info, a_, gen, llms, SITE
from price_pages import tb, PR, SPO, B1, B2
if (PR, SPO, B1, B2) != (1590, 1260, 85, 170): raise SystemExit('build_local_fees.py : un frais officiel a changé, revoir les totaux')
ul = lambda it: '<div class="prose"><ul>' + ''.join(f'<li>{x}</li>' for x in it) + '</ul></div>'
N = '\u00a0'; D = lambda x: x.replace('_', N) + N + '$'; note = lambda t: f'<p class="note">{t}</p>'; ar = lambda x: f'<bdi dir="ltr">{D(x)}</bdi>'
RP = {'fr': 'frais-residence-permanente-canada/', 'en': 'en/permanent-residence-fees/', 'ar': 'ar/permanent-residence-fees/'}
X = {
'fr': dict(home=('/', 'Accueil'), crumb='Frais de résidence permanente', title='Frais résidence permanente Canada : 1 590 $ | ATL Canada',
  desc="Frais de résidence permanente au Canada : 1 590 $ par adulte avec Entrée express, 1 260 $ en parrainage, 270 $ par enfant. Totaux par famille, quand payer.",
  eb='Budget · à jour au 22 décembre 2026', h1='Frais de résidence permanente au Canada : combien prévoir ?',
  lede=f"Avec Entrée express ou un programme des provinces, comptez {D('1_590')} par adulte et {D('270')} par enfant, plus la biométrie. Pour le parrainage d'un conjoint, comptez {D('1_260')}.",
  wa=('Estimer mon budget', "Bonjour ATL Canada, j'aimerais connaître le budget pour ma résidence permanente. Programme visé : . Nombre de personnes : ."), rdv=('/budget-immigration-canada/', 'Calculer mon budget'),
  body=[('Les frais du gouvernement, par personne', tb(('Demande', 'Frais'), [('Entrée express ou candidat des provinces, demandeur principal', D('1_590')), ('Conjoint qui accompagne', D('1_590')), ('Enfant à charge', D('270')), ('Parrainage d\'un époux ou conjoint', D('1_260')), ('Parent ou grand-parent, par personne (en pause)', D('1_260')), ('Parrainage d\'un enfant à charge', D('180')), ('Gens d\'affaires, demandeur principal', D('2_495')), ('Biométrie, une personne', D('85')), ('Biométrie, famille de deux personnes ou plus', D('170'))])
     + note("Les montants pour adultes comprennent les 600 $ du droit de résidence permanente. Les enfants à charge ne paient pas ce droit.")),
   ('Le total pour votre famille', tb(('Votre situation', 'Total', 'Calcul'), [('Entrée express, une personne', D('1_675'), '1590 + 85'), ('Entrée express, couple', D('3_350'), '2 × 1590 + 170'), ('Entrée express, couple et un enfant', D('3_620'), '2 × 1590 + 270 + 170'), ('Entrée express, couple et deux enfants', D('3_890'), '2 × 1590 + 2 × 270 + 170'), ('Conjoint parrainé', D('1_345'), '1260 + 85'), ('Deux parents ensemble (en pause)', D('2_690'), '2 × 1260 + 170')])
     + note('Frais du gouvernement fédéral seulement, biométrie comprise. Le total est plus bas si la biométrie n\'est pas exigée.')),
   ('Quand payer, et que peut-on récupérer ?', info([
     ('Au dépôt', "Les frais de traitement se paient en ligne quand vous envoyez la demande. Sans eux, le dossier n'est pas traité."),
     ('Les 600 $ peuvent attendre', "Le droit de résidence permanente peut être payé plus tard, quand IRCC le demande. Le payer dès le départ évite un délai."),
     ('En cas de refus', "Les 600 $ du droit de résidence permanente sont remboursés. Les frais de traitement ne le sont pas une fois l'étude commencée."),
     ('Les frais changent', "IRCC révise ses montants régulièrement. C'est le tarif en vigueur le jour du paiement qui compte.")])),
   ('Les autres dépenses à prévoir', ul(['Le test de langue, en français, en anglais ou les deux.', "L'évaluation de vos diplômes étrangers, pour la plupart des dossiers économiques.", "L'examen médical et les certificats de police.", 'Les traductions, si vos documents ne sont ni en français ni en anglais.', "Les frais de la province ou du Québec, s'il y a lieu : le Certificat de sélection du Québec (CSQ) se paie à part.", "La preuve de fonds : ce n'est pas une dépense, mais cet argent doit être disponible."])),
   ('Et nos honoraires ?', '<div class="prose"><p>' + f"Ils sont séparés des frais du gouvernement et commencent à {D('2_150')} pour Entrée express, {D('2_950')} ou {D('3_000')} pour un candidat des provinces, avec ou sans Entrée express, et {D('2_200')} pour le parrainage d'un conjoint. Chaque membre de la famille en plus : {D('400')}. Le devis final est écrit, après la consultation." + '</p><p>' + a_('/honoraires/', 'Voir tous les honoraires') + ' · ' + a_('/frais-officiels-immigration-canada/', 'Liste complète des frais IRCC') + '</p></div>')],
  fh='Questions fréquentes', faq=[
   ('Combien coûte la résidence permanente au Canada ?', "1 675 $ en frais du gouvernement pour une personne seule avec Entrée express : 1 590 $ de frais et 85 $ de biométrie. Pour un couple, le total est de 3 350 $."),
   ('Quels sont les frais pour Entrée express ?', "Créer un profil est gratuit. Vous payez seulement après l'invitation, au dépôt de la demande : 1 590 $ par adulte et 270 $ par enfant, plus la biométrie."),
   ("Qu'est-ce que le droit de résidence permanente ?", "Ce sont 600 $ par adulte, à payer avant de devenir résident permanent. Ils sont déjà compris dans les 1 590 $ et sont remboursés si la demande est refusée."),
   ('Combien coûte le parrainage de mon conjoint ?', "1 260 $ en frais du gouvernement, plus 85 $ de biométrie. Un enfant à charge ajoute 180 $."),
   ('Peut-on payer en plusieurs fois ?', "En partie : les 600 $ du droit de résidence permanente peuvent être payés plus tard. Les frais de traitement se paient en une seule fois, au dépôt.")],
  rel=[('/residence-permanente-canada/', 'Résidence permanente'), ('/entree-express-canada/', 'Entrée express'), ('/parrainage-familial-canada/', 'Parrainage familial')], upd='Dernière mise à jour : 29 décembre 2026.'),
'en': dict(home=('/en/', 'Home'), crumb='Permanent residence fees', title='Canada PR application fees: $1,590 per adult | ATL Canada',
  desc='Canada permanent residence fees: $1,590 per adult with Express Entry, $1,260 for sponsorship, $270 per child. Family totals, when to pay and refunds.',
  eb='Budget · up to date as of December 22, 2026', h1='Canada permanent residence fees: how much should you plan?',
  lede='With Express Entry or a provincial program, plan $1,590 per adult and $270 per child, plus biometrics. To sponsor a spouse, plan $1,260.',
  wa=('Estimate my budget', 'Hello ATL Canada, I would like to know the budget for my permanent residence. Program: . Number of people: .'), rdv=('/en/budget-calculator/', 'Calculate my budget'),
  body=[('Government fees, per person', tb(('Application', 'Fee'), [('Express Entry or provincial nominee, principal applicant', '$1,590'), ('Accompanying spouse or partner', '$1,590'), ('Dependent child', '$270'), ('Sponsored spouse or partner', '$1,260'), ('Parent or grandparent, per person (paused)', '$1,260'), ('Sponsored dependent child', '$180'), ('Business immigration, principal applicant', '$2,495'), ('Biometrics, one person', '$85'), ('Biometrics, family of two or more', '$170')])
     + note('Adult amounts include the $600 right of permanent residence fee. Dependent children do not pay it.')),
   ('The total for your family', tb(('Your situation', 'Total', 'Calculation'), [('Express Entry, one person', '$1,675', '1,590 + 85'), ('Express Entry, couple', '$3,350', '2 × 1,590 + 170'), ('Express Entry, couple with one child', '$3,620', '2 × 1,590 + 270 + 170'), ('Express Entry, couple with two children', '$3,890', '2 × 1,590 + 2 × 270 + 170'), ('Sponsored spouse', '$1,345', '1,260 + 85'), ('Two parents together (paused)', '$2,690', '2 × 1,260 + 170')])
     + note('Federal government fees only, biometrics included. The total is lower if biometrics are not required.')),
   ('When do you pay, and what is refunded?', info([
     ('When you apply', 'Processing fees are paid online when you submit the application. Without them, the file is not processed.'),
     ('The $600 can wait', 'The right of permanent residence fee can be paid later, when IRCC asks for it. Paying it at the start avoids a delay.'),
     ('If you are refused', 'The $600 right of permanent residence fee is refunded. Processing fees are not, once processing has started.'),
     ('Fees change', 'IRCC reviews its fees regularly. The amount in force on the day you pay is the one that counts.')])),
   ('Other costs to plan for', ul(['The language test, in French, in English or both.', 'The assessment of your foreign diplomas, for most economic applications.', 'The medical exam and police certificates.', 'Translations, if your documents are not in English or French.', 'Provincial or Quebec fees, if any: the Quebec Selection Certificate (CSQ) is paid separately.', 'Proof of funds: it is not an expense, but the money must be available.'])),
   ('What about our fees?', '<div class="prose"><p>They are separate from government fees and start at $2,150 for Express Entry, $2,950 or $3,000 for a provincial nominee, with or without Express Entry, and $2,200 to sponsor a spouse. Each additional family member: $400. The final quote is in writing, after the consultation.</p><p>' + a_('/en/fees/', 'See all our fees') + ' · ' + a_('/en/official-fees/', 'Full IRCC fees list') + '</p></div>')],
  fh='Frequently asked questions', faq=[
   ('How much does permanent residence in Canada cost?', '$1,675 in government fees for one person with Express Entry: $1,590 in fees and $85 for biometrics. For a couple, the total is $3,350.'),
   ('What are the Express Entry fees?', 'Creating a profile is free. You pay only after the invitation, when you submit the application: $1,590 per adult and $270 per child, plus biometrics.'),
   ('What is the right of permanent residence fee?', 'It is $600 per adult, to be paid before becoming a permanent resident. It is already included in the $1,590 and is refunded if the application is refused.'),
   ('How much does it cost to sponsor my spouse?', '$1,260 in government fees, plus $85 for biometrics. A dependent child adds $180.'),
   ('Can I pay in instalments?', 'Partly: the $600 right of permanent residence fee can be paid later. Processing fees are paid all at once, when you apply.')],
  rel=[('/en/permanent-residence/', 'Permanent residence'), ('/en/express-entry/', 'Express Entry'), ('/en/family-sponsorship/', 'Family sponsorship')], upd='Last updated: December 29, 2026.'),
'ar': dict(home=('/ar/', 'الرئيسية'), crumb='رسوم الإقامة الدائمة', title='رسوم الإقامة الدائمة في كندا: التكلفة للعائلة | ATL Canada',
  desc='رسوم الإقامة الدائمة في كندا للبالغ وللطفل، عبر الدخول السريع أو الكفالة، مع المجموع حسب العائلة، ومتى تدفع، وما الذي يُسترد في حالة الرفض.',
  eb='الميزانية · محدّثة في 22 ديسمبر 2026', h1='رسوم الإقامة الدائمة في كندا: كم يجب أن تجهّز؟',
  lede=f"مع الدخول السريع أو برامج المقاطعات، احسب {ar('1_590')} لكل بالغ و{ar('270')} لكل طفل، إضافة إلى البيانات البيومترية. ولكفالة الزوج أو الزوجة، احسب {ar('1_260')}.",
  wa=('قدّر ميزانيتي', 'مرحبا ATL Canada، أريد معرفة ميزانية الإقامة الدائمة. البرنامج: . عدد الأشخاص: .'), rdv=('/ar/budget-calculator/', 'احسب ميزانيتي'),
  body=[('الرسوم الحكومية للشخص الواحد', tb(('الطلب', 'الرسوم'), [('الدخول السريع أو مرشح مقاطعة، صاحب الطلب', D('1_590')), ('الزوج أو الزوجة المرافق', D('1_590')), ('طفل معال', D('270')), ('كفالة زوج أو زوجة', D('1_260')), ('أحد الوالدين أو الأجداد، للشخص (متوقف مؤقتًا)', D('1_260')), ('كفالة طفل معال', D('180')), ('هجرة الأعمال، صاحب الطلب', D('2_495')), ('البيانات البيومترية، شخص واحد', D('85')), ('البيانات البيومترية، عائلة من شخصين فأكثر', D('170'))])
     + note(f"مبالغ البالغين تشمل رسم حق الإقامة الدائمة وقدره {ar('600')}. ولا يدفعه الأطفال المعالون.")),
   ('المجموع لعائلتك', tb(('وضعك', 'المجموع', 'الحساب'), [('الدخول السريع، شخص واحد', D('1_675'), '1590 + 85'), ('الدخول السريع، زوجان', D('3_350'), '2 × 1590 + 170'), ('الدخول السريع، زوجان وطفل', D('3_620'), '2 × 1590 + 270 + 170'), ('الدخول السريع، زوجان وطفلان', D('3_890'), '2 × 1590 + 2 × 270 + 170'), ('كفالة زوج أو زوجة', D('1_345'), '1260 + 85'), ('الوالدان معًا (متوقف مؤقتًا)', D('2_690'), '2 × 1260 + 170')])
     + note('رسوم الحكومة الفيدرالية فقط، مع البيانات البيومترية. ويقل المجموع إذا لم تكن البيانات البيومترية مطلوبة.')),
   ('متى تدفع، وما الذي يُسترد؟', info([
     ('عند تقديم الطلب', 'تُدفع رسوم المعالجة عبر الإنترنت عند إرسال الطلب. وبدونها لا يُعالَج الملف.'),
     ('رسم حق الإقامة يمكن تأجيله', f"يمكن دفع مبلغ {ar('600')} لاحقًا عندما تطلبه IRCC. ودفعه من البداية يجنّبك التأخير."),
     ('في حالة الرفض', f"يُسترد رسم حق الإقامة الدائمة وقدره {ar('600')}. أما رسوم المعالجة فلا تُسترد بعد بدء دراسة الملف."),
     ('الرسوم تتغير', 'تراجع IRCC رسومها بانتظام. والمبلغ المعتمد هو المعمول به يوم الدفع.')])),
   ('مصاريف أخرى يجب توقعها', ul(['اختبار اللغة، بالفرنسية أو الإنجليزية أو كلتيهما.', 'تقييم شهاداتك الأجنبية في معظم الملفات الاقتصادية.', 'الفحص الطبي وشهادات الشرطة.', 'الترجمة إذا لم تكن وثائقك بالفرنسية أو الإنجليزية.', 'رسوم المقاطعة أو كيبيك عند الاقتضاء: تُدفع شهادة اختيار كيبيك (CSQ) على حدة.', 'إثبات الموارد المالية: ليس مصروفًا، لكن يجب أن يكون هذا المال متوفرًا.'])),
   ('وماذا عن أتعابنا؟', '<div class="prose"><p>' + f"هي منفصلة عن الرسوم الحكومية، وتبدأ من {ar('2_150')} للدخول السريع، و{ar('2_950')} أو {ar('3_000')} لمرشح مقاطعة، مع الدخول السريع أو دونه، و{ar('2_200')} لكفالة الزوج أو الزوجة. ولكل فرد إضافي من العائلة {ar('400')}. ويكون السعر النهائي مكتوبًا بعد الاستشارة." + '</p><p>' + a_('/ar/fees/', 'كل الأتعاب') + ' · ' + a_('/ar/official-fees/', 'لائحة رسوم IRCC الكاملة') + '</p></div>')],
  fh='أسئلة شائعة', faq=[
   ('كم تكلفة الإقامة الدائمة في كندا؟', f"{D('1_675')} رسومًا حكومية لشخص واحد عبر الدخول السريع، مع البيانات البيومترية. وللزوجين يبلغ المجموع {D('3_350')}."),
   ('ما رسوم الدخول السريع؟', f"إنشاء الملف الشخصي مجاني. ولا تدفع إلا بعد الدعوة عند تقديم الطلب: {D('1_590')} لكل بالغ و{D('270')} لكل طفل، إضافة إلى البيانات البيومترية."),
   ('ما هو رسم حق الإقامة الدائمة؟', f"هو {D('600')} لكل بالغ، يُدفع قبل الحصول على الإقامة الدائمة. وهو مشمول في مبلغ {D('1_590')} ويُسترد إذا رُفض الطلب."),
   ('كم تكلفة كفالة زوجي أو زوجتي؟', f"{D('1_260')} رسومًا حكومية، إضافة إلى {D('85')} للبيانات البيومترية. ويضيف الطفل المعال {D('180')}."),
   ('هل يمكن الدفع على دفعات؟', f"جزئيًا: يمكن دفع رسم حق الإقامة وقدره {D('600')} لاحقًا. أما رسوم المعالجة فتُدفع مرة واحدة عند تقديم الطلب.")],
  rel=[('/ar/permanent-residence/', 'الإقامة الدائمة'), ('/ar/express-entry/', 'الدخول السريع'), ('/ar/family-sponsorship/', 'كفالة العائلة')], upd='آخر تحديث: 29 ديسمبر 2026.')}
gen(X, RP, '2026-12-29')
llms(RP['fr'], f"- [Frais de résidence permanente au Canada]({SITE}/{RP['fr']}): montants par personne, totaux par famille, remboursement · [English]({SITE}/{RP['en']}) · [العربية]({SITE}/{RP['ar']})\n")

CA = {'fr': 'consultant-immigration-casablanca/', 'en': 'en/immigration-consultant-casablanca/', 'ar': 'ar/immigration-consultant-casablanca/'}
reg = 'https://registre.college-ic.ca/Public-Register-FR/Licensee/Profile.aspx?ID=10629'
ext = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener" style="text-decoration:underline">{t}</a>'
Y = {
'fr': dict(home=('/', 'Accueil'), crumb='Consultant en immigration à Casablanca', title='Consultant immigration Canada à Casablanca | ATL Canada',
  desc="Consultant réglementé (CRIC R705645) pour Casablanca et tout le Maroc. Consultation à distance par téléphone, WhatsApp ou vidéo, dès 50 $. Paiement au Maroc.",
  eb='Casablanca et tout le Maroc · à distance', h1="Consultant en immigration au Canada, pour Casablanca et tout le Maroc",
  lede="Vous parlez directement avec un consultant réglementé, sans vous déplacer. Tout se fait par téléphone, en vidéo et sur WhatsApp, de Casablanca ou d'ailleurs.",
  wa=('Écrire sur WhatsApp', 'Bonjour ATL Canada, je suis au Maroc et je voudrais un rendez-vous. Mon projet : . Ma ville : .'), rdv=('/rendez-vous/', 'Prendre rendez-vous'),
  body=[('Comment ça marche depuis le Maroc', info([
     ('Tout à distance', "Téléphone, WhatsApp ou vidéo. Vous envoyez vos documents en ligne et nous fixons l'heure selon l'heure du Maroc."),
     ('Paiement au Maroc', 'Vous payez par virement instantané, depuis votre banque marocaine.'),
     ('Trois langues', 'Nous travaillons en français, en arabe et en anglais. Vous choisissez.'),
     ('Un seul numéro', 'Appel ou WhatsApp : <bdi dir="ltr">+1 514 295 6635</bdi>. Écrivez sur WhatsApp : c\'est gratuit depuis le Maroc avec une connexion Internet.')])),
   ('Les étapes, du premier message à la décision', info([
     ('1. Vous nous écrivez', 'Sur WhatsApp, vous nous donnez votre projet et votre ville, et nous fixons un rendez-vous.'),
     ('2. Consultation de 30 minutes', 'Nous regardons votre situation et vous disons franchement ce qui est possible et ce qui ne l\'est pas.'),
     ('3. Entente écrite', 'Vous connaissez le prix et les services avant le début du travail. Rien ne commence sans votre accord.'),
     ('4. Préparation du dossier', 'Vous recevez la liste des documents. Le travail commence dans les 3 jours ouvrables après leur réception complète.'),
     ('5. Dépôt et suivi', 'Nous déposons la demande auprès d\'IRCC et la suivons avec vous jusqu\'à la décision.')])),
   ('Comment choisir un bureau d\'immigration au Maroc ?', info([
     ('Demandez le numéro de permis', "Pour vous conseiller contre paiement, il faut être consultant réglementé (CCIC), avocat, ou notaire au Québec. Le nôtre est R705645."),
     ('Vérifiez-le vous-même', 'La vérification est gratuite et prend une minute, dans le ' + ext(reg, 'registre public du CCIC') + '.'),
     ('Exigez une entente écrite', "Les services, le prix et les frais du gouvernement doivent être écrits avant tout paiement."),
     ('Fuyez les garanties', "Personne ne peut garantir un visa. Un bureau qui promet un résultat ne vous dit pas la vérité.")])),
   ('Les signes d\'un bureau peu sérieux', ul(["Il vous vend une offre d'emploi ou demande de l'argent pour un poste au Canada.", "Il vous propose un faux document ou une fausse information : vous risquez 5 ans d'interdiction de présenter une demande au Canada.", 'Il refuse de donner le nom du consultant et son numéro de permis.', 'Il vous presse de payer aujourd\'hui, ou parle d\'une « loterie » pour immigrer : ' + a_('/loterie-immigration-canada/', 'elle n\'existe pas') + '.'])),
   ('Ce que nous faisons pour vous', info([
     ('Études', 'Permis d\'études, attestation, lettre d\'explication. ' + a_('/etudier-au-canada-depuis-le-maroc/', 'Calendrier 2027')),
     ('Travail', 'Permis de travail avec une vraie offre d\'emploi. ' + a_('/permis-de-travail-canada/', 'En savoir plus')),
     ('Résidence permanente', 'Entrée express, avec un atout pour ceux qui parlent français. ' + a_('/entree-express-francophone-maroc/', 'Tirages francophones')),
     ('Famille', 'Parrainage d\'un conjoint ou d\'un enfant. ' + a_('/parrainage-familial-canada/', 'En savoir plus')),
     ('Visite', 'Visa de visiteur et super visa. ' + a_('/cout-visa-visiteur-canada/', 'Voir le prix')),
     ('Après un refus', 'Comprendre le motif et décider de la suite. ' + a_('/demande-refusee-immigration-canada/', 'Que faire ?'))])),
   ('Combien ça coûte ?', '<div class="prose"><p>' + f"La consultation de 30 minutes coûte {D('50')} canadiens, déduits du prix si vous retenez nos services. Nos honoraires commencent à {D('450')} pour un visa de visiteur, {D('900')} pour un permis d'études et {D('2_150')} pour Entrée express. Les frais du gouvernement sont à part." + '</p><p>' + a_('/honoraires/', 'Voir tous les honoraires') + '</p></div>')],
  fh='Questions fréquentes', faq=[
   ("Peut-on vous rencontrer à Casablanca ?", "Les consultations se font à distance, par téléphone, WhatsApp ou vidéo. Ne vous déplacez pas sans avoir convenu d'un rendez-vous avec nous."),
   ('Comment payer depuis le Maroc ?', "Par virement instantané, depuis votre banque marocaine. Nous vous donnons les coordonnées après avoir confirmé le rendez-vous."),
   ("Je n'habite pas à Casablanca. Pouvez-vous m'aider ?", "Oui. Rabat, Marrakech, Fès, Tanger, Agadir ou ailleurs : la consultation se fait par téléphone ou en vidéo, et les documents s'envoient en ligne."),
   ('Comment savoir si un bureau est sérieux ?', "Demandez le nom et le numéro de permis du consultant, puis cherchez-les dans le registre public du CCIC. Demandez aussi une entente écrite avant de payer."),
   ("Faut-il passer par un bureau d'immigration ?", "Non. Vous pouvez déposer votre demande vous-même sur le site d'IRCC, et un bureau ne donne pas de priorité. Nous vous aidons à choisir le bon programme et à éviter les erreurs qui mènent à un refus."),
   ('Êtes-vous le bureau des visas du Canada ?', "Non. Nous sommes un cabinet privé. Les décisions sont prises par IRCC, et les empreintes se donnent au centre VFS Global."),
   ('Garantissez-vous le visa ?', "Non, et personne ne peut le faire. Nous vérifions votre admissibilité et préparons un dossier complet et honnête.")],
  rel=[('/maroc/', 'Immigrer depuis le Maroc'), ('/documents-maroc-immigration-canada/', 'Documents marocains'), ('/a-propos/', 'Qui sommes-nous ?')], upd='Dernière mise à jour : 30 décembre 2026.'),
'en': dict(home=('/en/', 'Home'), crumb='Immigration consultant in Casablanca', title='Canada immigration consultant in Casablanca | ATL Canada',
  desc='Regulated consultant (RCIC R705645) for Casablanca and all of Morocco. Remote consultation by phone, WhatsApp or video, from $50. Payment in Morocco.',
  eb='Casablanca and all of Morocco · remote', h1='Canada immigration consultant for Casablanca and all of Morocco',
  lede='You speak directly with a regulated consultant, without travelling. Everything is done by phone, video and WhatsApp, from Casablanca or anywhere else.',
  wa=('Write on WhatsApp', 'Hello ATL Canada, I am in Morocco and would like an appointment. My project: . My city: .'), rdv=('/en/book-consultation/', 'Book a consultation'),
  body=[('How it works from Morocco', info([
     ('Everything remote', 'Phone, WhatsApp or video. You send your documents online and we set the time in Moroccan time.'),
     ('Payment in Morocco', 'You pay by instant bank transfer, from your Moroccan bank.'),
     ('Three languages', 'We work in French, Arabic and English. You choose.'),
     ('One number', 'Call or WhatsApp: <bdi dir="ltr">+1 514 295 6635</bdi>. WhatsApp messages are free from Morocco with an Internet connection.')])),
   ('The steps, from first message to decision', info([
     ('1. You write to us', 'On WhatsApp, you tell us your project and your city, and we set an appointment.'),
     ('2. A 30-minute consultation', 'We review your situation and tell you frankly what is possible and what is not.'),
     ('3. Written agreement', 'You know the price and the services before work begins. Nothing starts without your approval.'),
     ('4. Preparing the file', 'You receive the document list. Work starts within 3 business days of receiving everything.'),
     ('5. Submission and follow-up', 'We submit the application to IRCC and follow it with you until the decision.')])),
   ('How do you choose an immigration office in Morocco?', info([
     ('Ask for the licence number', 'To advise you for a fee, a person must be a regulated consultant (CICC), a lawyer, or a notary in Quebec. Ours is R705645.'),
     ('Check it yourself', 'It is free and takes a minute, in the ' + ext(reg, 'CICC public register') + '.'),
     ('Require a written agreement', 'The services, the price and the government fees must be written down before any payment.'),
     ('Avoid guarantees', 'No one can guarantee a visa. An office that promises a result is not telling you the truth.')])),
   ('Signs of an office to avoid', ul(['It sells you a job offer or asks for money in exchange for a job in Canada.', 'It suggests a false document or false information: you risk a 5-year ban on applying to Canada.', "It refuses to give the consultant's name and licence number.", 'It pressures you to pay today, or talks about an immigration "lottery": ' + a_('/en/canada-visa-lottery/', 'there is none') + '.'])),
   ('What we do for you', info([
     ('Study', 'Study permit, attestation, explanation letter. ' + a_('/en/study-in-canada-from-morocco/', '2027 calendar')),
     ('Work', 'Work permits with a real job offer. ' + a_('/en/work-permit/', 'Learn more')),
     ('Permanent residence', 'Express Entry, with an advantage for French speakers. ' + a_('/en/express-entry-french/', 'French-language draws')),
     ('Family', 'Sponsorship of a spouse or child. ' + a_('/en/family-sponsorship/', 'Learn more')),
     ('Visit', 'Visitor visa and super visa. ' + a_('/en/visitor-visa-cost/', 'See the cost')),
     ('After a refusal', 'Understand the reason and decide what to do next. ' + a_('/en/refused-application/', 'What to do'))])),
   ('How much does it cost?', '<div class="prose"><p>The 30-minute consultation costs 50 Canadian dollars, deducted from the price if you retain our services. Our fees start at $450 for a visitor visa, $900 for a study permit and $2,150 for Express Entry. Government fees are separate.</p><p>' + a_('/en/fees/', 'See all our fees') + '</p></div>')],
  fh='Frequently asked questions', faq=[
   ('Can we meet in Casablanca?', 'Consultations are held remotely, by phone, WhatsApp or video. Please do not travel without an appointment agreed with us.'),
   ('How do I pay from Morocco?', 'By instant transfer, from your Moroccan bank. We give you the details after confirming the appointment.'),
   ('I do not live in Casablanca. Can you help me?', 'Yes. Rabat, Marrakech, Fez, Tangier, Agadir or elsewhere: the consultation takes place by phone or video, and documents are sent online.'),
   ('How do I know if an office is serious?', "Ask for the consultant's name and licence number, then look them up in the CICC public register. Also ask for a written agreement before paying."),
   ('Do I have to use an immigration office?', 'No. You can apply yourself on the IRCC website, and an office does not give you priority. We help you choose the right program and avoid the mistakes that lead to a refusal.'),
   ('Are you the Canadian visa office?', 'No. We are a private firm. Decisions are made by IRCC, and fingerprints are given at the VFS Global centre.'),
   ('Do you guarantee the visa?', 'No, and no one can. We check your eligibility and prepare a complete and honest application.')],
  rel=[('/en/immigrate-from-morocco/', 'Immigrate from Morocco'), ('/en/moroccan-documents/', 'Moroccan documents'), ('/en/about/', 'About us')], upd='Last updated: December 30, 2026.'),
'ar': dict(home=('/ar/', 'الرئيسية'), crumb='مكتب الهجرة للمغرب', title='مكتب هجرة إلى كندا: الدار البيضاء والمغرب | ATL Canada',
  desc='مكتب هجرة إلى كندا يديره مستشار مرخَّص (CRIC R705645). استشارة عن بُعد من الدار البيضاء ومن كل مدن المغرب، بأسعار معلنة، والدفع في المغرب.',
  eb='الدار البيضاء وكل المغرب · عن بُعد', h1='مكتب هجرة إلى كندا لسكان الدار البيضاء وكل المغرب',
  lede='تتحدث مباشرة مع مستشار مرخَّص دون أن تتنقل. يتم كل شيء بالهاتف أو الفيديو أو واتساب، من الدار البيضاء أو من أي مدينة أخرى.',
  wa=('راسلنا عبر واتساب', 'مرحبا ATL Canada، أنا في المغرب وأريد موعدًا. مشروعي: . مدينتي: .'), rdv=('/ar/book-consultation/', 'احجز موعدًا'),
  body=[('كيف نعمل معك من المغرب', info([
     ('كل شيء عن بُعد', 'بالهاتف أو واتساب أو الفيديو. ترسل وثائقك عبر الإنترنت، ونحدد الموعد بتوقيت المغرب.'),
     ('الدفع في المغرب', 'تدفع بتحويل فوري من بنكك المغربي.'),
     ('ثلاث لغات', 'نعمل بالعربية والفرنسية والإنجليزية، والاختيار لك.'),
     ('رقم واحد', 'اتصال أو واتساب: <bdi dir="ltr">+1 514 295 6635</bdi>. رسائل واتساب مجانية من المغرب مع اتصال بالإنترنت.')])),
   ('خطوات العمل معنا، من أول رسالة إلى القرار', info([
     ('1. ترسل لنا رسالة', 'تكتب لنا على واتساب مشروعك ومدينتك، فنحدد معك موعدًا.'),
     ('2. استشارة لمدة 30 دقيقة', 'نراجع وضعك ونقول لك بصراحة ما هو ممكن وما هو غير ممكن.'),
     ('3. اتفاق مكتوب', 'تعرف السعر والخدمات قبل أن نبدأ، ولا نعمل على ملفك دون موافقتك.'),
     ('4. تحضير الملف', 'نرسل لك لائحة الوثائق، ونبدأ العمل خلال 3 أيام عمل من وصولها كاملة.'),
     ('5. التقديم والمتابعة', 'نقدّم الطلب إلى IRCC، ونتابعه معك إلى أن يصدر القرار.')])),
   ('كيف تختار مكتب هجرة في المغرب؟', info([
     ('اطلب رقم الترخيص', 'لا يحق تقديم المشورة مقابل أجر إلا لمستشار مرخَّص (CCIC) أو محامٍ أو موثّق في كيبيك. ورقم ترخيصنا هو R705645.'),
     ('تحقق بنفسك', 'التحقق مجاني ويستغرق دقيقة واحدة في ' + ext(reg, 'السجل العمومي للهيئة') + '.'),
     ('اطلب اتفاقًا مكتوبًا', 'يجب كتابة الخدمات والسعر والرسوم الحكومية قبل أي دفع.'),
     ('ابتعد عن الضمانات', 'لا يمكن لأحد ضمان التأشيرة. والمكتب الذي يعدك بنتيجة لا يقول لك الحقيقة.')])),
   ('علامات تكشف مكتبًا غير جدّي', ul(['يبيعك عرض عمل أو يطلب منك مالًا مقابل وظيفة في كندا.', 'يقترح عليك وثيقة غير صحيحة أو معلومة كاذبة: قد تُمنع بسببها من تقديم أي طلب إلى كندا لمدة 5 سنوات.', 'يرفض أن يعطيك اسم المستشار ورقم ترخيصه.', 'يضغط عليك لتدفع اليوم، أو يتحدث عن «قرعة» للهجرة إلى كندا: ' + a_('/ar/canada-visa-lottery/', 'هذه القرعة غير موجودة') + '.'])),
   ('ماذا نقدم لك؟', info([
     ('الدراسة', 'تصريح الدراسة ورسالة التصديق ورسالة التوضيح. ' + a_('/ar/study-in-canada-from-morocco/', 'جدول 2027')),
     ('العمل', 'تصريح العمل مع عرض عمل حقيقي. ' + a_('/ar/work-permit/', 'اعرف المزيد')),
     ('الإقامة الدائمة', 'الدخول السريع، مع ميزة لمن يتحدث الفرنسية. ' + a_('/ar/express-entry-french/', 'سحوبات الناطقين بالفرنسية')),
     ('التجمع العائلي', 'كفالة الزوج أو الزوجة أو الابن. ' + a_('/ar/family-sponsorship/', 'اعرف المزيد')),
     ('الزيارة', 'تأشيرة الزيارة والسوبر فيزا. ' + a_('/ar/visitor-visa-cost/', 'اطّلع على السعر')),
     ('بعد الرفض', 'فهم سبب الرفض وتحديد الخطوة التالية. ' + a_('/ar/refused-application/', 'ما العمل؟'))])),
   ('كم يكلف ذلك؟', '<div class="prose"><p>' + f"تكلف الاستشارة لمدة 30 دقيقة {ar('50')} كنديًا، تُخصم من السعر إذا اخترت خدماتنا. وتبدأ أتعابنا من {ar('450')} لتأشيرة الزيارة، و{ar('900')} لتصريح الدراسة، و{ar('2_150')} للدخول السريع. والرسوم الحكومية منفصلة." + '</p><p>' + a_('/ar/fees/', 'كل الأتعاب') + '</p></div>')],
  fh='أسئلة شائعة', faq=[
   ('هل يمكن أن نلتقي في الدار البيضاء؟', 'تتم الاستشارات عن بُعد، بالهاتف أو واتساب أو الفيديو. لا تتنقل قبل الاتفاق معنا على موعد.'),
   ('كيف أدفع من المغرب؟', 'بتحويل فوري من بنكك المغربي. نرسل لك المعلومات بعد تأكيد الموعد.'),
   ('لا أسكن في الدار البيضاء. هل يمكنكم مساعدتي؟', 'نعم. الرباط أو مراكش أو فاس أو طنجة أو أكادير أو غيرها: تتم الاستشارة بالهاتف أو الفيديو، وتُرسل الوثائق عبر الإنترنت.'),
   ('ما أفضل مكتب للهجرة إلى كندا في المغرب؟', 'هو المكتب الذي يمكنك التحقق منه: مستشار مرخَّص يظهر اسمه ورقمه في السجل العمومي للهيئة CCIC، وسعر مكتوب، ولا وعود بنتيجة مضمونة.'),
   ('هل يجب أن أمر عبر مكتب للهجرة إلى كندا؟', 'لا. يمكنك تقديم طلبك بنفسك على موقع IRCC، والمكتب لا يعطيك أولوية. نساعدك على اختيار البرنامج المناسب وعلى تفادي الأخطاء التي تؤدي إلى الرفض.'),
   ('كم تكلف خدمات مكتب الهجرة إلى كندا؟', f"عندنا، تبدأ الأتعاب من {D('450')} لتأشيرة الزيارة ومن {D('900')} لتصريح الدراسة، بالدولار الكندي. والاستشارة بـ {D('50')} تُخصم من السعر. والرسوم الحكومية منفصلة."),
   ('هل أنتم مكتب التأشيرات الكندي؟', 'لا. نحن مكتب خاص. تتخذ IRCC القرارات، وتُؤخذ البصمات في مركز VFS Global.'),
   ('هل تضمنون التأشيرة؟', 'لا، ولا يمكن لأحد ذلك. نتحقق من أهليتك ونُعدّ ملفًا كاملًا وصادقًا.')],
  rel=[('/ar/immigrate-from-morocco/', 'الهجرة من المغرب'), ('/ar/moroccan-documents/', 'الوثائق المغربية'), ('/ar/about/', 'من نحن')], upd='آخر تحديث: 30 ديسمبر 2026.')}
gen(Y, CA, '2026-12-28')
llms(CA['fr'], f"- [Consultant en immigration à Casablanca]({SITE}/{CA['fr']}): consultation à distance partout au Maroc, paiement au Maroc · [English]({SITE}/{CA['en']}) · [العربية]({SITE}/{CA['ar']})\n")
print('build_local_fees : 6 pages')
