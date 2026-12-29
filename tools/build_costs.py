#!/usr/bin/env python3
"""« Coût d'un permis d'études » et « Coût d'un visa de visiteur » (FR/EN/AR), aux adresses existantes. Gabarit : build_study.gen. Idempotent.
Prix lus dans build_official.py (F) et build_fees.py (H) : rien à changer ici si un tarif bouge, sauf seo.
Vérifié le 28 déc. 2026 : liste des frais d'IRCC ; argent à montrer pour étudier (montants du 1er sept. 2026, hors Québec, sans scolarité ni transport). La scolarité de 20 000 $ est un exemple, annoncé comme tel."""
from build_study import info, a_, gen
from build_process import prose
from build_french import grid, n_
from build_fees import H
from build_official import F
VI, VF, EXT, REV, AVE, ST, WP, OWP = F[:8]; B1, B2, RES = F[10], F[11], 400.5  # 400,50 $ : rétablissement d'étudiant, permis compris
if RES != 250.5 + ST: raise SystemExit("build_costs.py : revoir le rétablissement du statut d'étudiant sur la liste d'IRCC")
FD = [23448, 29192, 35888, 43572, 49419]; EX = 20000
def mk(l):
    def m(v):
        n = f'{v:,.2f}' if v != int(v) else f'{int(v):,}'
        if l == 'en': return '$' + n
        n = n.replace(',', '\u00a0').replace('.', ',') + '\u00a0$'
        return f'<bdi dir="ltr">{n}</bdi>' if l == 'ar' else n
    return m
