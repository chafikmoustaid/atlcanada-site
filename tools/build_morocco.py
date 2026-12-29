#!/usr/bin/env python3
"""« Immigrer depuis le Maroc » (FR/EN/AR) : /maroc/, /en/immigrate-from-morocco/, /ar/immigrate-from-morocco/. Gabarit : build_study.gen. Idempotent. Remplace la page écrite à la main et les versions de build_countries.py.
Prix lus dans build_fees.py, scores dans data/tirages.json.
Vérifié le 28 déc. 2026 (canada.ca) : AVE pour certains Marocains ; projet pilote francophone (Maroc admissible, fin prévue le 25 août 2027) ; listes du bureau des visas de Rabat : études IMM 5846 (02-2026), travail IMM 5926 (02-2026), visite IMM 5886 (04-2026) ;
fiche anthropométrique demandée dès 18 ans pour les études et le travail, et pour la résidence permanente ; bulletin n° 3 refusé pour les Marocains."""
from build_study import info, a_, gen
from build_docs import tb
from build_process import prose
from build_fees import H, GV, mon
from build_draws import lat, frY, dt
fr, en, ar = mon('fr'), mon('en'), mon('ar')
T = {k: H[i] + GV[i] for k, i in dict(et=1, tr=3, ee=6, pa=8, vi=4).items()}; lo, hi = min(t[4] for t in frY), max(t[4] for t in frY); L4 = lat['fr']; CEC = lat['cec'][4]
st = lambda x: '<link rel="stylesheet" href="/assets/steps.css"><div class="st-t">' + x + '</div>'
n_ = lambda *p: '<div style="margin-top:18px">' + prose(*p) + '</div>'
def docs(th, rows):  # sur téléphone, chaque document devient une carte (fees.css)
    s = ';'.join(f"--{k}:'{x}'" for k, x in zip('abc', th[1:]))
    return f'<link rel="stylesheet" href="/assets/fees.css"><div class="tbl-wrap"><table class="tbl fg fd" style="{s}"><thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in th) + '</tr></thead><tbody>' + ''.join(f'<tr><td>{a}</td><td class="num x">{b}</td><td class="gv">{c}</td><td class="num x tv">{d}</td></tr>' for a, b, c, d in rows).replace('num x tv', 'tt') + '</tbody></table></div>'
