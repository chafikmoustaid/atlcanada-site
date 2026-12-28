#!/usr/bin/env python3
"""Pages de prix : questions-réponses chiffrées (page + données FAQPage) et liens vers les outils gratuits, en FR/EN/AR.
Les montants sont lus dans les tableaux des pages Honoraires et Frais officiels : si un tableau change, les réponses suivent. Idempotent.
Lancé par postprocess.sh, après price_cta.py et avant les scripts de typographie."""
import re, os, json, html
from price_pages import extra_faq
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
rd = lambda p: open(R + p + 'index.html', encoding='utf-8').read()
SL = {'fr': ('honoraires/', 'frais-officiels-immigration-canada/', 'budget-immigration-canada/', 'cout-visa-visiteur-canada/', 'cout-permis-etudes-canada/'),
      'en': ('en/fees/', 'en/official-fees/', 'en/budget-calculator/', 'en/visitor-visa-cost/', 'en/study-permit-cost/'),
      'ar': ('ar/fees/', 'ar/official-fees/', 'ar/budget-calculator/', 'ar/visitor-visa-cost/', 'ar/study-permit-cost/')}
TOOLS = {'fr': ('Et votre dossier ?', [('/evaluer-mon-dossier/', 'Évaluer mon dossier', '5 questions pour savoir quelle voie regarder en premier.'),
                                      ('/calculateur-entree-express/', 'Calculer mon score Entrée express', "Une estimation gratuite, avec la grille d'IRCC en vigueur."),
                                      ('/budget-immigration-canada/', 'Calculer mon budget', 'Honoraires et frais du gouvernement réunis.')]),
         'en': ('What about your case?', [('/en/evaluate-my-case/', 'Assess my case', '5 questions to see which route to look at first.'),
                                         ('/en/express-entry-calculator/', 'Calculate my Express Entry score', 'A free estimate with the current IRCC grid.'),
                                         ('/en/budget-calculator/', 'Calculate my budget', 'Our fees and government fees together.')]),
         'ar': ('ماذا عن ملفك؟', [('/ar/evaluate-my-case/', 'قيّم ملفك', '5 أسئلة لمعرفة المسار الأنسب للبدء به.'),
                                  ('/ar/express-entry-calculator/', 'احسب درجتك في الدخول السريع', 'تقدير مجاني وفق جدول IRCC المعمول به.'),
                                  ('/ar/budget-calculator/', 'احسب ميزانيتك', 'أتعابنا والرسوم الحكومية معًا.')])}
def table(p): return [html.unescape(re.sub('<.*?>', '', x)) for x in re.findall(r'<tr><td>.*?</td><td class="num">(.*?)</td>', rd(p), re.S)]
def val(x): return float(re.sub(r'[^\d.]', '', x.replace(',', '.') if x.rstrip().endswith('$') else x))
def money(v, l):
    n = f'{int(v):,}'
    return '$' + n if l == 'en' else n.replace(',', '\u00a0') + '\u00a0$'
