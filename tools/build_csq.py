#!/usr/bin/env python3
"""« Qu'est-ce que le CSQ ? » (FR/EN/AR). Choisi d'après Search Console (28 déc. 2026) : « csq », « what is csq », « csq certificate ». Gabarit : build_study.gen. Idempotent.
Faits vérifiés le 28 déc. 2026 (quebec.ca, canada.ca) : validité 24 mois ou jusqu'à la décision d'IRCC ; PSTQ 970 $ + 207 $ par personne dès le 1er janv. 2027 (940 $ + 201 $ en 2026), AJUSTÉS CHAQUE 1er JANVIER (mettre Q et YEAR à jour) ; PEQ fermé depuis le 31 oct. 2026."""
from build_study import sec, info, a_, gen, llms, SITE
from price_pages import tb, PR, B1, B2
Q, QF, YEAR = 970, 207, 2027
if (PR, B1, B2) != (1590, 85, 170): raise SystemExit('build_csq.py : un frais fédéral a changé')
PR, B1, B2 = int(PR), int(B1), int(B2)
def cmp3(th, rows): return '<div class="tbl-wrap"><table class="tbl"><thead><tr>' + ''.join(f'<th>{x}</th>' for x in th) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>' for r in rows) + '</tbody></table></div>'
N = '\u00a0'; note = lambda t: f'<p class="note">{t}</p>'
f = lambda v: f'{v:,}'.replace(',', N) + N + '$'; e = lambda v: f'${v:,}'; ar = lambda v: f'<bdi dir="ltr">{f(v)}</bdi>'
steps = lambda it: '<ol class="steps">' + ''.join(f'<li><span>{x}</span></li>' for x in it) + '</ol>'
one, two = Q + PR + B1, Q + QF + 2 * PR + B2
X = {
'fr': dict(home=('/', 'Accueil'), crumb='Le CSQ expliqué', title="Qu'est-ce que le CSQ ? Certificat de sélection | ATL Canada",
  desc="Le CSQ est le document par lequel le Québec vous choisit comme immigrant. Comment l'obtenir, combien il coûte, sa durée de 24 mois et quoi faire après.",
  eb='Québec · expliqué simplement', h1="Qu'est-ce que le CSQ, le Certificat de sélection du Québec ?",
  lede="Le CSQ confirme que le Québec vous a choisi pour vous y installer de façon permanente. Ce n'est pas encore la résidence permanente : il faut ensuite la demander au gouvernement du Canada.",
  wa=('Parler de mon projet', "Bonjour ATL Canada, j'aimerais parler de mon projet au Canada. Mon métier : . Mon niveau de français : . Je vis à : ."), rdv=('/rendez-vous/', 'Prendre rendez-vous'),
  body=[('CSQ, CAQ, résidence permanente : ne pas confondre', cmp3(('Document', 'Qui le donne ?', 'À quoi il sert'), [('CSQ', 'Québec', "S'installer pour de bon : c'est la première étape vers la résidence permanente."), ('CAQ', 'Québec', 'Étudier ou travailler au Québec pour un temps limité.'), ('Résidence permanente', 'Canada (IRCC)', 'Vivre et travailler au Canada sans limite de temps.')])),
    ('Comment obtenir un CSQ ?', '<div class="prose"><p>Pour un travailleur qualifié, la voie principale est le Programme de sélection des travailleurs qualifiés (PSTQ).</p></div>' + steps(["Remplir une déclaration d'intérêt gratuite dans Arrima, la plateforme du Québec.", "Attendre une invitation. Elle dépend de votre profil et des besoins du Québec, et elle n'est jamais garantie.", "Accepter l'invitation dans les 30 jours.", 'Envoyer la demande de sélection permanente avec les documents, en général dans les 60 jours, et payer les frais.', 'Recevoir le CSQ si la réponse est favorable, pour vous et la famille qui vous accompagne.'])
      + note("Le Programme de l'expérience québécoise (PEQ) ne reçoit plus de demandes depuis le 31 octobre 2026. Une personne parrainée ou reconnue réfugiée au Québec suit un parcours différent.")),
    ('Combien coûte le CSQ ?', tb(('Frais', 'Montant'), [(f'Québec : demandeur principal, tarif {YEAR}', f(Q)), (f'Québec : conjoint ou enfant, par personne, tarif {YEAR}', f(QF)), ('Canada : résidence permanente, par adulte', f(PR)), ('Canada : résidence permanente, par enfant', f(270)), ('Biométrie : une personne, ou famille', f'{B1} ou {f(B2)}'), ('Total pour une personne', f(one)), ('Total pour un couple', f(two))])
      + note('Ces tarifs du Québec s\'appliquent dès le 1er janvier 2027. En 2026, ils étaient de 940 $ et 201 $.')),
    ('Vous avez votre CSQ : et après ?', info([('Vous avez 24 mois', "C'est la durée du CSQ. Déposez votre demande de résidence permanente avant la fin de cette période."), ('Il reste valide pendant l\'étude', "Si votre demande fédérale est en traitement, le CSQ reste bon jusqu'à la décision, même après sa date."), ('Le CSQ ne donne pas le droit de travailler', "Il vous faut toujours un permis de travail valide, jusqu'à la résidence permanente."), ('Le Canada vérifie le reste', "IRCC examine la santé, la sécurité et les antécédents. Il peut refuser une personne qui a un CSQ.")])),
    ('Québec ou reste du Canada ?', '<div class="prose"><p>Le CSQ sert seulement à ceux qui veulent vivre au Québec. Pour les autres provinces, il faut passer par Entrée express ou un programme provincial, sans CSQ. Si vous parlez bien français, comparez les deux voies : les tirages francophones demandent souvent un score plus bas.</p><p>' + a_('/immigration-quebec-canada/', 'Immigrer au Québec') + ' · ' + a_('/entree-express-francophone-maroc/', 'Entrée express francophone') + ' · ' + a_('/tirages-entree-express/', 'Derniers tirages') + '</p></div>')],
  fh='Questions fréquentes', faq=[
    ('Que veut dire CSQ ?', "Certificat de sélection du Québec. C'est le document qui confirme que le Québec vous a choisi pour y vivre de façon permanente."),
    ('Combien de temps le CSQ est-il valide ?', "24 mois. Si votre demande de résidence permanente est déjà en traitement, il reste valide jusqu'à la décision d'IRCC."),
    ('Le CSQ donne-t-il la résidence permanente ?', "Non. C'est la première étape. La résidence permanente est accordée ensuite par le gouvernement du Canada, après une demande séparée."),
    ('Peut-on travailler avec un CSQ ?', "Non, pas avec le CSQ seul. Il faut un permis de travail valide jusqu'à la résidence permanente."),
    ('Quelle est la différence entre CSQ et CAQ ?', "Le CAQ est temporaire : il sert à étudier ou à travailler un temps au Québec. Le CSQ sert à s'y installer pour de bon."),
    ('Combien coûte le CSQ en 2027 ?', f"{Q} $ pour le demandeur principal et {QF} $ pour chaque membre de la famille, en frais du Québec. Ces montants changent chaque 1er janvier, et les frais fédéraux s'ajoutent.")],
  rel=[('/immigration-quebec-canada/', 'Immigrer au Québec'), ('/frais-residence-permanente-canada/', 'Frais de résidence permanente'), ('/residence-permanente-canada/', 'Résidence permanente')], upd='Dernière mise à jour : 28 décembre 2026.'),
'en': dict(home=('/en/', 'Home'), crumb='The CSQ explained', title='What is a CSQ? Quebec Selection Certificate | ATL Canada',
  desc='A CSQ is the document by which Quebec selects you as an immigrant. How to get it, what it costs, its 24-month validity and what to do next.',
  eb='Quebec · explained simply', h1='What is a CSQ, the Quebec Selection Certificate?',
  lede='A CSQ (Certificat de sélection du Québec) confirms that Quebec has chosen you to settle there permanently. It is not permanent residence yet: you must then apply to the Government of Canada.',
  wa=('Talk about my project', 'Hello ATL Canada, I would like to talk about my plans for Canada. My occupation: . My level of French: . I live in: .'), rdv=('/en/book-consultation/', 'Book a consultation'),
  body=[('CSQ, CAQ, permanent residence: the difference', cmp3(('Document', 'Who issues it?', 'What it is for'), [('CSQ', 'Quebec', 'Settling for good: it is the first step toward permanent residence.'), ('CAQ', 'Quebec', 'Studying or working in Quebec for a limited time.'), ('Permanent residence', 'Canada (IRCC)', 'Living and working in Canada with no time limit.')])),
    ('How do you get a CSQ?', '<div class="prose"><p>For a skilled worker, the main route is the Skilled Worker Selection Program (PSTQ).</p></div>' + steps(["Fill in a free expression of interest in Arrima, Quebec's platform.", "Wait for an invitation. It depends on your profile and Quebec's needs, and it is never guaranteed.", 'Accept the invitation within 30 days.', 'Send the permanent selection application with the documents, usually within 60 days, and pay the fees.', 'Receive the CSQ if the answer is favourable, for you and the family coming with you.'])
      + note('The Quebec Experience Program (PEQ) has not accepted applications since October 31, 2026. A person who is sponsored or recognized as a refugee in Quebec follows a different process.')),
    ('How much does a CSQ cost?', tb(('Fee', 'Amount'), [(f'Quebec: principal applicant, {YEAR} rate', e(Q)), (f'Quebec: spouse or child, per person, {YEAR} rate', e(QF)), ('Canada: permanent residence, per adult', e(PR)), ('Canada: permanent residence, per child', e(270)), ('Biometrics: one person, or a family', f'${B1} or ${B2}'), ('Total for one person', e(one)), ('Total for a couple', e(two))])
      + note('These Quebec rates apply from January 1, 2027. In 2026, they were $940 and $201.')),
    ('You have your CSQ: what next?', info([('You have 24 months', 'That is how long a CSQ lasts. Submit your permanent residence application before the end of that period.'), ('It stays valid during processing', 'If your federal application is being processed, the CSQ remains valid until the decision, even after its date.'), ('A CSQ does not let you work', 'You still need a valid work permit until you become a permanent resident.'), ('Canada checks the rest', 'IRCC reviews health, security and background. It can refuse a person who holds a CSQ.')])),
    ('Quebec or the rest of Canada?', '<div class="prose"><p>The CSQ is only for people who want to live in Quebec. For the other provinces, you go through Express Entry or a provincial program, with no CSQ. If you speak French well, compare both routes: French-language draws often require a lower score.</p><p>' + a_('/en/immigrate-to-quebec/', 'Immigrate to Quebec') + ' · ' + a_('/en/express-entry-french/', 'Express Entry for French speakers') + ' · ' + a_('/en/express-entry-draws/', 'Latest draws') + '</p></div>')],
  fh='Frequently asked questions', faq=[
    ('What does CSQ stand for?', 'Certificat de sélection du Québec, or Quebec Selection Certificate. It confirms that Quebec has chosen you to live there permanently.'),
    ('How long is a CSQ valid?', '24 months. If your permanent residence application is already being processed, it stays valid until IRCC makes a decision.'),
    ('Is a CSQ the same as permanent residence?', 'No. It is the first step. Permanent residence is then granted by the Government of Canada, after a separate application.'),
    ('Can I work in Quebec with a CSQ?', 'Not with the CSQ alone. You need a valid work permit until you become a permanent resident.'),
    ('What is the difference between a CSQ and a CAQ?', 'A CAQ is temporary: it is for studying or working in Quebec for a time. A CSQ is for settling there for good.'),
    ('How much does a CSQ cost in 2027?', f'${Q} for the principal applicant and ${QF} for each family member, in Quebec fees. These amounts change every January 1, and federal fees are extra.')],
  rel=[('/en/immigrate-to-quebec/', 'Immigrate to Quebec'), ('/en/permanent-residence-fees/', 'Permanent residence fees'), ('/en/permanent-residence/', 'Permanent residence')], upd='Last updated: December 28, 2026.'),
'ar': dict(home=('/ar/', 'الرئيسية'), crumb='شرح شهادة CSQ', title='ما هي شهادة CSQ؟ شهادة اختيار كيبيك | ATL Canada',
  desc='شهادة CSQ هي الوثيقة التي تختارك بها كيبيك للهجرة. كيف تحصل عليها، وكم تكلف، ومدة صلاحيتها 24 شهرًا، وماذا تفعل بعدها.',
  eb='كيبيك · شرح مبسّط', h1='ما هي شهادة CSQ، شهادة اختيار كيبيك؟',
  lede='تؤكد شهادة CSQ أن كيبيك اختارتك للاستقرار فيها بشكل دائم. وهي ليست الإقامة الدائمة بعد: يجب طلبها بعد ذلك من حكومة كندا.',
  wa=('لنتحدث عن مشروعي', 'مرحبا ATL Canada، أود التحدث عن مشروعي في كندا. مهنتي: . مستواي في الفرنسية: . أعيش في: .'), rdv=('/ar/book-consultation/', 'احجز موعدًا'),
  body=[('الفرق بين CSQ وCAQ والإقامة الدائمة', cmp3(('الوثيقة', 'من يمنحها؟', 'ما فائدتها'), [('CSQ', 'كيبيك', 'الاستقرار الدائم: هي الخطوة الأولى نحو الإقامة الدائمة.'), ('CAQ', 'كيبيك', 'الدراسة أو العمل في كيبيك لمدة محددة.'), ('الإقامة الدائمة', 'كندا (IRCC)', 'العيش والعمل في كندا دون مدة محددة.')])),
    ('كيف تحصل على شهادة CSQ؟', '<div class="prose"><p>بالنسبة إلى العامل المؤهل، المسار الرئيسي هو برنامج اختيار العمال المؤهلين (PSTQ).</p></div>' + steps(['ملء إعلان اهتمام مجاني في Arrima، منصة كيبيك.', 'انتظار الدعوة. وهي تتوقف على ملفك وعلى احتياجات كيبيك، وليست مضمونة أبدًا.', 'قبول الدعوة خلال 30 يومًا.', 'إرسال طلب الاختيار الدائم مع الوثائق، خلال 60 يومًا عمومًا، ودفع الرسوم.', 'تسلّم شهادة CSQ إذا كان الرد إيجابيًا، لك ولأفراد عائلتك المرافقين.'])
      + note('لم يعد برنامج التجربة الكيبيكية (PEQ) يستقبل الطلبات منذ 31 أكتوبر 2026. أما من تمت كفالته أو الاعتراف به لاجئًا في كيبيك فيتبع مسارًا مختلفًا.')),
    ('كم تكلف شهادة CSQ؟', tb(('الرسوم', 'المبلغ'), [(f'كيبيك: صاحب الطلب، تعرفة {YEAR}', f(Q)), (f'كيبيك: الزوج أو الطفل، للشخص، تعرفة {YEAR}', f(QF)), ('كندا: الإقامة الدائمة، للبالغ', f(PR)), ('كندا: الإقامة الدائمة، للطفل', f(270)), ('البيانات البيومترية: شخص واحد', f(B1)), ('البيانات البيومترية: عائلة', f(B2)), ('المجموع لشخص واحد', f(one)), ('المجموع لزوجين', f(two))])
      + note('تُطبَّق رسوم كيبيك هذه ابتداءً من 1 يناير 2027. وفي 2026 كانت <bdi dir="ltr">940 $</bdi> و<bdi dir="ltr">201 $</bdi>.')),
    ('حصلت على CSQ: ماذا بعد؟', info([('أمامك 24 شهرًا', 'هذه مدة صلاحية الشهادة. قدّم طلب الإقامة الدائمة قبل نهايتها.'), ('تبقى صالحة خلال المعالجة', 'إذا كان طلبك الفيدرالي قيد المعالجة، تبقى الشهادة صالحة إلى حين صدور القرار، حتى بعد تاريخها.'), ('لا تمنحك حق العمل', 'تحتاج دائمًا إلى تصريح عمل صالح إلى أن تحصل على الإقامة الدائمة.'), ('كندا تتحقق من الباقي', 'تدرس IRCC الصحة والأمن والسوابق. ويمكنها رفض شخص يحمل شهادة CSQ.')])),
    ('كيبيك أم باقي كندا؟', '<div class="prose"><p>تخص شهادة CSQ من يريد العيش في كيبيك فقط. أما المقاطعات الأخرى فتمر عبر الدخول السريع أو برنامج مقاطعة، دون CSQ. وإذا كنت تتحدث الفرنسية جيدًا، فقارن بين الطريقين: فسحوبات الناطقين بالفرنسية تتطلب غالبًا درجة أقل.</p><p>' + a_('/ar/immigrate-to-quebec/', 'الهجرة إلى كيبيك') + ' · ' + a_('/ar/express-entry-french/', 'الدخول السريع للناطقين بالفرنسية') + ' · ' + a_('/ar/express-entry-draws/', 'آخر السحوبات') + '</p></div>')],
  fh='أسئلة شائعة', faq=[
    ('ما معنى CSQ؟', 'شهادة اختيار كيبيك. وهي الوثيقة التي تؤكد أن كيبيك اختارتك للعيش فيها بشكل دائم.'),
    ('كم مدة صلاحية CSQ؟', '24 شهرًا. وإذا كان طلب الإقامة الدائمة قيد المعالجة، تبقى صالحة إلى حين صدور قرار IRCC.'),
    ('هل CSQ هي الإقامة الدائمة؟', 'لا. هي الخطوة الأولى. وتمنح حكومة كندا الإقامة الدائمة بعد طلب منفصل.'),
    ('هل يمكن العمل بشهادة CSQ؟', 'لا، ليس بالشهادة وحدها. يلزم تصريح عمل صالح إلى حين الحصول على الإقامة الدائمة.'),
    ('ما الفرق بين CSQ وCAQ؟', 'شهادة CAQ مؤقتة للدراسة أو العمل في كيبيك لمدة محددة. أما CSQ فهي للاستقرار فيها بشكل دائم.'),
    ('كم تكلف شهادة CSQ في 2027؟', f'{f(Q)} لصاحب الطلب و{f(QF)} لكل فرد من العائلة، رسومًا لكيبيك. وتتغير هذه المبالغ في الأول من يناير من كل سنة، وتُضاف إليها الرسوم الفيدرالية.')],
  rel=[('/ar/immigrate-to-quebec/', 'الهجرة إلى كيبيك'), ('/ar/permanent-residence-fees/', 'رسوم الإقامة الدائمة'), ('/ar/permanent-residence/', 'الإقامة الدائمة')], upd='آخر تحديث: 28 ديسمبر 2026.')}
DST = {'fr': 'csq-certificat-selection-quebec/', 'en': 'en/csq-quebec-selection-certificate/', 'ar': 'ar/csq-quebec-selection-certificate/'}
gen(X, DST, '2026-12-28')
llms(DST['fr'], f"- [Qu'est-ce que le CSQ ?]({SITE}/{DST['fr']}): Certificat de sélection du Québec, étapes, coût, validité · [English]({SITE}/{DST['en']}) · [العربية]({SITE}/{DST['ar']})\n")
print('build_csq : 3 pages', one, two)
