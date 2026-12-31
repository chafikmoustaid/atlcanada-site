from render import T, NT, e

SPECS = {}
SRC_AB = T('Alberta (alberta.ca, page AAIP mise à jour le 16 décembre 2026)', 'Alberta (alberta.ca, AAIP page updated December 16, 2026)', 'ألبرتا (alberta.ca، صفحة AAIP المحدّثة في 16 ديسمبر 2026)')
SRC_PE = T('Île-du-Prince-Édouard (princeedwardisland.ca, tirages par déclaration d\'intérêt)', 'Prince Edward Island (princeedwardisland.ca, expression of interest draws)', 'جزيرة الأمير إدوارد (princeedwardisland.ca، سحوبات التعبير عن الاهتمام)')
NO = T('Aucune invitation garantie.', 'No invitation is guaranteed.', 'لا توجد دعوة مضمونة.')

SPECS['bilan-2026-provinces-alberta-invitations-31-decembre-2026'] = dict(
    theme='b',
    title=T('Alberta 2026 : 104 tirages, plus de 16 600 invitations', 'Alberta 2026: 104 draws, over 16,600 invitations', 'ألبرتا 2026: 104 جولات وأكثر من 16,600 دعوة'),
    sub=T('Invitations par volet du 26 janvier au 17 décembre (barres à partir de zéro)', 'Invitations by stream, January 26 to December 17 (bars start at zero)', 'الدعوات بحسب المسار من 26 يناير إلى 17 ديسمبر (الأعمدة تبدأ من الصفر)'),
    src=SRC_AB, srcx=T('Total calculé à partir du tableau officiel ; sept tirages inférieurs à 10 invitations ne sont pas comptés. ' + 'Aucune invitation garantie.', 'Total calculated from the official table; seven draws under 10 invitations are not counted. No invitation is guaranteed.', 'المجموع محسوب من الجدول الرسمي؛ لا تُحتسب سبع جولات أقل من 10 دعوات. لا توجد دعوة مضمونة.'),
    blocks=[('bars', dict(lw=330, tw=430, max=9656, rows=[
        (T('Alberta Opportunity Stream', 'Alberta Opportunity Stream', 'Alberta Opportunity Stream'), 9656, NT(9656), 'red', T('18 tirages', '18 draws', '18 جولة')),
        (T('Alberta Express Entry Stream', 'Alberta Express Entry Stream', 'Alberta Express Entry Stream'), 4122, NT(4122), 'navy', T('47 tirages', '47 draws', '47 جولة')),
        (T('Rural Renewal Stream', 'Rural Renewal Stream', 'Rural Renewal Stream'), 1565, NT(1565), 'navy', T('15 tirages', '15 draws', '15 جولة')),
        (T('Filière santé (Dedicated Health Care)', 'Dedicated Health Care Pathway', 'مسار الرعاية الصحية'), 1031, NT(1031), 'navy', T('19 tirages', '19 draws', '19 جولة')),
        (T('Tourism and Hospitality Stream', 'Tourism and Hospitality Stream', 'Tourism and Hospitality Stream'), 272, NT(272), 'navy', T('5 tirages', '5 draws', '5 جولات')),
    ])),
    ('note', T('Une invitation n\'est pas une nomination : l\'allocation 2026 de l\'Alberta (6 603 nominations) est atteinte, avec 6 612 émises.', 'An invitation is not a nomination: Alberta\'s 2026 allocation (6,603 nominations) has been met, with 6,612 issued.', 'الدعوة ليست ترشيحًا: خصّصت ألبرتا لعام 2026 ما مجموعه 6,603 ترشيحات وقد استُنفدت، إذ صدر 6,612.'))])

_m = [('janv.', 'Jan', 'يناير', 26), ('févr.', 'Feb', 'فبراير', 109), ('mars', 'Mar', 'مارس', 101), ('avr.', 'Apr', 'أبريل', 127), ('mai', 'May', 'مايو', 113), ('juin', 'Jun', 'يونيو', 182), ('juil.', 'Jul', 'يوليو', 195), ('août', 'Aug', 'أغسطس', 181), ('sept.', 'Sep', 'سبتمبر', 195), ('oct.', 'Oct', 'أكتوبر', 254), ('nov.', 'Nov', 'نوفمبر', 308), ('déc.', 'Dec', 'ديسمبر', 103)]
SPECS['bilan-2026-provinces-ipe-invitations-31-decembre-2026'] = dict(
    theme='b',
    title=T('Île-du-Prince-Édouard : 1 894 invitations en 2026', 'Prince Edward Island: 1,894 invitations in 2026', 'جزيرة الأمير إدوارد: 1,894 دعوة في 2026'),
    sub=T('Invitations par mois, volets Labour et Express Entry (barres à partir de zéro)', 'Invitations per month, Labour and Express Entry streams (bars start at zero)', 'الدعوات شهريًا، مساري Labour وExpress Entry (الأعمدة تبدأ من الصفر)'),
    src=SRC_PE, srcx=NO,
    blocks=[('vbars', dict(max=308, wide=True, rows=[
        (T(a, b, c), v, NT(v), 'red' if i == 10 else 'navy') for i, (a, b, c, v) in enumerate(_m)])),
    ('note', T('14 tirages du 15 janvier au 16 décembre ; le plus gros mois est novembre (2 tirages, 308 invitations).', '14 draws from January 15 to December 16; the biggest month is November (2 draws, 308 invitations).', '14 جولة من 15 يناير إلى 16 ديسمبر؛ وأكبر شهر هو نوفمبر (جولتان، 308 دعوة).'))])
