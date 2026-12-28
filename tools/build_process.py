#!/usr/bin/env python3
"""« Déroulement d'un dossier » (FR/EN/AR), aux adresses existantes. Gabarit : build_study.gen. Idempotent.
Vérifié le 28 déc. 2026 : contenu obligatoire de l'entente et copie au client (Code de déontologie, DORS/2022-128, art. 24)."""
from build_study import sec, info, a_, gen
from build_docs import tb
def steps(we, you, L): return '<link rel="stylesheet" href="/assets/steps.css"><ol class="st-l">' + ''.join(f'<li><div class="st-c"><h3>{t}</h3><div class="st-g"><div><strong>{we}</strong><p>{a}</p></div><div><strong>{you}</strong><p>{b}</p></div></div>' + (f'<p class="st-p">{p}</p>' if p else '') + '</div></li>' for t, a, b, p in L) + '</ol>'
prose = lambda *p: '<div class="prose">' + ''.join(f'<p>{x}</p>' for x in p) + '</div>'
REG = 'https://registre.college-ic.ca/Public-Register-FR/Licensee/Profile.aspx?ID=10629'
X = {
'fr': dict(home=('/', 'Accueil'), crumb="Déroulement d'un dossier", title="Déroulement d'un dossier d'immigration au Canada | ATL Canada",
  desc="Les 6 étapes d'un dossier d'immigration avec ATL Canada : ce que nous faisons, ce que vous faites, quand vous payez et ce qui se passe après le dépôt.",
  eb='Accompagnement · Clients du monde entier', h1="Comment se déroule votre dossier d'immigration", lede='De la première consultation à la décision : ce que nous faisons, ce que vous faites et à quel moment vous payez.',
  wa=('Poser une question', "Bonjour ATL Canada, j'ai une question sur le déroulement d'un dossier. Mon projet : ."), rdv=('/rendez-vous/', 'Prendre rendez-vous'),
  body=[('Les six étapes', steps('Nous', 'Vous', [
    ('Consultation', 'Nous étudions votre situation et vos anciennes demandes pendant 30 minutes.', 'Vous expliquez votre projet, par téléphone, WhatsApp ou Teams.', 'À payer : 50 $, taxes en sus'),
    ('Choix de la voie', 'Nous comparons les programmes ouverts et vous disons lesquels sont réalistes.', 'Vous décidez de continuer ou non, sans pression.', ''),
    ('Entente écrite', 'Nous écrivons les services prévus, le prix, les taxes et les conditions de remboursement.', 'Vous lisez, posez vos questions et signez. Vous gardez une copie.', 'À payer : les honoraires'),
    ('Préparation', 'Nous vous donnons la liste des pièces, vérifions chacune d\'elles et remplissons la demande.', 'Vous réunissez les documents et relisez tout avant le dépôt.', 'À payer : tests et traductions'),
    ('Dépôt', 'Nous déposons la demande et vous remettons la preuve d\'envoi.', 'Vous confirmez que tout est exact et complet.', 'À payer : les frais du gouvernement'),
    ('Suivi jusqu\'à la décision', 'Nous suivons le dossier, préparons les réponses et vous expliquons la décision.', 'Vous nous signalez tout changement : adresse, emploi, mariage, naissance.', '')])),
   ('Quand et à qui vous payez', '<div class="st-t">' + tb(('Montant', 'Quand', 'À qui'), [('Consultation', 'Avant l\'appel', 'ATL Canada'), ('Honoraires', 'Après la signature', 'ATL Canada'), ('Tests et traductions', 'En préparation', 'Centre, traducteur'), ('Frais officiels et biométrie', 'Au dépôt', 'Gouvernement'), ('Examen médical', 'Selon le programme', 'Médecin désigné')]) + '</div>'
     + prose('Les 50 $ de la consultation sont déduits si vous nous confiez votre dossier. Consultez nos ' + a_('/honoraires/', 'prix de départ') + ' ou ' + a_('/budget-immigration-canada/', 'calculez votre budget complet') + '.')),
   ('Après le dépôt, à quoi s\'attendre', info([('Un accusé de réception', 'Il confirme que la demande est arrivée et donne un numéro de dossier.'), ('La biométrie', 'Si elle est exigée, vous avez 30 jours pour donner vos empreintes et votre photo.'), ('L\'examen médical', 'Vous passez l\'examen chez un médecin désigné, dans le délai indiqué.'), ('Une demande de documents', 'La lettre fixe une date limite. Transmettez-la-nous le jour même.'), ('De longs silences', 'Des semaines sans nouvelles sont normales. Ce n\'est ni bon ni mauvais signe.'), ('La décision', 'Acceptation ou refus : nous lisons la lettre avec vous et préparons la suite.')])),
   ('Ce que personne ne peut vous promettre', prose('Ni un résultat, ni un délai, ni un traitement plus rapide. La décision appartient aux agents d\'IRCC et du Québec, et un consultant ne donne aucune priorité. Méfiez-vous de toute personne qui promet le contraire.', 'Votre rôle compte autant que le nôtre : vos informations et vos documents doivent être exacts. Une fausse déclaration peut vous fermer la porte du Canada pendant cinq ans.')),
   ('Un consultant réglementé, pas un intermédiaire', prose(f'Votre dossier est suivi par un consultant réglementé en immigration canadienne (CRIC), membre du Collège des consultants en immigration et en citoyenneté (CCIC). Vérifiez son permis R705645 dans le <a href="{REG}" target="_blank" rel="noopener">registre public</a>.'))],
  fh='Questions fréquentes', faq=[("Combien de temps dure un dossier d'immigration ?", "Tout dépend du programme et de votre pays. La préparation avance au rythme de vos documents, puis le délai appartient au gouvernement. Pendant la consultation, nous vous donnons les délais du moment pour votre projet."),
   ('Combien coûte un accompagnement ?', 'Le prix dépend du type de dossier. Il est écrit dans l\'entente avant tout paiement. Les prix de départ sont affichés sur la page ' + a_('/honoraires/', 'Honoraires') + '.'),
   ('Pouvez-vous accélérer mon dossier ?', 'Non, personne ne le peut. Un dossier complet dès le dépôt évite toutefois les demandes de documents, qui font perdre du temps.'),
   ('Que se passe-t-il si ma demande est refusée ?', 'Nous analysons la lettre avec vous et regardons les options. Déposer la même demande une seconde fois ne suffit presque jamais. Voyez notre page ' + a_('/demande-refusee-immigration-canada/', 'Demande refusée') + '.'),
   ('J\'ai déjà déposé ma demande seul. Pouvez-vous la reprendre ?', 'Souvent, oui. Nous regardons d\'abord ce qui a été envoyé, puis nous vous disons si nous pouvons vous représenter pour la suite.'),
   ('Puis-je être accompagné depuis l\'étranger ?', 'Oui. Tout se fait à distance, où que vous viviez, en français, en anglais ou en arabe.')],
  rel=[('/dossiers-en-attente-ircc/', 'Demande en attente'), ('/documents-a-preparer-immigration-canada/', 'Documents à préparer'), ('/evaluer-mon-dossier/', 'Évaluer mon dossier'), ('/honoraires/', 'Honoraires')], upd='Dernière mise à jour : 28 décembre 2026.'),
'en': dict(home=('/en/', 'Home'), crumb='How a case works', title='How a Canadian immigration case works, step by step | ATL Canada',
  desc='The 6 steps of an immigration case with ATL Canada: what we do, what you do, when you pay and what happens after your application is filed.',
  eb='Support · Clients worldwide', h1='How your immigration case works', lede='From the first consultation to the decision: what we do, what you do and when you pay.',
  wa=('Ask a question', 'Hello ATL Canada, I have a question about how a case works. My project: .'), rdv=('/en/book-consultation/', 'Book a consultation'),
  body=[('The six steps', steps('We', 'You', [
    ('Consultation', 'We review your situation and your past applications for 30 minutes.', 'You explain your project, by phone, WhatsApp or Teams.', 'To pay: $50, plus taxes'),
    ('Choosing the route', 'We compare the open programs and tell you which ones are realistic.', 'You decide whether to continue, with no pressure.', ''),
    ('Written agreement', 'We write down the planned services, the price, the taxes and the refund terms.', 'You read it, ask questions and sign. You keep a copy.', 'To pay: our fees'),
    ('Preparation', 'We give you the list of documents, check each one and complete the application.', 'You gather the documents and review everything before filing.', 'To pay: tests and translations'),
    ('Filing', 'We file the application and give you proof that it was sent.', 'You confirm that everything is accurate and complete.', 'To pay: the government fees'),
    ('Follow-up until the decision', 'We follow the file, prepare the replies and explain the decision to you.', 'You tell us about any change: address, job, marriage, birth.', '')])),
   ('When and who you pay', '<div class="st-t">' + tb(('Amount', 'When', 'Paid to'), [('Consultation', 'Before the call', 'ATL Canada'), ('Our fees', 'After signing', 'ATL Canada'), ('Tests and translations', 'During preparation', 'Centre, translator'), ('Official fees and biometrics', 'At filing', 'Government'), ('Medical exam', 'Depends on the program', 'Panel physician')]) + '</div>'
     + prose('The $50 consultation is deducted if you entrust us with your case. See our ' + a_('/en/fees/', 'starting prices') + ' or ' + a_('/en/budget-calculator/', 'calculate your full budget') + '.')),
   ('After filing, what to expect', info([('An acknowledgement of receipt', 'It confirms that the application has arrived and gives a file number.'), ('Biometrics', 'If required, you have 30 days to give your fingerprints and photo.'), ('The medical exam', 'You see a panel physician within the time stated.'), ('A request for documents', 'The letter sets a deadline. Send it to us the same day.'), ('Long silences', 'Weeks without news are normal. It is neither a good nor a bad sign.'), ('The decision', 'Approval or refusal: we read the letter with you and prepare what comes next.')])),
   ('What nobody can promise you', prose('Not a result, not a timeline, not faster processing. The decision belongs to IRCC and Quebec officers, and a consultant gives no priority. Be wary of anyone who promises otherwise.', 'Your part matters as much as ours: your information and documents must be accurate. A false statement can bar you from Canada for five years.')),
   ('A regulated consultant, not an intermediary', prose(f'Your case is handled by a Regulated Canadian Immigration Consultant (RCIC), a member of the College of Immigration and Citizenship Consultants (CICC). Check licence R705645 in the <a href="{REG}" target="_blank" rel="noopener">public register</a>.'))],
  fh='Frequently asked questions', faq=[('How long does an immigration case take?', 'It depends on the program and your country. Preparation moves at the pace of your documents, then the timeline belongs to the government. During the consultation, we give you the current processing times for your project.'),
   ('How much does support cost?', 'The price depends on the type of case. It is written in the agreement before any payment. Starting prices are shown on our ' + a_('/en/fees/', 'Fees') + ' page.'),
   ('Can you speed up my case?', 'No, nobody can. But a file that is complete from the start avoids document requests, which cost time.'),
   ('What happens if my application is refused?', 'We analyze the letter with you and look at the options. Filing the same application a second time is almost never enough. See our ' + a_('/en/refused-application/', 'Refused application') + ' page.'),
   ('I already filed on my own. Can you take over?', 'Often, yes. We first look at what was sent, then tell you whether we can represent you from there.'),
   ('Can I be supported from abroad?', 'Yes. Everything is done remotely, wherever you live, in English, French or Arabic.')],
  rel=[('/en/pending-applications/', 'Pending application'), ('/en/documents-checklist/', 'Documents to prepare'), ('/en/evaluate-my-case/', 'Assess my case'), ('/en/fees/', 'Our fees')], upd='Last updated: December 28, 2026.'),
'ar': dict(home=('/ar/', 'الرئيسية'), crumb='سير الملف', title='كيف يسير ملف الهجرة إلى كندا خطوة بخطوة | ATL Canada',
  desc='مراحل ملف الهجرة الست مع ATL Canada: ما نقوم به، وما تقوم به أنت، ومتى تدفع، وماذا يحدث بعد إيداع الطلب.',
  eb='مرافقة · زبناء من كل أنحاء العالم', h1='كيف يسير ملف هجرتك', lede='من الاستشارة الأولى إلى القرار: ما نقوم به، وما تقوم به أنت، ومتى تدفع.',
  wa=('اطرح سؤالك', 'مرحبا ATL Canada، لدي سؤال حول سير الملف. مشروعي: .'), rdv=('/ar/book-consultation/', 'احجز موعدًا'),
  body=[('المراحل الست', steps('نحن', 'أنت', [
    ('الاستشارة', 'ندرس وضعك وطلباتك السابقة خلال 30 دقيقة.', 'تشرح مشروعك بالهاتف أو واتساب أو Teams.', 'للدفع: 50 $ دون احتساب الضرائب'),
    ('اختيار المسار', 'نقارن البرامج المفتوحة ونخبرك بالواقعي منها.', 'تقرر الاستمرار أو التوقف دون أي ضغط.', ''),
    ('عقد مكتوب', 'نكتب الخدمات المتفق عليها والسعر والضرائب وشروط الاسترجاع.', 'تقرأ وتسأل ثم توقّع، وتحتفظ بنسخة.', 'للدفع: الأتعاب حسب العقد'),
    ('التحضير', 'نعطيك قائمة الوثائق ونتحقق من كل وثيقة ونملأ الطلب.', 'تجمع الوثائق وتراجع كل شيء قبل الإيداع.', 'للدفع: الاختبارات والترجمات وغيرها'),
    ('الإيداع', 'نودع الطلب ونسلّمك ما يثبت إرساله.', 'تؤكد أن كل المعلومات صحيحة وكاملة.', 'للدفع: رسوم الحكومة'),
    ('المتابعة حتى القرار', 'نتابع الملف ونُعدّ الردود ونشرح لك القرار.', 'تخبرنا بكل تغيير: العنوان أو العمل أو الزواج أو الولادة.', '')])),
   ('متى تدفع ولمن؟', '<div class="st-t">' + tb(('المبلغ', 'متى', 'لمن'), [('الاستشارة', 'قبل الموعد', 'ATL Canada'), ('الأتعاب', 'بعد التوقيع', 'ATL Canada'), ('الاختبارات والترجمات', 'أثناء التحضير', 'المركز أو المترجم'), ('الرسوم الرسمية والبصمات', 'عند الإيداع', 'الحكومة'), ('الفحص الطبي', 'حسب البرنامج', 'طبيب معتمد')]) + '</div>'
     + prose('يُخصم ثمن الاستشارة (50 $) إذا كلّفتنا بملفك. اطّلع على ' + a_('/ar/fees/', 'أسعارنا') + ' أو ' + a_('/ar/budget-calculator/', 'احسب ميزانيتك الكاملة') + '.')),
   ('ماذا تتوقع بعد الإيداع؟', info([('إشعار بالاستلام', 'يؤكد وصول الطلب ويحمل رقم الملف.'), ('البصمات', 'إذا طُلبت منك، فلديك 30 يومًا لتقديم بصماتك وصورتك.'), ('الفحص الطبي', 'تجريه لدى طبيب معتمد ضمن الأجل المحدد.'), ('طلب وثائق إضافية', 'تحدد الرسالة آخر أجل للرد. أرسلها إلينا في اليوم نفسه.'), ('فترات صمت طويلة', 'مرور أسابيع دون أخبار أمر عادي، وليس علامة جيدة ولا سيئة.'), ('القرار', 'قبول أو رفض: نقرأ الرسالة معك ونحضّر الخطوة التالية.')])),
   ('ما لا يستطيع أحد أن يعدك به', prose('لا نتيجة مضمونة ولا مدة محددة ولا معالجة أسرع. القرار بيد موظفي IRCC وكيبيك، والمستشار لا يمنح أي أولوية. احذر من كل من يعدك بغير ذلك.', 'دورك مهم مثل دورنا: يجب أن تكون معلوماتك ووثائقك صحيحة. فالتصريح الكاذب قد يمنعك من دخول كندا لمدة خمس سنوات.')),
   ('مستشار هجرة مرخَّص، وليس وسيطًا', prose(f'يتابع ملفك مستشار هجرة كندي مرخَّص (CRIC)، عضو في الهيئة الكندية لمستشاري الهجرة والمواطنة (CICC/CCIC). تحقق من الترخيص رقم R705645 في <a href="{REG}" target="_blank" rel="noopener">السجل العمومي</a>.'))],
  fh='أسئلة شائعة', faq=[('كم يستغرق ملف الهجرة؟', 'يتوقف ذلك على البرنامج وعلى بلدك. يسير التحضير بحسب سرعة جمع وثائقك، ثم يصبح الأجل بيد الحكومة. خلال الاستشارة نعطيك الآجال الحالية لمشروعك.'),
   ('كم تكلّف المرافقة؟', 'يتوقف السعر على نوع الملف، ويُكتب في العقد قبل أي دفع. تجد أسعار البداية في صفحة ' + a_('/ar/fees/', 'الأتعاب') + '.'),
   ('هل يمكنكم تسريع ملفي؟', 'لا، ولا أحد يستطيع ذلك. لكن الملف الكامل منذ الإيداع يجنّبك طلبات الوثائق التي تضيّع الوقت.'),
   ('ماذا لو رُفض طلبي؟', 'نحلّل الرسالة معك وننظر في الخيارات. إعادة إيداع الطلب نفسه لا تكفي في أغلب الحالات. اطّلع على صفحة ' + a_('/ar/refused-application/', 'طلب مرفوض') + '.'),
   ('أودعت طلبي بنفسي. هل يمكنكم متابعته؟', 'نعم في كثير من الحالات. نراجع أولًا ما أُرسل، ثم نخبرك إن كان بإمكاننا تمثيلك في ما تبقى.'),
   ('هل يمكن مرافقتي من خارج كندا؟', 'نعم. كل شيء يتم عن بُعد أينما كنت، بالعربية أو الفرنسية أو الإنجليزية.')],
  rel=[('/ar/pending-applications/', 'طلب قيد الانتظار'), ('/ar/documents-checklist/', 'الوثائق المطلوبة'), ('/ar/evaluate-my-case/', 'قيّم ملفك'), ('/ar/fees/', 'الأتعاب')], upd='آخر تحديث: 28 ديسمبر 2026.')}
if __name__ == '__main__':
    gen(X, {'fr': 'deroulement-dossier-immigration/', 'en': 'en/case-process/', 'ar': 'ar/case-process/'}, '2026-12-28')
    print('build_process : 3 pages')