def faq(l):
    H, G = [[money(val(x), l) if val(x) == int(val(x)) else x for x in table(p)] for p in SL[l][:2]]
    h, g = table(SL[l][0]), table(SL[l][1]); add = lambda *a: money(sum(val(x) for x in a), l)
    if len(h) != 13 or len(g) != 28: raise SystemExit(f'price_faq.py : un tableau de prix a changé ({l}) ; revoir les numéros de lignes')
    st, vi, pr = add(h[1], g[5], g[10]), add(h[4], g[0], g[10]), add(g[12], g[10])
    gs, gv = add(g[5], g[10]), add(g[0], g[10])
    if l == 'fr':
        return [('Combien coûte un consultant en immigration au Canada ?', f"Chez ATL Canada, les honoraires commencent à {H[4]} pour un visa de visiteur, {H[1]} pour un permis d'études, {H[6]} pour Entrée express et {H[8]} pour le parrainage d'un conjoint. La consultation initiale de 30 minutes coûte {H[0]}, déduits si vous retenez nos services. Les taxes et les frais du gouvernement s'ajoutent."),
                ("Combien coûte au total une demande de permis d'études ?", f"À partir de {st} avant taxes : {H[1]} d'honoraires, {G[5]} de frais de permis et {G[10]} de biométrie. Les traductions, l'examen médical et, pour le Québec, le CAQ s'ajoutent selon votre dossier."),
                ('Combien coûte au total une demande de visa de visiteur ?', f"À partir de {vi} avant taxes pour une personne : {H[4]} d'honoraires, {G[0]} de frais de visa et {G[10]} de biométrie."),
                ("Est-il obligatoire de passer par un consultant ?", "Non. Vous pouvez présenter votre demande vous-même, et passer par un consultant ne donne pas de traitement prioritaire. Mais si vous payez quelqu'un pour vous conseiller ou vous représenter, cette personne doit être autorisée : par exemple un consultant membre du CCIC, un avocat ou un notaire du Québec."),
                ("Travaillez-vous avec des clients à l'étranger ?", "Oui, partout dans le monde. La consultation et le suivi se font à distance, par téléphone, WhatsApp ou Teams, en français, en anglais ou en arabe.")], \
               [("Combien coûte un visa de visiteur pour le Canada ?", f"{gv} en frais du gouvernement pour une personne : {G[0]} pour le visa et {G[10]} pour la biométrie, si elle est exigée."),
                ("Combien coûte un permis d'études canadien ?", f"{gs} en frais du gouvernement : {G[5]} pour le permis et {G[10]} pour la biométrie, si elle est exigée."),
                ("Combien coûte la résidence permanente par Entrée express ?", f"{G[12]} pour le demandeur principal : {G[13]} de traitement et {G[18]} de droit de résidence permanente. Avec la biométrie, le total est de {pr}. Il faut ajouter {G[16]} pour un conjoint et {G[17]} par enfant à charge."),
                ('Les frais sont-ils remboursés si la demande est refusée ?', f"En général, non : les frais de traitement ne sont plus remboursés une fois le traitement commencé. Le droit de résidence permanente ({G[18]}) est remboursé si la demande est refusée ou retirée.")]
    if l == 'en':
        return [('How much does an immigration consultant cost in Canada?', f"At ATL Canada, fees start at {H[4]} for a visitor visa, {H[1]} for a study permit, {H[6]} for Express Entry and {H[8]} for sponsoring a spouse. The 30-minute initial consultation costs {H[0]}, deducted if you hire us. Taxes and government fees are extra."),
                ('What is the total cost of a study permit application?', f"From {st} before taxes: {H[1]} for our fees, {G[5]} for the permit and {G[10]} for biometrics. Translations, a medical exam and, for Quebec, the CAQ are added depending on your case."),
                ('What is the total cost of a visitor visa application?', f"From {vi} before taxes for one person: {H[4]} for our fees, {G[0]} for the visa and {G[10]} for biometrics."),
                ('Do I have to use a consultant?', "No. You can apply yourself, and using a consultant does not give your application priority. But if you pay someone to advise or represent you, that person must be authorized: for example a consultant who is a member of the CICC, a lawyer or a Quebec notary."),
                ('Do you work with clients abroad?', "Yes, all over the world. The consultation and follow-up are done remotely, by phone, WhatsApp or Teams, in French, English or Arabic.")], \
               [('How much does a Canadian visitor visa cost?', f"{gv} in government fees for one person: {G[0]} for the visa and {G[10]} for biometrics, if required."),
                ('How much does a Canadian study permit cost?', f"{gs} in government fees: {G[5]} for the permit and {G[10]} for biometrics, if required."),
                ('How much does permanent residence through Express Entry cost?', f"{G[12]} for the principal applicant: {G[13]} for processing and {G[18]} for the right of permanent residence fee. With biometrics, the total is {pr}. Add {G[16]} for a spouse and {G[17]} per dependent child."),
                ('Are the fees refunded if the application is refused?', f"Generally, no: processing fees are not refunded once processing has started. The right of permanent residence fee ({G[18]}) is refunded if the application is refused or withdrawn.")]
    return [('كم تكلفة مستشار الهجرة إلى كندا؟', f"تبدأ أتعاب ATL Canada من {H[4]} لتأشيرة الزيارة، و{H[1]} لتصريح الدراسة، و{H[6]} للدخول السريع، و{H[8]} لكفالة الزوج أو الزوجة. وتكلفة الاستشارة الأولية (30 دقيقة) {H[0]}، تُخصم من السعر إن اعتمدتم خدماتنا. وتُضاف الضرائب والرسوم الحكومية."),
            ('كم التكلفة الإجمالية لطلب تصريح الدراسة؟', f"ابتداءً من {st} قبل الضرائب: {H[1]} لأتعابنا، و{G[5]} لرسوم التصريح، و{G[10]} للبيانات البيومترية. وتُضاف حسب الملف تكاليف الترجمة والفحص الطبي، وشهادة CAQ لمن يدرس في كيبيك."),
            ('كم التكلفة الإجمالية لطلب تأشيرة الزيارة؟', f"ابتداءً من {vi} قبل الضرائب لشخص واحد: {H[4]} لأتعابنا، و{G[0]} لرسوم التأشيرة، و{G[10]} للبيانات البيومترية."),
            ('هل الاستعانة بمستشار إلزامية؟', "لا. يمكنك تقديم طلبك بنفسك، والاستعانة بمستشار لا تمنح طلبك أولوية في المعالجة. لكن إذا دفعت لشخص مقابل المشورة أو التمثيل، فيجب أن يكون مرخَّصًا له: مثل مستشار عضو في CCIC، أو محامٍ، أو موثّق في كيبيك."),
            ('هل تعملون مع زبناء خارج كندا؟', "نعم، من كل أنحاء العالم. تتم الاستشارة والمتابعة عن بُعد، عبر الهاتف أو واتساب أو Teams، بالفرنسية أو الإنجليزية أو العربية.")], \
           [('كم تكلفة تأشيرة الزيارة إلى كندا؟', f"{gv} رسومًا حكومية لشخص واحد: {G[0]} للتأشيرة و{G[10]} للبيانات البيومترية إذا كانت مطلوبة."),
            ('كم تكلفة تصريح الدراسة في كندا؟', f"{gs} رسومًا حكومية: {G[5]} للتصريح و{G[10]} للبيانات البيومترية إذا كانت مطلوبة."),
            ('كم تكلفة الإقامة الدائمة عبر الدخول السريع؟', f"{G[12]} لمقدّم الطلب الرئيسي: {G[13]} للمعالجة و{G[18]} لرسم حق الإقامة الدائمة. ومع البيانات البيومترية يصبح المجموع {pr}. ويُضاف {G[16]} للزوج أو الزوجة و{G[17]} لكل طفل معال."),
            ('هل تُسترد الرسوم إذا رُفض الطلب؟', f"عمومًا لا: لا تُسترد رسوم المعالجة بعد بدء معالجة الطلب. أما رسم حق الإقامة الدائمة ({G[18]}) فيُسترد إذا رُفض الطلب أو سُحب.")]
