#!/usr/bin/env python3
"""Page « Renouvellement du permis de travail » en FR/EN/AR, bâtie sur le gabarit de la page Permis de travail (en-tête, pied de page, bureaux,
encadré des prix). Lancé en premier par postprocess.sh ; idempotent. Règles et frais vérifiés sur le site d'IRCC le 22 déc. 2026."""
import re, os, json, html
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
SITE = 'https://www.atlcanada.com'; ISO = '2026-12-28'; e = lambda t: html.escape(t, quote=True)
SRC = {'fr': 'permis-de-travail-canada/', 'en': 'en/work-permit/', 'ar': 'ar/work-permit/'}
DST = {'fr': 'renouvellement-permis-travail-canada/', 'en': 'en/work-permit-renewal/', 'ar': 'ar/work-permit-renewal/'}
info = lambda items: '<div class="info-grid">' + ''.join(f'<div class="info"><h3>{a}</h3><p>{b}</p></div>' for a, b in items) + '</div>'
steps = lambda items: '<ol class="steps">\n' + ''.join(f'<li><span>{x}</span></li>\n' for x in items) + '</ol>'
def cmp(c): return '<div class="cmp">' + ''.join(f'<div class="cmp-card{" b" if k else ""}"><h3>{t}</h3>' + ''.join(f'<div class="cmp-row"><b>{a}</b><span>{b}</span></div>' for a, b in rows) + '</div>' for k, (t, rows) in enumerate(c)) + '</div>'
def table(h, rows): return f'<div class="tbl-wrap"><table class="tbl"><thead><tr><th>{h[0]}</th><th class="num">{h[1]}</th></tr></thead><tbody>' + ''.join(f'<tr><td>{a}</td><td class="num">{b}</td></tr>' for a, b in rows) + '</tbody></table></div>'
sec = lambda alt, t, b: f'<section class="sp{" alt" if alt else ""}"><div class="wrap"><h2>{t}</h2>\n{b}\n</div></section>\n'
ld = lambda x: '<bdi dir="ltr">' + x.replace(' ', '\u00a0') + '</bdi>'
C = {
'fr': dict(title='Renouvellement de permis de travail au Canada | ATL Canada', desc="Quand renouveler votre permis de travail, combien ça coûte (155 $), si vous pouvez travailler pendant le traitement et quoi faire s'il est déjà expiré.",
  crumb='Renouvellement du permis de travail', eb='Travail · Déjà au Canada', h1='Renouvellement du permis de travail : délais, coût et statut maintenu',
  lede="Votre permis de travail expire bientôt ? Déposez votre demande au moins 30 jours avant la date d'expiration. Si vous le faites à temps, vous pouvez rester au Canada et, en général, continuer à travailler en attendant la décision.",
  upd='Dernière mise à jour : 28 décembre 2026.', back='Permis de travail : tout savoir',
  body=[('Quand déposer votre demande ?', info([
     ('Au moins 30 jours avant', "C'est le délai conseillé par IRCC. Le plus tôt est le mieux, surtout si votre employeur doit d'abord obtenir un document."),
     ('Jamais après la date limite', "Une demande en ligne doit partir avant minuit, temps universel, le jour de l'expiration : à Montréal, cela correspond à 19 h en hiver et à 20 h en été."),
     ('Votre passeport compte aussi', "Le nouveau permis ne peut pas dépasser la date d'expiration de votre passeport. Renouvelez-le d'abord s'il expire bientôt.")])),
   ('Puis-je continuer à travailler pendant le traitement ?', '<div class="prose"><p>Oui, si votre demande a été reçue avant l\'expiration du permis : c\'est le statut maintenu. Les conditions dépendent de votre type de permis.</p></div>' + cmp([
     ('Permis lié à un employeur', [('Travail', 'Vous continuez pour le même employeur, dans le même poste et au même lieu.'), ('Changement', "Changer d'employeur demande des démarches particulières : parlez-nous-en avant.")]),
     ('Permis ouvert', [('Travail', 'Vous continuez à travailler.'), ('Changement', "Vous pouvez changer d'employeur et de poste.")])]) +
     '<p class="note" style="margin-top:18px">Pendant cette période, vous ne pouvez pas renouveler certains documents, comme le permis de conduire ou la carte d\'assurance maladie. Faites-le avant l\'expiration du permis.</p>'),
   ('Le renouvellement, étape par étape', steps(["Vérifier votre type de permis et la date d'expiration de votre passeport.", "Voir avec votre employeur ce qu'il doit fournir : une nouvelle EIMT ou, si le poste en est exempté, une nouvelle offre d'emploi transmise à IRCC. Au Québec, un CAQ peut aussi être nécessaire.",
     'Réunir les pièces et remplir le formulaire de demande.', "Payer les frais et déposer la demande en ligne avant l'expiration.", "Donner vos données biométriques si IRCC les demande, puis conserver la preuve de dépôt pour votre employeur."])),
   ('Votre permis est déjà expiré ?', info([
     ('Moins de 90 jours', "Vous pouvez demander le rétablissement de votre statut en même temps qu'un nouveau permis. Vous devez arrêter de travailler jusqu'à la décision."),
     ('Plus de 90 jours', "En règle générale, il faut quitter le Canada et présenter une nouvelle demande de l'étranger."),
     ('Dans les deux cas', "Contactez-nous vite : chaque jour compte, et travailler sans autorisation peut nuire à vos demandes futures.")])),
   ('Combien coûte le renouvellement ?', table(('Frais du gouvernement', 'Montant'), [('Permis de travail', '155 $'), ('Permis ouvert : frais en plus', '100 $'), ('Biométrie, si elle est exigée', '85 $'), ('Rétablissement du statut et nouveau permis', '405,50 $')]) +
     '<p class="note" style="margin-top:18px">Nos honoraires pour une prolongation commencent à 650 $, avec un devis final après la consultation.</p>'),
   ('Les erreurs qui coûtent cher', info([
     ('Attendre la dernière semaine', "Un document manquant peut faire refuser la demande et vous faire perdre le statut maintenu."),
     ("Changer d'emploi trop tôt", "Avec un permis lié à un employeur, commencer ailleurs sans autorisation est un travail non autorisé."),
     ('Oublier la famille', "Le statut de votre conjoint et de vos enfants a ses propres dates : il se renouvelle séparément.")]))],
  faq=[("Combien coûte le renouvellement d'un permis de travail ?", "155 $ en frais du gouvernement, plus 100 $ pour un permis ouvert et 85 $ de biométrie si elle est exigée."),
   ('Combien de temps avant l\'expiration faut-il faire la demande ?', "Au moins 30 jours avant, selon le conseil d'IRCC. La demande doit absolument être reçue avant la date d'expiration pour garder votre statut."),
   ('Puis-je travailler si mon permis expire pendant le traitement ?', "Oui, si vous avez demandé le renouvellement avant l'expiration. Vous devez respecter les mêmes conditions que sur votre permis actuel."),
   ('Mon permis est expiré depuis moins de 90 jours : que faire ?', "Vous pouvez demander le rétablissement de votre statut et un nouveau permis, pour 405,50 $. Vous ne pouvez pas travailler avant d'avoir reçu le nouveau permis."),
   ('Peut-on renouveler un permis de travail postdiplôme ?', "En général, non. L'exception la plus courante est un permis écourté parce que le passeport expirait : la durée restante peut alors être demandée."),
   ('Garantissez-vous le renouvellement ?', "Non. La décision appartient uniquement à IRCC. Notre rôle est de déposer une demande complète, à temps.")]),
'en': dict(title='Work permit renewal in Canada: timing and cost | ATL Canada', desc='When to renew your Canadian work permit, how much it costs ($155), whether you can keep working while you wait, and what to do if it has already expired.',
  crumb='Work permit renewal', eb='Work · Already in Canada', h1='Work permit renewal in Canada: timing, cost and maintained status',
  lede='Is your work permit about to expire? Apply at least 30 days before the expiry date. If you apply on time, you can stay in Canada and, in general, keep working while you wait for the decision.',
  upd='Last updated: December 28, 2026.', back='Work permits: the full guide',
  body=[('When should you apply?', info([
     ('At least 30 days before', 'This is the timing IRCC recommends. Earlier is better, especially if your employer must first obtain a document.'),
     ('Never after the deadline', 'An online application must be sent before midnight, Coordinated Universal Time, on the expiry date: in Montréal, that is 7 p.m. in winter and 8 p.m. in summer.'),
     ('Your passport matters too', 'The new permit cannot go past the expiry date of your passport. Renew your passport first if it expires soon.')])),
   ('Can I keep working while I wait?', '<div class="prose"><p>Yes, if your application was received before the permit expired: this is called maintained status. The conditions depend on your type of permit.</p></div>' + cmp([
     ('Employer-specific permit', [('Work', 'You continue with the same employer, in the same job and at the same location.'), ('Changes', 'Changing employers requires specific steps: talk to us first.')]),
     ('Open permit', [('Work', 'You keep working.'), ('Changes', 'You can change employers and jobs.')])]) +
     '<p class="note" style="margin-top:18px">During this period, you cannot renew some documents, such as your driver\'s licence or health card. Renew them before your permit expires.</p>'),
   ('Renewal, step by step', steps(['Check your type of permit and the expiry date of your passport.', 'Ask your employer what they must provide: a new LMIA or, if the job is exempt, a new offer of employment submitted to IRCC. In Quebec, a CAQ may also be required.',
     'Gather the documents and fill out the application form.', 'Pay the fees and apply online before the permit expires.', 'Give your biometrics if IRCC asks for them, then keep the proof of submission for your employer.'])),
   ('Has your permit already expired?', info([
     ('Less than 90 days ago', 'You can apply to restore your status together with a new permit. You must stop working until the decision.'),
     ('More than 90 days ago', 'As a general rule, you must leave Canada and apply again from abroad.'),
     ('In both cases', 'Contact us quickly: every day counts, and working without authorization can hurt your future applications.')])),
   ('How much does a renewal cost?', table(('Government fees', 'Amount'), [('Work permit', '$155'), ('Open work permit: additional fee', '$100'), ('Biometrics, if required', '$85'), ('Restoration of status and new permit', '$405.50')]) +
     '<p class="note" style="margin-top:18px">Our fees for an extension start at $650, with a final quote after the consultation.</p>'),
   ('Costly mistakes', info([
     ('Waiting until the last week', 'A missing document can lead to a refusal and cost you your maintained status.'),
     ('Changing jobs too early', 'With an employer-specific permit, starting elsewhere without authorization is unauthorized work.'),
     ('Forgetting your family', 'The status of your spouse and children has its own dates: it is renewed separately.')]))],
  faq=[('How much does it cost to renew a work permit in Canada?', '$155 in government fees, plus $100 for an open work permit and $85 for biometrics if required.'),
   ('How long before expiry should I apply?', 'At least 30 days before, as IRCC recommends. The application must be received before the expiry date for you to keep your status.'),
   ('Can I work if my permit expires while my application is in process?', 'Yes, if you applied before it expired. You must follow the same conditions as on your current permit.'),
   ('My permit expired less than 90 days ago: what can I do?', 'You can apply to restore your status and get a new permit, for $405.50. You cannot work until you receive the new permit.'),
   ('Can a post-graduation work permit be renewed?', 'Generally, no. The most common exception is a permit that was cut short because the passport was expiring: the remaining time can then be requested.'),
   ('Do you guarantee the renewal?', 'No. The decision belongs to IRCC alone. Our role is to submit a complete application, on time.')]),
'ar': dict(title='تجديد تصريح العمل في كندا: المواعيد والتكلفة | ATL Canada', desc='متى تجدد تصريح العمل في كندا، وكم يكلف (155 $)، وهل يمكنك مواصلة العمل أثناء المعالجة، وما العمل إذا انتهت صلاحيته.',
  crumb='تجديد تصريح العمل', eb='العمل · داخل كندا', h1='تجديد تصريح العمل في كندا: المواعيد والتكلفة ومواصلة العمل',
  lede='هل اقترب انتهاء تصريح عملك؟ قدّم طلبك قبل 30 يومًا على الأقل من تاريخ الانتهاء. إذا قدّمته في الوقت المناسب، يمكنك البقاء في كندا ومواصلة العمل عمومًا في انتظار القرار.',
  upd='آخر تحديث: 28 ديسمبر 2026.', back='كل ما يخص تصريح العمل',
  body=[('متى تقدّم طلبك؟', info([
     ('قبل 30 يومًا على الأقل', 'هذه هي المدة التي تنصح بها IRCC. وكلما بكّرت كان أفضل، خصوصًا إذا كان على صاحب العمل الحصول على وثيقة أولًا.'),
     ('ليس بعد الموعد النهائي أبدًا', 'يجب إرسال الطلب الإلكتروني قبل منتصف الليل بالتوقيت العالمي يوم انتهاء التصريح، أي الساعة 19:00 شتاءً و20:00 صيفًا بتوقيت مونتريال.'),
     ('انتبه إلى جواز سفرك', 'لا يمكن أن تتجاوز مدة التصريح الجديد تاريخ انتهاء جواز سفرك. جدّد الجواز أولًا إذا كان سينتهي قريبًا.')])),
   ('هل يمكنني مواصلة العمل أثناء المعالجة؟', '<div class="prose"><p>نعم، إذا وصل طلبك قبل انتهاء التصريح: يُسمى ذلك الحفاظ على الوضع القانوني. وتختلف الشروط حسب نوع تصريحك.</p></div>' + cmp([
     ('تصريح مرتبط بصاحب عمل', [('العمل', 'تواصل العمل لدى صاحب العمل نفسه، في الوظيفة نفسها والمكان نفسه.'), ('التغيير', 'تغيير صاحب العمل يتطلب إجراءات خاصة: استشرنا أولًا.')]),
     ('تصريح مفتوح', [('العمل', 'تواصل العمل.'), ('التغيير', 'يمكنك تغيير صاحب العمل والوظيفة.')])]) +
     '<p class="note" style="margin-top:18px">خلال هذه الفترة، لا يمكنك تجديد بعض الوثائق مثل رخصة السياقة أو بطاقة التأمين الصحي. جدّدها قبل انتهاء التصريح.</p>'),
   ('التجديد خطوة بخطوة', steps(['التحقق من نوع تصريحك ومن تاريخ انتهاء جواز سفرك.', 'معرفة ما يجب أن يوفره صاحب العمل: دراسة جديدة لتأثير سوق العمل (LMIA)، أو عرض عمل جديد يُرسل إلى IRCC إذا كانت الوظيفة معفاة. وفي كيبيك، قد تكون شهادة CAQ مطلوبة أيضًا.',
     'جمع الوثائق وملء استمارة الطلب.', 'دفع الرسوم وتقديم الطلب عبر الإنترنت قبل انتهاء التصريح.', 'تقديم البيانات البيومترية إذا طلبتها IRCC، ثم الاحتفاظ بإثبات الإيداع لصاحب العمل.'])),
   ('هل انتهت صلاحية تصريحك؟', info([
     ('منذ أقل من 90 يومًا', 'يمكنك طلب استعادة وضعك القانوني مع تصريح جديد. ويجب أن تتوقف عن العمل إلى حين صدور القرار.'),
     ('منذ أكثر من 90 يومًا', 'القاعدة العامة هي مغادرة كندا وتقديم طلب جديد من الخارج.'),
     ('في الحالتين', 'اتصل بنا بسرعة: كل يوم مهم، والعمل بدون تصريح قد يضر بطلباتك المقبلة.')])),
   ('كم يكلف التجديد؟', table(('الرسوم الحكومية', 'المبلغ'), [('تصريح العمل', ld('155 $')), ('التصريح المفتوح: رسم إضافي', ld('100 $')), ('البيانات البيومترية، إذا كانت مطلوبة', ld('85 $')), ('استعادة الوضع القانوني مع تصريح جديد', ld('405,50 $'))]) +
     '<p class="note" style="margin-top:18px">تبدأ أتعابنا للتمديد من ' + ld('650 $') + '، مع سعر نهائي بعد الاستشارة.</p>'),
   ('أخطاء مكلفة', info([
     ('انتظار الأسبوع الأخير', 'قد تؤدي وثيقة ناقصة إلى رفض الطلب وفقدان وضعك القانوني.'),
     ('تغيير العمل قبل الأوان', 'مع تصريح مرتبط بصاحب عمل، يُعد بدء العمل في مكان آخر بدون إذن عملًا غير مصرح به.'),
     ('نسيان العائلة', 'لوضع زوجك أو زوجتك وأبنائك تواريخه الخاصة، ويُجدَّد على حدة.')]))],
  faq=[('كم تكلفة تجديد تصريح العمل في كندا؟', '155 $ رسومًا حكومية، تُضاف إليها 100 $ للتصريح المفتوح و85 $ للبيانات البيومترية إذا كانت مطلوبة.'),
   ('كم من الوقت قبل الانتهاء يجب أن أقدّم الطلب؟', 'قبل 30 يومًا على الأقل كما تنصح IRCC. ويجب أن يصل الطلب قبل تاريخ الانتهاء حتى تحافظ على وضعك القانوني.'),
   ('هل يمكنني العمل إذا انتهى تصريحي أثناء المعالجة؟', 'نعم، إذا طلبت التجديد قبل انتهائه. ويجب أن تلتزم بالشروط نفسها المكتوبة في تصريحك الحالي.'),
   ('انتهى تصريحي منذ أقل من 90 يومًا، فما العمل؟', 'يمكنك طلب استعادة وضعك القانوني مع تصريح جديد مقابل 405,50 $. ولا يمكنك العمل قبل تسلّم التصريح الجديد.'),
   ('هل يمكن تجديد تصريح العمل بعد التخرج؟', 'عمومًا لا. والاستثناء الأكثر شيوعًا هو تصريح قُصّرت مدته بسبب قرب انتهاء جواز السفر: يمكن حينها طلب المدة المتبقية.'),
   ('هل تضمنون التجديد؟', 'لا. القرار يعود إلى IRCC وحدها. ودورنا هو تقديم طلب كامل في الوقت المناسب.')])}
