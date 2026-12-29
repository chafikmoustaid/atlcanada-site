#!/usr/bin/env python3
"""« Évaluer mon dossier » (FR/EN/AR), aux adresses existantes : le questionnaire (assets/eval.js : questions, réponses et conseils ; prix et chiffres écrits ici dans data-p), puis situations, étapes, préparation, FAQ. Gabarit : build_study.gen. Idempotent.
Prix : build_fees.py ; frais : build_official.py ; scores : data/tirages.json ; argent à montrer pour étudier : budget_page.STU."""
import json, html
from build_study import gen, a_
from build_costs import mk
from build_fees import H, GV
from build_official import F
from budget_page import STU
from build_draws import lat
if H[0] != 50: raise SystemExit('eval_page.py : prix de la consultation changé, revoir les textes')
st = lambda x: '<link rel="stylesheet" href="/assets/steps.css"><div class="st-t">' + x + '</div>'
tb = lambda th, rows: st('<div class="tbl-wrap"><table class="tbl"><thead><tr>' + ''.join(f'<th>{x}</th>' for x in th) + '</tr></thead><tbody>' + ''.join(f'<tr><td>{x}</td><td>{a_(u, y)}</td></tr>' for x, u, y in rows) + '</tbody></table></div>')
cal = lambda it: '<ol class="cal-t">' + ''.join(f'<li><strong>{a}</strong><div><h3>{b}</h3><p>{c}</p></div></li>' for a, b, c in it) + '</ol>'
ul = lambda it: '<div class="prose"><ul>' + ''.join(f'<li>{x}</li>' for x in it) + '</ul></div>'
def app(l, no):
    import re; m = lambda v: re.sub('<[^>]+>', '', mk(l)(v))
    p = dict(study=H[1] + GV[1], work=H[3] + GV[3], ren=H[2] + F[6], ee=H[6] + GV[6], fam=H[8] + GV[8], visit=H[4] + GV[4], super=H[5] + GV[5], cit=H[10] + GV[10], eta=F[4], cons=H[0])
    d = dict(p={k: m(v) for k, v in p.items()}, s=lat['fr'][4], c=lat['cec'][4], f=m(STU))
    return f'<link rel="stylesheet" href="/assets/budget.css"><link rel="stylesheet" href="/assets/eval.css"><div id="eval-app" data-lang="{l}" data-p="{html.escape(json.dumps(d, ensure_ascii=False), quote=True)}"></div><noscript><p class="note">{no}</p></noscript><script src="/assets/eval.js" defer></script>'
