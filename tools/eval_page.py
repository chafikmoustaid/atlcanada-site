#!/usr/bin/env python3
"""Pages « Évaluer mon dossier » (FR/EN/AR) : contenu sous le questionnaire (tableau des voies, étapes suivantes, à préparer), titre et FAQ. Idempotent. Lancé après budget_page.py.
Prix de la consultation : page Honoraires (50 $, 30 min, déduits)."""
import re, json, html, os
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
if not re.search(r'Consultation initiale \(30 min\), déduite.*?50[\s\u00a0]*\$', open(R + 'honoraires/index.html', encoding='utf-8').read(), re.S): raise SystemExit('eval_page.py : prix de la consultation changé')
sec = lambda alt, t, b: f'<section class="sp{" alt" if alt else ""}"><div class="wrap"><h2>{t}</h2>\n{b}\n</div></section>\n'
a_ = lambda u, t: f'<a href="{u}" style="text-decoration:underline">{t}</a>'
tb = lambda th, rows: '<div class="tbl-wrap"><table class="tbl" style="min-width:0"><thead><tr>' + ''.join(f'<th>{x}</th>' for x in th) + '</tr></thead><tbody>' + ''.join(f'<tr><td>{x}</td><td>{a_(u, y)}</td></tr>' for x, u, y in rows) + '</tbody></table></div>'
cal = lambda it: '<ol class="cal-t">' + ''.join(f'<li><strong>{a}</strong><div><h3>{b}</h3><p>{c}</p></div></li>' for a, b, c in it) + '</ol>'
ul = lambda it: '<div class="prose"><ul>' + ''.join(f'<li>{x}</li>' for x in it) + '</ul></div>'
X = {
'fr': dict(d='evaluer-mon-dossier/', t='Évaluer mon dossier d’immigration gratuitement | ATL Canada'.replace('’', "'"), ds='Quelle voie pour immigrer au Canada ? Répondez à 5 questions au plus : études, travail, résidence permanente, Québec ou famille. Gratuit, en une minute.',
  h1='Évaluer mon dossier : quelle voie pour le Canada ?', lede="Répondez à cinq questions au plus. Vous saurez par où commencer et ce qui compte dans votre cas. Vos réponses restent sur votre appareil.",
  up=('23 novembre 2026', '28 décembre 2026'),
  body=[('Votre situation, et la page à lire', tb(('Votre situation', 'Par où commencer'), [
      ('Vous parlez bien français et vous avez un diplôme', '/entree-express-francophone-maroc/', 'Entrée express francophone'), ('Vous avez un diplôme et de l\'expérience', '/entree-express-canada/', 'Entrée express'),
      ('Vous voulez vivre au Québec', '/immigration-quebec-canada/', 'Immigrer au Québec'), ('Une école canadienne vous intéresse', '/permis-etudes-canada-maroc/', "Permis d'études"),
      ('Un employeur canadien veut vous engager', '/permis-de-travail-canada/', 'Permis de travail'), ('Votre permis se termine bientôt', '/renouvellement-permis-travail-canada/', 'Prolongation'),
      ('Votre conjoint ou votre enfant vit à l\'étranger', '/parrainage-familial-canada/', 'Parrainage familial'), ('Vos parents veulent venir vous voir', '/visa-visiteur-super-visa-canada/', 'Super visa'),
      ('Votre demande a été refusée', '/demande-refusee-immigration-canada/', 'Que faire après un refus')])),
    ('Et après le questionnaire ?', cal([
      ('Étape 1', 'Vous nous écrivez', 'Envoyez vos réponses sur WhatsApp, avec une question précise si vous en avez une.'),
      ('Étape 2', 'Nous parlons de votre cas', f"La consultation dure 30 minutes et coûte {a_('/honoraires/', '50 $')}, déduits du prix si vous nous confiez le dossier. Elle se fait à distance ou au bureau, sur rendez-vous."),
      ('Étape 3', 'Vous décidez', 'Vous connaissez les voies réalistes, les documents à réunir et le prix, par écrit. Rien ne commence sans votre accord.')])),
    ('Ce qui rend la consultation plus utile', ul(['La date de fin de votre passeport et, si vous êtes au Canada, de votre permis.', 'Votre dernier diplôme et vos emplois des dix dernières années.', 'Vos résultats de test de langue, si vous en avez.', 'Toute lettre de refus, même ancienne ou venant d\'un autre pays.']))],
  faq=[('Comment savoir si je suis admissible au Canada ?', "Cela dépend de votre âge, de vos études, de votre expérience, de votre niveau de langue et de votre situation familiale. Le questionnaire vous montre par où commencer. La consultation permet ensuite de vérifier les conditions exactes."),
       ('L\'évaluation est-elle gratuite ?', "Le questionnaire est gratuit et sans inscription. La consultation de 30 minutes coûte 50 $, déduits du prix si vous nous confiez votre dossier.")]),
'en': dict(d='en/evaluate-my-case/', t='Free Canada immigration assessment | ATL Canada', ds='Which route to immigrate to Canada? Answer up to 5 questions: study, work, permanent residence, Quebec or family. Free, takes one minute.',
  h1='Assess my case: which route to Canada?', lede='Answer up to five questions. You will know where to start and what matters in your case. Your answers stay on your device.',
  up=('November 23, 2026', 'December 28, 2026'),
  body=[('Your situation, and the page to read', tb(('Your situation', 'Where to start'), [
      ('You speak French well and have a diploma', '/en/express-entry-french/', 'Express Entry for French speakers'), ('You have a diploma and work experience', '/en/express-entry/', 'Express Entry'),
      ('You want to live in Quebec', '/en/immigrate-to-quebec/', 'Immigrating to Quebec'), ('You are interested in a Canadian school', '/en/study-permit/', 'Study permit'),
      ('A Canadian employer wants to hire you', '/en/work-permit/', 'Work permit'), ('Your permit ends soon', '/en/work-permit-renewal/', 'Permit extension'),
      ('Your spouse or child lives abroad', '/en/family-sponsorship/', 'Family sponsorship'), ('Your parents want to visit you', '/en/visitor-visa/', 'Super visa'),
      ('Your application was refused', '/en/refused-application/', 'What to do after a refusal')])),
    ('What happens after the questionnaire?', cal([
      ('Step 1', 'You write to us', 'Send your answers on WhatsApp, with a specific question if you have one.'),
      ('Step 2', 'We discuss your case', f"The consultation lasts 30 minutes and costs {a_('/en/fees/', '$50')}, deducted from the price if you hire us. It takes place remotely or at the office, by appointment."),
      ('Step 3', 'You decide', 'You know the realistic routes, the documents to gather and the price, in writing. Nothing starts without your agreement.')])),
    ('What makes the consultation more useful', ul(['The expiry date of your passport and, if you are in Canada, of your permit.', 'Your latest diploma and your jobs over the last ten years.', 'Your language test results, if you have any.', 'Any refusal letter, even an old one or one from another country.']))],
  faq=[('How do I know if I am eligible for Canada?', 'It depends on your age, education, experience, language level and family situation. The questionnaire shows you where to start. The consultation then checks the exact requirements.'),
       ('Is the assessment free?', 'The questionnaire is free, with no sign-up. The 30-minute consultation costs $50, deducted from the price if you hire us.')]),
'ar': dict(d='ar/evaluate-my-case/', t='قيّم ملفك للهجرة إلى كندا مجانًا | ATL Canada', ds='ما الطريق الأنسب للهجرة إلى كندا؟ أجب عن 5 أسئلة على الأكثر: الدراسة أو العمل أو الإقامة الدائمة أو كيبيك أو العائلة. مجاني وفي دقيقة.',
  h1='قيّم ملفك: ما الطريق الأنسب إلى كندا؟', lede='أجب عن خمسة أسئلة على الأكثر. ستعرف من أين تبدأ وما يهم في حالتك. تبقى إجاباتك على جهازك.',
  up=('23 نوفمبر 2026', '28 ديسمبر 2026'),
  body=[('وضعك والصفحة التي تناسبه', tb(('وضعك', 'من أين تبدأ'), [
      ('تتقن الفرنسية ولديك شهادة', '/ar/express-entry-french/', 'الدخول السريع للناطقين بالفرنسية'), ('لديك شهادة وخبرة مهنية', '/ar/express-entry/', 'الدخول السريع'),
      ('تريد العيش في كيبيك', '/ar/immigrate-to-quebec/', 'الهجرة إلى كيبيك'), ('تهمك مؤسسة تعليمية كندية', '/ar/study-permit-morocco/', 'تصريح الدراسة'),
      ('يريد صاحب عمل كندي توظيفك', '/ar/work-permit/', 'تصريح العمل'), ('ينتهي تصريحك قريبًا', '/ar/work-permit-renewal/', 'التجديد'),
      ('يعيش زوجك أو طفلك خارج كندا', '/ar/family-sponsorship/', 'الكفالة العائلية'), ('يريد والداك زيارتك', '/ar/visitor-visa-super-visa/', 'التأشيرة الممتازة'),
      ('رُفض طلبك', '/ar/refused-application/', 'ماذا تفعل بعد الرفض')])),
    ('ماذا بعد الاستبيان؟', cal([
      ('الخطوة 1', 'تكتب إلينا', 'أرسل إجاباتك عبر واتساب، مع سؤال محدد إن كان لديك.'),
      ('الخطوة 2', 'نتحدث عن حالتك', f"تدوم الاستشارة 30 دقيقة وتكلف {a_('/ar/fees/', '<bdi dir=' + chr(34) + 'ltr' + chr(34) + '>50 $</bdi>')}، تُخصم من السعر إذا كلّفتنا بملفك. وتتم عن بُعد أو في المكتب بموعد مسبق."),
      ('الخطوة 3', 'أنت تقرر', 'تعرف الطرق الواقعية والوثائق المطلوبة والسعر كتابةً. ولا يبدأ أي شيء دون موافقتك.')])),
    ('ما يجعل الاستشارة أكثر فائدة', ul(['تاريخ انتهاء جواز سفرك، وتاريخ انتهاء تصريحك إن كنت في كندا.', 'آخر شهادة حصلت عليها ووظائفك خلال السنوات العشر الأخيرة.', 'نتائج اختبار اللغة إن وُجدت.', 'أي رسالة رفض، حتى لو كانت قديمة أو من بلد آخر.']))],
  faq=[('كيف أعرف إن كنت مؤهلًا للهجرة إلى كندا؟', 'يتوقف ذلك على عمرك ودراستك وخبرتك ومستواك اللغوي ووضعك العائلي. يبيّن لك الاستبيان من أين تبدأ، ثم تتيح الاستشارة التحقق من الشروط الدقيقة.'),
       ('هل التقييم مجاني؟', 'الاستبيان مجاني ودون تسجيل. وتكلف الاستشارة لمدة 30 دقيقة <bdi dir="ltr">50 $</bdi>، تُخصم من السعر إذا كلّفتنا بملفك.')])}
