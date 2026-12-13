from render import T, NT, e, COL, n

IRCC = 'IRCC (canada.ca)'
EDSC = T('EDSC (canada.ca)', 'ESDC (canada.ca)', 'ESDC (canada.ca)')
SPECS = {}
NB = ' '


def money(v):
    return T(n(v, 'fr', 2) + NB + '$', '$' + n(v, 'en', 2), n(v, 'en', 2) + ' $')


# ---------------------------------------------------------------- 36
SPECS['parlement-motion-conservatrice-plan-niveaux-2027-24-novembre-2026'] = dict(
    theme='b',
    title=T('Plan 2027 : ce qui est officiel, ce qui est estimé', '2027 plan: what is official, what is estimated', 'خطة 2027: ما هو رسمي وما هو تقديري'),
    sub=T('Résidents permanents, Canada', 'Permanent residents, Canada', 'المقيمون الدائمون، كندا'),
    src=T('IRCC (communiqué du 5 novembre 2026)', 'IRCC (announcement of November 5, 2026)', 'IRCC (بيان 5 نوفمبر 2026)'),
    srcx=T('Le chiffre de 662 000 est un calcul d\'analystes.', 'The 662,000 figure is an analysts\' calculation.', 'رقم 662,000 هو حساب أجراه محلّلون.'),
    blocks=[('ledger', [
        (NT(380000), None, 'navy', T('Cible officielle 2027', 'Official 2027 target', 'الهدف الرسمي لعام 2027'), T('Plan des niveaux 2027-2029', 'Levels plan 2027-2029', 'خطة المستويات 2027-2029'), T('OFFICIEL', 'OFFICIAL', 'رسمي')),
        (NT(200000), T('jusqu\'à', 'up to', 'حتى'), 'navy', T('Mesure ponctuelle annoncée', 'One-time measure announced', 'إجراء استثنائي معلن'), T('Personnes déjà au Canada, traitées en 2027 ; critères non publiés', 'People already in Canada, processed in 2027; criteria not published', 'أشخاص موجودون في كندا، تُعالج ملفاتهم في 2027؛ المعايير غير منشورة'), T('ANNONCÉ', 'ANNOUNCED', 'معلن')),
        (NT(662000), T('jusqu\'à', 'up to', 'حتى'), 'red', T('Estimation d\'analystes', 'Analysts\' estimate', 'تقدير المحلّلين'), T('Inclut des mesures ponctuelles ; pas une prévision d\'arrivées', 'Includes one-time measures; not a forecast of arrivals', 'يشمل إجراءات استثنائية؛ وليس توقعًا لأعداد الوافدين'), T('ESTIMATION', 'ESTIMATE', 'تقدير'), 'red')])])

# ---------------------------------------------------------------- 37
SPECS['express-entree-tirage-francais-25-novembre-2026'] = dict(
    theme='b',
    title=T('Tirages « compétence en français » : le seuil CRS baisse', '"French proficiency" draws: the CRS cut-off is falling', 'جولات «الكفاءة في الفرنسية»: حدّ CRS الأدنى يتراجع'),
    sub=T('Score CRS minimal des trois derniers tirages (barres à partir de zéro)', 'Minimum CRS score of the last three draws (bars start at zero)', 'الحد الأدنى لنتيجة CRS في آخر ثلاث جولات (الأعمدة تبدأ من الصفر)'),
    src=IRCC,
    blocks=[('vbars', dict(max=435, rows=[
        (T('16 octobre', 'October 16', '16 أكتوبر'), 435, '435', 'navy', T('5 000 invitations', '5,000 invitations', '5,000 دعوة')),
        (T('27 octobre', 'October 27', '27 أكتوبر'), 407, '407', 'navy', T('5 000 invitations', '5,000 invitations', '5,000 دعوة')),
        (T('25 novembre', 'November 25', '25 نوفمبر'), 401, '401', 'red', T('6 000 invitations', '6,000 invitations', '6,000 دعوة'))]))])

# ---------------------------------------------------------------- 38
SPECS['parlement-motion-rejetee-plan-niveaux-2027-25-novembre-2026'] = dict(
    theme='b',
    title=T('Plan d\'immigration 2027 : du plan au vote', '2027 immigration plan: from plan to vote', 'خطة الهجرة 2027: من الخطة إلى التصويت'),
    sub=T('Canada, novembre 2026', 'Canada, November 2026', 'كندا، نوفمبر 2026'),
    src=[T('IRCC (communiqué du 5 novembre 2026)', 'IRCC (announcement of November 5, 2026)', 'IRCC (بيان 5 نوفمبر 2026)'),
         T('Chambre des communes du Canada (vote n° 205, 25 novembre 2026)', 'House of Commons of Canada (vote no. 205, November 25, 2026)', 'مجلس العموم الكندي (التصويت رقم 205، 25 نوفمبر 2026)')],
    blocks=[('ledger', [
        (T('5 nov.', 'Nov 5', '5 نوفمبر'), None, 'navy', T('Plan 2027-2029 publié', '2027-2029 plan published', 'نشر خطة 2027-2029'), T('Cible de 380 000 résidents permanents par an ; mesure temporaire : jusqu\'à 200 000 personnes déjà au Canada', 'Target of 380,000 permanent residents a year; temporary measure: up to 200,000 people already in Canada', 'هدف 380,000 مقيم دائم سنويًا؛ وإجراء مؤقت: حتى 200,000 شخص موجودين في كندا'), T('PUBLIÉ', 'PUBLISHED', 'منشورة')),
        (T('24 nov.', 'Nov 24', '24 نوفمبر'), None, 'navy', T('Débat à la Chambre des communes', 'Debate in the House of Commons', 'نقاش في مجلس العموم'), T('Motion conservatrice demandant de rejeter le plan', 'Conservative motion asking to reject the plan', 'اقتراح من المحافظين يطالب برفض الخطة'), T('DÉBAT', 'DEBATE', 'نقاش')),
        (T('25 nov.', 'Nov 25', '25 نوفمبر'), None, 'red', T('Motion rejetée : 175 contre, 154 pour', 'Motion defeated: 175 against, 154 in favour', 'رفض الاقتراح: 175 ضد و154 مع'), T('Le plan reste inchangé', 'The plan remains unchanged', 'تبقى الخطة دون تغيير'), T('REJETÉE', 'DEFEATED', 'مرفوض'), 'red')])])


