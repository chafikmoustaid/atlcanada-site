#!/usr/bin/env python3
"""« Étudier au Canada depuis le Maroc » (FR/EN/AR) : étapes et calendrier pour la rentrée de septembre 2027. Idempotent, lancé par postprocess.sh.
Faits vérifiés le 28 déc. 2026 (canada.ca) : attestation (PAL/TAL) de l'année 2027 seulement si émise en 2027, exemptions (maîtrise et doctorat au public, projet pilote francophone) ;
volet direct fermé le 8 nov. 2024 ; 23 448 $ hors Québec depuis le 1er sept. 2026 ; permis postdiplôme : NCLC 7 (université) ou 5 (collège)."""
import re, os, json, html
from urllib.parse import quote
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
SITE = 'https://www.atlcanada.com'; ISO = '2026-12-28'; e = lambda t: html.escape(t, quote=True)
SRC = {'fr': 'permis-de-travail-canada/', 'en': 'en/work-permit/', 'ar': 'ar/work-permit/'}
DST = {'fr': 'etudier-au-canada-depuis-le-maroc/', 'en': 'en/study-in-canada-from-morocco/', 'ar': 'ar/study-in-canada-from-morocco/'}
m = re.search(r"<td>Permis d'études</td><td[^>]*>\s*([\d ]+?) \$", open(R + 'honoraires/index.html', encoding='utf-8').read().replace('\u00a0', ' '))
if not m: raise SystemExit('build_study.py : prix introuvable')
F = m.group(1)
sec = lambda alt, t, b: f'<section class="sp{" alt" if alt else ""}"><div class="wrap"><h2>{t}</h2>\n{b}\n</div></section>\n'
info = lambda it: '<div class="info-grid">' + ''.join(f'<div class="info"><h3>{a}</h3><p>{b}</p></div>' for a, b in it) + '</div>'
cal = lambda it: '<ol class="cal-t">' + ''.join(f'<li><strong>{a}</strong><div><h3>{b}</h3><p>{c}</p></div></li>' for a, b, c in it) + '</ol>'
a_ = lambda u, t: f'<a href="{u}" style="text-decoration:underline">{t}</a>'
X = {
'fr': dict(home=('/', 'Accueil'), crumb='Étudier au Canada depuis le Maroc', title='Étudier au Canada depuis le Maroc : rentrée 2027 | ATL Canada',
  desc="Rentrée de septembre 2027 : les étapes, le calendrier mois par mois, le budget à prouver et les erreurs à éviter pour étudier au Canada depuis le Maroc.",
  eb='Maroc · rentrée de septembre 2027', h1='Étudier au Canada depuis le Maroc : étapes et calendrier 2027',
  lede="La rentrée de septembre 2027 se prépare maintenant. Voici quoi faire, mois par mois, pour déposer un dossier complet et à temps.",
  wa=('Parler de mon projet d\'études', "Bonjour ATL Canada, je vis au Maroc et je veux étudier au Canada en septembre 2027. Programme visé : . Dernier diplôme : ."), rdv=('/rendez-vous/', 'Prendre rendez-vous'),
  body=[('Votre calendrier pour septembre 2027', cal([
     ('Janvier – février', 'Choisir et postuler', "Comparez deux ou trois programmes, vérifiez que l'établissement est désigné, puis envoyez vos demandes d'admission. Chaque école a sa date limite, et certaines sont dès janvier."),
     ('Janvier – mars', "Préparer l'argent", "Commencez vos relevés bancaires tôt : l'agent regarde les six derniers mois. Renseignez-vous auprès de votre banque sur le transfert des frais de scolarité vers l'étranger."),
     ('Mars – avril', "Recevoir l'admission et l'attestation", "Avec l'admission, l'école vous guide pour la lettre d'attestation de la province. Pour le Québec, demandez aussi le CAQ."),
     ('Avril – mai', "Déposer le permis d'études", 'Le dossier part en ligne, complet. Ensuite, vous donnez vos empreintes et votre photo au centre VFS Global, sur rendez-vous.'),
     ('Juin – août', 'Attendre et organiser le départ', "Répondez vite si IRCC demande une pièce. N'achetez un billet non remboursable qu'après la décision."),
     ('Septembre', 'La rentrée', "Si la réponse tarde, demandez à l'école une rentrée en janvier plutôt que de tout recommencer.")])
     + '<p class="rf-n">Ce calendrier est celui que nous conseillons. Les dates exactes dépendent de votre école, de la province et des délais d\'IRCC.</p>'),
   ('Ce qui change la réponse', info([
     ("La lettre d'attestation de 2027", "Pour une demande déposée en 2027, il faut une attestation émise en 2027. Celle de 2026 ne sert plus après le 31 décembre. Elle se demande par l'école, pas auprès d'IRCC."),
     ('Qui en est dispensé ?', "Les étudiants à la maîtrise ou au doctorat dans un établissement public, et ceux admis dans le projet pilote pour étudiants francophones."),
     ("L'argent à prouver", "Hors Québec : au moins 23 448 $ pour une personne seule, en plus de la première année de scolarité et du transport. Le Québec fixe son propre montant."),
     ('Le projet pilote francophone', "Le Maroc en fait partie. Il vise des études d'au moins deux ans, surtout en français, hors Québec, dans une école participante, avec un niveau 5 en français (NCLC)."),
     ("Votre lettre d'explication", "Elle relie votre parcours, le programme et votre projet après les études. C'est souvent elle qui convainc, ou non, l'agent."),
     ('Travailler après les études', "Un permis postdiplôme est possible selon le programme. Il faut un niveau 7 en français ou en anglais après l'université, 5 après un collège. Vérifiez-le avant de vous inscrire.")])),
   ('Québec ou autre province ?', info([
     ('Hors Québec', "Une attestation de la province dans la plupart des cas, puis le permis d'études. Des programmes en français existent en Ontario, au Nouveau-Brunswick, au Manitoba et ailleurs."),
     ('Au Québec', "Une étape de plus : le CAQ, avec la mention de l'attestation, et un montant à prouver fixé par le Québec. Prévoyez du temps en plus.")])),
   ('Les erreurs que nous voyons le plus', info([
     ('Suivre de vieux conseils', "Le volet direct pour les études, plus rapide, est fermé depuis novembre 2024. Le placement garanti (CPG) n'est plus obligatoire : c'est une preuve parmi d'autres."),
     ('Un gros dépôt juste avant la demande', "Sans explication, il inquiète. Montrez d'où vient l'argent : salaire, épargne, vente, aide d'un parent."),
     ('Un programme sans lien avec votre parcours', "Changer de voie est possible, mais il faut l'expliquer clairement."),
     ('Payer une « admission garantie »', "Aucune école ni aucun intermédiaire ne peut garantir un permis. Vérifiez toujours l'admission auprès de l'école.")])),
   ('Combien ça coûte ?', f'<div class="prose"><p>Nos honoraires pour un permis d\'études commencent à {F}\u00a0$. Les frais du gouvernement sont à part : 150\u00a0$ pour le permis et 85\u00a0$ pour la biométrie. Les frais de scolarité se paient à l\'école.</p><p>{a_("/cout-permis-etudes-canada/", "Voir le détail du coût")} · {a_("/permis-etudes-canada-maroc/", "Tout sur le permis d études".replace("d études", "d\'études"))} · {a_("/documents-a-preparer-immigration-canada/", "Documents à préparer")}</p></div>')],
  fh='Questions fréquentes', faq=[
   ("Est-il trop tard pour la rentrée de septembre 2027 ?", "Non. L'hiver est le bon moment pour déposer les demandes d'admission. Certains programmes ferment dès janvier ou février : vérifiez la date de chaque école en premier."),
   ("Peut-on viser la rentrée de janvier 2028 ?", "Oui, beaucoup d'établissements ont une rentrée en janvier. C'est une bonne solution si l'admission ou le permis arrive trop tard pour septembre."),
   ("Combien d'argent faut-il prouver depuis le Maroc ?", "Hors Québec, au moins 23 448 $ de frais de subsistance pour une personne seule, plus la première année de scolarité et le transport. Le Québec fixe son propre montant."),
   ("Faut-il un test de langue ?", "Cela dépend de l'école et du programme. Pour le projet pilote francophone, il faut un niveau 5 en français (NCLC). Un test sert aussi plus tard, pour le permis postdiplôme."),
   ("Mon conjoint et mes enfants peuvent-ils venir avec moi ?", "Parfois. Le permis de travail du conjoint dépend de votre programme, et le montant à prouver augmente pour chaque personne. Nous le vérifions avec vous avant le dépôt."),
   ("Mon permis a été refusé l'an dernier. Puis-je recommencer ?", "Oui, si la nouvelle demande répond au motif du refus. Déposer le même dossier donne en général la même réponse.")],
  rel=[('/consultant-immigration-casablanca/', 'Consultant pour le Maroc'), ('/maroc/', 'Immigrer depuis le Maroc'), ('/permis-etudes-canada-maroc/', "Permis d'études"), ('/demande-refusee-immigration-canada/', 'Demande refusée')], upd='Dernière mise à jour : 28 décembre 2026.'),
'en': dict(home=('/en/', 'Home'), crumb='Study in Canada from Morocco', title='Study in Canada from Morocco: September 2027 | ATL Canada',
  desc='September 2027 intake: the steps, a month-by-month calendar, the funds to prove and the mistakes to avoid to study in Canada from Morocco.',
  eb='Morocco · September 2027 intake', h1='Study in Canada from Morocco: steps and 2027 calendar',
  lede='The September 2027 intake is prepared now. Here is what to do, month by month, to submit a complete application on time.',
  wa=('Talk about my study plan', 'Hello ATL Canada, I live in Morocco and want to study in Canada in September 2027. Program: . Last diploma: .'), rdv=('/en/book-consultation/', 'Book a consultation'),
  body=[('Your calendar for September 2027', cal([
     ('January – February', 'Choose and apply', 'Compare two or three programs, check that the institution is designated, then send your admission applications. Each school has its own deadline, and some are as early as January.'),
     ('January – March', 'Prepare the money', 'Start your bank statements early: the officer looks at the last six months. Ask your bank about transferring tuition fees abroad.'),
     ('March – April', 'Receive the admission and attestation', 'With the admission, the school guides you for the provincial attestation letter. For Quebec, also apply for the CAQ.'),
     ('April – May', 'Submit the study permit', 'The application goes online, complete. You then give your fingerprints and photo at the VFS Global centre, by appointment.'),
     ('June – August', 'Wait and plan your departure', 'Answer quickly if IRCC asks for a document. Buy a non-refundable ticket only after the decision.'),
     ('September', 'Classes start', 'If the answer is late, ask the school for a January start instead of beginning again.')])
     + '<p class="rf-n">This is the calendar we recommend. Exact dates depend on your school, the province and IRCC processing times.</p>'),
   ('What changes the answer', info([
     ('The 2027 attestation letter', 'An application submitted in 2027 needs an attestation issued in 2027. A 2026 letter is no longer valid after December 31. You get it through the school, not from IRCC.'),
     ('Who is exempt?', "Master's and doctoral students at a public institution, and students admitted to the pilot for French-speaking students."),
     ('The money to prove', 'Outside Quebec: at least $23,448 for one person, on top of first-year tuition and travel. Quebec sets its own amount.'),
     ('The French-speaking student pilot', 'Morocco is included. It covers studies of at least two years, mainly in French, outside Quebec, at a participating school, with level 5 in French (NCLC).'),
     ('Your explanation letter', 'It links your background, the program and your plans after graduation. It is often what convinces the officer, or not.'),
     ('Working after graduation', 'A post-graduation work permit is possible depending on the program. You need level 7 in French or English after university, 5 after college. Check this before you enrol.')])),
   ('Quebec or another province?', info([
     ('Outside Quebec', 'A provincial attestation in most cases, then the study permit. Programs in French exist in Ontario, New Brunswick, Manitoba and elsewhere.'),
     ('In Quebec', 'One more step: the CAQ, which mentions the attestation, and an amount to prove set by Quebec. Allow extra time.')])),
   ('The mistakes we see most', info([
     ('Following old advice', 'The faster Student Direct Stream has been closed since November 2024. A guaranteed investment certificate (GIC) is no longer mandatory: it is one proof among others.'),
     ('A large deposit just before applying', 'Without an explanation, it raises doubts. Show where the money comes from: salary, savings, a sale, help from a parent.'),
     ('A program unrelated to your background', 'Changing direction is possible, but it has to be explained clearly.'),
     ('Paying for a “guaranteed admission”', 'No school or intermediary can guarantee a permit. Always check the admission with the school.')])),
   ('How much does it cost?', f'<div class="prose"><p>Our fees for a study permit start at ${F}. Government fees are separate: $150 for the permit and $85 for biometrics. Tuition is paid to the school.</p><p>{a_("/en/study-permit-cost/", "See the cost in detail")} · {a_("/en/study-permit/", "All about the study permit")} · {a_("/en/documents-checklist/", "Documents to prepare")}</p></div>')],
  fh='Frequently asked questions', faq=[
   ('Is it too late for September 2027?', 'No. Winter is the right time to send admission applications. Some programs close as early as January or February: check each school\'s date first.'),
   ('Can I aim for January 2028?', 'Yes, many institutions have a January intake. It is a good solution if the admission or permit arrives too late for September.'),
   ('How much money do I need to prove from Morocco?', 'Outside Quebec, at least $23,448 in living expenses for one person, plus first-year tuition and travel. Quebec sets its own amount.'),
   ('Do I need a language test?', 'It depends on the school and the program. The French-speaking student pilot requires level 5 in French (NCLC). A test is also useful later for the post-graduation work permit.'),
   ('Can my spouse and children come with me?', "Sometimes. The spouse's work permit depends on your program, and the amount to prove goes up for each person. We check this with you before applying."),
   ('My permit was refused last year. Can I try again?', 'Yes, if the new application answers the reason for refusal. Submitting the same file usually gets the same answer.')],
  rel=[('/en/immigration-consultant-casablanca/', 'Consultant for Morocco'), ('/en/immigrate-from-morocco/', 'Immigrate from Morocco'), ('/en/study-permit/', 'Study permit'), ('/en/refused-application/', 'Refused application')], upd='Last updated: December 28, 2026.'),
'ar': dict(home=('/ar/', 'الرئيسية'), crumb='الدراسة في كندا من المغرب', title='الدراسة في كندا من المغرب: دخول سبتمبر 2027 | ATL Canada',
  desc='دخول سبتمبر 2027: الخطوات، والجدول الزمني شهرًا بشهر، والمبلغ المطلوب إثباته، والأخطاء التي يجب تجنبها للدراسة في كندا من المغرب.',
  eb='المغرب · دخول سبتمبر 2027', h1='الدراسة في كندا من المغرب: الخطوات والجدول الزمني 2027',
  lede='يُحضَّر دخول سبتمبر 2027 من الآن. إليك ما يجب فعله شهرًا بشهر لتقديم ملف كامل وفي الوقت المناسب.',
  wa=('لنتحدث عن مشروع دراستي', 'مرحبا ATL Canada، أعيش في المغرب وأريد الدراسة في كندا في سبتمبر 2027. البرنامج: . آخر شهادة: .'), rdv=('/ar/book-consultation/', 'احجز موعدًا'),
  body=[('جدولك الزمني لدخول سبتمبر 2027', cal([
     ('يناير – فبراير', 'اختيار البرنامج والتقديم', 'قارن بين برنامجين أو ثلاثة، وتأكد من أن المؤسسة معتمدة لاستقبال الطلبة الأجانب، ثم أرسل طلبات القبول. لكل مؤسسة آخر أجل خاص بها، وبعضها ينتهي في يناير.'),
     ('يناير – مارس', 'تجهيز المال', 'ابدأ بتحضير كشوفك البنكية مبكرًا، فالموظف ينظر إلى الأشهر الستة الأخيرة. واسأل بنكك عن تحويل رسوم الدراسة إلى الخارج.'),
     ('مارس – أبريل', 'القبول ورسالة التصديق', 'بعد القبول، ترشدك المؤسسة للحصول على رسالة التصديق من المقاطعة. وبالنسبة إلى كيبيك، اطلب أيضًا شهادة CAQ.'),
     ('أبريل – مايو', 'تقديم طلب تصريح الدراسة', 'يُرسل الملف كاملًا عبر الإنترنت، ثم تقدّم بصماتك وصورتك في مركز VFS Global بموعد مسبق.'),
     ('يونيو – أغسطس', 'الانتظار وتنظيم السفر', 'أجب بسرعة إذا طلبت IRCC وثيقة. ولا تشترِ تذكرة غير قابلة للاسترداد إلا بعد القرار.'),
     ('سبتمبر', 'بداية الدراسة', 'إذا تأخر الرد، فاطلب من المؤسسة الدخول في يناير بدل البدء من جديد.')])
     + '<p class="rf-n">هذا هو الجدول الذي ننصح به. أما التواريخ الدقيقة فتتوقف على المؤسسة والمقاطعة ومدة المعالجة لدى IRCC.</p>'),
   ('ما الذي يؤثر في القرار', info([
     ('رسالة التصديق لسنة 2027', 'الطلب المقدَّم في 2027 يحتاج إلى رسالة تصديق صادرة في 2027. ورسالة 2026 لا تصلح بعد 31 ديسمبر. وتُطلب عن طريق المؤسسة، لا من IRCC.'),
     ('من المعفى منها؟', 'طلبة الماجستير والدكتوراه في مؤسسة عمومية، والمقبولون في المشروع التجريبي للطلبة الناطقين بالفرنسية.'),
     ('المبلغ المطلوب إثباته', 'خارج كيبيك: <bdi dir="ltr">23\u00a0448\u00a0$</bdi> على الأقل لشخص واحد، إضافة إلى رسوم السنة الأولى والسفر. وتحدد كيبيك مبلغها الخاص.'),
     ('المشروع التجريبي للناطقين بالفرنسية', 'المغرب من البلدان المؤهلة. ويخص دراسة لا تقل عن سنتين، أغلبها بالفرنسية، خارج كيبيك، في مؤسسة مشارِكة، مع المستوى 5 في الفرنسية (NCLC).'),
     ('رسالة التوضيح', 'تربط بين مسارك والبرنامج ومشروعك بعد الدراسة. وكثيرًا ما تكون هي ما يُقنع الموظف أو لا يُقنعه.'),
     ('العمل بعد الدراسة', 'يمكن الحصول على تصريح عمل بعد التخرج حسب البرنامج. ويلزم المستوى 7 في الفرنسية أو الإنجليزية بعد الجامعة، و5 بعد المعهد. تحقق من ذلك قبل التسجيل.')])),
   ('كيبيك أم مقاطعة أخرى؟', info([
     ('خارج كيبيك', 'رسالة تصديق من المقاطعة في معظم الحالات، ثم تصريح الدراسة. وتوجد برامج بالفرنسية في أونتاريو ونيو برونزويك ومانيتوبا وغيرها.'),
     ('في كيبيك', 'خطوة إضافية: شهادة CAQ التي تتضمن إشارة التصديق، ومبلغ تحدده كيبيك. خصّص وقتًا إضافيًا.')])),
   ('أكثر الأخطاء التي نراها', info([
     ('اتباع نصائح قديمة', 'المسار المباشر السريع للدراسة مغلق منذ نوفمبر 2024. وشهادة الاستثمار المضمونة (GIC) لم تعد إلزامية، بل هي دليل من بين أدلة أخرى.'),
     ('إيداع كبير قبل الطلب مباشرة', 'دون تفسير، يثير الشك. أثبت مصدر المال: راتب، ادخار، بيع، أو مساعدة من أحد الوالدين.'),
     ('برنامج لا علاقة له بمسارك', 'تغيير الاتجاه ممكن، لكن يجب شرحه بوضوح.'),
     ('الدفع مقابل «قبول مضمون»', 'لا يمكن لأي مؤسسة أو وسيط ضمان التصريح. تحقق دائمًا من القبول لدى المؤسسة نفسها.')])),
   ('كم يكلف ذلك؟', f'<div class="prose"><p>أتعابنا لتصريح الدراسة ابتداءً من <bdi dir="ltr">{F}\u00a0$</bdi>. والرسوم الحكومية منفصلة: <bdi dir="ltr">150\u00a0$</bdi> للتصريح و<bdi dir="ltr">85\u00a0$</bdi> للبصمات. أما رسوم الدراسة فتُدفع للمؤسسة.</p><p>{a_("/ar/study-permit-cost/", "تفاصيل التكلفة")} · {a_("/ar/study-permit-morocco/", "كل شيء عن تصريح الدراسة")} · {a_("/ar/documents-checklist/", "الوثائق المطلوبة")}</p></div>')],
  fh='أسئلة شائعة', faq=[
   ('هل فات الأوان لدخول سبتمبر 2027؟', 'لا. الشتاء هو الوقت المناسب لإرسال طلبات القبول. وبعض البرامج تغلق في يناير أو فبراير، فتحقق أولًا من آخر أجل لدى كل مؤسسة.'),
   ('هل يمكن استهداف دخول يناير 2028؟', 'نعم، لدى مؤسسات كثيرة دخول في يناير. وهو حل جيد إذا وصل القبول أو التصريح متأخرًا عن سبتمبر.'),
   ('كم المبلغ المطلوب إثباته من المغرب؟', 'خارج كيبيك، 23,448 دولارا كنديا على الأقل لمصاريف العيش لشخص واحد، إضافة إلى رسوم السنة الأولى والسفر. وتحدد كيبيك مبلغها الخاص.'),
   ('هل يلزم اختبار لغة؟', 'يتوقف ذلك على المؤسسة والبرنامج. ويشترط المشروع التجريبي للناطقين بالفرنسية المستوى 5 في الفرنسية (NCLC). ويفيد الاختبار لاحقًا لتصريح العمل بعد التخرج.'),
   ('هل يمكن أن يرافقني زوجي أو زوجتي وأطفالي؟', 'أحيانًا. يتوقف تصريح عمل الزوج أو الزوجة على برنامجك، ويرتفع المبلغ المطلوب مع كل فرد. نتحقق من ذلك معك قبل التقديم.'),
   ('رُفض طلبي في السنة الماضية. هل يمكنني المحاولة من جديد؟', 'نعم، إذا أجاب الطلب الجديد عن سبب الرفض. أما تقديم الملف نفسه فيعطي عادةً النتيجة نفسها.')],
  rel=[('/ar/immigration-consultant-casablanca/', 'مكتب هجرة للمغرب'), ('/ar/immigrate-from-morocco/', 'الهجرة من المغرب'), ('/ar/study-permit-morocco/', 'تصريح الدراسة'), ('/ar/refused-application/', 'طلب مرفوض')], upd='آخر تحديث: 28 ديسمبر 2026.')}