c = 0
for l, x in X.items():
    p = R + x['d'] + 'index.html'; s = o = open(p, encoding='utf-8').read()
    s = re.sub(r'<!-- EVX -->.*?<!-- /EVX -->\n?', '', s, flags=re.S); s = re.sub(r'<!-- EVQ -->.*?<!-- /EVQ -->', '', s, flags=re.S)
    s = re.sub(r'<section class="sp alt"><div class="wrap"><h2>(?:Pourquoi\s+une\s+consultation|Why\s+a\s+consultation|لماذا\s+الاستشارة\s+بعد).*?</section>\n?', '', s, count=1, flags=re.S)
    ot = re.search(r'<title>(.*?)</title>', s)[1]; od = re.search(r'<meta name="description" content="(.*?)"', s)[1]
    for a, b in ((ot, x['t']), (od, x['ds'])): s = s.replace(f'content="{a}"', f'content="{html.escape(b)}"').replace(f'<title>{a}</title>', f'<title>{html.escape(b)}</title>')
    s = re.sub(r'<h1>.*?</h1>', f"<h1>{x['h1']}</h1>", s, count=1); s = re.sub(r'<p class="lede">.*?</p>', f'<p class="lede">{x["lede"]}</p>', s, count=1)
    def ld(m):
        try: j = json.loads(m[1])
        except ValueError: return m[0]
        for n in j.get('@graph', [j]):
            if n.get('@type') == 'WebPage' and x['d'] in n.get('url', ''): n.update(dateModified='2026-12-28', description=x['ds'], name=x['t'])
            if n.get('@type') == 'FAQPage':
                qs = [q for q, _ in x['faq']]; n['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a)}} for q, a in x['faq']] + [e for e in n['mainEntity'] if e['name'] not in qs]
        return 'ld+json">' + json.dumps(j, ensure_ascii=False) + '</script>'
    s = re.sub(r'ld\+json">(.*?)</script>', ld, s, flags=re.S)
    k = s.index('</section>', s.index('id="eval-app"')) + len('</section>'); k += s[k:k + 1] == '\n'
    s = s[:k] + '<!-- EVX -->' + ''.join(sec((i + 1) % 2, t, b) for i, (t, b) in enumerate(x['body'])) + '<!-- /EVX -->\n' + s[k:]
    s = s.replace('<details class="faq-item" open>', '<details class="faq-item">')
    s = s.replace('<div class="faq-list">', '<div class="faq-list"><!-- EVQ -->' + ''.join(f'<details class="faq-item"{" open" if q == 0 else ""}><summary>{a}</summary><p>{b}</p></details>' for q, (a, b) in enumerate(x['faq'])) + '<!-- /EVQ -->', 1).replace(*x['up'])
    if s != o: open(p, 'w', encoding='utf-8').write(s); c += 1
print('eval_page :', c, 'fichiers')