# ---------------------------------------------------------------- 39
def _stim(lang):
    rows = [(T('Gestionnaires en architecture et en sciences', 'Architecture and science managers', 'مديرو الهندسة المعمارية والعلوم'), '20011'),
            (T('Spécialistes en cybersécurité', 'Cybersecurity specialists', 'متخصصو الأمن السيبراني'), '21220'),
            (T('Ingénieurs civils', 'Civil engineers', 'المهندسون المدنيون'), '21300'),
            (T('Ingénieurs mécaniciens', 'Mechanical engineers', 'المهندسون الميكانيكيون'), '21301'),
            (T('Ingénieurs électriciens et électroniciens', 'Electrical and electronics engineers', 'مهندسو الكهرباء والإلكترونيات'), '21310'),
            (T('Ingénieurs d\'industrie et de fabrication', 'Industrial and manufacturing engineers', 'مهندسو الصناعة والتصنيع'), '21321'),
            (T('Ingénieurs géologues', 'Geological engineers', 'المهندسون الجيولوجيون'), '21331'),
            (T('Technologues et techniciens en génie civil', 'Civil engineering technologists and technicians', 'تقنيو وفنيو الهندسة المدنية'), '22300'),
            (T('Technologues et techniciens en génie mécanique', 'Mechanical engineering technologists and technicians', 'تقنيو وفنيو الهندسة الميكانيكية'), '22301'),
            (T('Technologues et techniciens en génie électrique et électronique', 'Electrical and electronics engineering technologists and technicians', 'تقنيو وفنيو الهندسة الكهربائية والإلكترونية'), '22310'),
            (T('Agents et courtiers d\'assurance', 'Insurance agents and brokers', 'وكلاء ووسطاء التأمين'), '63100')]
    tb = ''.join(f'<tr><td style="padding:7px 4px;border-bottom:1px solid #ddd3bb;font-size:16px">{e(a, lang)}</td><td dir="ltr" style="padding:7px 4px;border-bottom:1px solid #ddd3bb;font-size:16px;text-align:end;color:#46506a">{c}</td></tr>' for a, c in rows)
    right = (f'<div><table style="width:100%;border-collapse:collapse"><tr><th style="text-align:start;font-size:17px;padding:4px;border-bottom:3px solid #15233e">{e(T("Professions admissibles", "Eligible occupations", "المهن المؤهَّلة"), lang)}</th>'
             f'<th style="text-align:end;font-size:17px;padding:4px;border-bottom:3px solid #15233e">{e(T("CNP", "NOC", "NOC"), lang)}</th></tr>{tb}</table></div>')
    left = (f'<div><div style="border-top:3px solid #15233e;padding-top:4px"><div style="font-family:Lora,serif;font-weight:700;font-size:62px;line-height:1.1;color:#e2252b">600</div>'
            f'<div style="font-size:18px">{e(T("invitations à présenter une demande", "invitations to apply", "دعوة لتقديم طلب"), lang)}</div></div>'
            f'<div style="border-top:3px solid #15233e;padding-top:4px;margin-top:14px"><div style="font-family:Lora,serif;font-weight:700;font-size:62px;line-height:1.1">547</div>'
            f'<div style="font-size:18px">{e(T("score CRS minimal", "minimum CRS score", "الحد الأدنى لنتيجة CRS"), lang)}</div></div>'
            f'<div style="background:#fbf7ec;padding:12px 16px;margin-top:14px;font-size:15.5px;line-height:1.4">{e(T("<b>Expérience requise :</b> au moins 12 mois à temps plein (ou l\'équivalent) dans une seule de ces professions, au cours des 3 dernières années, au Canada ou à l\'étranger.", "<b>Experience required:</b> at least 12 months full-time (or equivalent) in one of these occupations only, within the last 3 years, in Canada or abroad.", "<b>الخبرة المطلوبة:</b> 12 شهرًا على الأقل بدوام كامل (أو ما يعادله) في إحدى هذه المهن فقط، خلال السنوات الثلاث الأخيرة، داخل كندا أو خارجها."), lang)}</div></div>')
    return f'<div class="blk" style="display:grid;grid-template-columns:330px 1fr;gap:34px">{left}{right}</div>'


SPECS['express-entree-tirage-stim-26-novembre-2026'] = dict(
    theme='b',
    title=T('Entrée express : tirage STIM du 26 novembre 2026', 'Express Entry: STEM draw of November 26, 2026', 'الدخول السريع: جولة STEM بتاريخ 26 نوفمبر 2026'),
    sub=T('Premier tirage de la catégorie STIM depuis avril 2024', 'First STEM category draw since April 2024', 'أول جولة لفئة STEM منذ أبريل 2024'),
    src=IRCC,
    blocks=[('raw', _stim), ('fine', T('Aucune invitation garantie.', 'No invitation is guaranteed.', 'لا توجد دعوة مضمونة.'))])


