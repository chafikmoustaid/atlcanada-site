#!/usr/bin/env python3
"""Pages « Prendre rendez-vous » (FR/EN/AR) : repères au-dessus du formulaire, déroulement, à préparer, titre et FAQ. Idempotent. Lancé après eval_page.py.
Prix de la consultation : page Honoraires (50 $, 30 min, déduits)."""
import re, json, html, os
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
if not re.search(r'Consultation initiale \(30 min\), déduite.*?50[\s\u00a0]*\$', open(R + 'honoraires/index.html', encoding='utf-8').read(), re.S): raise SystemExit('rdv_page.py : prix de la consultation changé')
sec = lambda alt, t, b: f'<section class="sp{" alt" if alt else ""}"><div class="wrap"><h2>{t}</h2>\n{b}\n</div></section>\n'
a_ = lambda u, t: f'<a href="{u}" style="text-decoration:underline">{t}</a>'
cal = lambda it: '<ol class="cal-t">' + ''.join(f'<li><strong>{a}</strong><div><h3>{b}</h3><p>{c}</p></div></li>' for a, b, c in it) + '</ol>'
ul = lambda it: '<div class="prose"><ul>' + ''.join(f'<li>{x}</li>' for x in it) + '</ul></div>'
X = {
'fr': dict(d='rendez-vous/', t='Consultation en immigration Canada : 50 $ | ATL Canada', ds="Réservez une consultation de 30 minutes avec un consultant réglementé en immigration : 50 $, déduits si vous nous confiez votre dossier. Partout dans le monde.",
  h1='Prendre rendez-vous', lede="Parlez de votre projet avec un consultant réglementé, où que vous viviez. Choisissez un jour, nous fixons l'heure avec vous.",
  up=('23 novembre 2026', '28 décembre 2026'), facts=[('30 minutes', 'avec un consultant réglementé'), ('50 $, taxes en sus', 'déduits si vous nous confiez le dossier'), ('Partout dans le monde', 'téléphone, WhatsApp ou Teams')],
  body=[('Comment se déroule la consultation ?', cal([
      ('Avant', 'Nous confirmons l\'heure', "L'heure tient compte de votre pays. Vous recevez aussi la façon de nous joindre et de payer. Votre demande seule n'est pas encore un rendez-vous."),
      ('Pendant', 'Nous étudions votre situation', "Vous expliquez votre projet et posez vos questions. Nous vérifions les règles en vigueur et comparons les voies possibles pour vous."),
      ('À la fin', 'Vous savez quoi faire', "Vous repartez avec les voies réalistes, les points faibles à corriger et les documents à réunir."),
      ('Ensuite', 'Vous décidez, sans pression', f"Si vous voulez continuer avec nous, vous recevez un prix par écrit. Les {a_('/honoraires/', 'prix de départ')} sont affichés sur le site."),])),
    ('Quoi préparer', ul(['Votre passeport et, si vous êtes au Canada, votre permis avec sa date de fin.', 'Vos diplômes et la liste de vos emplois des dix dernières années.', 'Vos résultats de test de langue, si vous en avez.', 'Toute lettre de refus, du Canada ou d\'un autre pays.', 'Vos questions, écrites à l\'avance.'])
      + '<p class="note">N\'envoyez pas de document par le formulaire. Nous vous dirons lesquels sont utiles et comment les transmettre.</p>')],
  faq=[('Combien coûte une consultation en immigration ?', "Chez ATL Canada, la consultation de 30 minutes coûte 50 $, taxes en sus. Ce montant est déduit du prix si vous nous confiez votre dossier."),
       ('Comment payer la consultation ?', "Au Maroc, par virement instantané. Au Canada, par virement Interac. Dans un autre pays, nous choisissons avec vous le moyen le plus simple avant le rendez-vous."),
       ('En quelles langues se fait la consultation ?', "En français, en anglais ou en arabe, à votre choix.")]),
'en': dict(d='en/book-consultation/', t='Canada immigration consultation: $50 | ATL Canada', ds='Book a 30-minute consultation with a regulated Canadian immigration consultant: $50, deducted if you hire us. Remote, from any country.',
  h1='Book a consultation', lede='Discuss your plans with a regulated consultant, wherever you live. Choose a day and we will set the time with you.',
  up=('November 24, 2026', 'December 28, 2026'), facts=[('30 minutes', 'with a regulated consultant'), ('$50, plus taxes', 'deducted if you hire us'), ('Anywhere in the world', 'phone, WhatsApp or Teams')],
  body=[('How does the consultation work?', cal([
      ('Before', 'We confirm the time', 'The time takes your country into account. You also receive how to reach us and how to pay. Your request alone is not an appointment yet.'),
      ('During', 'We study your situation', 'You explain your plans and ask your questions. We check the rules in force and compare the routes open to you.'),
      ('At the end', 'You know what to do', 'You leave with the realistic routes, the weak points to fix and the documents to gather.'),
      ('Afterwards', 'You decide, with no pressure', f"If you want to continue with us, you receive a price in writing. Our {a_('/en/fees/', 'starting prices')} are shown on the site."),])),
    ('What to prepare', ul(['Your passport and, if you are in Canada, your permit with its end date.', 'Your diplomas and a list of your jobs over the last ten years.', 'Your language test results, if you have any.', 'Any refusal letter, from Canada or another country.', 'Your questions, written down in advance.'])
      + '<p class="note">Do not send documents through the form. We will tell you which ones are useful and how to share them.</p>')],
  faq=[('How much does an immigration consultation cost?', 'At ATL Canada, the 30-minute consultation costs $50, plus taxes. This amount is deducted from the price if you hire us.'),
       ('How do I pay for the consultation?', 'In Canada, by Interac e-Transfer. In Morocco, by instant bank transfer. In another country, we choose the simplest method with you before the appointment.'),
       ('Which languages do you offer?', 'English, French or Arabic, as you prefer.')]),
'ar': dict(d='ar/book-consultation/', t='استشارة الهجرة إلى كندا مع مستشار مرخَّص | ATL Canada', ds='احجز استشارة لمدة 30 دقيقة مع مستشار هجرة كندي مرخَّص، تُخصم تكلفتها إذا كلّفتنا بملفك. عن بُعد من أي بلد.',
  h1='احجز موعدًا', lede='تحدّث عن مشروعك مع مستشار مرخَّص أينما كنت. اختر اليوم المناسب، ونحدد معك الوقت.',
  up=('23 نوفمبر 2026', '28 ديسمبر 2026'), facts=[('30 دقيقة', 'مع مستشار مرخَّص'), ('<bdi dir="ltr">50 $</bdi> دون احتساب الضرائب', 'تُخصم إذا كلّفتنا بملفك'), ('من أي بلد في العالم', 'هاتف أو واتساب أو Teams')],
  body=[('كيف تتم الاستشارة؟', cal([
      ('قبل', 'نؤكد الوقت', 'نراعي توقيت بلدك. وتتلقى أيضًا طريقة التواصل معنا وطريقة الدفع. الطلب وحده ليس موعدًا مؤكدًا بعد.'),
      ('أثناء', 'ندرس وضعك', 'تشرح مشروعك وتطرح أسئلتك. نتحقق من القواعد المعمول بها ونقارن الطرق المتاحة لك.'),
      ('في النهاية', 'تعرف ما عليك فعله', 'تخرج بالطرق الواقعية ونقاط الضعف التي يجب تصحيحها والوثائق المطلوبة.'),
      ('بعد ذلك', 'تقرر دون ضغط', f"إذا أردت المتابعة معنا، تتلقى السعر كتابةً. وتجد {a_('/ar/fees/', 'الأسعار الابتدائية')} على الموقع."),])),
    ('ماذا تجهّز؟', ul(['جواز سفرك، وتصريحك مع تاريخ انتهائه إن كنت في كندا.', 'شهاداتك وقائمة وظائفك خلال السنوات العشر الأخيرة.', 'نتائج اختبار اللغة إن وُجدت.', 'أي رسالة رفض من كندا أو من بلد آخر.', 'أسئلتك مكتوبة مسبقًا.'])
      + '<p class="note">لا ترسل أي وثيقة عبر النموذج. سنخبرك بالوثائق المفيدة وبطريقة إرسالها.</p>')],
  faq=[('كم تكلف استشارة الهجرة؟', 'في ATL Canada، تكلف الاستشارة لمدة 30 دقيقة <bdi dir="ltr">50 $</bdi> دون احتساب الضرائب. ويُخصم هذا المبلغ من السعر إذا كلّفتنا بملفك.'),
       ('كيف أدفع ثمن الاستشارة؟', 'في المغرب، بتحويل بنكي فوري. وفي كندا، بتحويل Interac. وفي بلد آخر، نختار معك أسهل طريقة قبل الموعد.'),
       ('بأي لغة تتم الاستشارة؟', 'بالعربية أو الفرنسية أو الإنجليزية، حسب اختيارك.')])}
