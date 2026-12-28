#!/usr/bin/env python3
"""Compléments ajoutés d'après la Search Console (22 déc. 2026) : parrainage d'un enfant, calcul des points Entrée express, liens vers la page
Renouvellement du permis de travail (page Permis de travail, pieds de page, llms.txt). FR/EN/AR, idempotent. Lancé par postprocess.sh."""
import re, os, json, glob
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
SITE = 'https://www.atlcanada.com'; REN = {'fr': '/renouvellement-permis-travail-canada/', 'en': '/en/work-permit-renewal/', 'ar': '/ar/work-permit-renewal/'}
info = lambda items: '<div class="info-grid">' + ''.join(f'<div class="info"><h3>{a}</h3><p>{b}</p></div>' for a, b in items) + '</div>'
ld = lambda x: '<bdi dir="ltr">' + x.replace(' ', '\u00a0') + '</bdi>'
def table(h, rows): return f'<div class="tbl-wrap"><table class="tbl"><thead><tr><th>{h[0]}</th><th class="num">{h[1]}</th></tr></thead><tbody>' + ''.join(f'<tr><td>{a}</td><td class="num">{b}</td></tr>' for a, b in rows) + '</tbody></table></div>'
CHILD = {}  # repris dans build_family.py
CALC = {
 'calculateur-entree-express/': ('Comment les points Entrée express sont calculés', '<div class="prose"><p>Le score SCG (CRS en anglais) additionne quatre blocs. Voici le maximum de chacun selon la grille en vigueur depuis le 3 novembre 2026.</p></div>'
   + table(('Bloc', 'Maximum'), [('Âge, études, langues et expérience canadienne, sans conjoint', '570'), ('Les mêmes facteurs, avec un conjoint', '530'), ('Études, langue et expérience du conjoint', '40'), ('Combinaisons de compétences', '100'), ('Points additionnels, dont 600 pour une désignation provinciale', '600')]),
   [('Quel est le score maximum dans Entrée express ?', "1 270 points selon la grille en vigueur depuis le 3 novembre 2026 : 670 pour votre profil et 600 pour les points additionnels."),
    ('Comment augmenter son score Entrée express ?', "Les gains les plus fréquents viennent d'un meilleur résultat au test de langue, du français, d'une année d'expérience de plus ou d'une désignation provinciale. En consultation, nous repérons ce qui est réaliste pour vous.")]),
 'en/express-entry-calculator/': ('How Express Entry points are calculated', '<div class="prose"><p>Your Comprehensive Ranking System (CRS) score adds up four blocks. Here is the maximum for each one under the grid in force since November\u00a03,\u00a02026.</p></div>'
   + table(('Block', 'Maximum'), [('Age, education, languages and Canadian experience, without a spouse', '570'), ('The same factors, with a spouse', '530'), ("Spouse's education, language and experience", '40'), ('Skill combinations', '100'), ('Additional points, including 600 for a provincial nomination', '600')]),
   [('What is the maximum CRS score in Express Entry?', '1,270 points under the grid in force since November 3, 2026: 670 for your profile and 600 in additional points.'),
    ('How can I increase my Express Entry score?', 'The most common gains come from a better language test result, French, one more year of experience or a provincial nomination. In a consultation, we identify what is realistic for you.'),
    ('Is this Express Entry calculator free?', 'Yes. It is free, requires no sign-up and your answers stay in your browser.')]),
 'ar/express-entry-calculator/': ('كيف تُحسب نقاط الدخول السريع', '<div class="prose"><p>تجمع درجة CRS أربع مجموعات من النقاط. إليك الحد الأقصى لكل مجموعة وفق الجدول المعمول به منذ 3 نوفمبر 2026.</p></div>'
   + table(('المجموعة', 'الحد الأقصى'), [('العمر والدراسة واللغات والخبرة الكندية، بدون شريك', '570'), ('العوامل نفسها، مع شريك', '530'), ('دراسة الشريك ولغته وخبرته', '40'), ('الجمع بين المهارات', '100'), ('النقاط الإضافية، منها 600 للترشيح من مقاطعة', '600')]),
   [('ما أعلى درجة ممكنة في الدخول السريع؟', '1\u00a0270 نقطة وفق الجدول المعمول به منذ 3 نوفمبر 2026: 670 لملفك و600 للنقاط الإضافية.'),
    ('كيف أرفع درجتي في الدخول السريع؟', 'تأتي أكثر الزيادات شيوعًا من تحسين نتيجة اختبار اللغة، أو إتقان الفرنسية، أو سنة خبرة إضافية، أو ترشيح من مقاطعة. وفي الاستشارة نحدد ما هو واقعي بالنسبة لك.')])}