# ---------------------------------------------------------------- 40
SPECS['residents-temporaires-prevision-5-5-pour-cent-fin-2027-26-novembre-2026'] = dict(
    theme='b',
    title=T('Résidents temporaires : part de la population', 'Temporary residents: share of the population', 'المقيمون المؤقتون: حصتهم من السكان'),
    sub=T('Canada. Constat, prévision et cible', 'Canada. Observed, forecast and target', 'كندا. الواقع والتوقع والهدف'),
    src=[T('Statistique Canada (estimations)', 'Statistics Canada (estimates)', 'إحصاءات كندا (تقديرات)'), T('ministre de l\'Immigration, comité de la Chambre des communes, 26 novembre 2026', 'Immigration Minister, House of Commons committee, November 26, 2026', 'وزير الهجرة، لجنة مجلس العموم، 26 نوفمبر 2026')],
    blocks=[('vbars', dict(max=7.4, wide=True, rows=[
        (T('1er oct. 2024', 'Oct 1, 2024', '1 أكتوبر 2024'), 7.4, T('7,4 %', '7.4%', '7.4%'), 'navy', T('Sommet', 'Peak', 'الذروة')),
        (T('1er juillet 2026', 'July 1, 2026', '1 يوليو 2026'), 6.7, T('6,7 %', '6.7%', '6.7%'), 'navy', T('Dernière estimation', 'Latest estimate', 'آخر تقدير')),
        (T('Fin 2027', 'End of 2027', 'نهاية 2027'), 5.5, T('≤ 5,5 %', '≤ 5.5%', '\u200e≤ 5.5%\u200e'), 'hatch', T('Prévision', 'Forecast', 'توقع')),
        (T('Fin 2027', 'End of 2027', 'نهاية 2027'), 5.0, T('≤ 5 %', '≤ 5%', '\u200e≤ 5%\u200e'), 'outline', T('Cible du gouvernement', 'Government target', 'هدف الحكومة'))]))])


# ---------------------------------------------------------------- 41
def _frais(lang):
    rows = [(T('Rétablissement du statut (visiteur, travailleur, étudiant)', 'Restoration of status (visitor, worker, student)', 'استعادة الوضع (زائر، عامل، طالب)'), 246.25, 250.50),
            (T('Travailleur : rétablissement + permis de travail', 'Worker: restoration + work permit', 'عامل: استعادة الوضع + تصريح العمل'), 401.25, 405.50),
            (T('Étudiant : rétablissement + permis d\'études', 'Student: restoration + study permit', 'طالب: استعادة الوضع + تصريح الدراسة'), 396.25, 400.50),
            (T('Autorisation de revenir au Canada', 'Authorization to return to Canada', 'إذن العودة إلى كندا'), 492.50, 501.00),
            (T('Réadaptation, criminalité', 'Rehabilitation, criminality', 'إعادة التأهيل، السوابق الجنائية'), 246.25, 250.50)]
    hd = [T('Frais', 'Fee', 'الرسوم'), T('Avant', 'Before', 'قبل'), T('Dès le 1er déc.', 'From Dec 1', 'اعتبارًا من 1 ديسمبر')]
    th = (f'<th style="text-align:start;padding:6px 4px;border-bottom:3px solid #15233e;font-size:17px">{e(hd[0], lang)}</th><th style="text-align:end;padding:6px 4px;border-bottom:3px solid #15233e;font-size:17px">{e(hd[1], lang)}</th>'
          f'<th style="text-align:end;padding:6px 4px;border-bottom:3px solid #15233e;font-size:17px;color:#e2252b">{e(hd[2], lang)}</th>')
    body = ''.join(f'<tr><td style="padding:15px 4px;border-bottom:1px solid #ddd3bb;font-size:19px">{e(a, lang)}</td><td style="padding:15px 4px;border-bottom:1px solid #ddd3bb;text-align:end;font-size:19px;white-space:nowrap">{e(money(b), lang)}</td>'
                   f'<td style="padding:15px 4px;border-bottom:1px solid #ddd3bb;text-align:end;font-size:21px;font-weight:700;color:#e2252b;white-space:nowrap">{e(money(c), lang)}</td></tr>' for a, b, c in rows)
    return f'<div class="blk"><table style="width:100%;border-collapse:collapse"><tr>{th}</tr>{body}</table></div>'


SPECS['frais-ircc-retablissement-statut-1er-decembre-2026'] = dict(
    theme='b',
    title=T('Frais d\'IRCC : ce qui change le 1er décembre 2026', 'IRCC fees: what changes on December 1, 2026', 'رسوم IRCC: ما الذي يتغيّر في 1 ديسمبر 2026'),
    sub=T('Frais de rétablissement du statut et d\'interdiction de territoire (dollars canadiens)', 'Fees for restoration of status and inadmissibility (Canadian dollars)', 'رسوم استعادة الوضع وعدم القبول للدخول (بالدولار الكندي)'),
    src=T('IRCC, modifications des frais (page mise à jour le 25 novembre 2026)', 'IRCC, fee changes (page updated on November 25, 2026)', 'IRCC، تعديلات الرسوم (صفحة محدَّثة في 25 نوفمبر 2026)'),
    blocks=[('raw', _frais)])


# ---------------------------------------------------------------- 42
def _etudes(lang):
    prov = [(T('Ontario', 'Ontario', 'أونتاريو'), 104780, 'navy'), (T('Québec', 'Québec', 'كيبيك'), 93069, 'red'), (T('Colombie-Britannique', 'British Columbia', 'كولومبيا البريطانية'), 32596, 'navy'),
            (T('Alberta', 'Alberta', 'ألبرتا'), 32271, 'navy'), (T('Autres provinces et territoires', 'Other provinces and territories', 'المقاطعات والأقاليم الأخرى'), 46954, 'navy')]
    rows = ''.join(f'<div style="display:grid;grid-template-columns:200px 1fr 70px;gap:10px;align-items:center;margin:11px 0"><div style="font-size:16.5px">{e(a, lang)}</div>'
                   f'<div style="background:#e3dbc6;border-radius:3px;height:20px"><div style="width:{100 * v / 104780:.1f}%;background:{COL[c]};height:20px;border-radius:3px"></div></div><b style="font-size:16px;text-align:end">{n(v, lang)}</b></div>' for a, v, c in prov)
    right = (f'<div><div style="color:#e2252b;font-weight:700;font-size:20px;margin-bottom:10px">{e(T("Plafond : 309 670 demandes PAL/TAL, par province", "Cap: 309,670 PAL/TAL applications, by province", "السقف: 309,670 طلب PAL/TAL، بحسب المقاطعة"), lang)}</div>{rows}'
             f'<div style="font-size:15.5px;color:#46506a;margin-top:6px">{e(T("Allocations inchangées par rapport à 2026.", "Allocations unchanged from 2026.", "الحصص دون تغيير مقارنةً بعام 2026."), lang)}</div></div>')
    left = (f'<div><div style="color:#e2252b;font-weight:700;font-size:20px;margin-bottom:10px">{e(T("Cible : jusqu\'à 403 000 permis délivrés (2026 : 408 000)", "Target: up to 403,000 permits issued (2026: 408,000)", "الهدف: حتى 403,000 تصريح يُصدر (2026: 408,000)"), lang)}</div>'
            f'<div style="display:flex;height:46px;border-radius:6px;overflow:hidden"><div style="flex:150;background:#e2252b;color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center;font-size:18px">{n(150000, lang)}</div>'
            f'<div style="flex:253;background:#15233e;color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center;font-size:18px">{n(253000, lang)}</div></div>'
            f'<div style="font-size:16px;margin:8px 0 18px">{e(T("150 000 nouveaux arrivants · 253 000 prolongations", "150,000 new arrivals · 253,000 extensions", "150,000 وافد جديد · 253,000 تمديد"), lang)}</div>'
            f'<div style="font-size:16.5px;color:#26324c;line-height:1.45">{e(T("Ce chiffre est distinct du plafond de demandes ci-contre : il couvre tous les permis d\'études prévus.", "This figure is separate from the application cap shown alongside: it covers all planned study permits.", "هذا الرقم مختلف عن سقف الطلبات المجاور: فهو يشمل جميع تصاريح الدراسة المتوقعة."), lang)}</div></div>')
    return f'<div class="blk" style="display:grid;grid-template-columns:1fr 1.05fr;gap:40px;min-height:300px">{left}{right}</div>'


