from render import T, e

SPECS = {}


def _mil(lang):
    cards = [
        (T('10 ans', '10 years', '10 سنوات'), T('de service continu dans une armée étrangère reconnue', 'of continuous service in a recognized foreign military', 'من الخدمة المتواصلة في جيش أجنبي معترف به')),
        (T('3 ans', '3 years', '3 سنوات'), T('au moins : offre d\'emploi à temps plein des Forces armées canadiennes', 'at least: full-time job offer from the Canadian Armed Forces', 'على الأقل: عرض عمل بدوام كامل من القوات المسلحة الكندية')),
        (T('2 ans', '2 years', 'سنتان'), T('au moins d\'études postsecondaires (diplôme évalué s\'il est étranger)', 'at least of post-secondary education (assessed if foreign)', 'على الأقل من التعليم ما بعد الثانوي (مع تقييم الشهادة الأجنبية)')),
        (T('Profil', 'Profile', 'ملف'), T('Entrée express, avec admissibilité à l\'un des 3 programmes', 'in Express Entry, eligible for one of the 3 programs', 'في الدخول السريع، مع الأهلية لأحد البرامج الثلاثة')),
    ]
    h = ''.join(f'<div class="card" style="min-height:190px"><span class="circ">{i}</span><div style="font-family:Lora,serif;font-weight:700;font-size:34px;color:#e2252b;line-height:1.2">{e(a, lang)}</div><p>{e(b, lang)}</p></div>' for i, (a, b) in enumerate(cards, 1))
    return f'<div class="blk cards" style="grid-template-columns:repeat(4,1fr)">{h}</div>'


SPECS['entree-express-recrues-militaires-qualifiees-14-decembre-2026'] = dict(
    theme='b',
    title=T('Recrues militaires qualifiées : les conditions', 'Skilled military recruits: the conditions', 'فئة المجندين العسكريين المؤهلين: الشروط'),
    sub=T('Catégorie d\'Entrée express annoncée en février 2026', 'Express Entry category announced in February 2026', 'فئة في الدخول السريع أُعلن عنها في فبراير 2026'),
    src=T('IRCC, sélection par catégorie (canada.ca)', 'IRCC, category-based selection (canada.ca)', 'IRCC، الاختيار حسب الفئة (canada.ca)'),
    srcx=T('Aucune invitation garantie.', 'No invitation is guaranteed.', 'لا توجد دعوة مضمونة.'),
    blocks=[('raw', _mil),
            ('note', T('Professions visées (CNP) : 40042 officiers · 42102 membres spécialisés · 43204 membres des opérations', 'Target occupations (NOC): 40042 commissioned officers · 42102 specialized members · 43204 operations members', 'المهن المستهدفة (NOC): 40042 الضباط · 42102 الأفراد المتخصصون · 43204 أفراد العمليات'))])
