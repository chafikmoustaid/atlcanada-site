#!/usr/bin/env python3
"""Calculateur Entrée express (FR/EN/AR) : exemples de scores, derniers scores demandés, gains de points. Lancé après seo_sections.py ; idempotent.
Scores calculés avec assets/crs.js le 28 déc. 2026 (grille du 3 nov. 2026) : à refaire si la grille change. Tirages de décembre 2026 : à mettre à jour avec les nouveaux tirages (D et DATE)."""
import re, os
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
b = lambda x: f'<bdi dir="ltr">{x}</bdi>'
def tb(th, rows): return '<div class="tbl-wrap"><table class="tbl cx-t"><thead><tr>' + ''.join(f'<th{" class=num" if k else ""}>{x}</th>' for k, x in enumerate(th)) + '</tr></thead><tbody>' + ''.join('<tr><td>' + r[0] + '</td>' + ''.join(f'<td class="num">{b(x)}</td>' for x in r[1:]) + '</tr>' for r in rows) + '</tbody></table></div>'
X = {
'calculateur-entree-express/': dict(
  h1='Calculateur de points Entrée express pour le Canada',
  a=('Exemples de scores Entrée express', "Ces profils ont été calculés avec l'outil de cette page. Les niveaux de langue sont ceux d'un test officiel.", ('Profil', 'Score'), [
    ('30 ans, maîtrise, français niveau 9, anglais niveau 6, 3 ans d\'expérience à l\'étranger', '518'), ('32 ans, maîtrise, en couple, français niveau 9, anglais niveau 7, 3 ans à l\'étranger, conjoint avec baccalauréat et niveau 5', '501'),
    ('29 ans, baccalauréat canadien, anglais niveau 9, 2 ans d\'expérience au Canada', '487'), ('29 ans, baccalauréat, anglais niveau 9, 3 ans à l\'étranger, sans français', '429'), ('35 ans, baccalauréat, français niveau 8, anglais niveau 5, 3 ans à l\'étranger', '381')]),
  d=('Quel score faut-il pour être invité ?', "Voici le score le plus bas invité au dernier tirage de chaque type. Il change à chaque fois et dépend du type de tirage.", ('Type de tirage', 'Score minimal', 'Invitations'), [
    ('Francophones, 16 décembre', '424', '3 000'), ('Expérience canadienne, 9 décembre', '550', '6 000'), ('Chercheurs avec expérience au Canada, 17 décembre', '518', '500'), ('Candidats des provinces, 7 décembre', '688', '717')],
    "Le tirage francophone demande au moins le niveau 7 en français dans les quatre compétences. Le score des candidats des provinces comprend déjà les 600 points de la désignation."),
  g=('Comment gagner des points ?', "Prenons une personne de 30 ans, avec un baccalauréat, un anglais de niveau 8 et 3 ans d'expérience à l'étranger. Son score de départ est de 355.", ('Ce qui change', 'Gain', 'Nouveau score'), [
    ('Désignation d\'une province', '+600', '955'), ('Un an d\'expérience qualifiée au Canada', '+78', '433'), ('Anglais de niveau 9 au lieu de 8', '+69', '424'), ('Français de niveau 7 en plus', '+62', '417'), ('Une maîtrise au lieu du baccalauréat', '+27', '382'), ('Attendre d\'avoir 35 ans', '−28', '327')],
    "Avec l'anglais de niveau 9 et le français de niveau 7, le score passe de 355 à 486.")),
'en/express-entry-calculator/': dict(
  h1='Express Entry points calculator for Canada',
  a=('Examples of Express Entry scores', 'These profiles were calculated with the tool on this page. Language levels are those of an official test.', ('Profile', 'CRS score'), [
    ("Age 30, master's degree, French level 9, English level 6, 3 years of foreign experience", '518'), ("Age 32, master's degree, with a spouse, French level 9, English level 7, 3 years abroad, spouse with a bachelor's degree and level 5", '501'),
    ("Age 29, Canadian bachelor's degree, English level 9, 2 years of Canadian experience", '487'), ("Age 29, bachelor's degree, English level 9, 3 years abroad, no French", '429'), ("Age 35, bachelor's degree, French level 8, English level 5, 3 years abroad", '381')]),
  d=('What CRS score do you need to be invited?', 'Here is the lowest score invited in the latest draw of each type. It changes every time and depends on the type of draw.', ('Type of draw', 'Minimum CRS', 'Invitations'), [
    ('French speakers, December 16', '424', '3,000'), ('Canadian Experience Class, December 9', '550', '6,000'), ('Researchers with Canadian experience, December 17', '518', '500'), ('Provincial nominees, December 7', '688', '717')],
    'The French-language draw requires at least level 7 in French in all four skills. The score of provincial nominees already includes the 600 nomination points.'),
  g=('How can you raise your CRS score?', "Take a 30-year-old with a bachelor's degree, level 8 English and 3 years of foreign experience. The starting score is 355.", ('What changes', 'Gain', 'New score'), [
    ('Nomination by a province', '+600', '955'), ('One year of skilled work in Canada', '+78', '433'), ('English at level 9 instead of 8', '+69', '424'), ('French at level 7 as well', '+62', '417'), ("A master's degree instead of a bachelor's", '+27', '382'), ('Waiting until age 35', '−28', '327')],
    'With level 9 English and level 7 French, the score goes from 355 to 486.')),
'ar/express-entry-calculator/': dict(
  h1='حاسبة نقاط الدخول السريع إلى كندا',
  a=('أمثلة على درجات الدخول السريع', 'حُسبت هذه الحالات بالأداة الموجودة في هذه الصفحة. ومستويات اللغة هي مستويات اختبار رسمي.', ('الحالة', 'الدرجة'), [
    ('30 سنة، ماجستير، الفرنسية مستوى 9، الإنجليزية مستوى 6، خبرة 3 سنوات خارج كندا', '518'), ('32 سنة، ماجستير، مع زوج، الفرنسية مستوى 9، الإنجليزية مستوى 7، خبرة 3 سنوات خارج كندا، والزوج حاصل على بكالوريوس ومستوى 5', '501'),
    ('29 سنة، بكالوريوس كندي، الإنجليزية مستوى 9، خبرة سنتين في كندا', '487'), ('29 سنة، بكالوريوس، الإنجليزية مستوى 9، خبرة 3 سنوات خارج كندا، بدون فرنسية', '429'), ('35 سنة، بكالوريوس، الفرنسية مستوى 8، الإنجليزية مستوى 5، خبرة 3 سنوات خارج كندا', '381')]),
  d=('ما الدرجة المطلوبة لتلقي دعوة؟', 'إليك أدنى درجة تلقّت دعوة في آخر سحب من كل نوع. وهي تتغير كل مرة وتتوقف على نوع السحب.', ('نوع السحب', 'أدنى درجة', 'الدعوات'), [
    ('الناطقون بالفرنسية، 16 ديسمبر', '424', '3 000'), ('الخبرة الكندية، 9 ديسمبر', '550', '6 000'), ('الباحثون ذوو الخبرة الكندية، 17 ديسمبر', '518', '500'), ('مرشحو المقاطعات، 7 ديسمبر', '688', '717')],
    'يشترط سحب الناطقين بالفرنسية المستوى 7 على الأقل في الفرنسية في المهارات الأربع. ودرجة مرشحي المقاطعات تشمل نقاط الترشيح وعددها 600.'),
  g=('كيف ترفع درجتك؟', 'لنأخذ شخصًا عمره 30 سنة، حاصلًا على بكالوريوس، ومستواه في الإنجليزية 8، وله خبرة 3 سنوات خارج كندا. درجته الأولى 355.', ('ما الذي يتغير', 'الفرق', 'الدرجة'), [
    ('ترشيح من مقاطعة', '+600', '955'), ('سنة من العمل المؤهل في كندا', '+78', '433'), ('الإنجليزية بمستوى 9 بدل 8', '+69', '424'), ('إضافة الفرنسية بمستوى 7', '+62', '417'), ('ماجستير بدل البكالوريوس', '+27', '382'), ('الانتظار حتى سن 35', '−28', '327')],
    'مع الإنجليزية بمستوى 9 والفرنسية بمستوى 7، ترتفع الدرجة من 355 إلى 486.'))}