c = 0
for l, x in X.items():
    p = R + x['d'] + 'index.html'; s = o = open(p, encoding='utf-8').read()
    s = re.sub(r'<!-- RDX -->.*?<!-- /RDX -->\n?', '', s, flags=re.S); s = re.sub(r'<!-- RDQ -->.*?<!-- /RDQ -->', '', s, flags=re.S)
    s = re.sub(r'<section class="sp alt"><div class="wrap"><h2>(?!<)(?:Comment\s+se\s+déroule\s+la\s+consultation|How\s+does\s+the\s+consultation\s+work|كيف\s+تتم\s+الاستشارة).*?</section>\n?', '', s, count=1, flags=re.S)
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
    s = re.sub(r'<!-- RDF -->.*?<!-- /RDF -->', '', s, flags=re.S)
    s = s.replace('<div id="rdv-app"', '<!-- RDF --><ul class="rdv-facts">' + ''.join(f'<li><strong>{a}</strong>{b}</li>' for a, b in x['facts']) + '</ul><!-- /RDF --><div id="rdv-app"', 1)
    k = s.index('</section>', s.index('id="rdv-app"')) + len('</section>'); k += s[k:k + 1] == '\n'
    s = s[:k] + '<!-- RDX -->' + ''.join(sec((i + 1) % 2, t, b) for i, (t, b) in enumerate(x['body'])) + '<!-- /RDX -->\n' + s[k:]
    s = s.replace('<details class="faq-item" open>', '<details class="faq-item">')
    s = s.replace('<div class="faq-list">', '<div class="faq-list"><!-- RDQ -->' + ''.join(f'<details class="faq-item"{" open" if q == 0 else ""}><summary>{a}</summary><p>{b}</p></details>' for q, (a, b) in enumerate(x['faq'])) + '<!-- /RDQ -->', 1).replace(*x['up'])
    if s != o: open(p, 'w', encoding='utf-8').write(s); c += 1
print('rdv_page :', c, 'fichiers')