SPECS['permis-etudes-plafond-2027-1er-decembre-2026'] = dict(
    theme='b',
    title=T('Permis d\'études 2027 : plafond et cible annoncés par IRCC', 'Study permits 2027: cap and target announced by IRCC', 'تصاريح الدراسة 2027: السقف والهدف اللذان أعلنتهما IRCC'),
    sub=T('Avis du 1er décembre 2026', 'Notice of December 1, 2026', 'إشعار 1 ديسمبر 2026'),
    src=T('IRCC (canada.ca), avis du 1er décembre 2026', 'IRCC (canada.ca), notice of December 1, 2026', 'IRCC (canada.ca)، إشعار 1 ديسمبر 2026'),
    srcx=T('Aucune approbation garantie : un plafond ne prédit pas l\'issue d\'un dossier.', 'No approval is guaranteed: a cap does not predict the outcome of a file.', 'لا توجد موافقة مضمونة: السقف لا يتنبأ بنتيجة الملف.'),
    blocks=[('raw', _etudes)])

# ---------------------------------------------------------------- 43
SPECS['nouveau-brunswick-travailleurs-francophones-residence-12-mois-1er-decembre-2026'] = dict(
    theme='b',
    title=T('Nouveau-Brunswick : résidence minimale exigée', 'New Brunswick: minimum residence required', 'نيو برونزويك: مدة الإقامة الدنيا المطلوبة'),
    sub=T('Volets francophones de l\'initiative stratégique (PCNB), en vigueur depuis le 1er décembre 2026', 'Francophone streams of the strategic initiative (NBPNP), in force since December 1, 2026', 'مسارات الناطقين بالفرنسية ضمن المبادرة الاستراتيجية (NBPNP)، سارية منذ 1 ديسمبر 2026'),
    src=T('Gouvernement du Nouveau-Brunswick, avis importants (gnb.ca), décembre 2026', 'Government of New Brunswick, important notices (gnb.ca), December 2026', 'حكومة نيو برونزويك، إشعارات مهمة (gnb.ca)، ديسمبر 2026'),
    blocks=[
        ('bars', dict(lw=360, tw=520, max=12, ticks=[0, 6, 12], rows=[
            (T('Travailleurs francophones', 'Francophone workers', 'العمال الناطقون بالفرنسية'), 12, T('12 mois', '12 months', '12 شهرًا'), 'red'),
            (T('Francophones travaillant à distance', 'Francophones working remotely', 'الناطقون بالفرنسية العاملون عن بُعد'), 12, T('12 mois', '12 months', '12 شهرًا'), 'navy'),
            (T('Priorités francophones', 'Francophone priorities', 'أولويات الناطقين بالفرنسية'), 6, T('6 mois', '6 months', '6 أشهر'), 'navy', None, T('Diplômés seulement', 'Graduates only', 'الخريجون فقط'))])),
        ('raw', lambda lang: ('<div class="blk" style="background:#fff;border:1.5px solid #ddd3bb;border-radius:8px;padding:14px 20px;font-size:19px">'
                              f'<div style="font-weight:700;margin-bottom:8px">✓ {e(T("Invitation déjà reçue : l\'admissibilité ne change pas.", "Invitation already received: eligibility does not change.", "دعوة مستلمة بالفعل: لا تتغيّر الأهلية."), lang)}</div>'
                              f'<div style="font-weight:700;color:#e2252b">! {e(T("Déclaration d\'intérêt dans le bassin sans la durée requise : la retirer, puis en soumettre une nouvelle une fois admissible.", "Expression of interest in the pool without the required duration: withdraw it, then submit a new one once eligible.", "تصريح اهتمام في البنك دون المدة المطلوبة: يجب سحبه ثم تقديم تصريح جديد عند استيفاء الشرط."), lang)}</div></div>'))])