# Ajout du 28 déc. 2026 (Search Console : « renouvellement permis de travail en ligne », « délai de traitement ») : délais publiés par IRCC en oct.-nov. 2026 (108 à 119 jours), lettre WP-EXT de 365 jours depuis avril 2026.
A = {
'fr': ('Combien de temps prend le renouvellement en ligne ?', info([
    ('Trois à quatre mois', "À l'automne 2026, IRCC annonçait de 108 à 119 jours pour une demande faite au Canada. Ce délai change souvent."),
    ('Notre conseil : quatre mois avant', "Les 30 jours d'IRCC sont un minimum. En vous y prenant quatre mois avant, vous avez le temps de corriger un document."),
    ('Une lettre pour votre employeur', "Après un dépôt en ligne à temps, une lettre d'IRCC confirme que vous pouvez continuer à travailler. Elle porte une date de 365 jours après la réception de la demande.")]),
  [('Combien de temps faut-il pour renouveler un permis de travail ?', "De 108 à 119 jours selon les délais annoncés par IRCC à l'automne 2026. Si vous avez déposé avant l'expiration, vous pouvez en général continuer à travailler pendant ce temps."),
   ('Comment renouveler son permis de travail en ligne ?', "Avec un compte sur le site du gouvernement du Canada : vous remplissez le formulaire, joignez vos documents, payez les frais et envoyez la demande avant l'expiration. Nous pouvons la préparer et la déposer pour vous."),
   ("Comment prouver à mon employeur que je peux travailler ?", "Montrez la lettre d'IRCC reçue dans votre compte après le dépôt, avec votre ancien permis. Elle confirme votre droit de travailler pendant le traitement.")]),
'en': ('How long does an online renewal take?', info([
    ('Three to four months', 'In the fall of 2026, IRCC announced 108 to 119 days for an application made in Canada. This time changes often.'),
    ('Our advice: four months before', "IRCC's 30 days are a minimum. Starting four months before leaves you time to correct a document."),
    ('A letter for your employer', 'After an online application made on time, a letter from IRCC confirms that you can keep working. It carries a date 365 days after the application is received.')]),
  [('How long does it take to renew a work permit?', 'From 108 to 119 days, based on the times announced by IRCC in the fall of 2026. If you applied before the expiry date, you can generally keep working during that time.'),
   ('How do I renew my work permit online?', 'With an account on the Government of Canada website: you fill in the form, attach your documents, pay the fees and submit before the expiry date. We can prepare and submit it for you.'),
   ('How do I prove to my employer that I can work?', 'Show the IRCC letter received in your account after you applied, with your old permit. It confirms your right to work during processing.')]),
'ar': ('كم يستغرق التجديد عبر الإنترنت؟', info([
    ('من ثلاثة إلى أربعة أشهر', 'في خريف 2026، أعلنت IRCC مدة بين 108 و119 يومًا للطلبات المقدَّمة من داخل كندا. وتتغير هذه المدة كثيرًا.'),
    ('نصيحتنا: قبل أربعة أشهر', 'مدة 30 يومًا التي تذكرها IRCC هي الحد الأدنى. والبدء قبل أربعة أشهر يمنحك الوقت لتصحيح أي وثيقة.'),
    ('رسالة لصاحب العمل', 'بعد تقديم الطلب عبر الإنترنت في الوقت المناسب، تؤكد رسالة من IRCC أنه يمكنك مواصلة العمل. وتحمل تاريخًا بعد 365 يومًا من استلام الطلب.')]),
  [('كم من الوقت يستغرق تجديد تصريح العمل؟', 'بين 108 و119 يومًا حسب المدد التي أعلنتها IRCC في خريف 2026. وإذا قدّمت الطلب قبل انتهاء التصريح، فيمكنك عمومًا مواصلة العمل خلال هذه المدة.'),
   ('كيف أجدد تصريح العمل عبر الإنترنت؟', 'بحساب على موقع حكومة كندا: تملأ الاستمارة وترفق وثائقك وتدفع الرسوم وترسل الطلب قبل تاريخ الانتهاء. ويمكننا إعداده وتقديمه نيابة عنك.'),
   ('كيف أثبت لصاحب العمل أنه يمكنني العمل؟', 'قدّم رسالة IRCC التي تصلك في حسابك بعد تقديم الطلب، مع تصريحك القديم. فهي تؤكد حقك في العمل خلال المعالجة.')])}