from calc_examples import QA
CALC = {k: (*v[:2], v[2] + QA[k], *v[3:]) for k, v in CALC.items()}
norm = lambda t: re.sub(r'[\s\u00a0\u202f\u2066-\u2069]+', ' ', t).strip()
def faq(s, qa):
    s = re.sub(r'<!-- PFAQ -->.*?<!-- /PFAQ -->', '', s, flags=re.S); i = s.index('<div class="faq-list">') + 22
    s = s[:i] + '<!-- PFAQ -->' + ''.join(f'<details class="faq-item"><summary>{q}</summary><p>{a}</p></details>' for q, a in qa) + '<!-- /PFAQ -->' + s[i:]
    names = {norm(q) for q, _ in qa}
    def f(m):
        if 'FAQPage' not in m.group(2): return m.group(0)
        d = json.loads(m.group(2))
        for n in d.get('@graph', [d]):
            if n.get('@type') == 'FAQPage': n['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qa] + [x for x in n['mainEntity'] if norm(x['name']) not in names]
        return m.group(1) + json.dumps(d, ensure_ascii=False) + m.group(3)
    return re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', f, s, flags=re.S)
RD = lambda p: open(R + p + 'index.html', encoding='utf-8').read()
def WR(p, s): open(R + p + 'index.html', 'w', encoding='utf-8').write(s)
for p, (h, b, qa) in {**CHILD, **CALC}.items():
    s = re.sub(r'<!-- SEOX -->.*?<!-- /SEOX -->\n', '', RD(p), flags=re.S)
    if p in CALC: i = s.index('id="faq"')
    else: i = s.index('id="faq"')
    i = s.rindex('<section', 0, i) if p in CALC else s.index('</section>', s.index('<section class="sp alt">')) + len('</section>')
    st = '<style>.tbl .num{text-align:end;white-space:nowrap}</style>' if 'class="num"' in b else ''
    s = s[:i] + ('' if p in CALC else '\n') + f'<!-- SEOX -->{st}<section class="sp"><div class="wrap"><h2>{h}</h2>{b}</div></section><!-- /SEOX -->\n' + s[i:].lstrip('\n')
    WR(p, faq(s, qa))
W = {'permis-de-travail-canada/': ('fr', 'Votre permis expire bientôt ?', 'Délais, coût, travail pendant le traitement et permis expiré : tout est expliqué ici.', 'Renouveler mon permis de travail', '→'),
     'en/work-permit/': ('en', 'Is your permit about to expire?', 'Timing, cost, working while you wait and expired permits: everything is explained here.', 'Renew my work permit', '→'),
     'ar/work-permit/': ('ar', 'هل اقترب انتهاء تصريحك؟', 'المواعيد والتكلفة والعمل أثناء المعالجة والتصريح المنتهي: كل شيء مشروح هنا.', 'جدّد تصريح عملك', '←')}
for p, (l, q, d, b, ar) in W.items():
    s = re.sub(r'<!-- RENEW -->.*?<!-- /RENEW -->\n', '', RD(p), flags=re.S); i = s.index('</section>\n', s.index('class="pg-hero"')) + len('</section>\n')
    WR(p, s[:i] + f'<!-- RENEW --><section class="renew"><div class="wrap"><div><strong>{q}</strong><span>{d}</span></div><a class="btn btn-solid" href="{REN[l]}">{b} <span aria-hidden="true">{ar}</span></a></div></section><!-- /RENEW -->\n' + s[i:])
# pieds de page
F = {'fr': ('/permis-de-travail-canada/', 'Renouvellement du permis de travail'), 'en': ('/en/work-permit/', 'Work permit renewal'), 'ar': ('/ar/work-permit/', 'تجديد تصريح العمل')}; n = 0
for f in glob.glob(R + '**/index.html', recursive=True):
    if '/tools/' in f or '/social/' in f: continue
    s = o = open(f, encoding='utf-8').read(); i = s.find('<footer')
    if i < 0: continue
    a, z = s[:i], s[i:]
    for l, (w, t) in F.items():
        if REN[l] in z: continue
        z, k = re.subn(r'(<li>)(<a [^>]*href="' + re.escape(w) + r'"[^>]*>[^<]*</a></li>)', lambda m: m.group(0) + f'\n          <li><a href="{REN[l]}">{t}</a></li>', z, count=1)
        if not k: z = re.sub(r'<a href="' + re.escape(w) + r'">[^<]*</a>', lambda m: m.group(0) + f' · <a href="{REN[l]}">{t}</a>', z, count=1)
    if a + z != o: open(f, 'w', encoding='utf-8').write(a + z); n += 1
ll = open(R + 'llms.txt', encoding='utf-8').read()
if REN['fr'] not in ll:
    ll = re.sub(r'(- \[Permis de travail pour le Canada\][^\n]*\n)', lambda m: m.group(1) + f"- [Renouvellement du permis de travail]({SITE}{REN['fr']}): quand déposer, coût (155 $), statut maintenu, permis expiré · [English]({SITE}{REN['en']}) · [العربية]({SITE}{REN['ar']})\n", ll, count=1); open(R + 'llms.txt', 'w', encoding='utf-8').write(ll)
print('seo_sections : ok, pieds de page', n)