# ---------------------------------------------------------------- 44
def _ont(lang):
    rows = [(T('Général, TEER 0 à 3', 'General, TEER 0 to 3', 'عام، TEER 0 إلى 3'), 1798, 97, 'navy'), (T('Santé, TEER 0 à 3', 'Health, TEER 0 to 3', 'الصحة، TEER 0 إلى 3'), 1019, 89, 'navy'),
            (T('Francophones, TEER 0 à 3', 'Francophone, TEER 0 to 3', 'الناطقون بالفرنسية، TEER 0 إلى 3'), 96, 92, 'red'), (T('Santé, TEER 4 et 5', 'Health, TEER 4 and 5', 'الصحة، TEER 4 و5'), 50, 83, 'navy'),
            (T('Francophones, TEER 4 et 5', 'Francophone, TEER 4 and 5', 'الناطقون بالفرنسية، TEER 4 و5'), 9, 75, 'red')]
    tw = 520
    out = ''
    for a, v, s, c in rows:
        w = max(4, tw * v / 1798)
        big = w > 120
        lab = n(v, lang)
        bar = (f'<div style="width:{w:.0f}px;height:34px;background:{COL[c]};border-radius:3px;color:#fff;font-weight:700;font-size:17px;display:flex;align-items:center;justify-content:flex-end;padding-inline-end:8px">{lab if big else ""}</div>')
        outside = '' if big else f'<b style="font-size:17px;color:{COL[c]}">{lab}</b>'
        out += (f'<div style="display:grid;grid-template-columns:280px 1fr 90px;align-items:center;margin:13px 0"><div style="font-weight:700;font-size:19px">{e(a, lang)}</div>'
                f'<div style="display:flex;align-items:center;gap:10px">{bar}{outside}</div><div style="font-weight:700;font-size:20px;text-align:center">{s}</div></div>')
    hdr = f'<div style="text-align:end;padding-inline-end:6px;font-weight:700;font-size:14.5px;color:#46506a">{e(T("Score min.", "Min. score", "الحد الأدنى"), lang)}</div>'
    return f'<div class="blk">{hdr}{out}</div>'


SPECS['ontario-priorites-main-oeuvre-2972-invitations-1er-decembre-2026'] = dict(
    theme='b',
    title=T('Ontario : 2 972 invitations le 1er décembre 2026', 'Ontario: 2,972 invitations on December 1, 2026', 'أونتاريو: 2,972 دعوة في 1 ديسمبر 2026'),
    sub=T('Volet Priorités de main-d\'œuvre (OINP), cinq tirages, candidats déjà au Canada avec un permis valide', 'Workforce Priority stream (OINP), five draws, candidates already in Canada with a valid permit', 'مسار أولويات القوى العاملة (OINP)، خمس جولات، لمرشحين موجودين في كندا بتصريح ساري'),
    src=T('Ontario (ontario.ca), mises à jour 2026 du programme OINP', 'Ontario (ontario.ca), 2026 OINP updates', 'أونتاريو (ontario.ca)، تحديثات برنامج OINP لعام 2026'),
    blocks=[('raw', _ont),
            ('fine', T('Total : 2 972 invitations. Ces tirages passés ne disent rien des prochains ; aucune invitation n\'est garantie.', 'Total: 2,972 invitations. These past draws say nothing about future ones; no invitation is guaranteed.', 'المجموع: 2,972 دعوة. هذه الجولات السابقة لا تدل على القادمة؛ ولا توجد دعوة مضمونة.'))])


# ---------------------------------------------------------------- 45
def _tl_alt(items, lang, h=330):
    """Chronologie avec textes alternés au-dessus / en dessous de la ligne."""
    pos = [16.7, 50, 83.3]
    out = f'<div style="position:relative;height:{h}px;margin-top:10px"><div style="position:absolute;top:{h // 2 - 2}px;left:3%;right:3%;height:5px;background:#15233e;border-radius:3px"></div>'
    for i, (d, t, c, above) in enumerate(items):
        x = pos[i]
        out += f'<div style="position:absolute;top:{h // 2 - 13}px;inset-inline-start:calc({x}% - 14px);width:28px;height:28px;border-radius:50%;background:#e2252b;border:6px solid #f1ebde;box-sizing:border-box"></div>'
        blk = (f'<div style="position:absolute;width:300px;inset-inline-start:calc({x}% - 150px);text-align:center;{"bottom:" + str(h // 2 + 30) + "px" if above else "top:" + str(h // 2 + 30) + "px"}">'
               f'<b style="font-family:Lora,serif;font-size:21px;color:#e2252b;display:block">{e(d, lang)}</b><span style="font-size:17.5px;line-height:1.35;color:#26324c;display:block;margin-top:4px">{e(t, lang)}</span></div>')
        out += blk
    return out + '</div>'


SPECS['pstq-traitement-demandes-mars-avril-2026-25-novembre-2026'] = dict(
    theme='b',
    title=T('PSTQ : ce que Québec indique sur le traitement', 'PSTQ: what Québec says about processing', 'PSTQ: ما تذكره كيبيك بشأن المعالجة'),
    sub=T('Page « Présenter une demande » du Gouvernement du Québec, information du 25 novembre 2026', 'Québec government\'s "Submit an application" page, information of November 25, 2026', 'صفحة «تقديم طلب» لدى حكومة كيبيك، معلومات 25 نوفمبر 2026'),
    src='quebec.ca',
    srcx=T('Le délai court depuis la réception de la demande, pas depuis l\'invitation. Aucune approbation garantie.', 'The delay runs from receipt of the application, not from the invitation. No approval is guaranteed.', 'تُحتسب المدة منذ استلام الطلب وليس منذ الدعوة. ولا توجد موافقة مضمونة.'),
    blocks=[('raw', lambda lang: _tl_alt([
        (T('Mars et avril 2026', 'March and April 2026', 'مارس وأبريل 2026'), T('Demandes de sélection permanente reçues, en cours d\'examen', 'Permanent selection applications received, under review', 'طلبات الاختيار الدائم المستلمة، قيد الدراسة'), 'red', True),
        (T('13 mai 2026', 'May 13, 2026', '13 مايو 2026'), T('Priorité aux travailleurs temporaires dont le permis est échu ou arrive à échéance', 'Priority for temporary workers whose permit has expired or is about to expire', 'الأولوية للعمال المؤقتين الذين انتهى تصريحهم أو أوشك على الانتهاء'), 'red', False),
        (T('25 novembre 2026', 'November 25, 2026', '25 نوفمبر 2026'), T('Information mise à jour par Québec ; aucun délai chiffré affiché', 'Information updated by Québec; no specific timeframe shown', 'معلومات محدَّثة من كيبيك؛ ولا يوجد أي أجل محدد معلن'), 'red', True)], lang))])