from build_draws import lat, TY, LI, dt, nb  # data/tirages.json
for p_, l_ in (('calculateur-entree-express/', 'fr'), ('en/express-entry-calculator/', 'en'), ('ar/express-entry-calculator/', 'ar')):
    d_ = X[p_]['d']; u_ = {'fr': ('/tirages-entree-express/', 'Voir tous les tirages'), 'en': ('/en/express-entry-draws/', 'See all draws'), 'ar': ('/ar/express-entry-draws/', 'جميع السحوبات')}[l_]
    X[p_]['d'] = (d_[0], d_[1], d_[2], [(TY[k][LI[l_]] + {'fr': ', ', 'en': ', ', 'ar': '، '}[l_] + dt(lat[k][1], l_), str(lat[k][4]), nb(lat[k][3], l_)) for k in ('fr', 'cec', 'san', 'met', 'pnp')], d_[4] + f' <a href="{u_[0]}" style="text-decoration:underline">{u_[1]}</a>')
QA = {  # repris par seo_sections.py (questions et données structurées)
'calculateur-entree-express/': [("Quel est un bon score Entrée express ?", "Cela dépend du tirage. En décembre 2026, il fallait 424 points au tirage francophone et 550 au tirage de l'Expérience canadienne. Le score change à chaque tirage."),
  ("Le français augmente-t-il le score Entrée express ?", "Oui. À partir du niveau 7 dans les quatre compétences, le français donne 25 ou 50 points de plus, selon votre anglais, et ouvre les tirages francophones.")],
'en/express-entry-calculator/': [('What is a good CRS score for Express Entry?', 'It depends on the draw. In December 2026, the French-language draw went down to 424 points and the Canadian Experience Class draw to 550. The score changes with every draw.'),
  ('Does French increase my CRS score?', 'Yes. From level 7 in all four skills, French gives 25 or 50 additional points, depending on your English, and opens the French-language draws.')],
'ar/express-entry-calculator/': [('ما الدرجة الجيدة في الدخول السريع؟', 'يتوقف ذلك على السحب. في ديسمبر 2026، كانت أدنى درجة 424 في سحب الناطقين بالفرنسية و550 في سحب الخبرة الكندية. وتتغير الدرجة في كل سحب.'),
  ('هل ترفع الفرنسية الدرجة؟', 'نعم. ابتداءً من المستوى 7 في المهارات الأربع، تمنح الفرنسية 25 أو 50 نقطة إضافية حسب مستواك في الإنجليزية، وتفتح لك سحوبات الناطقين بالفرنسية.')]}
