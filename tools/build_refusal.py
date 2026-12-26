#!/usr/bin/env python3
"""Page « Demande refusée » (FR/EN/AR) : ce que vous avez reçu, premières étapes, motifs, recours et délais. Idempotent, lancé par postprocess.sh.
Délais vérifiés le 25 déc. 2026 : Cour fédérale 15 jours (affaire au Canada) ou 60 jours (à l'étranger), art. 72 LIPR ; appel de parrainage 30 jours (règle 16 SAI) ;
rétablissement du statut 90 jours (R182) ; réexamen sans délai fixé, cas exceptionnels ; notes de l'agent jointes depuis le 29 juillet 2025 ; fausse déclaration : 5 ans."""
import re, os, json, html
from urllib.parse import quote
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
ISO = '2026-12-25'
m = re.search(r'<td>Consultation initiale[^<]*</td><td[^>]*>\s*(\d+)', open(R + 'honoraires/index.html', encoding='utf-8').read().replace('\u00a0', ' '))
if not m: raise SystemExit('build_refusal.py : prix de la consultation introuvable')
C = m.group(1)
sec = lambda alt, t, b: f'<section class="sp{" alt" if alt else ""}"><div class="wrap"><h2>{t}</h2>\n{b}\n</div></section>\n'
info = lambda it: '<div class="info-grid">' + ''.join(f'<div class="info"><h3>{a}</h3><p>{b}</p></div>' for a, b in it) + '</div>'
steps = lambda it: '<ol class="steps">' + ''.join(f'<li><span><b>{a}</b> {b}</span></li>' for a, b in it) + '</ol>'
table = lambda h, rows: '<div class="rf-t" role="table"><div class="rf-r rf-h" role="row">' + ''.join(f'<span role="columnheader">{x}</span>' for x in h) + '</div>' + ''.join(
    f'<div class="rf-r" role="row"><span role="cell"><strong>{a}</strong></span><span role="cell">{b}</span><span role="cell" class="rf-d"><i>{h[2]}</i>{c}</span></div>' for a, b, c in rows) + '</div>'