# ---------------------------------------------------------------- 46
def _pnp(lang):
    rows = [(T('23 novembre 2026', 'November 23, 2026', '23 نوفمبر 2026'), 1999, 'red', '673'), (T('7 décembre 2026', 'December 7, 2026', '7 ديسمبر 2026'), 717, 'navy', '688')]
    hd = lambda t: f'<div style="font-size:15px;letter-spacing:.08em;color:#46506a">{e(t, lang)}</div>'
    out = f'<div style="display:grid;grid-template-columns:230px 1fr 130px;gap:14px;align-items:center">{hd(T("DATE", "DATE", "التاريخ"))}{hd(T("INVITATIONS", "INVITATIONS", "الدعوات"))}{hd(T("CRS MINIMUM", "MINIMUM CRS", "أدنى CRS"))}'
    for d, v, c, s in rows:
        w = 520 * v / 1999
        out += (f'<div style="font-family:Lora,serif;font-weight:700;font-size:22px">{e(d, lang)}</div>'
                f'<div><div style="width:{w:.0f}px;height:44px;background:{COL[c]};border-radius:3px;color:#fff;font-weight:700;font-size:19px;display:flex;align-items:center;padding-inline-start:12px">{n(v, lang)}</div></div>'
                f'<div style="font-weight:700;font-size:28px;color:#e2252b">{s}</div>')
    return f'<div class="blk" style="margin-top:34px">{out}</div></div>'


SPECS['express-entree-tirage-pnp-7-decembre-2026'] = dict(
    theme='b',
    title=T('Tirages Entrée express : candidats des provinces', 'Express Entry draws: provincial nominees', 'جولات الدخول السريع: مرشحو المقاطعات'),
    sub=T('Invitations et score CRS minimum, deux derniers tirages PNP', 'Invitations and minimum CRS score, last two PNP draws', 'الدعوات والحد الأدنى لنتيجة CRS، آخر جولتين لبرنامج PNP'),
    src=IRCC,
    srcx=T('Le score minimum varie d\'un tirage à l\'autre et ne garantit aucun résultat.', 'The minimum score varies from one draw to another and does not guarantee any result.', 'يختلف الحد الأدنى للنتيجة من جولة إلى أخرى ولا يضمن أي نتيجة.'),
    blocks=[('raw', _pnp)])

# ---------------------------------------------------------------- 47
MO = lambda v: T(f'{v} mois', f'{v} months', (f'{v} أشهر' if 3 <= v <= 10 else f'{v} شهرًا'))
SPECS['delais-traitement-ircc-7-decembre-2026'] = dict(
    theme='b',
    title=T('Délais de traitement IRCC au 7 décembre 2026', 'IRCC processing times as of December 7, 2026', 'مدد معالجة IRCC حتى 7 ديسمبر 2026'),
    sub=T('Estimations affichées, en mois — pas des décisions ni des garanties', 'Displayed estimates, in months — not decisions or guarantees', 'تقديرات معروضة بالأشهر — وليست قرارات ولا ضمانات'),
    src=T('IRCC (canada.ca), outil de délais de traitement au 7 décembre 2026', 'IRCC (canada.ca), processing times tool as of December 7, 2026', 'IRCC (canada.ca)، أداة مدد المعالجة حتى 7 ديسمبر 2026'),
    srcx=T('Aucun délai garanti.', 'No timeframe is guaranteed.', 'لا توجد مدة مضمونة.'),
    blocks=[('bars', dict(lw=400, tw=420, max=34, rows=[
        (T('Expérience canadienne (CEC)', 'Canadian Experience Class (CEC)', 'التجربة الكندية (CEC)'), 6, MO(6), 'red'),
        (T('Travailleurs qualifiés (fédéral)', 'Skilled workers (federal)', 'العمال المهرة (فيدرالي)'), 9, MO(9), 'red'),
        (T('Candidats des provinces via Entrée express', 'Provincial nominees via Express Entry', 'مرشحو المقاطعات عبر الدخول السريع'), 7, MO(7), 'red'),
        (T('PSTQ (Québec)', 'PSTQ (Québec)', 'PSTQ (كيبيك)'), 11, MO(11), 'red'),
        (T('Candidats des provinces, hors Entrée express', 'Provincial nominees, outside Express Entry', 'مرشحو المقاطعات، خارج الدخول السريع'), 13, MO(13), 'red', T('12 mois avant', '12 months before', 'سابقًا: 12 شهرًا')),
        (T('Conjoint hors du Canada, hors Québec', 'Spouse outside Canada, outside Québec', 'الزوج/الزوجة خارج كندا، خارج كيبيك'), 18, MO(18), 'red', T('19 mois avant', '19 months before', 'سابقًا: 19 شهرًا')),
        (T('Conjoint hors du Canada, au Québec', 'Spouse outside Canada, in Québec', 'الزوج/الزوجة خارج كندا، في كيبيك'), 34, MO(34), 'red')]))])


# ---------------------------------------------------------------- 48
def _kv(lang):
    rows = [(T('INVITATIONS', 'INVITATIONS', 'الدعوات'), '<div style="font-family:Lora,serif;font-weight:700;font-size:92px;line-height:1.1;color:#e2252b">' + n(6000, lang) + '</div>'),
            (T('SCORE CRS MINIMUM', 'MINIMUM CRS SCORE', 'الحد الأدنى لنتيجة CRS'), '<div style="font-family:Lora,serif;font-weight:700;font-size:50px">550</div>'),
            (T('DÉPARTAGE À 550', 'TIE-BREAK AT 550', 'كسر التعادل عند 550'), f'<div style="font-family:Lora,serif;font-weight:700;font-size:26px">{e(T("profil créé avant le 30 novembre 2026, 07:58:29 UTC", "profile created before November 30, 2026, 07:58:29 UTC", "ملف أُنشئ قبل 30 نوفمبر 2026، 07:58:29 UTC"), lang)}</div>')]
    out = ''.join(f'<div style="display:grid;grid-template-columns:330px 1fr;align-items:center;border-bottom:1.5px solid #ddd3bb;padding:12px 0"><div style="font-size:18px;letter-spacing:.06em;color:#46506a">{e(a, lang)}</div><div>{b}</div></div>' for a, b in rows)
    return f'<div class="blk" style="margin-top:34px">{out}</div>'


