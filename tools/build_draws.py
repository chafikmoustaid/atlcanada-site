#!/usr/bin/env python3
"""« Dernier tirage Entrée express » (FR/EN/AR), entièrement généré depuis data/tirages.json : dernier tirage, score par type, mois, liste complète, questions.
Pour un nouveau tirage : ajouter une ligne dans data/tirages.json (rien à changer ici). Idempotent, lancé après build_local_fees.py."""
import json, os, statistics
from datetime import date
from build_study import info, a_, gen, llms, SITE, R
J = json.load(open(R + 'data/tirages.json', encoding='utf-8')); T = sorted(J['tirages'], key=lambda t: t[0]); V = J['verifie']
MO = {'fr': 'janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split(), 'en': 'January February March April May June July August September October November December'.split(),
      'ar': 'يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر'.split()}
TY = {'fr': ('Francophones', 'French speakers', 'الناطقون بالفرنسية'), 'cec': ("Expérience canadienne", 'Canadian Experience Class', 'الخبرة الكندية'), 'pnp': ('Candidats des provinces', 'Provincial nominees', 'مرشحو المقاطعات'),
      'san': ('Santé et services sociaux', 'Healthcare and social services', 'الصحة والخدمات الاجتماعية'), 'med': ('Médecins avec expérience au Canada', 'Physicians with Canadian experience', 'الأطباء ذوو الخبرة الكندية'),
      'met': ('Métiers spécialisés', 'Trades', 'الحرف والمهن المتخصصة'), 'tra': ('Transports', 'Transport', 'النقل'), 'sti': ('Sciences et technologies (STIM)', 'Science and technology (STEM)', 'العلوم والتكنولوجيا'),
      'cad': ('Cadres supérieurs avec expérience au Canada', 'Senior managers with Canadian experience', 'كبار المديرين ذوو الخبرة الكندية'), 'mil': ('Recrues militaires qualifiées', 'Skilled military recruits', 'المجنّدون العسكريون المؤهلون'),
      'che': ('Chercheurs avec expérience au Canada', 'Researchers with Canadian experience', 'الباحثون ذوو الخبرة الكندية'), 'edu': ('Éducation', 'Education', 'التعليم'), 'gen': ('Tirage général', 'General draw', 'سحب عام')}
LI = {'fr': 0, 'en': 1, 'ar': 2}; N = '\u00a0'; b = lambda x: f'<bdi dir="ltr">{x}</bdi>'
def nb(v, l): return f'{v:,}' if l == 'en' else f'{v:,}'.replace(',', N)
def dt(s, l, y=True):
    a, m, d = map(int, s.split('-')); m = MO[l][m - 1]
    if l == 'en': return f'{m}{N}{d}' + (f', {a}' if y else '')
    return f"{d if not (l == 'fr' and d == 1) else '1er'}{N}{m}" + (f'{N}{a}' if y else '')
def tab(th, rows): return '<div class="tbl-wrap"><table class="tbl cx-t dr-t"><thead><tr>' + ''.join(f'<th{" class=num" if k > 1 else ""}>{h}</th>' for k, h in enumerate(th)) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td{" class=num" if k > 1 else ""}>{b(c) if k > 1 else c}</td>' for k, c in enumerate(r)) + '</tr>' for r in rows) + '</tbody></table></div>'
last = T[-1]; Y = int(last[1][:4]); YT = [t for t in T if t[1].startswith(str(Y))]; TOT = sum(t[3] for t in YT)
lat = {}
for t in T: lat[t[2]] = t
LAT = sorted(lat.values(), key=lambda t: -t[0])
def gap(k):
    d = [date.fromisoformat(t[1]) for t in T if t[2] == k]; g = [(y - x).days for x, y in zip(d, d[1:])]
    return round(statistics.median(g))
