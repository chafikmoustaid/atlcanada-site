#!/usr/bin/env python3
"""« Questions sur l'immigration au Canada » (FR/EN/AR) : rassemble les questions-réponses déjà publiées sur les pages de service (données FAQPage), par thème, avec recherche.
Rien à écrire ici : pour changer une réponse, changer sa page. Lancé après tous les scripts qui modifient une FAQ. Gabarit : build_study.gen. Idempotent."""
import re, json, html, difflib
from build_study import R, gen, llms, SITE
SRC_ = {'fr': 'questions-immigration-canada/', 'en': 'en/canada-immigration-questions/', 'ar': 'ar/canada-immigration-questions/'}
C = [  # clé, titres, pages françaises (les autres langues sont trouvées par hreflang)
 ('commencer', ('Par où commencer', 'Where to start', 'من أين تبدأ'), 'residence-permanente-canada loterie-immigration-canada evaluer-mon-dossier maroc immigrer-canada-tunisie immigrer-canada-senegal'),
 ('entree-express', ('Entrée express et provinces', 'Express Entry and provinces', 'الدخول السريع والمقاطعات'), 'tirages-entree-express calculateur-entree-express entree-express-canada entree-express-francophone-maroc candidats-provinces-canada'),
 ('etudes', ('Étudier au Canada', 'Studying in Canada', 'الدراسة في كندا'), 'permis-etudes-canada-maroc cout-permis-etudes-canada etudier-au-canada-depuis-le-maroc'),
 ('travail', ('Travailler au Canada', 'Working in Canada', 'العمل في كندا'), 'permis-de-travail-canada renouvellement-permis-travail-canada'),
 ('famille', ('Famille et visite', 'Family and visits', 'العائلة والزيارة'), 'parrainage-familial-canada visa-visiteur-super-visa-canada cout-visa-visiteur-canada'),
 ('quebec', ('Québec', 'Quebec', 'كيبيك'), 'csq-certificat-selection-quebec immigration-quebec-canada'),
 ('argent', ('Frais et budget', 'Fees and budget', 'الرسوم والميزانية'), 'frais-residence-permanente-canada frais-officiels-immigration-canada budget-immigration-canada'),
 ('dossier', ('Documents, délais et refus', 'Documents, timelines and refusals', 'الوثائق والآجال والرفض'), 'documents-a-preparer-immigration-canada documents-maroc-immigration-canada dossiers-en-attente-ircc demande-refusee-immigration-canada'),
 ('citoyennete', ('Citoyenneté et affaires', 'Citizenship and business', 'الجنسية والأعمال'), 'citoyennete-canadienne gens-affaires-immigration-canada'),
 ('consultant', ('Choisir un consultant', 'Choosing a consultant', 'اختيار مستشار'), 'consultant-immigration-canada honoraires rendez-vous consultant-immigration-casablanca a-propos deroulement-dossier-immigration')]
NON = re.compile(r"Et si mon score est|What if my score is|^وإذا كانت درجتي|يؤكد الطلب|«إن طُلبت|as “if required|Ce montant est-il|Is this amount|هل هذا المبلغ|garanti|guarantee|تضمن|ضمان|Mes réponses|my answers|إجاباتي|calculateur est-il|calculator official|الحاسبة رسمية|questionnaire|الاستبيان|venir à votre bureau|come to your office|إلى مكتبكم|honoraires sont-ils inclus|your fees included|أتعابكم|s'ajoutent-ils|on top of your fees|renseignements sont-ils|my information|معلوماتي|confirme-t-elle|confirm the app|« à partir|\"from\"|«ابتداءً|si requise|if required|عند الطلب|حظوظي في القبول|chances d'être accepté|chances of being", re.I)
T = {
 'fr': dict(home=('/', 'Accueil'), crumb='Questions et réponses', title='Immigration au Canada : # questions et réponses | ATL Canada', desc="# réponses courtes sur l'immigration au Canada : Entrée express, études, travail, parrainage, frais, délais, refus. Par un consultant réglementé.",
  eb='Réponses courtes et claires', h1="Vos questions sur l'immigration au Canada", lede='# réponses courtes, classées par thème. Tapez un mot pour trouver la vôtre.', wa=('Poser ma question', "Bonjour ATL Canada, je n'ai pas trouvé la réponse à ma question : "), rdv=('/rendez-vous/', 'Prendre rendez-vous'),
  ph='Ex. : biométrie, conjoint, refus…', lab='Chercher une question', none='Aucune question trouvée. Écrivez-nous sur WhatsApp, nous vous répondrons.', more='En savoir plus', rel=[('/evaluer-mon-dossier/', 'Évaluer mon dossier'), ('/actualites/', 'Actualités'), ('/consultant-immigration-canada/', 'Choisir un consultant')], upd='Dernière mise à jour : 28 décembre 2026.'),
 'en': dict(home=('/en/', 'Home'), crumb='Questions and answers', title='Immigration to Canada: # questions and answers | ATL Canada', desc='# short answers about immigrating to Canada: Express Entry, study, work, sponsorship, fees, timelines, refusals. By a regulated consultant.',
  eb='Short, clear answers', h1='Your questions about immigrating to Canada', lede='# short answers, sorted by topic. Type a word to find yours.', wa=('Ask my question', 'Hello ATL Canada, I could not find the answer to my question: '), rdv=('/en/book-consultation/', 'Book a consultation'),
  ph='E.g. biometrics, spouse, refusal…', lab='Search for a question', none='No question found. Write to us on WhatsApp and we will answer.', more='Learn more', rel=[('/en/evaluate-my-case/', 'Assess my case'), ('/en/news/', 'News'), ('/en/canadian-immigration-consultant/', 'Choosing a consultant')], upd='Last updated: December 28, 2026.'),
 'ar': dict(home=('/ar/', 'الرئيسية'), crumb='أسئلة وأجوبة', title='الهجرة إلى كندا: # سؤالًا وجوابًا | ATL Canada', desc='# جوابًا مختصرًا حول الهجرة إلى كندا: الدخول السريع والدراسة والعمل والكفالة والرسوم والآجال والرفض. من مستشار مرخَّص.',
  eb='أجوبة قصيرة وواضحة', h1='أسئلتك حول الهجرة إلى كندا', lede='# جوابًا مختصرًا حسب الموضوع. اكتب كلمة لتجد سؤالك.', wa=('اطرح سؤالي', 'مرحبا ATL Canada، لم أجد جوابًا عن سؤالي: '), rdv=('/ar/book-consultation/', 'احجز موعدًا'),
  ph='مثال: البصمات، الزوج، الرفض…', lab='ابحث عن سؤال', none='لم نجد أي سؤال. راسلنا عبر واتساب وسنجيبك.', more='اقرأ المزيد', rel=[('/ar/evaluate-my-case/', 'قيّم ملفك'), ('/ar/actualites/', 'الأخبار'), ('/ar/immigration-consultant-canada/', 'اختيار مستشار')], upd='آخر تحديث: 28 ديسمبر 2026.')}