SPECS['express-entree-tirage-cec-9-decembre-2026'] = dict(
    theme='b',
    title=T('Tirage Entrée express du 9 décembre 2026', 'Express Entry draw of December 9, 2026', 'جولة الدخول السريع بتاريخ 9 ديسمبر 2026'),
    sub=T('Catégorie Expérience canadienne', 'Canadian Experience Class', 'فئة التجربة الكندية'),
    src=IRCC,
    blocks=[('raw', _kv), ('fine', T('Aucune invitation n\'est garantie.', 'No invitation is guaranteed.', 'لا توجد دعوة مضمونة.'))])


# ---------------------------------------------------------------- 49
def _tl3(items, lang):
    cols = ''
    for d, t, c in items:
        cols += (f'<div style="position:relative;padding-top:26px"><div style="position:absolute;top:0;inset-inline-start:0;width:18px;height:18px;border-radius:50%;background:{COL[c]}"></div>'
                 f'<b style="font-family:Lora,serif;font-size:23px;color:{COL[c] if c == "red" else "#15233e"};display:block;margin-top:2px">{e(d, lang)}</b><span style="font-size:17px;color:#46506a;display:block;margin-top:4px;padding-inline-end:20px">{e(t, lang)}</span></div>')
    return f'<div style="position:relative;display:grid;grid-template-columns:repeat(3,1fr);gap:18px"><div style="position:absolute;top:7px;inset-inline:0;height:3px;background:#15233e"></div>{cols}</div>'


def _cnp(lang):
    tl = _tl3([(T('4 décembre 2026', 'December 4, 2026', '4 ديسمبر 2026'), T('La CNP 2026 est publiée', 'NOC 2026 is published', 'نُشر تصنيف NOC 2026'), 'navy'),
               (T('Aujourd\'hui', 'Today', 'اليوم'), T('La CNP 2021 reste utilisée', 'NOC 2021 is still used', 'لا يزال NOC 2021 هو المعتمد'), 'red'),
               (T('Pas avant l\'automne 2027', 'Not before autumn 2027', 'ليس قبل خريف 2027'), T('Passage attendu dans les programmes du ministère', 'Switch expected in the department\'s programs', 'الانتقال متوقع في برامج الوزارة'), 'navy')], lang)
    ex = [(T('Concepteur d\'interfaces utilisateur', 'User interface designer', 'مصمم واجهات المستخدم'), '21232', 1, '52120', 2),
          (T('Certains jardiniers et paysagistes', 'Some gardeners and landscapers', 'بعض البستانيين ومنسقي الحدائق'), '22114', 2, '85121', 5),
          (T('Aide-éducateur à la petite enfance', 'Early childhood educator assistant', 'مساعد مربّي الطفولة المبكرة'), '42202', 2, '43101', 3)]
    A = '←' if lang == 'ar' else '→'
    rows = ''.join(f'<div style="display:grid;grid-template-columns:1.3fr 1fr 40px 1fr;align-items:center;border-bottom:1px solid #ddd3bb;padding:12px 0;font-size:18px"><div>{e(a, lang)}</div>'
                   f'<div><b style="font-family:Lora,serif;font-size:22px" dir="ltr">{o}</b> <span style="color:#46506a;font-size:16px">· {e(T("FÉER", "TEER", "TEER"), lang)} {fo}</span></div><div style="color:#46506a;text-align:center">{A}</div>'
                   f'<div><b style="font-family:Lora,serif;font-size:22px;color:#e2252b" dir="ltr">{nw}</b> <span style="color:#46506a;font-size:16px">· {e(T("FÉER", "TEER", "TEER"), lang)} {fn}</span></div></div>' for a, o, fo, nw, fn in ex)
    return (f'<div class="blk" style="margin-top:26px">{tl}</div><div class="blk" style="margin-top:36px"><div style="font-size:15px;letter-spacing:.08em;color:#46506a;margin-bottom:4px">'
            f'{e(T("EXEMPLES DE CHANGEMENTS DE CODE", "EXAMPLES OF CODE CHANGES", "أمثلة على تغيّر الرموز"), lang)}</div>{rows}</div>')


SPECS['cnp-2026-nouvelle-classification-professions-4-decembre-2026'] = dict(
    theme='b',
    title=T('CNP 2026 : ce qui change, et quand', 'NOC 2026: what changes, and when', 'NOC 2026: ما الذي يتغيّر ومتى'),
    src=T('Emploi et Développement social Canada (noc.esdc.gc.ca)', 'Employment and Social Development Canada (noc.esdc.gc.ca)', 'وزارة التوظيف والتنمية الاجتماعية الكندية (noc.esdc.gc.ca)'),
    blocks=[('raw', _cnp)])


# ---------------------------------------------------------------- 50
def _peq(lang):
    tl = _tl3([(T('2 juillet – 31 octobre 2026', 'July 2 – October 31, 2026', '2 يوليو – 31 أكتوبر 2026'), T('Réception des demandes au PEQ', 'PEQ application intake', 'استقبال طلبات PEQ'), 'navy'),
               (T('10 décembre 2026', 'December 10, 2026', '10 ديسمبر 2026'), T('Québec annonce qu\'il n\'y aura pas de deuxième période', 'Québec announces there will be no second intake period', 'كيبيك تعلن أنه لن تكون هناك فترة استقبال ثانية'), 'red'),
               (T('2 février 2027', 'February 2, 2027', '2 فبراير 2027'), T('Dépôt prévu du Plan d\'immigration 2027', 'Immigration Plan 2027 expected to be tabled', 'موعد متوقع لإيداع خطة الهجرة 2027'), 'navy')], lang)
    stats = (f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:30px;margin-top:6px"><div><div style="font-family:Lora,serif;font-weight:700;font-size:54px;color:#46506a;line-height:1.1">{e(T("8 000 à 12 000", "8,000 to 12,000", "من 8,000 إلى 12,000"), lang)}</div>'
             f'<div style="font-size:18px;color:#46506a;margin-top:10px">{e(T("attendues par le gouvernement", "expected by the government", "متوقعة بحسب الحكومة"), lang)}</div></div>'
             f'<div><div style="font-family:Lora,serif;font-weight:700;font-size:54px;color:#e2252b;line-height:1.1">{e(T("plus de 12 000", "more than 12,000", "أكثر من 12,000"), lang)}</div>'
             f'<div style="font-size:18px;color:#46506a;margin-top:10px">{e(T("reçues en juillet et août seulement", "received in July and August alone", "استُلمت في يوليو وأغسطس فقط"), lang)}</div></div></div>')
    return (f'<div class="blk" style="margin-top:30px">{tl}</div><div class="blk" style="margin-top:40px"><div style="font-size:15px;letter-spacing:.08em;color:#46506a;margin-bottom:8px">'
            f'{e(T("DEMANDES AU PEQ", "PEQ APPLICATIONS", "طلبات PEQ"), lang)}</div>{stats}</div>')