fr, cec, pnp = lat['fr'], lat['cec'], lat['pnp']
frY = [t for t in T if t[2] == 'fr'][-14:]
months = {}
for t in YT: months.setdefault(t[1][:7], [0, 0]); months[t[1][:7]][0] += t[3]; months[t[1][:7]][1] += 1
mx = max(v[0] for v in months.values())
def bars(l): return '<ol class="fx">' + ''.join(f'<li><span class="fx-d">{MO[l][int(k[5:]) - 1]}</span><span class="fx-b"><i style="width:calc((100% - 62px)*{v[0]/mx:.3f})"></i><em>{b(nb(v[0], l))}</em></span><strong>{b(v[1])} <small>{ {"fr": "tirage" + ("s" if v[1] > 1 else ""), "en": "draw" + ("s" if v[1] > 1 else ""), "ar": "سحب"}[l]}</small></strong></li>' for k, v in months.items()) + '</ol>'
def tiles(it): return '<div class="px">' + ''.join(f'<div><span>{x}</span><strong>{b(y)}</strong></div>' for x, y in it) + '</div>'
def full(l, th, more):
    rows = [(dt(t[1], l, y=len({x[1][:4] for x in T}) > 1), TY[t[2]][LI[l]], t[4], nb(t[3], l)) for t in reversed(T)]
    return tab(th, rows[:12]) + (f'<details class="dr-m"><summary>{more.format(len(rows) - 12)}</summary>{tab(th, rows[12:])}</details>' if len(rows) > 12 else '')