X = {
'fr': dict(home=('/', 'Accueil'), crumb='Immigrer depuis le Maroc', title='Immigrer au Canada depuis le Maroc en 2027 | ATL Canada',
  desc='Immigrer au Canada depuis le Maroc en 2027 : études, travail, résidence, famille, visite. Prix, documents demandés à Rabat, visa ou AVE, paiement au Maroc.',
  eb='Maroc · tout se fait à distance', h1='Immigrer au Canada depuis le Maroc', lede='Études, travail, résidence, famille ou visite : voici les voies ouvertes, les prix et les documents demandés aux Marocains en 2027.',
  wa=('Parler de mon projet', "Bonjour ATL Canada, je vis au Maroc et j'aimerais parler de mon projet. Études / travail / résidence / famille / visite : . Mon niveau de français : ."), rdv=('/rendez-vous/', 'Prendre rendez-vous'),
  body=[('Quelle voie pour votre projet ?', st(tb(('Votre projet', 'Ce qu\'il faut', 'Total, dès'), [
      (a_('/permis-etudes-canada-maroc/', 'Étudier'), f'Une admission et {fr(23448)} pour vivre un an', fr(T['et'])),
      (a_('/permis-de-travail-canada/', 'Travailler'), 'Une offre d\'un employeur canadien', fr(T['tr'])),
      (a_('/entree-express-canada/', 'S\'installer'), 'Un métier qualifié, une bonne langue, assez de points', fr(T['ee'])),
      (a_('/parrainage-familial-canada/', 'Rejoindre son conjoint'), 'Un conjoint citoyen ou résident permanent', fr(T['pa'])),
      (a_('/visa-visiteur-super-visa-canada/', 'Visiter'), 'Un motif clair, de l\'argent et des raisons de rentrer', fr(T['vi']))]))
      + n_('En dollars canadiens, pour une personne : nos honoraires de départ et les frais du gouvernement, avant taxes. Le prix du travail vaut pour un permis sans EIMT. Voir ' + a_('/honoraires/', 'tous les prix') + '.')),
   ('Votre français vaut de l\'or', info([
      ('Des tirages pour francophones', f'Au dernier, il fallait {L4[4]} points, contre {CEC} pour l\'Expérience canadienne. ' + a_('/entree-express-francophone-maroc/', 'Voir les scores') + '.'),
      ('Des points en plus', 'À partir du niveau 7 partout, le français ajoute 25 ou 50 points dans Entrée express.'),
      ('Travailler sans EIMT', 'Avec un niveau 5 à l\'oral et une offre hors Québec, la Mobilité francophone simplifie la tâche de l\'employeur.'),
      ('Étudier en français', 'Un projet pilote accepte les Marocains hors Québec, sans lettre d\'attestation. Il est prévu jusqu\'au 25 août 2027. ' + a_('/etudier-au-canada-depuis-le-maroc/', 'Voir le calendrier') + '.')])),
   ('Les documents demandés aux Marocains', docs(('Document', 'Études', 'Travail', 'Visite'), [
      ('Fiche anthropométrique, dès 18 ans', 'Oui', 'Oui', 'Non'), ('Relevés bancaires de six mois', 'Oui', 'Oui', 'Oui'), ('Déclaration de salaires CNSS', 'Non', 'Si salarié', 'Si salarié'),
      ('Lettre de l\'employeur', 'Si emploi', 'Oui', 'Si salarié'), ('Diplômes et relevés de notes', 'Oui', 'Selon poste', 'Non'), ('Anciens passeports', 'Non', 'Non', 'Oui')])
      + n_('Ce sont les pièces qui surprennent le plus souvent, pas la liste complète. Un document en arabe seulement doit être accompagné d\'une traduction certifiée. Pour la résidence permanente, la fiche anthropométrique est toujours exigée. Voir ' + a_('/documents-maroc-immigration-canada/', 'comment l\'obtenir') + '.')),
   ('Visa ou simple AVE ?', info([('Vous avez déjà eu un visa', 'Un visa de visiteur canadien dans les dix dernières années peut vous ouvrir droit à une AVE.'), ('Vous avez un visa américain', 'Un visa temporaire encore valide peut suffire aussi.'), ('Ce que ça change', 'L\'AVE coûte 7 $, se demande en ligne et ne demande pas d\'empreintes. Elle vaut seulement pour un voyage en avion.'), ('Sinon', 'Il vous faut un visa, avec empreintes et photo sur rendez-vous au centre VFS Global de Rabat.')])),
   ('Travailler avec nous depuis le Maroc', info([('Consulter', f'Par téléphone, WhatsApp ou vidéo, à l\'heure du Maroc. Les 30 minutes coûtent {fr(H[0])}, déduits si vous continuez avec nous.'), ('Payer', 'Par virement instantané, depuis votre banque marocaine.'), ('Envoyer vos pièces', 'En ligne. Nous vérifions chacune d\'elles avant le dépôt.'), ('Choisir la langue', 'Français, arabe ou anglais. ' + a_('/consultant-immigration-casablanca/', 'En savoir plus') + '.')])),
   ('Les erreurs à éviter', info([('Envoyer le bulletin n° 3', 'Celui du tribunal est refusé pour les Marocains : il ne couvre que votre ville. Il faut la fiche anthropométrique.'), ('Une simple attestation de solde', 'Elle ne remplace pas les relevés. L\'agent veut voir six mois de mouvements.'), ('Acheter un contrat de travail', 'Payer pour une offre d\'emploi est interdit et mène souvent à un refus.'), ('Croire à la loterie', 'Le Canada n\'en a pas. ' + a_('/loterie-immigration-canada/', 'Vrai ou faux ?'))]))],
  fh='Questions fréquentes', faq=[('Comment immigrer au Canada depuis le Maroc ?', 'Les cinq voies les plus courantes sont les études, le travail avec une offre, Entrée express, le parrainage par un conjoint et la visite. Un francophone qualifié regarde d\'abord Entrée express, où des tirages lui sont réservés.'),
   ('Les Marocains ont-ils besoin d\'un visa pour le Canada ?', 'En général, oui. Une AVE à 7 $ suffit pour une visite en avion si vous avez eu un visa de visiteur canadien dans les dix dernières années ou si vous avez un visa américain temporaire valide.'),
   ('Combien coûte un consultant en immigration au Maroc ?', f'Chez ATL Canada, la consultation de 30 minutes coûte {fr(H[0])} canadiens. Nos honoraires commencent à {fr(H[4])} pour un visa de visiteur, {fr(H[1])} pour un permis d\'études et {fr(H[6])} pour Entrée express. Les taxes et les frais du gouvernement s\'ajoutent. Vous payez au Maroc par virement instantané.'),
   ('Quel casier judiciaire les Marocains doivent-ils fournir ?', 'La fiche anthropométrique, délivrée par la police. Elle est demandée pour la résidence permanente et, dès 18 ans, pour un permis d\'études ou de travail. Le bulletin n° 3 du tribunal n\'est pas accepté pour les Marocains.'),
   ('Quel est l\'avantage du français pour immigrer au Canada ?', f'Dans Entrée express, un niveau 7 dans les quatre compétences donne 25 ou 50 points de plus et ouvre les tirages francophones. Aux {len(frY)} derniers, il fallait entre {lo} et {hi} points.'),
   ('Peut-on faire sa demande depuis le Maroc avec ATL Canada ?', 'Oui. La consultation, les documents et le paiement se font à distance. Vous vous déplacez seulement pour vos empreintes et, si on vous le demande, l\'examen médical.'),
   ('Comment prendre rendez-vous avec ATL Canada ?', 'Écrivez-nous sur WhatsApp ou appelez au +1 514 295 6635. Vous pouvez aussi remplir le formulaire de la page Prendre rendez-vous.'),
   ('Garantissez-vous l\'obtention d\'un visa ou d\'un permis ?', 'Non, personne ne le peut : la décision appartient aux autorités canadiennes. Nous vous disons franchement si votre projet est réaliste.')],
  rel=[('/documents-maroc-immigration-canada/', 'Documents marocains'), ('/etudier-au-canada-depuis-le-maroc/', 'Étudier depuis le Maroc'), ('/evaluer-mon-dossier/', 'Évaluer mon dossier')], upd='Dernière mise à jour : 28 décembre 2026.'),
'en': dict(home=('/en/', 'Home'), crumb='Immigrate from Morocco', title='Immigrate to Canada from Morocco in 2027 | ATL Canada',
  desc='Immigrate to Canada from Morocco in 2027: study, work, residence, family, visit. Prices, documents required in Rabat, visa or eTA, payment in Morocco.',
  eb='Morocco · everything is remote', h1='Immigrating to Canada from Morocco', lede='Study, work, residence, family or a visit: here are the open routes, the prices and the documents Moroccans must provide in 2027.',
  wa=('Talk about my project', 'Hello ATL Canada, I live in Morocco and I would like to talk about my plans. Study / work / residence / family / visit: . My level of French: .'), rdv=('/en/book-consultation/', 'Book a consultation'),
  body=[('Which route for your project?', st(tb(('Your project', 'What you need', 'Total, from'), [
      (a_('/en/study-permit/', 'Study'), f'An admission and {en(23448)} to live on for a year', en(T['et'])),
      (a_('/en/work-permit/', 'Work'), 'An offer from a Canadian employer', en(T['tr'])),
      (a_('/en/express-entry/', 'Settle'), 'A skilled occupation, good language skills, enough points', en(T['ee'])),
      (a_('/en/family-sponsorship/', 'Join your spouse'), 'A spouse who is a citizen or permanent resident', en(T['pa'])),
      (a_('/en/visitor-visa/', 'Visit'), 'A clear reason, funds and reasons to return', en(T['vi']))]))
      + n_('In Canadian dollars, for one person: our starting fee and the government fees, before taxes. The work price is for a permit with no LMIA. See ' + a_('/en/fees/', 'all prices') + '.')),
   ('Your French is a real asset', info([
      ('Draws for French speakers', f'The latest one required {L4[4]} points, against {CEC} for Canadian Experience. ' + a_('/en/express-entry-french/', 'See the scores') + '.'),
      ('Extra points', 'From level 7 in all skills, French adds 25 or 50 points in Express Entry.'),
      ('Working with no LMIA', 'With level 5 in spoken French and an offer outside Quebec, Francophone Mobility makes things easier for the employer.'),
      ('Studying in French', 'A pilot accepts Moroccans outside Quebec, with no attestation letter. It is planned until August 25, 2027. ' + a_('/en/study-in-canada-from-morocco/', 'See the calendar') + '.')])),
   ('Documents Moroccans must provide', docs(('Document', 'Study', 'Work', 'Visit'), [
      ('Fiche anthropométrique, from age 18', 'Yes', 'Yes', 'No'), ('Six months of bank statements', 'Yes', 'Yes', 'Yes'), ('CNSS wage declaration', 'No', 'If employed', 'If employed'),
      ('Letter from the employer', 'If any job', 'Yes', 'If employed'), ('Diplomas and transcripts', 'Yes', 'By job', 'No'), ('Old passports', 'No', 'No', 'Yes')])
      + n_('These are the items that surprise people most, not the complete list. A document in Arabic only needs a certified translation. For permanent residence, the fiche anthropométrique is always required. See ' + a_('/en/moroccan-documents/', 'how to get it') + '.')),
   ('A visa or just an eTA?', info([('You have already had a visa', 'A Canadian visitor visa in the last ten years can make you eligible for an eTA.'), ('You have a U.S. visa', 'A temporary visa that is still valid can be enough too.'), ('What it changes', 'The eTA costs $7, is requested online and needs no fingerprints. It is only for travel by air.'), ('Otherwise', 'You need a visa, with fingerprints and a photo by appointment at the VFS Global centre in Rabat.')])),
   ('Working with us from Morocco', info([('Consulting', f'By phone, WhatsApp or video, on Morocco time. The 30 minutes cost {en(H[0])}, deducted if you continue with us.'), ('Paying', 'By instant transfer from your Moroccan bank.'), ('Sending your documents', 'Online. We check each of them before filing.'), ('Choosing the language', 'French, Arabic or English. ' + a_('/en/immigration-consultant-casablanca/', 'Learn more') + '.')])),
   ('Mistakes to avoid', info([('Sending Bulletin No. 3', 'The one from the court is refused for Moroccans: it covers only your city. You need the fiche anthropométrique.'), ('A simple balance certificate', 'It does not replace statements. The officer wants to see six months of transactions.'), ('Buying a work contract', 'Paying for a job offer is illegal and often leads to a refusal.'), ('Believing in the lottery', 'Canada has none. ' + a_('/en/canada-visa-lottery/', 'True or false?'))]))],
  fh='Frequently asked questions', faq=[('How can I immigrate to Canada from Morocco?', 'The five most common routes are studies, work with an offer, Express Entry, sponsorship by a spouse and a visit. A skilled French speaker looks at Express Entry first, where some draws are reserved for them.'),
   ('Do Moroccan citizens need a visa for Canada?', 'Usually, yes. A $7 eTA is enough for a visit by air if you have had a Canadian visitor visa in the last ten years or have a valid temporary U.S. visa.'),
   ('How much does an immigration consultant cost in Morocco?', f'At ATL Canada, the 30-minute consultation costs {en(H[0])} Canadian. Our fees start at {en(H[4])} for a visitor visa, {en(H[1])} for a study permit and {en(H[6])} for Express Entry. Taxes and government fees are extra. You pay in Morocco by instant transfer.'),
   ('Which police certificate do Moroccans need for Canada?', 'The fiche anthropométrique, issued by the police. It is required for permanent residence and, from age 18, for a study or work permit. Bulletin No. 3 from the court is not accepted for Moroccans.'),
   ('How does French help me immigrate to Canada?', f'In Express Entry, level 7 in all four skills gives 25 or 50 extra points and opens the French-language draws. The last {len(frY)} required between {lo} and {hi} points.'),
   ('Can I apply from Morocco with ATL Canada?', 'Yes. The consultation, the documents and the payment are all remote. You only travel for your fingerprints and, if it is requested, the medical exam.'),
   ('How do I book with ATL Canada from Morocco?', 'Message us on WhatsApp or call +1 514 295 6635. You can also fill in the form on the Book a consultation page.'),
   ('Do you guarantee a visa or permit?', 'No, nobody can: the decision belongs to the Canadian authorities. We tell you frankly whether your project is realistic.')],
  rel=[('/en/moroccan-documents/', 'Moroccan documents'), ('/en/study-in-canada-from-morocco/', 'Study from Morocco'), ('/en/evaluate-my-case/', 'Assess my case')], upd='Last updated: December 28, 2026.'),
'ar': dict(home=('/ar/', 'الرئيسية'), crumb='الهجرة من المغرب', title='الهجرة إلى كندا من المغرب في 2027 | ATL Canada',
  desc='الهجرة إلى كندا من المغرب في 2027: الدراسة والعمل والإقامة والعائلة والزيارة. الأسعار والوثائق المطلوبة في الرباط والتأشيرة أو eTA والدفع في المغرب.',
  eb='المغرب · كل شيء عن بُعد', h1='الهجرة إلى كندا من المغرب', lede='الدراسة أو العمل أو الإقامة أو العائلة أو الزيارة: إليك المسارات المفتوحة والأسعار والوثائق المطلوبة من المغاربة في 2027.',
  wa=('لنتحدث عن مشروعي', 'مرحبا ATL Canada، أعيش في المغرب وأود التحدث عن مشروعي. دراسة / عمل / إقامة / عائلة / زيارة: . مستواي في الفرنسية: .'), rdv=('/ar/book-consultation/', 'احجز موعدًا'),
  body=[('ما المسار المناسب لمشروعك؟', st(tb(('مشروعك', 'ما يلزم', 'المجموع، من'), [
      (a_('/ar/study-permit-morocco/', 'الدراسة'), f'قبول دراسي و{ar(23448)} للعيش سنة', ar(T['et'])),
      (a_('/ar/work-permit/', 'العمل'), 'عرض من صاحب عمل كندي', ar(T['tr'])),
      (a_('/ar/express-entry/', 'الاستقرار'), 'مهنة مؤهلة ولغة جيدة ونقاط كافية', ar(T['ee'])),
      (a_('/ar/family-sponsorship/', 'الالتحاق بالزوج'), 'زوج أو زوجة بجنسية كندية أو إقامة دائمة', ar(T['pa'])),
      (a_('/ar/visitor-visa-super-visa/', 'الزيارة'), 'سبب واضح ومال وأسباب للعودة', ar(T['vi']))]))
      + n_('بالدولار الكندي لشخص واحد: أتعابنا الابتدائية ورسوم الحكومة، قبل الضرائب. وسعر العمل يخص تصريحًا دون LMIA. اطّلع على ' + a_('/ar/fees/', 'كل الأسعار') + '.')),
   ('فرنسيتك ورقة رابحة', info([
      ('سحوبات للناطقين بالفرنسية', f'تطلّب آخر سحب {L4[4]} نقطة، مقابل {CEC} للخبرة الكندية. ' + a_('/ar/express-entry-french/', 'اطّلع على الدرجات') + '.'),
      ('نقاط إضافية', 'ابتداءً من المستوى 7 في كل المهارات، تضيف الفرنسية 25 أو 50 نقطة في الدخول السريع.'),
      ('العمل دون LMIA', 'بالمستوى 5 شفويًا وعرض عمل خارج كيبيك، يسهّل برنامج التنقل الفرنكوفوني الأمر على صاحب العمل.'),
      ('الدراسة بالفرنسية', 'مشروع تجريبي يقبل المغاربة خارج كيبيك دون رسالة تصديق. وهو مقرَّر حتى 25 أغسطس 2027. ' + a_('/ar/study-in-canada-from-morocco/', 'اطّلع على الجدول') + '.')])),
   ('الوثائق المطلوبة من المغاربة', docs(('الوثيقة', 'الدراسة', 'العمل', 'الزيارة'), [
      ('البطاقة الأنتروبومترية، من سن 18', 'نعم', 'نعم', 'لا'), ('كشوف بنكية لستة أشهر', 'نعم', 'نعم', 'نعم'), ('التصريح بالأجور من CNSS', 'لا', 'للأجير', 'للأجير'),
      ('رسالة من صاحب العمل', 'إن وُجد عمل', 'نعم', 'للأجير'), ('الشهادات وكشوف النقط', 'نعم', 'حسب المنصب', 'لا'), ('جوازات السفر القديمة', 'لا', 'لا', 'نعم')])
      + n_('هذه هي الوثائق التي تفاجئ الناس أكثر، وليست القائمة الكاملة. وكل وثيقة بالعربية فقط تحتاج إلى ترجمة معتمدة. أما للإقامة الدائمة فالبطاقة الأنتروبومترية مطلوبة دائمًا. اطّلع على ' + a_('/ar/moroccan-documents/', 'كيفية الحصول عليها') + '.')),
   ('تأشيرة أم مجرد إذن إلكتروني eTA؟', info([('سبق أن حصلت على تأشيرة', 'تأشيرة زيارة كندية خلال السنوات العشر الأخيرة قد تمنحك الحق في الإذن الإلكتروني.'), ('لديك تأشيرة أمريكية', 'قد تكفي أيضًا تأشيرة مؤقتة ما زالت سارية.'), ('ما الفرق؟', f'يكلّف الإذن {ar(7)} ويُطلب عبر الإنترنت دون بصمات. وهو صالح للسفر بالطائرة فقط.'), ('غير ذلك', 'تلزمك تأشيرة، مع البصمات والصورة بموعد في مركز VFS Global بالرباط.')])),
   ('كيف نعمل معك من المغرب', info([('الاستشارة', f'بالهاتف أو واتساب أو الفيديو، بتوقيت المغرب. تكلّف 30 دقيقة {ar(H[0])}، تُخصم إذا واصلت معنا.'), ('الدفع', 'بتحويل فوري من بنكك المغربي.'), ('إرسال الوثائق', 'عبر الإنترنت. ونراجع كل وثيقة قبل الإيداع.'), ('اختيار اللغة', 'العربية أو الفرنسية أو الإنجليزية. ' + a_('/ar/immigration-consultant-casablanca/', 'اعرف المزيد') + '.')])),
   ('أخطاء يجب تجنبها', info([('إرسال السجل العدلي رقم 3', 'السجل الصادر عن المحكمة يُرفض للمغاربة لأنه لا يغطي إلا مدينتك. المطلوب هو البطاقة الأنتروبومترية.'), ('شهادة رصيد فقط', 'لا تعوّض الكشوف البنكية. فالموظف يريد رؤية حركات ستة أشهر.'), ('شراء عقد عمل', 'الدفع مقابل عرض عمل ممنوع، ويؤدي غالبًا إلى الرفض.'), ('تصديق القرعة', 'لا توجد قرعة للهجرة إلى كندا. ' + a_('/ar/canada-visa-lottery/', 'صحيح أم خطأ؟'))]))],
  fh='أسئلة شائعة', faq=[('كيف أهاجر إلى كندا من المغرب؟', 'أكثر المسارات شيوعًا خمسة: الدراسة، والعمل بعرض، والدخول السريع، وكفالة الزوج، والزيارة. والعامل المؤهل الناطق بالفرنسية ينظر أولًا إلى الدخول السريع، حيث توجد سحوبات مخصصة له.'),
   ('هل يحتاج المغاربة إلى تأشيرة لكندا؟', 'عمومًا نعم. ويكفي إذن إلكتروني eTA للزيارة بالطائرة إذا حصلت على تأشيرة زيارة كندية خلال السنوات العشر الأخيرة، أو كانت لديك تأشيرة أمريكية مؤقتة سارية.'),
   ('كم يكلّف مستشار الهجرة في المغرب؟', f'لدى ATL Canada، تكلّف استشارة 30 دقيقة {ar(H[0])} كندي. وتبدأ أتعابنا من {ar(H[4])} لتأشيرة الزيارة، و{ar(H[1])} لتصريح الدراسة، و{ar(H[6])} للدخول السريع. وتُضاف الضرائب ورسوم الحكومة. وتدفع في المغرب بتحويل فوري.'),
   ('ما شهادة الشرطة المطلوبة من المغاربة لكندا؟', 'البطاقة الأنتروبومترية التي تسلّمها الشرطة. وهي مطلوبة للإقامة الدائمة، ومن سن 18 لتصريح الدراسة أو العمل. أما السجل العدلي رقم 3 الصادر عن المحكمة فلا يُقبل للمغاربة.'),
   ('ما فائدة الفرنسية للهجرة إلى كندا؟', f'في الدخول السريع، يمنح المستوى 7 في المهارات الأربع 25 أو 50 نقطة إضافية ويفتح سحوبات الناطقين بالفرنسية. وتطلّبت آخر {len(frY)} سحبًا ما بين {lo} و{hi} نقطة.'),
   ('هل يمكنني تقديم طلبي من المغرب مع ATL Canada؟', 'نعم. الاستشارة والوثائق والدفع عن بُعد. ولا تتنقل إلا للبصمات، وللفحص الطبي إذا طُلب منك.'),
   ('كيف أحجز موعدًا مع ATL Canada من المغرب؟', 'راسلنا عبر واتساب أو اتصل على +1 514 295 6635. ويمكنك أيضًا ملء الاستمارة في صفحة احجز موعدًا.'),
   ('هل تضمنون الحصول على التأشيرة أو التصريح؟', 'لا، ولا يمكن لأحد ذلك: القرار يعود إلى السلطات الكندية. ونقول لك بصراحة هل مشروعك واقعي.')],
  rel=[('/ar/moroccan-documents/', 'الوثائق المغربية'), ('/ar/study-in-canada-from-morocco/', 'الدراسة من المغرب'), ('/ar/evaluate-my-case/', 'قيّم ملفك')], upd='آخر تحديث: 28 ديسمبر 2026.')}
if __name__ == '__main__':
    gen(X, {'fr': 'maroc/', 'en': 'en/immigrate-from-morocco/', 'ar': 'ar/immigrate-from-morocco/'}, '2026-12-28')
    print('build_morocco : 3 pages')
