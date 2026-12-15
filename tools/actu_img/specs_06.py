from render import T, NT, e

SPECS = {}
SRC = T('WelcomeBC (page officielle BC PNP, mise à jour le 10 décembre 2026)', 'WelcomeBC (official BC PNP page, updated December 10, 2026)', 'WelcomeBC (الصفحة الرسمية لبرنامج BC PNP، محدّثة في 10 ديسمبر 2026)')
D3 = T('3 déc.', 'Dec 3', '3 ديسمبر')
D10 = T('10 déc.', 'Dec 10', '10 ديسمبر')
SPECS['bc-pnp-tirages-decembre-2026'] = dict(
    theme='b',
    title=T('Colombie-Britannique : les tirages de décembre 2026', 'British Columbia: the December 2026 draws', 'كولومبيا البريطانية: جولات ديسمبر 2026'),
    sub=T('Invitations par volet, catégorie « Skills Immigration » (barres à partir de zéro)', 'Invitations by stream, "Skills Immigration" category (bars start at zero)', 'الدعوات بحسب المسار، فئة «Skills Immigration» (الأعمدة تبدأ من الصفر)'),
    src=SRC,
    blocks=[('bars', dict(lw=330, tw=430, max=400, rows=[
        (T('Innovate : impact économique élevé (points)', 'Innovate: High Economic Impact (points)', 'Innovate: أثر اقتصادي مرتفع (نقاط)'), 395, NT(395), 'red', T('score min. 123', 'min. score 123', 'الحد الأدنى 123'), D10),
        (T('Innovate : impact économique élevé (salaire)', 'Innovate: High Economic Impact (wage)', 'Innovate: أثر اقتصادي مرتفع (أجر)'), 332, NT(332), 'red', T('47 $/h et 92 000 $/an', '$47/h and $92,000/yr', '47 $ للساعة و92,000 $ سنويًا'), D10),
        (T('Care : petite enfance', 'Care: Childcare', 'Care: الطفولة المبكرة'), 165, NT(165), 'navy', T('score min. 90', 'min. score 90', 'الحد الأدنى 90'), D3),
        (T('Build : métiers de la construction', 'Build: Construction Trades', 'Build: مهن البناء'), 147, NT(147), 'navy', T('score min. 90', 'min. score 90', 'الحد الأدنى 90'), D3),
        (T('Care : santé', 'Care: Health', 'Care: الصحة'), 46, NT(46), 'navy', T('score min. 72', 'min. score 72', 'الحد الأدنى 72'), D3),
        (T('Care : soins vétérinaires', 'Care: Veterinary Care', 'Care: الرعاية البيطرية'), 5, T('moins de 5', 'fewer than 5', 'أقل من 5'), 'navy', T('score min. 82', 'min. score 82', 'الحد الأدنى 82'), D3),
    ])),
    ('note', T('Le volet « salaire » n\'a pas de score minimal : il se fonde sur le salaire et la profession (CNP 0 à 3). Les scores BC PNP ne se comparent pas à ceux d\'Entrée express.', 'The "wage" draw has no minimum score: it is based on wage and occupation (NOC 0 to 3). BC PNP scores cannot be compared with Express Entry scores.', 'مسار «الأجر» لا يتضمن حدًا أدنى للنقاط: يعتمد على الأجر والمهنة (NOC من 0 إلى 3). ولا تُقارن نقاط BC PNP بنقاط الدخول السريع.'))])
