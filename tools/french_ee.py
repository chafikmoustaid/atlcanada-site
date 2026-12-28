#!/usr/bin/env python3
"""Entrée express francophone (FR/EN/AR) : tirages francophones de 2026, scores par niveau de français, conditions. Lancé avant price_faq.py ; idempotent.
Tirages 2026 (CEC exclus) recoupés le 28 déc. 2026 : 14 tirages, 69 500 invitations. Scores calculés avec assets/crs.js (grille du 3 nov. 2026).
Grille des 67 points (baccalauréat 21, âge 12, 3 ans 11) : français 7 + anglais 5 = 64, français 8 + anglais 5 = 68. À mettre à jour avec les nouveaux tirages (T)."""
import re, os, json
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
T = [(2, 6, 8500, 400), (3, 4, 5500, 397), (3, 18, 4000, 393), (4, 15, 4000, 419), (4, 29, 4000, 400), (5, 28, 4500, 409), (7, 9, 5000, 420), (7, 22, 5000, 399), (8, 6, 5000, 391), (8, 19, 5000, 382), (10, 16, 5000, 435), (10, 27, 5000, 407), (11, 25, 6000, 401), (12, 16, 3000, 424)]
if sum(t[2] for t in T) != 69500 or len(T) != 14: raise SystemExit('french_ee.py : tirages à revoir')
W = lambda s: sum(s >= t[3] for t in T)
S = (385, 409, 478, 486)  # français 7/anglais 5, 8/5, 9/5, 9/7 : 30 ans, baccalauréat, 3 ans à l'étranger
if [W(s) for s in S] != [1, 10, 14, 14]: raise SystemExit('french_ee.py : textes à revoir')
MO = {'fr': 'janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split(), 'en': 'January February March April May June July August September October November December'.split(),
      'ar': 'يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر'.split()}