f, g, r = mk('fr'), mk('en'), mk('ar')
def sit(m, L): return [(L[0], m(ST), m(B1), m(ST + B1)), (L[1], m(ST), '–', m(ST)), (L[2], m(ST + WP + OWP), m(B2), m(ST + WP + OWP + B2)), (L[3], m(RES), '–', m(RES))]
def money(m, L): return [(t, m(v), m(EX), m(v + EX)) for t, v in zip(L, FD)]
def fam(m, L): return [(L[0], m(VI), m(B1), m(VI + B1)), (L[1], m(2 * VI), m(B2), m(2 * VI + B2)), (L[2], m(4 * VI), m(B2), m(4 * VI + B2)), (L[3], m(VF), m(B2), m(VF + B2))]
def full(m, L): return [(L[0], m(H[4]), m(VI + B1), m(H[4] + VI + B1)), (L[1], m(H[5]), m(VI + B1), m(H[5] + VI + B1)), (L[2], m(2 * H[5]), m(2 * VI + B2), m(2 * H[5] + 2 * VI + B2))]
S1, V1, T1 = ST + B1, VI + B1, H[1] + ST + B1
ETU = {
'fr': dict(home=('/', 'Accueil'), crumb="Coût d'un permis d'études", title=f"Frais permis d'études Canada : prix {ST} $ + {B1} $ | ATL Canada",
  desc=f"Prix d'un permis d'études au Canada : {S1} $ avec la biométrie, {ST} $ pour une prolongation. Voyez aussi l'argent à montrer, seul ou en famille.",
  eb='Études · Clients du monde entier', h1="Combien coûte un permis d'études au Canada ?", lede=f"La demande coûte {f(S1)} au gouvernement : {f(ST)} pour le permis et {f(B1)} de biométrie. Le vrai budget, c'est l'argent à montrer pour vivre et étudier.",
  wa=('Parler de mon budget', "Bonjour ATL Canada, j'ai une question sur le coût d'un permis d'études. Mon programme : . Je pars seul ou en famille : ."), rdv=('/rendez-vous/', 'Prendre rendez-vous'),
  body=[('Les frais selon votre situation', grid(('Votre situation', 'Permis', 'Biométrie', 'Total'), sit(f, ('Première demande, une personne', 'Prolongation depuis le Canada', 'Étudiant et conjoint avec un permis de travail ouvert', "Statut d'étudiant à rétablir")))
      + n_(f"Ce sont les frais du gouvernement. Avec notre accompagnement, à partir de {f(H[1])}, une première demande revient à {f(T1)} avant taxes.", "Une biométrie donnée dans les dix dernières années n'est en général pas à refaire. Le permis de travail du conjoint n'est ouvert qu'à certains programmes.")),
   ("L'argent à montrer", grid(('Qui part ?', 'Pour vivre un an', 'Scolarité, exemple', 'Total à montrer'), money(f, ('Vous seul', 'Vous et une personne', 'Trois personnes', 'Quatre personnes', 'Cinq personnes')))
      + n_(f"Cet argent reste à vous : il sert à prouver que vous pouvez payer. Nous avons pris une scolarité de {f(EX)} comme exemple ; remplacez-la par celle de votre lettre d'admission.", "Ajoutez le voyage, aller et retour. Si le programme dure plus d'un an, expliquez aussi comment vous paierez la suite. Ces montants valent hors Québec, qui fixe les siens.")),
   ('Quand allez-vous payer ?', info([("Avant l'admission", "Les frais de dossier de chaque école, et le test de langue si elle le demande."), ("Après l'admission", "Un acompte ou toute la scolarité. L'attestation de la province en dépend souvent."), ('Au dépôt', f"Les {f(S1)} du gouvernement, en ligne et par carte."), ('Avant le départ', "Le billet, le logement et l'assurance, une fois la décision reçue.")])),
   ("Ce qui peut s'ajouter", info([("L'examen médical", "Selon votre pays et votre programme."), ('Les traductions', "Pour chaque pièce qui n'est ni en français ni en anglais."), ('Le Québec', "Le CAQ, avec ses propres frais. Voir " + a_('/immigration-quebec-canada/', 'comment ça marche') + '.'), ('Après les études', f"Le permis de travail postdiplôme coûte {f(WP + OWP)} au gouvernement.")])),
   ('Comment éviter de payer pour rien', info([('Déposez un dossier complet', "Les frais ne sont en général pas remboursés après un refus."), ("Lisez les règles de l'école", "Demandez par écrit ce qu'elle rembourse si le permis est refusé, avant de payer."), ('Attendez pour le billet', "Pas de billet non remboursable avant la décision."), ('Prolongez à temps', f"À temps, vous payez {f(ST)}. Une fois le statut perdu, c'est {f(RES)}.")]))],
  fh='Questions fréquentes', faq=[("Combien coûte un permis d'études canadien ?", f"{f(S1)} en frais du gouvernement : {f(ST)} pour le permis et {f(B1)} de biométrie, si elle est exigée."),
   ("Combien coûte la prolongation d'un permis d'études ?", f"{f(ST)}, le même prix que le premier permis. En général, la biométrie n'est pas à refaire. Si votre statut est expiré, le rétablissement coûte {f(RES)}, permis compris."),
   ("Combien d'argent faut-il montrer pour un permis d'études ?", f"Hors Québec, au moins {f(FD[0])} pour vivre un an si vous partez seul, plus la première année de scolarité et le voyage. Avec une personne de plus, c'est {f(FD[1])}."),
   ("Dois-je payer toute la scolarité avant le permis d'études ?", "Pas toujours : cela dépend de l'école. Un reçu de paiement aide pourtant à prouver que vous avez les moyens d'étudier."),
   ("Combien coûte un permis d'études avec un consultant ?", f"Chez ATL Canada, à partir de {f(H[1])}, plus {f(S1)} de frais du gouvernement, soit {f(T1)} avant taxes. Les {f(H[0])} de la consultation sont déduits si vous nous confiez le dossier."),
   ("Le permis d'études est-il remboursé en cas de refus ?", f"En général, non : les {f(ST)} ne sont plus remboursés une fois le traitement commencé."),
   ("Peut-on payer un permis d'études en plusieurs fois ?", "Non, les frais du gouvernement se paient en une fois, au dépôt. Pour nos honoraires, parlez-en avec nous pendant la consultation.")],
  rel=[('/permis-etudes-canada-maroc/', "Obtenir un permis d'études"), ('/budget-immigration-canada/', 'Calculer mon budget'), ('/honoraires/', 'Nos honoraires')], upd='Dernière mise à jour : 28 décembre 2026.'),
'en': dict(home=('/en/', 'Home'), crumb='Study permit cost', title=f'Canada study permit fee: ${ST} + ${B1} biometrics | ATL Canada',
  desc=f'Canada study permit cost: ${S1} with biometrics, ${ST} for an extension. See also how much money you must show, alone or with family.',
  eb='Study · Clients worldwide', h1='How much does a Canadian study permit cost?', lede=f'The application costs {g(S1)} in government fees: {g(ST)} for the permit and {g(B1)} for biometrics. The real budget is the money you must show to live and study.',
  wa=('Talk about my budget', 'Hello ATL Canada, I have a question about the cost of a study permit. My program: . I am going alone or with family: .'), rdv=('/en/book-consultation/', 'Book a consultation'),
  body=[('Fees for your situation', grid(('Your situation', 'Permit', 'Biometrics', 'Total'), sit(g, ('First application, one person', 'Extension from inside Canada', 'Student and spouse with an open work permit', 'Student status to restore')))
      + n_(f'These are government fees. With our help, from {g(H[1])}, a first application comes to {g(T1)} before taxes.', "Biometrics given in the last ten years usually do not have to be done again. A spouse's work permit is available for some programs only.")),
   ('The money you must show', grid(('Who is going?', 'One year of living', 'Tuition, example', 'Total to show'), money(g, ('You alone', 'You and one person', 'Three people', 'Four people', 'Five people')))
      + n_(f'This money stays yours: it proves that you can pay. We used tuition of {g(EX)} as an example; replace it with the figure in your letter of acceptance.', 'Add travel to and from Canada. If the program lasts more than a year, also explain how you will pay for the rest. These amounts apply outside Quebec, which sets its own.')),
   ('When will you pay?', info([('Before admission', "Each school's application fee, and a language test if the school asks for one."), ('After admission', 'A deposit or the full tuition. The provincial attestation often depends on it.'), ('When you apply', f'The {g(S1)} in government fees, online and by card.'), ('Before you leave', 'The ticket, housing and insurance, once you have the decision.')])),
   ('What may be added', info([('The medical exam', 'Depending on your country and your program.'), ('Translations', 'For every document that is not in English or French.'), ('Quebec', 'The CAQ, with its own fee. See ' + a_('/en/immigrate-to-quebec/', 'how it works') + '.'), ('After your studies', f'The post-graduation work permit costs {g(WP + OWP)} in government fees.')])),
   ('How to avoid paying for nothing', info([('Submit a complete file', 'Fees are generally not refunded after a refusal.'), ("Read the school's rules", 'Before paying, ask in writing what it refunds if the permit is refused.'), ('Wait for the ticket', 'No non-refundable ticket before the decision.'), ('Extend on time', f'On time, you pay {g(ST)}. Once status is lost, it is {g(RES)}.')]))],
  fh='Frequently asked questions', faq=[('How much does a Canadian study permit cost?', f'{g(S1)} in government fees: {g(ST)} for the permit and {g(B1)} for biometrics, if required.'),
   ('How much does a study permit extension cost?', f'{g(ST)}, the same price as the first permit. Biometrics usually do not have to be done again. If your status has expired, restoring it costs {g(RES)}, permit included.'),
   ('How much money must I show for a study permit?', f'Outside Quebec, at least {g(FD[0])} to live for a year if you go alone, plus the first year of tuition and travel. With one more person, it is {g(FD[1])}.'),
   ('Do I have to pay all my tuition before the study permit?', 'Not always: it depends on the school. A payment receipt does help prove that you can afford your studies.'),
   ('How much does a study permit cost with a consultant?', f'At ATL Canada, from {g(H[1])}, plus {g(S1)} in government fees, or {g(T1)} before taxes. The {g(H[0])} consultation fee is deducted if you hire us.'),
   ('Is the study permit fee refunded after a refusal?', f'Generally, no: the {g(ST)} is not refunded once processing has started.'),
   ('Can I pay for a study permit in instalments?', 'No, government fees are paid at once, when you apply. For our fees, talk to us during the consultation.')],
  rel=[('/en/study-permit/', 'Getting a study permit'), ('/en/budget-calculator/', 'Calculate my budget'), ('/en/fees/', 'Our fees')], upd='Last updated: December 28, 2026.'),
'ar': dict(home=('/ar/', 'الرئيسية'), crumb='تكلفة تصريح الدراسة', title=f'رسوم تصريح الدراسة في كندا: {ST} $ + {B1} $ | ATL Canada',
  desc=f'تكلفة تصريح الدراسة في كندا: {S1} $ مع البيانات البيومترية، و{ST} $ للتمديد. مع المبلغ الذي يجب إثباته، لشخص واحد أو لعائلة.',
  eb='الدراسة · زبناء من كل أنحاء العالم', h1='كم تكلفة تصريح الدراسة في كندا؟', lede=f'يكلّف الطلب {r(S1)} رسومًا حكومية: {r(ST)} للتصريح و{r(B1)} للبيانات البيومترية. أما الميزانية الحقيقية فهي المال الذي يجب إثباته للعيش والدراسة.',
  wa=('لنتحدث عن ميزانيتي', 'مرحبا ATL Canada، لدي سؤال حول تكلفة تصريح الدراسة. البرنامج: . سأسافر وحدي أو مع عائلتي: .'), rdv=('/ar/book-consultation/', 'احجز موعدًا'),
  body=[('الرسوم حسب وضعك', grid(('وضعك', 'التصريح', 'البيومترية', 'المجموع'), sit(r, ('أول طلب، شخص واحد', 'تمديد من داخل كندا', 'طالب وزوجه بتصريح عمل مفتوح', 'استعادة وضع الطالب')))
      + n_(f'هذه رسوم الحكومة. ومع مرافقتنا، ابتداءً من {r(H[1])}، يصل أول طلب إلى {r(T1)} قبل الضرائب.', 'لا تُعاد عمومًا البيانات البيومترية المقدَّمة خلال السنوات العشر الأخيرة. وتصريح عمل الزوج أو الزوجة متاح لبعض البرامج فقط.')),
   ('المال الذي يجب إثباته', grid(('من سيسافر؟', 'للعيش سنة', 'الدراسة، مثال', 'المجموع'), money(r, ('أنت وحدك', 'أنت وشخص آخر', 'ثلاثة أشخاص', 'أربعة أشخاص', 'خمسة أشخاص')))
      + n_(f'يبقى هذا المال لك، فهو يثبت أنك قادر على الدفع. أخذنا رسوم دراسة قدرها {r(EX)} مثالًا، فعوّضها بالمبلغ المكتوب في رسالة القبول.', 'أضف تكاليف السفر ذهابًا وإيابًا. وإذا تجاوز البرنامج سنة، فاشرح أيضًا كيف ستدفع الباقي. تخص هذه المبالغ الدراسة خارج كيبيك التي تحدد مبالغها الخاصة.')),
   ('متى ستدفع؟', info([('قبل القبول', 'رسوم ملف كل مؤسسة، واختبار اللغة إذا طلبته.'), ('بعد القبول', 'دفعة أولى أو كامل رسوم الدراسة. وغالبًا ترتبط بها شهادة المقاطعة.'), ('عند إيداع الطلب', f'رسوم الحكومة، أي {r(S1)}، عبر الإنترنت وبالبطاقة.'), ('قبل السفر', 'التذكرة والسكن والتأمين بعد التوصل بالقرار.')])),
   ('ما قد يُضاف', info([('الفحص الطبي', 'حسب بلدك وبرنامجك.'), ('الترجمات', 'لكل وثيقة ليست بالفرنسية ولا بالإنجليزية.'), ('كيبيك', 'شهادة CAQ ولها رسومها الخاصة. اطّلع على ' + a_('/ar/immigrate-to-quebec/', 'كيف تسير الأمور') + '.'), ('بعد الدراسة', f'يكلّف تصريح العمل بعد التخرج {r(WP + OWP)} رسومًا حكومية.')])),
   ('كيف تتجنب الدفع بلا فائدة؟', info([('أودِع ملفًا كاملًا', 'لا تُسترد الرسوم عمومًا بعد الرفض.'), ('اقرأ قواعد المؤسسة', 'قبل الدفع، اسأل كتابةً عمّا تعيده إليك إذا رُفض التصريح.'), ('انتظر قبل شراء التذكرة', 'لا تشترِ تذكرة غير قابلة للاسترداد قبل القرار.'), ('مدّد في الوقت المناسب', f'في الوقت المناسب تدفع {r(ST)}. وبعد فقدان الوضع القانوني تدفع {r(RES)}.')]))],
  fh='أسئلة شائعة', faq=[('كم تكلفة تصريح الدراسة في كندا؟', f'{r(S1)} رسومًا حكومية: {r(ST)} للتصريح و{r(B1)} للبيانات البيومترية إذا كانت مطلوبة.'),
   ('كم تكلفة تمديد تصريح الدراسة؟', f'{r(ST)}، وهو سعر التصريح الأول نفسه. ولا تُعاد البيانات البيومترية عمومًا. وإذا انتهى وضعك القانوني، فاستعادته تكلّف {r(RES)} شاملة التصريح.'),
   ('كم المبلغ الذي يجب إثباته لتصريح الدراسة؟', f'خارج كيبيك، {r(FD[0])} على الأقل للعيش سنة إذا سافرت وحدك، إضافة إلى رسوم السنة الأولى والسفر. ومع شخص آخر يصبح المبلغ {r(FD[1])}.'),
   ('هل يجب دفع كل رسوم الدراسة قبل طلب التصريح؟', 'ليس دائمًا، فالأمر يتعلق بالمؤسسة. لكن وصل الدفع يساعد على إثبات قدرتك على تمويل دراستك.'),
   ('كم تكلفة تصريح الدراسة مع مستشار؟', f'لدى ATL Canada، ابتداءً من {r(H[1])}، إضافة إلى {r(S1)} رسومًا حكومية، أي {r(T1)} قبل الضرائب. وتُخصم تكلفة الاستشارة، وهي {r(H[0])}، إذا كلّفتنا بملفك.'),
   ('هل تُسترد رسوم تصريح الدراسة عند الرفض؟', f'عمومًا لا، فمبلغ {r(ST)} لا يُسترد بعد بدء معالجة الطلب.'),
   ('هل يمكن دفع رسوم تصريح الدراسة على دفعات؟', 'لا، تُدفع رسوم الحكومة مرة واحدة عند الإيداع. أما أتعابنا فتحدّث معنا بشأنها أثناء الاستشارة.')],
  rel=[('/ar/study-permit-morocco/', 'الحصول على تصريح الدراسة'), ('/ar/budget-calculator/', 'احسب ميزانيتي'), ('/ar/fees/', 'أتعابنا')], upd='آخر تحديث: 28 ديسمبر 2026.')}