X = {
'fr': dict(path='demande-refusee-immigration-canada/', crumb='Demande refusée', eb="Refus · délais · recours", h1='Votre demande a été refusée : que faire ?',
  lede="Un refus n'est pas toujours la fin du chemin, mais certains délais sont de 15 ou 30 jours. Voici comment lire votre lettre, ce que veulent dire les motifs et ce que vous pouvez faire.",
  wa=('Envoyer ma situation sur WhatsApp', "Bonjour ATL Canada, ma demande a été refusée. Type de demande : . Date de la lettre : ."), rdv=('/rendez-vous/', 'Prendre rendez-vous'),
  body=[("Qu'avez-vous reçu exactement ?", info([
     ('Une lettre de refus', "La décision est prise. La lettre donne les motifs. Pour un visa de visiteur, un permis d'études ou un permis de travail, les notes de l'agent sont souvent jointes : lisez-les, elles sont plus précises."),
     ("Une lettre d'équité procédurale", "Ce n'est pas un refus. L'agent a un doute et vous laisse répondre avant de décider. Le délai est écrit dans la lettre : c'est le moment le plus important du dossier."),
     ('Une demande renvoyée', "Il manquait une pièce, une signature ou un paiement. La demande n'a pas été étudiée. Si vous êtes au Canada, vérifiez tout de suite la date de fin de votre statut.")])),
   ('Les premières étapes', steps([
     ('Notez la date de réception.', 'Les délais de recours partent de ce jour-là.'),
     ('Rassemblez tout.', "La lettre, les notes de l'agent et une copie complète de ce que vous aviez envoyé."),
     ('Ne redéposez pas la même demande.', 'Sans élément nouveau, le résultat risque fort d\'être le même, et les frais ne sont pas remboursés.'),
     ('Si vous êtes au Canada, vérifiez votre statut.', "Après le refus d'une prolongation, vous devez cesser de travailler ou d'étudier, sauf si un autre permis vous le permet."),
     ('Faites lire la lettre avant de choisir.', 'Nouvelle demande, réexamen, appel ou Cour fédérale : le bon choix dépend du motif.')])),
   ('Les motifs courants, et ce qu\'ils veulent dire', info([
     ("«\u00a0Je ne suis pas convaincu que vous quitterez le\u00a0Canada\u00a0»", "Le motif le plus fréquent pour un visa de visiteur. L'agent n'a pas vu assez de liens avec votre pays : emploi, famille, biens, voyages passés. Il faut des preuves, pas des promesses."),
     ('Les moyens financiers', "Le montant ne suffit pas toujours. Un dépôt récent sans explication ou des relevés incomplets inquiètent. Il faut montrer d'où vient l'argent."),
     ('Le but du séjour ou le projet d\'études', "Le programme ne suit pas votre parcours, ou l'invitation est vague. Une lettre d'explication claire, appuyée par des pièces, change la lecture du dossier."),
     ('Un document manquant ou la biométrie', "Une pièce demandée n'est pas arrivée, ou les empreintes n'ont pas été données à temps. C'est souvent le motif le plus simple à corriger."),
     ('Une fausse déclaration', "C'est le plus grave : l'interdiction d'entrer au Canada dure au moins cinq ans. Vous répondez de tout ce que contient votre demande, même si quelqu'un d'autre l'a remplie."),
     ('Un casier judiciaire ou un motif médical', "Une infraction, même ancienne ou mineure, peut bloquer un dossier. Des solutions existent selon le cas, comme la réadaptation.")])),
   ('Vos options et leurs délais', table(('Option', 'Pour qui', 'Délai'), [
     ('Déposer une nouvelle demande', "Vous avez des éléments nouveaux qui répondent au motif du refus. Impossible pendant une interdiction pour fausse déclaration.", 'Aucun délai imposé'),
     ('Demander un réexamen', "L'agent a manqué ou mal lu une pièce. IRCC n'est pas obligé de rouvrir le dossier et le fait dans des cas exceptionnels.", 'Aucun délai fixé, le plus tôt possible'),
     ("Faire appel d'un parrainage refusé", "Le visa de résident permanent d'un proche parrainé a été refusé. C'est le répondant qui fait appel, devant la Section d'appel de l'immigration. Certains cas graves sont exclus.", '30 jours'),
     ('Rétablir votre statut', "Vous êtes au Canada, et votre statut a pris fin, par exemple après le refus d'une prolongation.", '90 jours'),
     ('Demander un contrôle judiciaire', "La décision vous semble déraisonnable ou injuste. La Cour fédérale ne donne pas le visa : elle peut renvoyer le dossier à un autre agent. Il faut un avocat.", "15 jours si l'affaire a eu lieu au Canada, 60 jours si elle a eu lieu à l'étranger")])
     + '<p class="rf-n">Une demande de réexamen n\'arrête pas le délai de la Cour fédérale. Si vous hésitez entre les deux, parlez-en à un avocat dès les premiers jours.</p>'),
   ('Ce que nous faisons pour vous', f'<div class="prose"><p>Nous lisons la lettre et votre ancien dossier, nous repérons ce qui a posé problème et nous vous disons franchement si une nouvelle demande a du sens. Si oui, nous la préparons autour du motif du refus. Si un recours en cour est la bonne voie, nous vous le disons tout de suite pour que vous voyiez un avocat à temps.</p><p>La consultation initiale de 30 minutes coûte {C}\u00a0$, déduits du prix si vous retenez nos services. Nous ne promettons jamais un résultat : la décision appartient aux autorités.</p></div>')],
  fh='Questions fréquentes', faq=[
   ("Peut-on faire appel d'un refus de visa de visiteur, d'études ou de travail ?", "Non, il n'y a pas d'appel pour ces demandes. Vous pouvez déposer une nouvelle demande, demander un réexamen ou, avec un avocat, demander un contrôle judiciaire à la Cour fédérale."),
   ('Quand puis-je redéposer une demande ?', "Dès que vous avez de quoi répondre au motif du refus. Il n'y a pas de délai d'attente, sauf en cas d'interdiction pour fausse déclaration, qui dure au moins cinq ans."),
   ("Où trouver les vraies raisons de l'agent ?", "Dans les notes de l'agent, souvent jointes à la lettre pour les visas de visiteur, les permis d'études et les permis de travail. Si vous ne les avez pas, on peut les demander par une demande d'accès à l'information."),
   ('Dois-je déclarer un ancien refus dans une nouvelle demande ?', "Oui, toujours, même si le refus vient d'un autre pays. Le cacher peut être traité comme une fausse déclaration."),
   ("Qu'est-ce qu'une lettre d'équité procédurale ?", "Une lettre qui vous fait part d'un doute de l'agent et vous laisse répondre avant la décision. Le délai de réponse est écrit dans la lettre."),
   ('Un refus va-t-il nuire à mes prochaines demandes ?', "Il reste au dossier, mais il n'interdit pas une acceptation. Ce qui compte, c'est que la nouvelle demande réponde clairement au motif du refus.")],
  upd='Dernière mise à jour : 25 décembre 2026.'),
'en': dict(path='en/refused-application/', crumb='Refused application', eb='Refusal · deadlines · options', h1='Your application was refused: what can you do?',
  lede='A refusal is not always the end of the road, but some deadlines are only 15 or 30 days. Here is how to read your letter, what the reasons mean and what you can do.',
  wa=('Send my situation on WhatsApp', 'Hello ATL Canada, my application was refused. Type of application: . Date of the letter: .'), rdv=('/en/book-consultation/', 'Book a consultation'),
  body=[('What exactly did you receive?', info([
     ('A refusal letter', "The decision is made. The letter gives the reasons. For a visitor visa, study permit or work permit, the officer's notes are often attached: read them, they say more."),
     ('A procedural fairness letter', 'This is not a refusal. The officer has a concern and lets you answer before deciding. The deadline is written in the letter: this is the most important moment of the file.'),
     ('A returned application', 'A document, signature or payment was missing. The application was not reviewed. If you are in Canada, check right away when your status ends.')])),
   ('The first steps', steps([
     ('Write down the date you received it.', 'Deadlines run from that day.'),
     ('Gather everything.', "The letter, the officer's notes and a full copy of what you had sent."),
     ('Do not submit the same application again.', 'Without anything new, the result is likely to be the same, and fees are not refunded.'),
     ('If you are in Canada, check your status.', 'After an extension is refused, you must stop working or studying unless another permit allows it.'),
     ('Have the letter read before you choose.', 'New application, reconsideration, appeal or Federal Court: the right choice depends on the reason.')])),
   ('Common reasons, and what they mean', info([
     ('“I am not satisfied that you will leave Canada”', 'The most frequent reason for a visitor visa. The officer did not see enough ties to your country: job, family, property, past travel. Evidence is needed, not promises.'),
     ('Financial means', 'The amount is not always enough. A recent unexplained deposit or incomplete statements raise doubts. You need to show where the money comes from.'),
     ('Purpose of the visit or study plan', 'The program does not follow from your background, or the invitation is vague. A clear explanation letter backed by documents changes how the file is read.'),
     ('A missing document or biometrics', 'A requested document did not arrive, or fingerprints were not given in time. This is often the easiest reason to fix.'),
     ('Misrepresentation', 'The most serious one: the ban on entering Canada lasts at least five years. You are responsible for everything in your application, even if someone else filled it in.'),
     ('A criminal record or a medical reason', 'An offence, even old or minor, can block a file. Solutions exist depending on the case, such as rehabilitation.')])),
   ('Your options and their deadlines', table(('Option', 'Who it is for', 'Deadline'), [
     ('Submit a new application', 'You have something new that answers the reason for refusal. Not possible during a misrepresentation ban.', 'No set deadline'),
     ('Ask for reconsideration', 'The officer missed or misread a document. IRCC does not have to reopen the file and does so in exceptional cases.', 'No set deadline, as soon as possible'),
     ('Appeal a refused sponsorship', 'The permanent resident visa of a relative you sponsored was refused. The sponsor files the appeal, with the Immigration Appeal Division. Some serious cases are excluded.', '30 days'),
     ('Restore your status', 'You are in Canada and your status has ended, for example after an extension was refused.', '90 days'),
     ('Apply for judicial review', 'The decision seems unreasonable or unfair. The Federal Court does not grant the visa: it can send the file back to another officer. You need a lawyer.', '15 days if the matter arose in Canada, 60 days if it arose abroad')])
     + '<p class="rf-n">A reconsideration request does not stop the Federal Court deadline. If you are hesitating between the two, speak to a lawyer in the first few days.</p>'),
   ('What we do for you', f'<div class="prose"><p>We read the letter and your previous file, find what caused the problem and tell you frankly whether a new application makes sense. If it does, we build it around the reason for refusal. If going to court is the right path, we tell you right away so that you can see a lawyer in time.</p><p>The initial 30-minute consultation costs ${C}, deducted from the price if you retain our services. We never promise a result: the decision belongs to the authorities.</p></div>')],
  fh='Frequently asked questions', faq=[
   ('Can I appeal a refused visitor visa, study permit or work permit?', 'No, there is no appeal for these applications. You can submit a new application, ask for reconsideration or, with a lawyer, apply to the Federal Court for judicial review.'),
   ('When can I apply again?', 'As soon as you can answer the reason for refusal. There is no waiting period, except for a misrepresentation ban, which lasts at least five years.'),
   ("Where can I find the officer's real reasons?", "In the officer's notes, often attached to the letter for visitor visas, study permits and work permits. If you do not have them, they can be requested through an access to information request."),
   ('Do I have to declare a past refusal in a new application?', 'Yes, always, even if the refusal came from another country. Hiding it can be treated as misrepresentation.'),
   ('What is a procedural fairness letter?', "A letter that tells you about an officer's concern and lets you answer before the decision. The deadline to respond is written in the letter."),
   ('Will a refusal hurt my next applications?', 'It stays on file, but it does not rule out an approval. What matters is that the new application clearly answers the reason for refusal.')],
  upd='Last updated: December 25, 2026.'),
'ar': dict(path='ar/refused-application/', crumb='طلب مرفوض', eb='رفض · مهل · خيارات', h1='رُفض طلبك: ماذا يمكنك أن تفعل؟',
  lede='الرفض ليس دائمًا نهاية الطريق، لكن بعض المهل لا تتجاوز 15 أو 30 يومًا. إليك كيف تقرأ رسالتك، وماذا تعني أسباب الرفض، وما الذي يمكنك فعله.',
  wa=('أرسل وضعي عبر واتساب', 'مرحبا ATL Canada، رُفض طلبي. نوع الطلب: . تاريخ الرسالة: .'), rdv=('/ar/book-consultation/', 'احجز موعدًا'),
  body=[('ما الذي وصلك بالضبط؟', info([
     ('رسالة رفض', 'صدر القرار، والرسالة تذكر الأسباب. وفي طلبات تأشيرة الزيارة وتصريح الدراسة وتصريح العمل، تُرفق غالبًا ملاحظات الموظف: اقرأها، فهي أدق.'),
     ('رسالة الإنصاف الإجرائي', 'ليست رفضًا. لدى الموظف شك ويمنحك فرصة للرد قبل القرار. المهلة مكتوبة في الرسالة، وهذه أهم لحظة في الملف.'),
     ('طلب أُعيد إليك', 'كانت تنقصه وثيقة أو توقيع أو دفعة، ولم تتم دراسته. إذا كنت في كندا، فتحقق فورًا من تاريخ انتهاء وضعك.')])),
   ('الخطوات الأولى', steps([
     ('سجّل تاريخ استلام الرسالة.', 'تبدأ مهل الطعن من ذلك اليوم.'),
     ('اجمع كل شيء.', 'الرسالة، وملاحظات الموظف، ونسخة كاملة مما أرسلته.'),
     ('لا تُعد تقديم الطلب نفسه.', 'دون عنصر جديد، ستكون النتيجة على الأرجح نفسها، ولا تُسترد الرسوم.'),
     ('إذا كنت في كندا، فتحقق من وضعك.', 'بعد رفض التمديد، يجب أن تتوقف عن العمل أو الدراسة، إلا إذا كان لديك تصريح آخر يسمح بذلك.'),
     ('اعرض الرسالة على مختص قبل أن تختار.', 'طلب جديد أو إعادة نظر أو استئناف أو المحكمة الفدرالية: الخيار الصحيح يتوقف على سبب الرفض.')])),
   ('أسباب شائعة وماذا تعني', info([
     ('«لست مقتنعًا بأنك ستغادر كندا»', 'السبب الأكثر شيوعًا في تأشيرة الزيارة. لم يجد الموظف روابط كافية مع بلدك: عمل، عائلة، ممتلكات، أسفار سابقة. المطلوب أدلة لا وعود.'),
     ('الموارد المالية', 'المبلغ وحده لا يكفي دائمًا. إيداع حديث دون تفسير أو كشوف ناقصة تثير الشك. يجب إثبات مصدر المال.'),
     ('الغرض من الزيارة أو مشروع الدراسة', 'البرنامج لا ينسجم مع مسارك، أو الدعوة غامضة. رسالة توضيح جيدة مدعومة بوثائق تغيّر قراءة الملف.'),
     ('وثيقة ناقصة أو بصمات لم تُقدَّم', 'لم تصل وثيقة مطلوبة، أو لم تُقدَّم البصمات في الوقت المحدد. وهو غالبًا أسهل سبب يمكن تصحيحه.'),
     ('تصريح كاذب', 'هو الأخطر: يدوم منع الدخول إلى كندا خمس سنوات على الأقل. أنت مسؤول عن كل ما في طلبك، حتى لو ملأه شخص آخر.'),
     ('سوابق قضائية أو سبب طبي', 'قد توقف مخالفة قديمة أو بسيطة الملف. وتوجد حلول حسب الحالة، مثل طلب رد الاعتبار.')])),
   ('خياراتك ومهلها', table(('الخيار', 'لمن؟', 'المهلة'), [
     ('تقديم طلب جديد', 'لديك عناصر جديدة تجيب عن سبب الرفض. وهذا غير ممكن خلال فترة المنع بسبب تصريح كاذب.', 'لا مهلة محددة'),
     ('طلب إعادة النظر', 'أغفل الموظف وثيقة أو أساء قراءتها. IRCC غير ملزمة بإعادة فتح الملف، وتفعل ذلك في حالات استثنائية.', 'لا مهلة محددة، في أقرب وقت'),
     ('استئناف رفض الكفالة', 'رُفضت تأشيرة الإقامة الدائمة لقريب كفلته. الكفيل هو من يقدّم الاستئناف أمام شعبة استئناف الهجرة. وتُستثنى بعض الحالات الخطيرة.', '30 يومًا'),
     ('استعادة وضعك', 'أنت في كندا وانتهى وضعك، مثلًا بعد رفض التمديد.', '90 يومًا'),
     ('طلب مراجعة قضائية', 'يبدو لك القرار غير معقول أو غير عادل. لا تمنح المحكمة الفدرالية التأشيرة، لكنها قد تعيد الملف إلى موظف آخر. ويلزم محامٍ.', '15 يومًا إذا نشأت القضية في كندا، و60 يومًا إذا نشأت خارجها')])
     + '<p class="rf-n">طلب إعادة النظر لا يوقف مهلة المحكمة الفدرالية. إذا كنت مترددًا بين الاثنين، فاستشر محاميًا منذ الأيام الأولى.</p>'),
   ('ما نقوم به من أجلك', f'<div class="prose"><p>نقرأ الرسالة وملفك السابق، ونحدد ما سبّب المشكلة، ونخبرك بصراحة هل لطلب جديد معنى. إذا كان الجواب نعم، نُعدّه انطلاقًا من سبب الرفض. وإذا كان اللجوء إلى المحكمة هو الطريق الصحيح، نخبرك فورًا حتى تستشير محاميًا في الوقت المناسب.</p><p>تكلفة الاستشارة الأولى (30 دقيقة) <bdi dir="ltr">{C}\u00a0$</bdi>، تُخصم من السعر إذا اخترت خدماتنا. ولا نعد أبدًا بنتيجة: القرار يعود إلى السلطات.</p></div>')],
  fh='أسئلة شائعة', faq=[
   ('هل يمكن استئناف رفض تأشيرة زيارة أو تصريح دراسة أو عمل؟', 'لا، لا يوجد استئناف لهذه الطلبات. يمكنك تقديم طلب جديد، أو طلب إعادة النظر، أو طلب مراجعة قضائية أمام المحكمة الفدرالية بمساعدة محامٍ.'),
   ('متى يمكنني التقديم من جديد؟', 'بمجرد أن يكون لديك ما يجيب عن سبب الرفض. لا توجد فترة انتظار، إلا في حالة المنع بسبب تصريح كاذب، ومدته خمس سنوات على الأقل.'),
   ('أين أجد الأسباب الحقيقية للموظف؟', 'في ملاحظات الموظف التي تُرفق غالبًا بالرسالة في طلبات تأشيرة الزيارة وتصريح الدراسة وتصريح العمل. وإذا لم تكن لديك، فيمكن الحصول عليها عبر طلب الاطلاع على المعلومات.'),
   ('هل يجب أن أصرّح برفض سابق في طلب جديد؟', 'نعم، دائمًا، حتى لو كان الرفض من بلد آخر. وقد يُعامل إخفاؤه كتصريح كاذب.'),
   ('ما هي رسالة الإنصاف الإجرائي؟', 'رسالة تُعلمك بشك لدى الموظف وتتيح لك الرد قبل القرار. ومهلة الرد مكتوبة في الرسالة.'),
   ('هل يضر الرفض بطلباتي المقبلة؟', 'يبقى مسجّلًا في ملفك، لكنه لا يمنع القبول. المهم أن يجيب الطلب الجديد بوضوح عن سبب الرفض.')],
  upd='آخر تحديث: 25 ديسمبر 2026.')}