for l, (t, b, q) in A.items(): C[l]['body'].insert(1, (t, b)); C[l]['faq'] = q + C[l]['faq']
C['fr'].update(title='Renouvellement permis de travail : délai et coût | ATL Canada', desc="Renouveler son permis de travail en ligne : délai de 108 à 119 jours, coût de 155 $, quand déposer et comment continuer à travailler pendant le traitement.", h1='Renouvellement du permis de travail au Canada : délai, coût, étapes')
C['en'].update(title='Work permit renewal Canada: time and cost | ATL Canada', desc='Renew a Canadian work permit online: 108 to 119 days, $155, when to apply and how to keep working while IRCC processes your application.')
TB = '<style>.tbl .num{text-align:end;white-space:nowrap}</style>'
for l, c in C.items():
    s = open(R + SRC[l] + 'index.html', encoding='utf-8').read(); src, dst = '/' + SRC[l], '/' + DST[l]; url = SITE + dst
    ot = re.search(r'<title>(.*?)</title>', s).group(1); od = re.search(r'<meta name="description" content="(.*?)"', s).group(1)
    i, j = s.index('<main>'), s.index('</main>'); head, main, foot = s[:i], s[i:j], s[j:]
    BL = json.load(open(R + 'tools/blocs_modele.json', encoding='utf-8'))[l]; pick = lambda k: BL[k]  # blocs repris de l'ancienne page Permis de travail
    office = re.search(r'<section class="sp" id="bureaux">.*?</section>', main, re.S).group(0)
    fees = pick('fee-box').replace(html.escape(SITE + src), url).replace(('https%3A//www.atlcanada.com' + src), 'https%3A//www.atlcanada.com' + dst)
    head = head.replace(f'content="{ot}"', f'content="{e(c["title"])}"').replace(f'<title>{ot}</title>', f'<title>{e(c["title"])}</title>').replace(f'content="{od}"', f'content="{e(c["desc"])}"')
    for k in SRC:  # canonique, hreflang, liens de langue
        head = head.replace(f'href="{SITE}/{SRC[k]}"', f'href="{SITE}/{DST[k]}"').replace(f'content="{SITE}/{SRC[k]}"', f'content="{SITE}/{DST[k]}"')
        head = re.sub(r'(<a (?=[^>]*lang=")[^>]*href=")/' + re.escape(SRC[k]) + '"', lambda m: m.group(1) + '/' + DST[k] + '"', head)
    home = {'fr': ('/', 'Accueil'), 'en': ('/en/', 'Home'), 'ar': ('/ar/', 'الرئيسية')}[l]
    g = json.loads(re.search(r'ld\+json">(.*?)</script>', head, re.S).group(1))
    g['@graph'] = [n for n in g['@graph'] if n['@type'] in ('ProfessionalService', 'WebSite')] + [
        {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': c['title'], 'description': c['desc'], 'inLanguage': l, 'dateModified': ISO, 'isPartOf': {'@id': SITE + '/#website'}, 'about': {'@id': SITE + '/#organization'}},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'name': a, 'item': SITE + b} for n, (a, b) in enumerate([(home[1], home[0]), ({'fr': 'Permis de travail', 'en': 'Work permit', 'ar': 'تصريح العمل'}[l], src), (c['crumb'], dst)])]},
        {'@type': 'FAQPage', '@id': url + '#faq', 'inLanguage': l, 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in c['faq']]}]
    head = re.sub(r'(ld\+json">).*?(</script>)', lambda m: m.group(1) + json.dumps(g, ensure_ascii=False) + m.group(2), head, count=1, flags=re.S)
    m2 = (f'<main>\n<section class="pg-hero"><div class="wrap">\n  <p class="crumb"><a href="{home[0]}">{home[1]}</a> › <a href="{src}">{g["@graph"][-2]["itemListElement"][1]["name"]}</a> › {c["crumb"]}</p>\n  <p class="eyebrow">{c["eb"]}</p>\n  <h1>{c["h1"]}</h1>\n  <p class="lede">{c["lede"]}</p>\n</div></section>\n'
          + TB + ''.join(sec(k % 2 == 0, t, b) for k, (t, b) in enumerate(c['body'])) + pick('trustbox') + fees
          + f'<section class="sp alt" id="faq"><div class="wrap"><h2>{ {"fr": "Questions fréquentes", "en": "Frequently asked questions", "ar": "أسئلة شائعة"}[l]}</h2><div class="faq-list">' + ''.join(f'<details class="faq-item"{" open" if k == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for k, (q, a) in enumerate(c['faq']))
          + f'</div></div></section>\n<section class="sp"><div class="wrap">\n<p class="note" style="margin-top:18px">{c["upd"]}</p>\n<div class="related"><a class="btn btn-outline" style="color:var(--ink);border-color:var(--ink)" href="{src}">{c["back"]}</a></div></div></section>\n' + office + '\n')
    os.makedirs(R + DST[l], exist_ok=True); open(R + DST[l] + 'index.html', 'w', encoding='utf-8').write(head + m2 + foot)
print('build_renewal : 3 pages')