VIS = {
'fr': dict(home=('/', 'Accueil'), crumb="Coût d'un visa de visiteur", title=f'Frais visa visiteur Canada : prix {VI} $ + {B1} $ | ATL Canada',
  desc=f"Prix d'un visa visiteur pour le Canada : {V1} $ par personne, {2*VI+B2} $ pour un couple, {VF+B2} $ au maximum en famille. Visa touriste, super visa et AVE ({AVE} $).",
  eb='Visiteurs · Clients du monde entier', h1='Combien coûte un visa de visiteur pour le Canada ?', lede=f"Une personne paie {f(V1)} au gouvernement : {f(VI)} de visa et {f(B1)} de biométrie. Le super visa coûte le même prix, et certains voyageurs ne paient que {f(AVE)}.",
  wa=('Parler de mon voyage', "Bonjour ATL Canada, j'ai une question sur le coût d'un visa de visiteur. Ma nationalité : . Nous sommes combien : ."), rdv=('/rendez-vous/', 'Prendre rendez-vous'),
  body=[('Les frais par famille', grid(('Qui voyage ?', 'Visa', 'Biométrie', 'Total'), fam(f, ('Une personne', 'Un couple', 'Une famille de quatre', 'Une famille de cinq ou plus')))
      + n_("Ce sont les frais du gouvernement, pour une famille qui dépose en même temps.", "La biométrie reste valable dix ans. Si vous l'avez déjà donnée, vous ne payez que le visa.")),
   ('Le prix avec notre accompagnement', grid(('Votre demande', 'Honoraires, dès', 'Gouvernement', 'Total, dès'), full(f, ('Visa de visiteur, une personne', 'Super visa, un parent', 'Super visa, deux parents')))
      + n_("En dollars canadiens, taxes en sus sur nos honoraires. " + a_('/budget-immigration-canada/', 'Calculer mon budget') + '.')),
   ("Payez-vous vraiment un visa ?", info([("L'AVE suffit parfois", f"Elle coûte {f(AVE)}. Un Marocain peut y avoir droit, en avion, s'il a eu un visa canadien dans les dix dernières années ou s'il a un visa américain valide."), ('Votre visa est encore valide', "S'il permet plusieurs entrées, utilisez-le : vous n'avez rien à payer."), ('Rester plus longtemps', f"La prolongation coûte {f(EXT)} par personne, si vous la demandez à temps."), ('Statut expiré', f"Le rétablissement coûte {f(REV)}, à demander dans les 90 jours.")])),
   ('Le reste du budget', info([('Le billet', "Attendez la décision avant d'acheter un billet non remboursable."), ('Le séjour', "Logement, repas et déplacements. Être logé par un proche réduit la somme à montrer."), ("L'assurance", "Obligatoire pour le super visa, avec 100 000 $ de couverture. Elle peut se payer en versements."), ('Les pièces', "Les traductions, et l'examen médical pour le super visa.")])),
   ('Comment payer moins', info([('Déposez ensemble', f"Le visa est plafonné à {f(VF)} dès cinq personnes, et la biométrie à {f(B2)} dès deux."), ('Allez sur le site officiel', f"Des sites imitent celui du gouvernement et vendent l'AVE bien plus cher que {f(AVE)}."), ('Ne redéposez pas trop vite', "Après un refus, la même demande donne souvent la même réponse, et vous payez encore."), ('Demandez le bon document', "Un super visa pour vos parents évite de payer une prolongation à chaque séjour.")]))],
  fh='Questions fréquentes', faq=[('Combien coûte un visa de visiteur pour le Canada ?', f"{f(V1)} pour une personne : {f(VI)} de visa et {f(B1)} de biométrie, si elle est exigée. Le visa touriste est le même document, au même prix."),
   ("Quel est le prix d'une AVE pour le Canada ?", f"{f(AVE)} par personne, sans biométrie. L'autorisation de voyage électronique remplace le visa pour certains voyageurs seulement, selon la nationalité et les visas déjà obtenus."),
   ('Combien coûte un super visa pour ses parents ?', f"{f(V1)} au gouvernement pour un parent et {f(2*VI+B2)} pour deux. Il faut aussi une assurance médicale d'au moins un an et un examen médical."),
   ("Combien coûte la prolongation d'un séjour de visiteur au Canada ?", f"{f(EXT)} par personne. Si votre statut est déjà expiré, le rétablissement coûte {f(REV)}."),
   ('Une famille paie-t-elle moins cher pour un visa de visiteur ?', f"Oui, à partir de cinq personnes qui déposent ensemble : {f(VF)} au maximum pour les visas. La biométrie est plafonnée à {f(B2)} dès deux personnes."),
   ('Le visa à entrées multiples est-il plus cher ?', f"Non. Le prix est de {f(VI)} pour une ou plusieurs entrées, et c'est IRCC qui choisit."),
   ('Le visa de visiteur est-il remboursé en cas de refus ?', "En général, non. Les frais ne sont plus remboursés une fois le traitement commencé.")],
  rel=[('/visa-visiteur-super-visa-canada/', 'Visa, super visa ou AVE'), ('/demande-refusee-immigration-canada/', 'Demande refusée'), ('/honoraires/', 'Nos honoraires')], upd='Dernière mise à jour : 28 décembre 2026.'),
'en': dict(home=('/en/', 'Home'), crumb='Visitor visa cost', title=f'Canada visitor visa fee: ${VI} + ${B1} biometrics | ATL Canada',
  desc=f'Canada visitor visa cost: ${V1} for one person, ${2*VI+B2} for a couple, ${VF+B2} maximum for a family. Tourist visa, super visa and eTA (${AVE}) prices included.',
  eb='Visitors · Clients worldwide', h1='How much does a Canadian visitor visa cost?', lede=f'One person pays {g(V1)} in government fees: {g(VI)} for the visa and {g(B1)} for biometrics. A super visa costs the same, and some travellers pay only {g(AVE)}.',
  wa=('Talk about my trip', 'Hello ATL Canada, I have a question about the cost of a visitor visa. My nationality: . Number of travellers: .'), rdv=('/en/book-consultation/', 'Book a consultation'),
  body=[('Fees for your family', grid(('Who is travelling?', 'Visa', 'Biometrics', 'Total'), fam(g, ('One person', 'A couple', 'A family of four', 'A family of five or more')))
      + n_('These are government fees, for a family applying at the same time.', 'Biometrics stay valid for ten years. If you have already given them, you pay for the visa only.')),
   ('The price with our help', grid(('Your application', 'Our fee, from', 'Government', 'Total, from'), full(g, ('Visitor visa, one person', 'Super visa, one parent', 'Super visa, two parents')))
      + n_('In Canadian dollars, plus taxes on our fees. ' + a_('/en/budget-calculator/', 'Calculate my budget') + '.')),
   ('Do you really need to pay for a visa?', info([('Sometimes an eTA is enough', f'It costs {g(AVE)}. A Moroccan citizen may qualify, when flying, with a Canadian visa held in the last ten years or a valid U.S. visa.'), ('Your visa is still valid', 'If it allows multiple entries, use it: there is nothing to pay.'), ('Staying longer', f'An extension costs {g(EXT)} per person, if you apply on time.'), ('Expired status', f'Restoring it costs {g(REV)}, and you must apply within 90 days.')])),
   ('The rest of the budget', info([('The ticket', 'Wait for the decision before buying a non-refundable ticket.'), ('The stay', 'Housing, meals and transport. Staying with a relative lowers the amount to show.'), ('Insurance', 'Mandatory for the super visa, with $100,000 of coverage. It can be paid in instalments.'), ('Documents', 'Translations, and the medical exam for the super visa.')])),
   ('How to avoid paying too much', info([('Apply together', f'Visas are capped at {g(VF)} from five people, and biometrics at {g(B2)} from two.'), ('Use the official website', f'Some sites imitate the government and sell the eTA for far more than {g(AVE)}.'), ('Do not reapply too fast', 'After a refusal, the same application often gets the same answer, and you pay again.'), ('Ask for the right document', 'A super visa for your parents avoids paying for an extension at every stay.')]))],
  fh='Frequently asked questions', faq=[('How much does a Canadian visitor visa cost?', f'{g(V1)} for one person: {g(VI)} for the visa and {g(B1)} for biometrics, if required. A tourist visa is the same document, at the same price.'),
   ('How much does an eTA for Canada cost?', f'{g(AVE)} per person, with no biometrics. The electronic travel authorization replaces the visa for some travellers only, depending on nationality and visas already held.'),
   ('How much does a super visa cost for parents?', f'{g(V1)} in government fees for one parent and {g(2*VI+B2)} for two. You also need medical insurance for at least one year and a medical exam.'),
   ('How much does it cost to extend a visitor stay in Canada?', f'{g(EXT)} per person. If your status has already expired, restoring it costs {g(REV)}.'),
   ('Does a family pay less for visitor visas?', f'Yes, from five people applying together: {g(VF)} maximum for the visas. Biometrics are capped at {g(B2)} from two people.'),
   ('Does a multiple-entry visa cost more?', f'No. The price is {g(VI)} for one or several entries, and IRCC decides which one you get.'),
   ('Is the visitor visa fee refunded after a refusal?', 'Generally, no. Fees are not refunded once processing has started.')],
  rel=[('/en/visitor-visa/', 'Visa, super visa or eTA'), ('/en/refused-application/', 'Refused application'), ('/en/fees/', 'Our fees')], upd='Last updated: December 28, 2026.'),
'ar': dict(home=('/ar/', 'الرئيسية'), crumb='تكلفة تأشيرة الزيارة', title=f'رسوم تأشيرة الزيارة إلى كندا: {VI} $ + {B1} $ | ATL Canada',
  desc=f'تكلفة تأشيرة الزيارة إلى كندا: {V1} $ للشخص، {2*VI+B2} $ للزوجين، و{VF+B2} $ كحد أقصى للعائلة. مع سعر التأشيرة السياحية والتأشيرة الفائقة وإذن eTA ({AVE} $).',
  eb='الزيارة · زبناء من كل أنحاء العالم', h1='كم تكلفة تأشيرة الزيارة إلى كندا؟', lede=f'يدفع الشخص الواحد {r(V1)} رسومًا حكومية: {r(VI)} للتأشيرة و{r(B1)} للبيانات البيومترية. وللتأشيرة الفائقة السعر نفسه، وبعض المسافرين لا يدفعون سوى {r(AVE)}.',
  wa=('لنتحدث عن سفري', 'مرحبا ATL Canada، لدي سؤال حول تكلفة تأشيرة الزيارة. جنسيتي: . عدد المسافرين: .'), rdv=('/ar/book-consultation/', 'احجز موعدًا'),
  body=[('الرسوم حسب عائلتك', grid(('من سيسافر؟', 'التأشيرة', 'البيومترية', 'المجموع'), fam(r, ('شخص واحد', 'زوجان', 'عائلة من أربعة أفراد', 'عائلة من خمسة أفراد فأكثر')))
      + n_('هذه رسوم الحكومة لعائلة تقدّم طلباتها في الوقت نفسه.', 'تبقى البيانات البيومترية صالحة عشر سنوات. إذا سبق أن قدّمتها، تدفع التأشيرة فقط.')),
   ('السعر مع مرافقتنا', grid(('طلبك', 'أتعابنا، من', 'رسوم الحكومة', 'المجموع، من'), full(r, ('تأشيرة الزيارة، شخص واحد', 'التأشيرة الفائقة، أحد الوالدين', 'التأشيرة الفائقة، الوالدان معًا')))
      + n_('بالدولار الكندي، وتُضاف الضرائب إلى أتعابنا. ' + a_('/ar/budget-calculator/', 'احسب ميزانيتي') + '.')),
   ('هل تحتاج فعلًا إلى دفع ثمن تأشيرة؟', info([('قد يكفي إذن eTA', f'سعره {r(AVE)}. وقد يستفيد منه المغربي المسافر جوًا إذا حصل على تأشيرة كندية خلال السنوات العشر الأخيرة أو لديه تأشيرة أمريكية صالحة.'), ('تأشيرتك ما زالت صالحة', 'إذا كانت تسمح بعدة زيارات فاستعملها، ولا تدفع شيئًا.'), ('البقاء مدة أطول', f'يكلّف التمديد {r(EXT)} للشخص إذا طلبته في الوقت المناسب.'), ('انتهاء الوضع القانوني', f'تكلّف استعادته {r(REV)}، ويجب طلبها خلال 90 يومًا.')])),
   ('بقية الميزانية', info([('التذكرة', 'انتظر القرار قبل شراء تذكرة غير قابلة للاسترداد.'), ('الإقامة', 'السكن والأكل والتنقل. والإقامة عند قريب تخفّض المبلغ الذي يجب إثباته.'), ('التأمين', 'إلزامي للتأشيرة الفائقة بتغطية قدرها ' + r(100000) + '، ويمكن دفعه على أقساط.'), ('الوثائق', 'الترجمات، والفحص الطبي للتأشيرة الفائقة.')])),
   ('كيف تتجنب دفع أكثر من اللازم؟', info([('قدّموا طلباتكم معًا', f'الحد الأقصى للتأشيرات {r(VF)} ابتداءً من خمسة أشخاص، وللبيانات البيومترية {r(B2)} ابتداءً من شخصين.'), ('استعمل الموقع الرسمي', f'بعض المواقع تقلّد موقع الحكومة وتبيع إذن eTA بسعر أعلى بكثير من {r(AVE)}.'), ('لا تُعد الطلب بسرعة', 'بعد الرفض، غالبًا يلقى الطلب نفسه الجواب نفسه، وتدفع مرة أخرى.'), ('اطلب الوثيقة المناسبة', 'التأشيرة الفائقة لوالديك تغنيك عن دفع التمديد في كل زيارة.')]))],
  fh='أسئلة شائعة', faq=[('كم تكلفة تأشيرة الزيارة إلى كندا؟', f'{r(V1)} لشخص واحد: {r(VI)} للتأشيرة و{r(B1)} للبيانات البيومترية إذا كانت مطلوبة. والتأشيرة السياحية هي الوثيقة نفسها وبالسعر نفسه.'),
   ('كم سعر إذن السفر الإلكتروني eTA إلى كندا؟', f'{r(AVE)} للشخص، من دون بيانات بيومترية. ويحل هذا الإذن محل التأشيرة لبعض المسافرين فقط، حسب الجنسية والتأشيرات السابقة.'),
   ('كم تكلفة التأشيرة الفائقة للوالدين؟', f'{r(V1)} رسومًا حكومية لأحد الوالدين و{r(2*VI+B2)} للوالدين معًا. ويلزم أيضًا تأمين صحي لسنة على الأقل وفحص طبي.'),
   ('كم تكلفة تمديد إقامة الزائر في كندا؟', f'{r(EXT)} للشخص. وإذا انتهى وضعك القانوني، فاستعادته تكلّف {r(REV)}.'),
   ('هل تدفع العائلة أقل لتأشيرة الزيارة؟', f'نعم، ابتداءً من خمسة أشخاص يقدّمون معًا: {r(VF)} كحد أقصى للتأشيرات. وللبيانات البيومترية حد أقصى قدره {r(B2)} ابتداءً من شخصين.'),
   ('هل تكلّف التأشيرة متعددة الدخول أكثر؟', f'لا. السعر {r(VI)} لدخول واحد أو عدة مرات، وIRCC هي التي تحدد النوع.'),
   ('هل تُسترد رسوم تأشيرة الزيارة عند الرفض؟', 'عمومًا لا. لا تُسترد الرسوم بعد بدء معالجة الطلب.')],
  rel=[('/ar/visitor-visa-super-visa/', 'أي تأشيرة تناسبك؟'), ('/ar/refused-application/', 'طلب مرفوض'), ('/ar/fees/', 'أتعابنا')], upd='آخر تحديث: 28 ديسمبر 2026.')}
if __name__ == '__main__':
    gen(ETU, {'fr': 'cout-permis-etudes-canada/', 'en': 'en/study-permit-cost/', 'ar': 'ar/study-permit-cost/'}, '2026-12-28')
    gen(VIS, {'fr': 'cout-visa-visiteur-canada/', 'en': 'en/visitor-visa-cost/', 'ar': 'ar/visitor-visa-cost/'}, '2026-12-28')
    print('build_costs : 6 pages')