nm = lambda t, l: TY[t[2]][LI[l]]
low = lambda x: x[0].lower() + x[1:]
X = {
'fr': dict(home=('/', 'Accueil'), crumb='Tirages Entrée express', title=f'Dernier tirage Entrée express : {dt(last[1], "fr")} | ATL Canada'.replace(N, ' '),
  desc=f"Dernier tirage Entrée express : {last[4]} points et {nb(last[3], 'fr')} invitations le {dt(last[1], 'fr')}. Scores par catégorie, tous les tirages {Y} et prochain tirage.".replace(N, ' '),
  eb=f'Entrée express · vérifié le {dt(V, "fr")}', h1='Dernier tirage Entrée express : score et invitations',
  lede=f"Le {dt(last[1], 'fr')}, IRCC a envoyé {nb(last[3], 'fr')} invitations, avec un score minimal de {last[4]} points. Type de tirage : {low(nm(last, 'fr'))}.",
  wa=('Mon score suffit-il ?', "Bonjour ATL Canada, voici mon profil Entrée express. Âge : . Études : . Expérience : . Langues : . Mon score suffit-il ?"), rdv=('/calculateur-entree-express/', 'Calculer mon score'),
  body=[('Le dernier score de chaque type de tirage', tiles([('Francophones', fr[4]), ('Expérience canadienne', cec[4]), ('Candidats des provinces', pnp[4]), (f'Invitations en {Y}', nb(TOT, 'fr'))])
      + tab(('Type de tirage', 'Date', 'Score', 'Invitations'), [(nm(t, 'fr'), dt(t[1], 'fr'), t[4], nb(t[3], 'fr')) for t in LAT])
      + '<p class="note">Le score des candidats des provinces comprend les 600 points de la désignation. Chaque type de tirage a ses propres conditions : un score suffisant ne garantit pas une invitation.</p>'),
    (f'Les tirages de {Y}, mois par mois', f'<div class="prose"><p>{len(YT)} tirages et {nb(TOT, "fr")} invitations depuis le début de l\'année. Chaque barre montre les invitations du mois, et le chiffre rouge, le nombre de tirages.</p></div>' + bars('fr')),
    ('Quand aura lieu le prochain tirage ?', info([
      ('Aucune date n\'est annoncée', "IRCC ne publie pas de calendrier. Le tirage est connu le jour même ou le lendemain."),
      ('Le rythme habituel', f"Dans nos relevés, l'écart le plus courant est d'environ {gap('cec')} jours pour l'Expérience canadienne, {gap('fr')} jours pour les francophones et {gap('pnp')} jours pour les provinces."),
      ('Soyez prêt avant', "Test de langue valide, évaluation des diplômes et profil à jour : seuls les profils déjà dans le bassin sont invités."),
      ('Après l\'invitation', "Vous avez 60 jours pour déposer la demande complète. Préparez vos documents dès maintenant.")])),
    ('Tous les tirages', full('fr', ('Date', 'Type de tirage', 'Score', 'Invitations'), 'Voir les {} tirages précédents')),
    ('Votre score est trop bas ?', '<div class="prose"><p>Tout dépend de votre profil. Le français ouvre des tirages où le score est souvent plus bas, une province peut vous désigner, et quelques points se gagnent avec un meilleur test de langue.</p><p>' + a_('/entree-express-francophone-maroc/', 'Tirages francophones') + ' · ' + a_('/candidats-provinces-canada/', 'Programmes des provinces') + ' · ' + a_('/calculateur-entree-express/', 'Comment gagner des points') + '</p></div>')],
  fh='Questions fréquentes', faq=[
    ('Quel est le dernier tirage Entrée express ?', f"Celui du {dt(last[1], 'fr')} : {nb(last[3], 'fr')} invitations, avec un score minimal de {last[4]} points ({low(nm(last, 'fr'))})."),
    ('Quand est le prochain tirage Entrée express ?', f"IRCC n'annonce pas les dates. L'écart le plus courant est d'environ {gap('cec')} jours pour l'Expérience canadienne et de {gap('fr')} jours pour les francophones, mais il varie beaucoup."),
    ('Quel score faut-il en Entrée express ?', f"Cela dépend du tirage : {fr[4]} points au dernier tirage francophone et {cec[4]} au dernier tirage de l'Expérience canadienne."),
    ('Quel est le score du dernier tirage francophone ?', f"{fr[4]} points le {dt(fr[1], 'fr')}, avec {nb(fr[3], 'fr')} invitations. Sur les {len(frY)} derniers tirages francophones, le score a varié de {min(t[4] for t in frY)} à {max(t[4] for t in frY)}."),
    ('Combien de personnes ont été invitées cette année ?', f"{nb(TOT, 'fr')} invitations en {Y}, en {len(YT)} tirages.")],
  rel=[('/calculateur-entree-express/', 'Calculer mon score'), ('/entree-express-francophone-maroc/', 'Entrée express francophone'), ('/entree-express-canada/', 'Comprendre Entrée express')], upd=f'Dernière vérification : {dt(V, "fr")}.'),
'en': dict(home=('/en/', 'Home'), crumb='Express Entry draws', title=f'Latest Express Entry draw: {dt(last[1], "en")} | ATL Canada'.replace(N, ' '),
  desc=f"Latest Express Entry draw: CRS {last[4]} and {nb(last[3], 'en')} invitations on {dt(last[1], 'en')}. Cut-offs by category, every {Y} draw and when to expect the next one.".replace(N, ' '),
  eb=f'Express Entry · checked on {dt(V, "en")}', h1='Latest Express Entry draw: CRS score and invitations',
  lede=f"On {dt(last[1], 'en')}, IRCC sent {nb(last[3], 'en')} invitations with a minimum CRS score of {last[4]}. Type of draw: {nm(last, 'en')}.",
  wa=('Is my score enough?', 'Hello ATL Canada, here is my Express Entry profile. Age: . Education: . Experience: . Languages: . Is my score enough?'), rdv=('/en/express-entry-calculator/', 'Calculate my score'),
  body=[('The latest score for each type of draw', tiles([('French speakers', fr[4]), ('Canadian Experience Class', cec[4]), ('Provincial nominees', pnp[4]), (f'Invitations in {Y}', nb(TOT, 'en'))])
      + tab(('Type of draw', 'Date', 'CRS', 'Invitations'), [(nm(t, 'en'), dt(t[1], 'en'), t[4], nb(t[3], 'en')) for t in LAT])
      + '<p class="note">The score of provincial nominees includes the 600 nomination points. Each type of draw has its own conditions: a high enough score does not guarantee an invitation.</p>'),
    (f'{Y} draws, month by month', f'<div class="prose"><p>{len(YT)} draws and {nb(TOT, "en")} invitations since the start of the year. Each bar shows the invitations sent that month, and the red figure, the number of draws.</p></div>' + bars('en')),
    ('When is the next Express Entry draw?', info([
      ('No date is announced', 'IRCC does not publish a calendar. A draw becomes known the same day or the next day.'),
      ('The usual pace', f"In our records, the most common gap is about {gap('cec')} days for the Canadian Experience Class, {gap('fr')} days for French speakers and {gap('pnp')} days for the provinces."),
      ('Be ready before', 'Valid language test, assessed diplomas and an up-to-date profile: only profiles already in the pool are invited.'),
      ('After the invitation', 'You have 60 days to submit the complete application. Prepare your documents now.')])),
    ('All draws', full('en', ('Date', 'Type of draw', 'CRS', 'Invitations'), 'See the {} previous draws')),
    ('Is your score too low?', '<div class="prose"><p>It depends on your profile. French opens draws where the score is often lower, a province can nominate you, and a better language test adds points.</p><p>' + a_('/en/express-entry-french/', 'French-language draws') + ' · ' + a_('/en/provincial-nominee/', 'Provincial programs') + ' · ' + a_('/en/express-entry-calculator/', 'How to gain points') + '</p></div>')],
  fh='Frequently asked questions', faq=[
    ('What is the latest Express Entry draw?', f"The one on {dt(last[1], 'en')}: {nb(last[3], 'en')} invitations with a minimum CRS score of {last[4]} ({nm(last, 'en')})."),
    ('When is the next Express Entry draw?', f"IRCC does not announce dates. The most common gap is about {gap('cec')} days for the Canadian Experience Class and {gap('fr')} days for French speakers, but it varies a lot."),
    ('What CRS score do I need?', f"It depends on the draw: {fr[4]} points in the latest French-language draw and {cec[4]} in the latest Canadian Experience Class draw."),
    ('What was the score of the latest French-language draw?', f"{fr[4]} points on {dt(fr[1], 'en')}, with {nb(fr[3], 'en')} invitations. Over the last {len(frY)} French-language draws, the score ranged from {min(t[4] for t in frY)} to {max(t[4] for t in frY)}."),
    ('How many people have been invited this year?', f"{nb(TOT, 'en')} invitations in {Y}, in {len(YT)} draws.")],
  rel=[('/en/express-entry-calculator/', 'Calculate my score'), ('/en/express-entry-french/', 'Express Entry for French speakers'), ('/en/express-entry/', 'Understand Express Entry')], upd=f'Last checked: {dt(V, "en")}.'),
'ar': dict(home=('/ar/', 'الرئيسية'), crumb='سحوبات الدخول السريع', title=f'آخر سحب في الدخول السريع: {dt(last[1], "ar")} | ATL Canada'.replace(N, ' '),
  desc=f"آخر سحب في الدخول السريع: {last[4]} نقطة و{nb(last[3], 'ar')} دعوة يوم {dt(last[1], 'ar')}. الدرجات حسب الفئة، وجميع سحوبات {Y}، وموعد السحب القادم.".replace(N, ' '),
  eb=f'الدخول السريع · تم التحقق في {dt(V, "ar")}', h1='آخر سحب في الدخول السريع: الدرجة وعدد الدعوات',
  lede=f"في {dt(last[1], 'ar')}، أرسلت IRCC {nb(last[3], 'ar')} دعوة بدرجة دنيا قدرها {last[4]} نقطة. نوع السحب: {nm(last, 'ar')}.",
  wa=('هل درجتي كافية؟', 'مرحبا ATL Canada، هذا ملفي في الدخول السريع. السن: . الدراسة: . الخبرة: . اللغات: . هل درجتي كافية؟'), rdv=('/ar/express-entry-calculator/', 'احسب درجتي'),
  body=[('آخر درجة لكل نوع من السحوبات', tiles([('الناطقون بالفرنسية', fr[4]), ('الخبرة الكندية', cec[4]), ('مرشحو المقاطعات', pnp[4]), (f'الدعوات في {Y}', nb(TOT, 'ar'))])
      + tab(('نوع السحب', 'التاريخ', 'الدرجة', 'الدعوات'), [(nm(t, 'ar'), dt(t[1], 'ar'), t[4], nb(t[3], 'ar')) for t in LAT])
      + '<p class="note">تشمل درجة مرشحي المقاطعات نقاط الترشيح وعددها 600. ولكل نوع من السحوبات شروطه: فالدرجة الكافية لا تضمن الدعوة.</p>'),
    (f'سحوبات {Y} شهرًا بشهر', f'<div class="prose"><p>{len(YT)} سحبًا و{nb(TOT, "ar")} دعوة منذ بداية السنة. يبيّن كل شريط عدد دعوات الشهر، ويبيّن الرقم الأحمر عدد السحوبات.</p></div>' + bars('ar')),
    ('متى يكون السحب القادم؟', info([
      ('لا يُعلن عن أي تاريخ', 'لا تنشر IRCC جدولًا زمنيًا. ويُعرف السحب في اليوم نفسه أو في اليوم التالي.'),
      ('الوتيرة المعتادة', f"حسب سجلاتنا، الفارق الأكثر شيوعًا هو نحو {gap('cec')} يومًا للخبرة الكندية، و{gap('fr')} يومًا للناطقين بالفرنسية، و{gap('pnp')} يومًا للمقاطعات."),
      ('كن مستعدًا قبل ذلك', 'اختبار لغة صالح، وشهادات مقيَّمة، وملف محدَّث: لا تُرسل الدعوات إلا إلى الملفات الموجودة في المجموعة.'),
      ('بعد الدعوة', 'أمامك 60 يومًا لتقديم الطلب الكامل. جهّز وثائقك من الآن.')])),
    ('جميع السحوبات', full('ar', ('التاريخ', 'نوع السحب', 'الدرجة', 'الدعوات'), 'عرض السحوبات السابقة ({})')),
    ('درجتك منخفضة؟', '<div class="prose"><p>يتوقف الأمر على ملفك. فالفرنسية تفتح سحوبات تكون درجتها أقل في الغالب، ويمكن أن ترشحك مقاطعة، كما أن نتيجة أفضل في اختبار اللغة تضيف نقاطًا.</p><p>' + a_('/ar/express-entry-french/', 'سحوبات الناطقين بالفرنسية') + ' · ' + a_('/ar/provincial-nominee/', 'برامج المقاطعات') + ' · ' + a_('/ar/express-entry-calculator/', 'كيف ترفع درجتك') + '</p></div>')],
  fh='أسئلة شائعة', faq=[
    ('ما آخر سحب في الدخول السريع؟', f"سحب {dt(last[1], 'ar')}: {nb(last[3], 'ar')} دعوة بدرجة دنيا قدرها {last[4]} نقطة ({nm(last, 'ar')})."),
    ('متى السحب القادم في الدخول السريع؟', f"لا تعلن IRCC عن التواريخ. والفارق الأكثر شيوعًا هو نحو {gap('cec')} يومًا للخبرة الكندية و{gap('fr')} يومًا للناطقين بالفرنسية، لكنه يتغير كثيرًا."),
    ('ما الدرجة المطلوبة في الدخول السريع؟', f"يتوقف ذلك على السحب: {fr[4]} نقطة في آخر سحب للناطقين بالفرنسية و{cec[4]} في آخر سحب للخبرة الكندية."),
    ('ما درجة آخر سحب للناطقين بالفرنسية؟', f"{fr[4]} نقطة يوم {dt(fr[1], 'ar')} مع {nb(fr[3], 'ar')} دعوة. وفي آخر {len(frY)} سحبًا للناطقين بالفرنسية، تراوحت الدرجة بين {min(t[4] for t in frY)} و{max(t[4] for t in frY)}."),
    ('كم عدد المدعوين هذه السنة؟', f"{nb(TOT, 'ar')} دعوة في {Y} خلال {len(YT)} سحبًا.")],
  rel=[('/ar/express-entry-calculator/', 'احسب درجتي'), ('/ar/express-entry-french/', 'الدخول السريع للناطقين بالفرنسية'), ('/ar/express-entry/', 'فهم الدخول السريع')], upd=f'آخر تحقق: {dt(V, "ar")}.')}
DST = {'fr': 'tirages-entree-express/', 'en': 'en/express-entry-draws/', 'ar': 'ar/express-entry-draws/'}
if __name__ == '__main__':
    gen(X, DST, V)
    llms(DST['fr'], f"- [Tirages Entrée express]({SITE}/{DST['fr']}): dernier tirage, score par catégorie, liste complète · [English]({SITE}/{DST['en']}) · [العربية]({SITE}/{DST['ar']})\n")
    print('build_draws : 3 pages, dernier tirage', last[1], '| écarts', gap('cec'), gap('fr'), gap('pnp'))