norm = lambda t: re.sub(r'[\s\u00a0\u202f\u2066-\u2069]+', ' ', t).strip()
def put(s, qa):
    s = re.sub(r'<!-- PFAQ -->.*?<!-- /PFAQ -->', '', s, flags=re.S)
    i = s.index('<div class="faq-list">') + len('<div class="faq-list">'); j = s.index('</section>', i)
    blk = '<!-- PFAQ -->' + ''.join(f'<details class="faq-item"{" open" if k == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for k, (q, a) in enumerate(qa)) + '<!-- /PFAQ -->'
    s = s[:i] + blk + s[i:j].replace('<details class="faq-item" open>', '<details class="faq-item">') + s[j:]
    names = {norm(q) for q, _ in qa}
    def ld(m):
        if 'FAQPage' not in m.group(2): return m.group(0)
        d = json.loads(m.group(2))
        for n in d.get('@graph', [d]):
            if n.get('@type') == 'FAQPage':
                n['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qa] + [x for x in n['mainEntity'] if norm(x['name']) not in names]
        return m.group(1) + json.dumps(d, ensure_ascii=False) + m.group(3)
    return re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', ld, s, flags=re.S)
n = 0
for l, sl in SL.items():
    F = faq(l)
    for k, p in enumerate(sl):
        s = o = rd(p)
        qa = (F[k] if k < 2 else []) + extra_faq.get(p, [])
        if qa: s = put(s, qa)
        s = re.sub(r'<!-- PTOOLS -->.*?<!-- /PTOOLS -->\n', '', s, flags=re.S)
        t, L = TOOLS[l]
        sec = (f'<!-- PTOOLS --><section class="ptools"><div class="wrap"><h2>{t}</h2><div class="pt-grid">'
               + ''.join(f'<a href="{u}"><strong>{a}</strong><span>{b}</span><i aria-hidden="true">{"←" if l == "ar" else "→"}</i></a>' for u, a, b in L if u.strip('/') != p.strip('/')) + '</div></div></section><!-- /PTOOLS -->\n')
        i = s.index('id="faq"'); i = s.rindex('<section', 0, i)
        s = s[:i] + sec + s[i:]
        if s != o: open(R + p + 'index.html', 'w', encoding='utf-8').write(s); n += 1
print('price_faq :', n, 'pages')