SPECS['quebec-peq-pas-de-deuxieme-periode-10-decembre-2026'] = dict(
    theme='b',
    title=T('PEQ : pas de deuxième période de réception', 'PEQ: no second intake period', 'PEQ: لا فترة استقبال ثانية'),
    src=T('gouvernement du Québec (quebec.ca)', 'Government of Québec (quebec.ca)', 'حكومة كيبيك (quebec.ca)'),
    blocks=[('raw', _peq)])


# ---------------------------------------------------------------- 51
def _jum(lang):
    ban = f'<div style="background:#e2252b;color:#fff;font-weight:700;font-size:21px;padding:16px 22px;margin-top:20px">{e(T("Depuis le 9 décembre 2026 : le service Jumelage-emploi est terminé", "Since December 9, 2026: the Job Match service has ended", "منذ 9 ديسمبر 2026: انتهت خدمة Job Match"), lang)}</div>'
    def col(title, big, c):
        return (f'<div style="border-top:3px solid {COL[c]};padding-top:14px"><b style="font-family:Lora,serif;font-size:25px;color:{COL[c]}">{e(title, lang)}</b>'
                f'<div style="font-family:Lora,serif;font-weight:700;font-size:70px;line-height:1.1;color:{COL[c]};margin-top:8px">{e(big, lang)}</div>'
                f'<div style="font-size:17.5px;color:#46506a">{e(T("consécutives au minimum, dans les 3 mois avant la demande", "consecutive at minimum, within the 3 months before the application", "متتالية على الأقل، خلال الأشهر الثلاثة التي تسبق الطلب"), lang)}</div>'
                f'<div style="font-size:20px;margin-top:12px;line-height:1.4">{e(T("Guichet-Emplois + au moins 2 autres méthodes de recrutement", "Job Bank + at least 2 other recruitment methods", "بنك الوظائف (Job Bank) + طريقتان أخريان على الأقل للتوظيف"), lang)}</div></div>')
    cols = f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:42px;margin-top:30px">{col(T("Volet à salaire élevé", "High-wage stream", "مسار الأجور المرتفعة"), T("4 semaines", "4 weeks", "4 أسابيع"), "navy")}{col(T("Volet à bas salaire", "Low-wage stream", "مسار الأجور المنخفضة"), T("8 semaines", "8 weeks", "8 أسابيع"), "red")}</div>'
    bot = f'<div style="font-weight:700;font-size:19px;margin-top:30px">{e(T("Dans les deux volets : les candidatures reçues par « Candidature directe » doivent être examinées.", "In both streams: applications received through “Direct Apply” must be reviewed.", "في المسارين: يجب فحص الطلبات الواردة عبر «Direct Apply»."), lang)}</div>'
    return ban + cols + bot


SPECS['eimt-fin-jumelage-emploi-9-decembre-2026'] = dict(
    theme='b',
    title=T('EIMT : ce qui change, ce qui reste', 'LMIA: what changes, what stays', 'LMIA: ما الذي يتغيّر وما الذي يبقى'),
    src=T('Canada.ca, pages modifiées le 9 décembre 2026', 'Canada.ca, pages modified on December 9, 2026', 'Canada.ca، صفحات عُدّلت في 9 ديسمبر 2026'),
    srcx=T('Exigences générales, exceptions possibles.', 'General requirements, exceptions possible.', 'متطلبات عامة، وقد توجد استثناءات.'),
    blocks=[('raw', _jum)])

# ---------------------------------------------------------------- 52
SPECS['entree-express-cec-candidats-non-invites-13-decembre-2026'] = dict(
    theme='b',
    title=T('Bassin Entrée express au 6 décembre 2026', 'Express Entry pool as of December 6, 2026', 'بنك الدخول السريع حتى 6 ديسمبر 2026'),
    sub=T('235 802 profils, répartis par score CRS', '235,802 profiles, broken down by CRS score', '235,802 ملفًا، موزعة بحسب نتيجة CRS'),
    src=T('IRCC, rondes d\'invitations d\'Entrée express (canada.ca)', 'IRCC, Express Entry rounds of invitations (canada.ca)', 'IRCC، جولات دعوات الدخول السريع (canada.ca)'),
    blocks=[('bars', dict(lw=170, tw=620, max=70000, rows=[
        (T('601 à 1 200', '601 to 1,200', '601 إلى 1,200'), 779, NT(779), 'gray'),
        (T('501 à 600', '501 to 600', '501 إلى 600'), 46437, NT(46437), 'red', T('◄ seuil du 9 décembre : 550 points', '◄ December 9 cut-off: 550 points', '► حدّ 9 ديسمبر: 550 نقطة')),
        (T('451 à 500', '451 to 500', '451 إلى 500'), 66437, NT(66437), 'gray'),
        (T('401 à 450', '401 to 450', '401 إلى 450'), 53176, NT(53176), 'gray'),
        (T('351 à 400', '351 to 400', '351 إلى 400'), 45586, NT(45586), 'gray'),
        (T('301 à 350', '301 to 350', '301 إلى 350'), 16290, NT(16290), 'gray'),
        (T('0 à 300', '0 to 300', '0 إلى 300'), 7097, NT(7097), 'gray')]))])