REL = {'fr': [('/honoraires/', 'Honoraires'), ('/documents-a-preparer-immigration-canada/', 'Documents à préparer'), ('/evaluer-mon-dossier/', 'Évaluer mon dossier')],
       'en': [('/en/fees/', 'Fees'), ('/en/documents-checklist/', 'Documents to prepare'), ('/en/evaluate-my-case/', 'Assess my case')],
       'ar': [('/ar/fees/', 'الأتعاب'), ('/ar/documents-checklist/', 'الوثائق المطلوبة'), ('/ar/evaluate-my-case/', 'قيّم ملفك')]}
for l, x in X.items():
    f = R + x['path'] + 'index.html'; s = o = open(f, encoding='utf-8').read(); u = '/' + x['path']
    i, j = s.index('<main>'), s.index('</main>'); main = s[i:j]
    trust = re.search(r'<section class="sp(?: alt)?"[^>]*><div class="wrap"><div class="trustbox">.*?</section>\n?', main, re.S).group(0).replace('class="sp alt"', 'class="sp"', 1)
    office = re.search(r'<section class="sp" id="bureaux">.*?</section>', main, re.S).group(0)
    rel = '<div class="related" style="display:flex;flex-wrap:wrap;gap:12px">' + ''.join(f'<a class="btn btn-outline" style="color:var(--ink);border-color:var(--ink)" href="{u2}">{t2}</a>' for u2, t2 in REL[l]) + '</div>'; home = re.search(r'<p class="crumb">(<a.*?</a>)', main).group(1)
    svg = re.search(r'class="fab-wa"[^>]*>(<svg.*?</svg>)', s, re.S).group(1).replace('<svg ', '<svg class="wa-ico" ', 1)
    cta = f'<div class="hero-cta"><a class="btn hc-wa" href="https://wa.me/15142956635?text={quote(x["wa"][1])}" target="_blank" rel="noopener">{svg}{x["wa"][0]}</a><a class="btn hc-rdv" href="{x["rdv"][0]}">{x["rdv"][1]}</a></div>'
    new = (f'<main>\n<section class="pg-hero"><div class="wrap">\n  <p class="crumb">{home} › {x["crumb"]}</p>\n  <p class="eyebrow">{x["eb"]}</p>\n  <h1>{x["h1"]}</h1>\n  <p class="lede">{x["lede"]}</p>\n  {cta}\n</div></section>\n'
           + ''.join(sec(k % 2, t, b) for k, (t, b) in enumerate(x['body'])) + trust
           + f'<section class="sp alt" id="faq"><div class="wrap"><h2>{x["fh"]}</h2><div class="faq-list">' + ''.join(f'<details class="faq-item"{" open" if k == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for k, (q, a) in enumerate(x['faq'])) + '</div></div></section>\n'
           + f'<section class="sp"><div class="wrap">\n<p class="note" style="margin-top:0">{x["upd"]}</p>\n{rel}</div></section>\n' + office + '\n')
    s = s[:i] + new + s[j:]
    def ld(mm):
        g = json.loads(mm.group(1))
        for n in g.get('@graph', []):
            if n['@type'] == 'FAQPage': n['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in x['faq']]
            if n['@type'] == 'WebPage': n['dateModified'] = ISO
        return 'ld+json">' + json.dumps(g, ensure_ascii=False) + '</script>'
    s = re.sub(r'ld\+json">(\{.*?)</script>', ld, s, flags=re.S)
    if s != o: open(f, 'w', encoding='utf-8').write(s)
print('build_refusal : 3 pages')