b = lambda x: f'<bdi dir="ltr">{x}</bdi>'
P = {
'entree-express-francophone-maroc/': dict(l='fr', title='Entrée express francophone : tirages 2026 et score | ATL Canada', desc="Tirages francophones 2026 : 14 tirages, 69 500 invitations, de 382 à 435 points. Voyez le score selon votre niveau de français et les conditions à remplir.",
  h1='Entrée express francophone : tirages 2026 et score à viser', lede="En 2026, le Canada a envoyé 69 500 invitations à des candidats francophones, à partir de 382 points. Aux tirages de l'Expérience canadienne, il en fallait plus de 500. Voici comment en profiter.",
  a=('Les tirages francophones de 2026', "Chaque barre montre le nombre d'invitations. Le chiffre rouge est le score le plus bas invité.", 'points', "14 tirages, 69 500 invitations, un score entre 382 et 435. Les règles et les scores peuvent changer en 2027."),
  c=('Votre niveau de français change tout', "Prenons une personne de 30 ans, avec un baccalauréat (bac + 3 ou plus) et 3 ans d'expérience hors du Canada. Seules ses langues changent.", ('Niveaux de langue', 'Score', 'Tirages 2026 à sa portée'),
     [('Français 7, anglais 5', '385', '1 sur 14'), ('Français 8, anglais 5', '409', '10 sur 14'), ('Français 9, anglais 5', '478', '14 sur 14'), ('Français 9, anglais 7', '486', '14 sur 14')],
     "Attention au niveau 7 : il ouvre la catégorie francophone, mais ce profil n'aurait alors que 64 points sur 100 à la grille d'admissibilité, et il en faut 67. Avec le niveau 8, il en a 68. Une maîtrise, un conjoint francophone ou un proche au Canada peuvent aussi aider."),
  d=("Les conditions à remplir d'abord", [('Le français', "Au moins le niveau 7 dans les quatre compétences, avec un test TEF Canada ou TCF Canada de moins de deux ans."), ("L'expérience", "Au moins un an de travail qualifié et payé, sans interruption, au cours des 10 dernières années. Il peut être fait au Maroc."), ("L'admissibilité", "67 points sur 100 selon l'âge, les études, l'expérience et les langues. Cette grille est différente du score de classement."), ("L'argent et le lieu", "Une preuve de fonds, sauf exception, et l'intention de vivre hors du Québec. Le Québec choisit ses candidats lui-même.")]),
  q=[('Combien y a-t-il eu de tirages francophones en 2026 ?', "14 tirages, pour 69 500 invitations. Le score le plus bas a été de 382 points le 19 août et le plus élevé de 435 points le 16 octobre."),
     ('Le NCLC 7 en français suffit-il depuis le Maroc ?', "Souvent non. Il ouvre la catégorie francophone, mais beaucoup de profils sans expérience au Canada doivent viser 8 ou 9 pour atteindre les 67 points d'admissibilité et un bon score."),
     ("Faut-il aussi passer un test d'anglais ?", "Ce n'est pas obligatoire, mais c'est rentable : un niveau 5 en anglais dans les quatre compétences fait passer le bonus du français de 25 à 50 points.")]),
'en/express-entry-french/': dict(l='en', title='Express Entry French draws 2026: scores needed | ATL Canada', desc='French Express Entry draws in 2026: 14 draws, 69,500 invitations, cut-offs from 382 to 435. See the score for your French level and the conditions to meet.',
  h1='Express Entry for French speakers: 2026 draws and target score', lede='In 2026, Canada sent 69,500 invitations to French-speaking candidates, from 382 points. Canadian Experience Class draws required more than 500. Here is how to benefit.',
  a=('French-language draws in 2026', 'Each bar shows the number of invitations. The red figure is the lowest score invited.', 'points', '14 draws, 69,500 invitations, a score between 382 and 435. Rules and scores may change in 2027.'),
  c=('Your French level changes everything', "Take a 30-year-old with a bachelor's degree and 3 years of experience outside Canada. Only the language levels change.", ('Language levels', 'Score', '2026 draws within reach'),
     [('French 7, English 5', '385', '1 of 14'), ('French 8, English 5', '409', '10 of 14'), ('French 9, English 5', '478', '14 of 14'), ('French 9, English 7', '486', '14 of 14')],
     "Be careful with level 7: it opens the French category, but this profile would have only 64 points out of 100 on the eligibility grid, and 67 are required. With level 8, it has 68. A master's degree, a French-speaking spouse or a relative in Canada can also help."),
  d=('The conditions to meet first', [('French', 'At least level 7 in all four skills, with a TEF Canada or TCF Canada test less than two years old.'), ('Experience', 'At least one year of skilled, paid and continuous work in the last 10 years. It can be done in your own country.'), ('Eligibility', '67 points out of 100 for age, education, experience and languages. This grid is different from the ranking score.'), ('Money and place', 'Proof of funds, with some exceptions, and a plan to live outside Quebec. Quebec selects its own candidates.')]),
  q=[('How many French-language draws were there in 2026?', '14 draws, for 69,500 invitations. The lowest score was 382 points on August 19 and the highest was 435 points on October 16.'),
     ('Is NCLC 7 in French enough?', 'Often not. It opens the French category, but many profiles without Canadian experience need level 8 or 9 to reach the 67 eligibility points and a good score.'),
     ('Do I also need an English test?', 'It is not mandatory, but it pays off: level 5 in English in all four skills raises the French bonus from 25 to 50 points.')]),
'ar/express-entry-french/': dict(l='ar', title='سحوبات الناطقين بالفرنسية 2026 والدرجة المطلوبة | ATL Canada', desc='سحوبات الدخول السريع للناطقين بالفرنسية في 2026: 14 سحبًا و69 500 دعوة بدرجات بين 382 و435. اعرف درجتك حسب مستواك في الفرنسية والشروط المطلوبة.',
  h1='الدخول السريع للناطقين بالفرنسية: سحوبات 2026 والدرجة المطلوبة', lede='في 2026، أرسلت كندا 69 500 دعوة إلى مرشحين ناطقين بالفرنسية، ابتداءً من 382 نقطة. أما سحوبات الخبرة الكندية فتطلبت أكثر من 500. إليك كيف تستفيد من ذلك.',
  a=('سحوبات الناطقين بالفرنسية في 2026', 'يبيّن كل شريط عدد الدعوات. والرقم الأحمر هو أدنى درجة تلقّت دعوة.', 'نقطة', '14 سحبًا و69 500 دعوة بدرجات بين 382 و435. وقد تتغير القواعد والدرجات في 2027.'),
  c=('مستواك في الفرنسية يغيّر كل شيء', 'لنأخذ شخصًا عمره 30 سنة، حاصلًا على بكالوريوس (إجازة)، وله خبرة 3 سنوات خارج كندا. لا يتغير سوى مستوى اللغات.', ('مستوى اللغات', 'الدرجة', 'سحوبات 2026'),
     [('الفرنسية 7، الإنجليزية 5', '385', '1 / 14'), ('الفرنسية 8، الإنجليزية 5', '409', '10 / 14'), ('الفرنسية 9، الإنجليزية 5', '478', '14 / 14'), ('الفرنسية 9، الإنجليزية 7', '486', '14 / 14')],
     'يبيّن العمود الأخير عدد السحوبات التي كانت فيها هذه الدرجة كافية. وانتبه إلى المستوى 7: فهو يفتح فئة الناطقين بالفرنسية، لكن هذا الملف لن يجمع سوى 64 نقطة من 100 في جدول الأهلية، والمطلوب 67. ومع المستوى 8 يجمع 68. ويمكن أن يساعد أيضًا الماجستير أو زوج يتحدث الفرنسية أو قريب في كندا.'),
  d=('الشروط التي يجب استيفاؤها أولًا', [('الفرنسية', 'المستوى 7 على الأقل في المهارات الأربع، باختبار TEF Canada أو TCF Canada لم يمر عليه سنتان.'), ('الخبرة', 'سنة واحدة على الأقل من العمل المؤهل والمدفوع الأجر دون انقطاع خلال السنوات العشر الأخيرة. ويمكن أن تكون في المغرب.'), ('الأهلية', '67 نقطة من 100 حسب السن والدراسة والخبرة واللغات. وهذا الجدول مختلف عن درجة الترتيب.'), ('المال ومكان الإقامة', 'إثبات الموارد المالية، مع بعض الاستثناءات، ونية العيش خارج كيبيك. فكيبيك تختار مرشحيها بنفسها.')]),
  q=[('كم عدد سحوبات الناطقين بالفرنسية في 2026؟', '14 سحبًا و69 500 دعوة. كانت أدنى درجة 382 نقطة يوم 19 أغسطس، وأعلاها 435 نقطة يوم 16 أكتوبر.'),
     ('هل يكفي المستوى 7 في الفرنسية من المغرب؟', 'غالبًا لا. فهو يفتح فئة الناطقين بالفرنسية، لكن ملفات كثيرة بدون خبرة كندية تحتاج إلى المستوى 8 أو 9 لبلوغ 67 نقطة في الأهلية ودرجة جيدة.'),
     ('هل يلزم أيضًا اختبار في الإنجليزية؟', 'ليس إلزاميًا لكنه مفيد: فالمستوى 5 في الإنجليزية في المهارات الأربع يرفع نقاط الفرنسية الإضافية من 25 إلى 50.')])}