X = {
'fr': dict(home=('/', 'Accueil'), crumb='Évaluer mon dossier', title="Évaluer mon dossier d'immigration gratuitement | ATL Canada", desc='Quelle voie pour immigrer au Canada ? Quelques questions, une réponse claire : la voie, ce qui compte dans votre cas et le prix. Gratuit, en une minute.', eb='Outil gratuit · 1 minute',
  wa=('Écrire sur WhatsApp', "Bonjour ATL Canada, j'aimerais savoir quelle voie me convient. Mon projet : ."), rdv=('/rendez-vous/', 'Prendre rendez-vous'),
  h1='Évaluer mon dossier : quelle voie pour le Canada ?', lede='Répondez à quelques questions. Vous saurez par où commencer, ce qui compte dans votre cas et combien prévoir. Rien n\'est enregistré.',
  body=[('Quelle voie vous convient ?', app('fr', "Ce questionnaire demande JavaScript. Vous pouvez aussi nous appeler au +1 514 295 6635.")), ('Votre situation, et la page à lire', tb(('Votre situation', 'Par où commencer'), [
      ('Vous parlez bien français et vous avez un diplôme', '/entree-express-francophone-maroc/', 'Entrée express francophone'), ('Vous avez un diplôme et de l\'expérience', '/entree-express-canada/', 'Entrée express'),
      ('Vous voulez vivre au Québec', '/immigration-quebec-canada/', 'Immigrer au Québec'), ('Une école canadienne vous intéresse', '/permis-etudes-canada-maroc/', "Permis d'études"),
      ('Un employeur canadien veut vous engager', '/permis-de-travail-canada/', 'Permis de travail'), ('Votre permis se termine bientôt', '/renouvellement-permis-travail-canada/', 'Prolongation'),
      ('Votre conjoint ou votre enfant vit à l\'étranger', '/parrainage-familial-canada/', 'Parrainage familial'), ('Vos parents veulent venir vous voir', '/visa-visiteur-super-visa-canada/', 'Super visa'),
      ('Votre demande a été refusée', '/demande-refusee-immigration-canada/', 'Que faire après un refus')])),
    ('Et après le questionnaire ?', cal([
      ('Étape 1', 'Vous nous écrivez', 'Envoyez vos réponses sur WhatsApp, avec une question précise si vous en avez une.'),
      ('Étape 2', 'Nous parlons de votre cas', f"La consultation dure 30 minutes et coûte {a_('/honoraires/', '50 $')}, déduits du prix si vous nous confiez le dossier. Elle se fait à distance, où que vous viviez."),
      ('Étape 3', 'Vous décidez', 'Vous connaissez les voies réalistes, les documents à réunir et le prix, par écrit. Rien ne commence sans votre accord.')])),
    ('Ce qui rend la consultation plus utile', ul(['La date de fin de votre passeport et, si vous êtes au Canada, de votre permis.', 'Votre dernier diplôme et vos emplois des dix dernières années.', 'Vos résultats de test de langue, si vous en avez.', 'Toute lettre de refus, même ancienne ou venant d\'un autre pays.']))],
  faq=[('Comment savoir si je suis admissible au Canada ?', "Cela dépend de votre âge, de vos études, de votre expérience, de votre niveau de langue et de votre situation familiale. Le questionnaire vous montre par où commencer. La consultation permet ensuite de vérifier les conditions exactes."),
       ('L\'évaluation d\'immigration est-elle gratuite ?', "Le questionnaire est gratuit et sans inscription. La consultation de 30 minutes coûte 50 $, déduits du prix si vous nous confiez votre dossier."),
       ('Ce questionnaire est-il une évaluation officielle ?', "Non. C'est une orientation générale. Seule une analyse complète de votre dossier permet de choisir une voie."),
       ('Mes réponses au questionnaire sont-elles enregistrées ?', "Non. Tout se fait dans votre navigateur. Rien ne part tant que vous n'appuyez pas sur le bouton WhatsApp."),
       ('ATL Canada accompagne-t-il toutes les nationalités ?', "Oui. Nous accompagnons des personnes de tous les pays, y compris celles qui sont déjà au Canada, par exemple pour prolonger un permis de travail."),
       ("Peut-on connaître ses chances d'être accepté au Canada ?", "Personne ne peut garantir une décision. En consultation, nous vous disons franchement quelles voies sont réalistes pour votre profil.")],
  fh='Questions fréquentes', rel=[('/calculateur-entree-express/', 'Calculer mon score'), ('/budget-immigration-canada/', 'Calculer mon budget'), ('/residence-permanente-canada/', 'Résidence permanente')], upd='Dernière mise à jour : 28 décembre 2026.'),
'en': dict(home=('/en/', 'Home'), crumb='Assess my case', title='Free Canada immigration assessment | ATL Canada', desc='Which route to immigrate to Canada? A few questions, one clear answer: the route, what matters in your case and the price. Free, takes one minute.', eb='Free tool · 1 minute',
  wa=('Message us on WhatsApp', 'Hello ATL Canada, I would like to know which route suits me. My project: .'), rdv=('/en/book-consultation/', 'Book a consultation'),
  h1='Assess my case: which route to Canada?', lede='Answer a few questions. You will know where to start, what matters in your case and how much to plan. Nothing is saved.',
  body=[('Which route suits you?', app('en', 'This questionnaire needs JavaScript. You can also call us at +1 514 295 6635.')), ('Your situation, and the page to read', tb(('Your situation', 'Where to start'), [
      ('You speak French well and have a diploma', '/en/express-entry-french/', 'Express Entry for French speakers'), ('You have a diploma and work experience', '/en/express-entry/', 'Express Entry'),
      ('You want to live in Quebec', '/en/immigrate-to-quebec/', 'Immigrating to Quebec'), ('You are interested in a Canadian school', '/en/study-permit/', 'Study permit'),
      ('A Canadian employer wants to hire you', '/en/work-permit/', 'Work permit'), ('Your permit ends soon', '/en/work-permit-renewal/', 'Permit extension'),
      ('Your spouse or child lives abroad', '/en/family-sponsorship/', 'Family sponsorship'), ('Your parents want to visit you', '/en/visitor-visa/', 'Super visa'),
      ('Your application was refused', '/en/refused-application/', 'What to do after a refusal')])),
    ('What happens after the questionnaire?', cal([
      ('Step 1', 'You write to us', 'Send your answers on WhatsApp, with a specific question if you have one.'),
      ('Step 2', 'We discuss your case', f"The consultation lasts 30 minutes and costs {a_('/en/fees/', '$50')}, deducted from the price if you hire us. It takes place remotely, wherever you live."),
      ('Step 3', 'You decide', 'You know the realistic routes, the documents to gather and the price, in writing. Nothing starts without your agreement.')])),
    ('What makes the consultation more useful', ul(['The expiry date of your passport and, if you are in Canada, of your permit.', 'Your latest diploma and your jobs over the last ten years.', 'Your language test results, if you have any.', 'Any refusal letter, even an old one or one from another country.']))],
  faq=[('How do I know if I am eligible for Canada?', 'It depends on your age, education, experience, language level and family situation. The questionnaire shows you where to start. The consultation then checks the exact requirements.'),
       ('Is the immigration assessment free?', 'The questionnaire is free, with no sign-up. The 30-minute consultation costs $50, deducted from the price if you hire us.'),
       ('Is this questionnaire an official assessment?', 'No. It is general guidance. Only a full analysis of your case allows a route to be chosen.'),
       ('Are my questionnaire answers saved?', 'No. Everything happens in your browser. Nothing is sent until you press the WhatsApp button.'),
       ('Does ATL Canada help all nationalities?', 'Yes. We help people from every country, including those already in Canada, for example to extend a work permit.'),
       ('Can I know my chances of being accepted in Canada?', 'Nobody can guarantee a decision. At the consultation, we tell you frankly which routes are realistic for your profile.')],
  fh='Frequently asked questions', rel=[('/en/express-entry-calculator/', 'Calculate my score'), ('/en/budget-calculator/', 'Calculate my budget'), ('/en/permanent-residence/', 'Permanent residence')], upd='Last updated: December 28, 2026.'),
'ar': dict(home=('/ar/', 'الرئيسية'), crumb='قيّم ملفك', title='قيّم ملفك للهجرة إلى كندا مجانًا | ATL Canada', desc='ما الطريق الأنسب للهجرة إلى كندا؟ أسئلة قليلة وجواب واضح: المسار، وما يهم في حالتك، والسعر. مجاني وفي دقيقة.', eb='أداة مجانية · دقيقة واحدة',
  wa=('راسلنا عبر واتساب', 'مرحبا ATL Canada، أود معرفة المسار الذي يناسبني. مشروعي: .'), rdv=('/ar/book-consultation/', 'احجز موعدًا'),
  h1='قيّم ملفك: ما الطريق الأنسب إلى كندا؟', lede='أجب عن أسئلة قليلة. ستعرف من أين تبدأ، وما يهم في حالتك، وكم تجهّز. لا يُحفَظ أي شيء.',
  body=[('أي مسار يناسبك؟', app('ar', 'يحتاج هذا الاستبيان إلى JavaScript. ويمكنك أيضًا الاتصال بنا على +1 514 295 6635.')), ('وضعك والصفحة التي تناسبه', tb(('وضعك', 'من أين تبدأ'), [
      ('تتقن الفرنسية ولديك شهادة', '/ar/express-entry-french/', 'الدخول السريع للناطقين بالفرنسية'), ('لديك شهادة وخبرة مهنية', '/ar/express-entry/', 'الدخول السريع'),
      ('تريد العيش في كيبيك', '/ar/immigrate-to-quebec/', 'الهجرة إلى كيبيك'), ('تهمك مؤسسة تعليمية كندية', '/ar/study-permit-morocco/', 'تصريح الدراسة'),
      ('يريد صاحب عمل كندي توظيفك', '/ar/work-permit/', 'تصريح العمل'), ('ينتهي تصريحك قريبًا', '/ar/work-permit-renewal/', 'التجديد'),
      ('يعيش زوجك أو طفلك خارج كندا', '/ar/family-sponsorship/', 'الكفالة العائلية'), ('يريد والداك زيارتك', '/ar/visitor-visa-super-visa/', 'التأشيرة الفائقة'),
      ('رُفض طلبك', '/ar/refused-application/', 'ماذا تفعل بعد الرفض')])),
    ('ماذا بعد الاستبيان؟', cal([
      ('الخطوة 1', 'تكتب إلينا', 'أرسل إجاباتك عبر واتساب، مع سؤال محدد إن كان لديك.'),
      ('الخطوة 2', 'نتحدث عن حالتك', f"تدوم الاستشارة 30 دقيقة وتكلف {a_('/ar/fees/', '<bdi dir=' + chr(34) + 'ltr' + chr(34) + '>50 $</bdi>')}، تُخصم من السعر إذا كلّفتنا بملفك. وتتم عن بُعد أينما كنت."),
      ('الخطوة 3', 'أنت تقرر', 'تعرف الطرق الواقعية والوثائق المطلوبة والسعر كتابةً. ولا يبدأ أي شيء دون موافقتك.')])),
    ('ما يجعل الاستشارة أكثر فائدة', ul(['تاريخ انتهاء جواز سفرك، وتاريخ انتهاء تصريحك إن كنت في كندا.', 'آخر شهادة حصلت عليها ووظائفك خلال السنوات العشر الأخيرة.', 'نتائج اختبار اللغة إن وُجدت.', 'أي رسالة رفض، حتى لو كانت قديمة أو من بلد آخر.']))],
  faq=[('كيف أعرف إن كنت مؤهلًا للهجرة إلى كندا؟', 'يتوقف ذلك على عمرك ودراستك وخبرتك ومستواك اللغوي ووضعك العائلي. يبيّن لك الاستبيان من أين تبدأ، ثم تتيح الاستشارة التحقق من الشروط الدقيقة.'),
       ('هل تقييم ملف الهجرة مجاني؟', 'الاستبيان مجاني ودون تسجيل. وتكلف الاستشارة لمدة 30 دقيقة <bdi dir="ltr">50 $</bdi>، تُخصم من السعر إذا كلّفتنا بملفك.'),
       ('هل هذا الاستبيان تقييم رسمي؟', 'لا. هو توجيه عام. ووحده التحليل الكامل لملفك يسمح باختيار المسار.'),
       ('هل تُحفظ إجاباتي عن الاستبيان؟', 'لا. كل شيء يتم داخل متصفحك، ولا يُرسل أي شيء قبل أن تضغط على زر واتساب.'),
       ('هل ترافق ATL Canada جميع الجنسيات؟', 'نعم. نرافق أشخاصًا من جميع البلدان، بمن فيهم الموجودون في كندا، مثلًا لتمديد تصريح العمل.'),
       ('هل يمكنني معرفة فرص قبولي في كندا؟', 'لا أحد يستطيع ضمان قرار. وفي الاستشارة نخبرك بصراحة بالمسارات الواقعية لملفك.')],
  fh='أسئلة شائعة', rel=[('/ar/express-entry-calculator/', 'احسب درجتي'), ('/ar/budget-calculator/', 'احسب ميزانيتي'), ('/ar/permanent-residence/', 'الإقامة الدائمة')], upd='آخر تحديث: 28 ديسمبر 2026.')}
if __name__ == '__main__':
    gen(X, {'fr': 'evaluer-mon-dossier/', 'en': 'en/evaluate-my-case/', 'ar': 'ar/evaluate-my-case/'}, '2026-12-28')
    print('eval_page : 3 pages')