def main():
    n = 0
    for p, x in X.items():
        f = R + p + 'index.html'; s = o = open(f, encoding='utf-8').read()
        s = re.sub(r'<!-- CX -->.*?<!-- /CX -->\n?', '', s, flags=re.S)
        s = re.sub(r'<h1>.*?</h1>', lambda _: '<h1>' + x['h1'] + '</h1>', s, count=1, flags=re.S)
        sec = lambda c, k: f'<section class="sp{c}"><div class="wrap"><h2>{k[0]}</h2><div class="prose"><p>{k[1]}</p></div>{tb(k[2], k[3])}' + (f'<p class="note">{k[4]}</p>' if len(k) > 4 else '') + '</div></section>\n'
        i = s.index('<section', s.index('id="crs-app"'))
        s = s[:i] + '<!-- CX -->' + sec(' alt', x['a']) + sec('', x['d']) + sec(' alt', x['g']) + '<!-- /CX -->\n' + re.sub(r'^<section class="sp alt">', '<section class="sp">', s[i:])
        for a, d in ((r'(Dernière[\s\u00a0]mise[\s\u00a0]à[\s\u00a0]jour[\s\u00a0]:[\s\u00a0])\d+[\s\u00a0]\w+[\s\u00a0]\d{4}', '28 décembre 2026'), (r'(Last[\s\u00a0]updated:[\s\u00a0])\w+[\s\u00a0]\d+,[\s\u00a0]\d{4}', 'December 28, 2026'), (r'(آخر[\s\u00a0]تحديث:[\s\u00a0])\d+[\s\u00a0]\w+[\s\u00a0]\d{4}', '28 ديسمبر 2026')):
            s = re.sub(a, lambda m: m.group(1) + d, s)
        s = re.sub(r'("dateModified": ?")[\d-]+"', r'\g<1>2026-12-28"', s)
        if s != o: open(f, 'w', encoding='utf-8').write(s); n += 1
    print('calc_examples :', n, 'pages')
if __name__ == '__main__': main()