norm = lambda t: re.sub(r'\W+', ' ', t.lower()).strip()
def page(fr, l):
    s = open(f'{R}{fr}/index.html', encoding='utf-8').read()
    return fr + '/' if l == 'fr' else re.search(r'hreflang="' + l + r'" href="' + SITE + r'/([^"]*)"', s).group(1)
def faq(p):
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', open(R + p + 'index.html', encoding='utf-8').read(), re.S):
        for n in json.loads(m).get('@graph', []):
            if n.get('@type') == 'FAQPage': return [(q['name'], q['acceptedAnswer']['text']) for q in n['mainEntity']]
    raise SystemExit('build_questions.py : FAQ absente, ' + p)
def crumb(p):  # deux pages arabes ont le même nom court
    if p == 'ar/express-entry-french/': return 'الدخول السريع للناطقين بالفرنسية'
    # nom court de la page, pris dans son fil d'Ariane
    c = re.search(r'<p class="crumb">(.*?)</p>', open(R + p + 'index.html', encoding='utf-8').read(), re.S).group(1)
    return re.sub('<[^>]+>', '', c).split('›')[-1].strip()
X, ALLQ = {}, {}
for i, l in enumerate(('fr', 'en', 'ar')):
    t = T[l]; seen, body, allq = [], [], []
    for key, tt, pages in C:
        out = ''
        for fr_ in pages.split():
            p = page(fr_, l); items = []
            for q, a in faq(p):
                k = norm(q)
                if NON.search(q) or any(k == z or difflib.SequenceMatcher(None, k, z).ratio() > .86 for z in seen): continue
                seen.append(k); allq.append((q, a))
                items.append(f'<details class="faq-item"><summary>{html.escape(q, quote=False)}</summary><p>{html.escape(a, quote=False)} <a href="/{p}">{t["more"]}</a></p></details>')
            if items: out += f'<div class="q-g"><h3>{crumb(p)}</h3>' + ''.join(items) + '</div>'
        body.append((tt[i], f'<div class="faq-list q-l" id="{key}">' + out + '</div>'))
    n = str(len(allq) // 10 * 10); ALLQ[l] = allq
    sub = lambda v: v.replace('#', n) if isinstance(v, str) else v
    x = {k: sub(v) for k, v in t.items()}; x['fh'] = 'FAQ'; x['faq'] = []
    chips = ''.join(f'<a href="#{key}">{tt[i]}</a>' for key, tt, _ in C)
    body[0] = (body[0][0], body[0][1]); x['body'] = body
    x['_top'] = (f'<section class="q-top"><link rel="stylesheet" href="/assets/questions.css"><div class="wrap"><form role="search" onsubmit="return false"><label for="q-in">{t["lab"]}</label><input id="q-in" type="search" autocomplete="off" placeholder="{t["ph"]}"></form>'
                 f'<nav class="q-chips" aria-label="{t["crumb"]}">{chips}</nav><p class="q-none" hidden aria-live="polite">{t["none"]}</p></div></section><script src="/assets/questions.js" defer></script>\n')
    X[l] = x
gen(X, SRC_, '2026-12-28')
for l, d in SRC_.items():
    f = R + d + 'index.html'; s = open(f, encoding='utf-8').read()
    s = re.sub(r'<section class="sp(?: alt)?" id="faq">.*?</section>\n', '', s, count=1, flags=re.S)
    i = s.index('</section>', s.index('class="pg-hero"')) + len('</section>\n'); s = s[:i] + X[l]['_top'] + s[i:]
    def fix(m):
        g = json.loads(m.group(2))
        for n in g['@graph']:
            if n['@type'] == 'FAQPage': n['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in ALLQ[l]]
        return m.group(1) + json.dumps(g, ensure_ascii=False) + m.group(3)
    open(f, 'w', encoding='utf-8').write(re.sub(r'(ld\+json">)(.*?)(</script>)', fix, s, count=1, flags=re.S))
llms(SRC_['fr'], f"- [Questions et réponses sur l'immigration au Canada]({SITE}/{SRC_['fr']}): réponses courtes par thème, le meilleur point de départ · [English]({SITE}/{SRC_['en']}) · [العربية]({SITE}/{SRC_['ar']})\n")
print('build_questions :', {l: len(v) for l, v in ALLQ.items()})