N = '\u00a0'
def nb(v, l): return f'{v:,}' if l == 'en' else f'{v:,}'.replace(',', N)
def day(m, d, l): return f'{MO[l][m-1]}{N}{d}' if l == 'en' else f'{d}{N}{MO[l][m-1]}'
norm = lambda t: re.sub(r'[\s\u00a0\u202f\u2066-\u2069]+', ' ', re.sub('<[^>]+>', '', t)).strip()
def faq(s, qa):
    s = re.sub(r'<!-- FFAQ -->.*?<!-- /FFAQ -->', '', s, flags=re.S); i = s.index('<div class="faq-list">') + 22
    s = s[:i] + '<!-- FFAQ -->' + ''.join(f'<details class="faq-item"><summary>{q}</summary><p>{a}</p></details>' for q, a in qa) + '<!-- /FFAQ -->' + s[i:]
    names = {norm(q) for q, _ in qa}
    def f(m):
        if 'FAQPage' not in m.group(2): return m.group(0)
        d = json.loads(m.group(2))
        for n in d.get('@graph', [d]):
            if n.get('@type') == 'FAQPage': n['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qa] + [x for x in n['mainEntity'] if norm(x['name']) not in names]
        return m.group(1) + json.dumps(d, ensure_ascii=False) + m.group(3)
    return re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', f, s, flags=re.S)
n = 0
for p, x in P.items():
    l = x['l']; f = R + p + 'index.html'; s = o = open(f, encoding='utf-8').read()
    s = re.sub(r'<!-- FX -->.*?<!-- /FX -->\n?', '', s, flags=re.S)
    s = re.sub(r'<h1>.*?</h1>', lambda _: '<h1>' + x['h1'] + '</h1>', s, count=1, flags=re.S); s = re.sub(r'<p class="lede">.*?</p>', lambda _: '<p class="lede">' + x['lede'] + '</p>', s, count=1, flags=re.S)
    a, c, d = x['a'], x['c'], x['d']
    bars = '<ol class="fx">' + ''.join(f'<li><span class="fx-d">{day(m, dd, l)}</span><span class="fx-b"><i style="width:calc((100% - 58px)*{inv/8500:.3f})"></i><em>{b(nb(inv, l))}</em></span><strong>{b(cut)} <small>{a[2]}</small></strong></li>' for m, dd, inv, cut in T) + '</ol>'
    tb = '<div class="tbl-wrap"><table class="tbl cx-t"><thead><tr>' + ''.join(f'<th{" class=num" if k else ""}>{h}</th>' for k, h in enumerate(c[2])) + '</tr></thead><tbody>' + ''.join(f'<tr><td>{r[0]}</td><td class="num">{b(r[1])}</td><td class="num">{b(r[2])}</td></tr>' for r in c[3]) + '</tbody></table></div>'
    new = (f'<section class="sp"><div class="wrap"><h2>{a[0]}</h2><div class="prose"><p>{a[1]}</p></div>{bars}<p class="note">{a[3]}</p></div></section>\n'
        f'<section class="sp alt"><div class="wrap"><h2>{c[0]}</h2><div class="prose"><p>{c[1]}</p></div>{tb}<p class="note">{c[4]}</p></div></section>\n'
        f'<section class="sp"><div class="wrap"><h2>{d[0]}</h2><div class="info-grid">' + ''.join(f'<div class="info"><h3>{h}</h3><p>{t}</p></div>' for h, t in d[1]) + '</div></div></section>\n')
    i = s.index('<section class="sp', s.index('<!-- /BREF -->')); s = s[:i] + '<!-- FX -->' + new + '<!-- /FX -->\n' + s[i:]
    s = faq(s, x['q']); u = '[\\s\u00a0]'
    for r, t in (('(Dernière%smise%sà%sjour%s:%s)\\d+%s\\w+%s\\d{4}', '28 décembre 2026'), ('(Last%supdated:%s)\\w+%s\\d+,%s\\d{4}', 'December 28, 2026'), ('(آخر%sتحديث:%s)\\d+%s\\w+%s\\d{4}', '28 ديسمبر 2026')): s = re.sub(r.replace('%s', u), lambda m: m.group(1) + t, s)
    s = re.sub(r'("dateModified": ?")[\d-]+"', r'\g<1>2026-12-28"', s)
    if s != o: open(f, 'w', encoding='utf-8').write(s); n += 1
print('french_ee :', n, 'pages')