def gen(X, DST, ISO):  # gabarit commun, aussi utilisé par build_lottery.py
    for l, x in X.items():
        s = open(R + SRC[l] + 'index.html', encoding='utf-8').read(); dst = '/' + DST[l]; url = SITE + dst
        ot = re.search(r'<title>(.*?)</title>', s).group(1); od = re.search(r'<meta name="description" content="(.*?)"', s).group(1)
        i, j = s.index('<main>'), s.index('</main>'); head, main, foot = s[:i], s[i:j], s[j:]
        office = re.search(r'<section class="sp" id="bureaux">.*?</section>', main, re.S).group(0)
        head = head.replace(f'content="{ot}"', f'content="{e(x["title"])}"').replace(f'<title>{ot}</title>', f'<title>{e(x["title"])}</title>').replace(f'content="{od}"', f'content="{e(x["desc"])}"')
        for k in SRC:
            head = head.replace(f'href="{SITE}/{SRC[k]}"', f'href="{SITE}/{DST[k]}"').replace(f'content="{SITE}/{SRC[k]}"', f'content="{SITE}/{DST[k]}"')
            head = re.sub(r'(<a (?=[^>]*lang=")[^>]*href=")/' + re.escape(SRC[k]) + '"', lambda q: q.group(1) + '/' + DST[k] + '"', head)
        g = json.loads(re.search(r'ld\+json">(.*?)</script>', head, re.S).group(1)); plain = lambda t: re.sub('<[^>]+>', '', t)
        g['@graph'] = [n for n in g['@graph'] if n['@type'] in ('ProfessionalService', 'WebSite')] + [
            {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': x['title'], 'description': x['desc'], 'inLanguage': l, 'dateModified': ISO, 'isPartOf': {'@id': SITE + '/#website'}, 'about': {'@id': SITE + '/#organization'}},
            {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'name': a, 'item': SITE + b} for n, (a, b) in enumerate([(x['home'][1], x['home'][0]), (x['crumb'], dst)])]},
            {'@type': 'FAQPage', '@id': url + '#faq', 'inLanguage': l, 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a)}} for q, a in x['faq']]}]
        head = re.sub(r'(ld\+json">).*?(</script>)', lambda q: q.group(1) + json.dumps(g, ensure_ascii=False) + q.group(2), head, count=1, flags=re.S)
        svg = re.search(r'class="fab-wa"[^>]*>(<svg.*?</svg>)', s, re.S).group(1); svg = svg if 'wa-ico' in svg else svg.replace('<svg ', '<svg class="wa-ico" ', 1)
        cta = f'<div class="hero-cta"><a class="btn hc-wa" href="https://wa.me/15142956635?text={quote(x["wa"][1])}" target="_blank" rel="noopener">{svg}{x["wa"][0]}</a><a class="btn hc-rdv" href="{x["rdv"][0]}">{x["rdv"][1]}</a></div>'
        new = (f'<main>\n<section class="pg-hero"><div class="wrap">\n  <p class="crumb"><a href="{x["home"][0]}">{x["home"][1]}</a> › {x["crumb"]}</p>\n  <p class="eyebrow">{x["eb"]}</p>\n  <h1>{x["h1"]}</h1>\n  <p class="lede">{x["lede"]}</p>\n  {cta}\n</div></section>\n'
            + ''.join(sec(k % 2, t, b) for k, (t, b) in enumerate(x['body']))
            + f'<section class="sp{" alt" if len(x["body"]) % 2 else ""}" id="faq"><div class="wrap"><h2>{x["fh"]}</h2><div class="faq-list">' + ''.join(f'<details class="faq-item"{" open" if k == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for k, (q, a) in enumerate(x['faq'])) + '</div></div></section>\n'
            + f'<section class="sp{"" if len(x["body"]) % 2 else " alt"}"><div class="wrap">\n<p class="note" style="margin-top:0">{x["upd"]}</p>\n<div class="related" style="display:flex;flex-wrap:wrap;gap:12px">' + ''.join(f'<a class="btn btn-outline" style="color:var(--ink);border-color:var(--ink)" href="{u}">{t}</a>' for u, t in x['rel']) + '</div></div></section>\n' + office + '\n')
        new = re.sub(r'>[^<]+<', lambda q: re.sub(r'(?<=\d) (?=\d{3}(?!\d))|(?<=\d) (?=\$)|(?<=295) (?=6635)', '\u00a0', q.group(0)), new)  # montants et téléphone jamais coupés (texte seulement, pas les attributs ni les icônes)
        os.makedirs(R + DST[l], exist_ok=True); open(R + DST[l] + 'index.html', 'w', encoding='utf-8').write(head + new + foot)
def llms(mark, line):
    p = R + 'llms.txt'; ll = open(p, encoding='utf-8').read()
    if mark in ll: return
    ll, k = re.subn(r'(- \[Immigrer depuis la Tunisie\])', lambda q: line + q.group(1), ll, count=1)
    if not k: raise SystemExit('repère absent dans llms.txt')
    open(p, 'w', encoding='utf-8').write(ll)
if __name__ == '__main__':
    gen(X, DST, ISO)
    llms(DST['fr'], f"- [Étudier au Canada depuis le Maroc]({SITE}/{DST['fr']}): étapes et calendrier pour la rentrée de septembre 2027 · [English]({SITE}/{DST['en']}) · [العربية]({SITE}/{DST['ar']})\n")
    print('build_study : 3 pages')
