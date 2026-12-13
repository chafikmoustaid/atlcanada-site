from render import T, NT

IRCC = 'IRCC (canada.ca)'
QC = 'quebec.ca'
pts = lambda v: T(f'{v} points', f'{v} points', f'{v} نقطة')
INV = lambda v, fr, en: None
def inv(v):
    from render import n
    return T('· ' + n(v, 'fr') + ' invitations', '· ' + n(v, 'en') + ' invitations', '· ' + n(v, 'en') + ' دعوة')
GAR = T('Une invitation n\'est pas une garantie de résidence permanente.', 'An invitation is not a guarantee of permanent residence.', 'الدعوة ليست ضمانًا للحصول على الإقامة الدائمة.')
CATSEUIL = T('Chaque catégorie a son propre seuil : un score plus bas ne veut pas dire un tirage « plus facile » pour tous.',
             'Each category has its own cut-off: a lower score does not mean an "easier" draw for everyone.',
             'لكل فئة حدّها الأدنى الخاص: انخفاض النتيجة لا يعني أن الجولة «أسهل» للجميع.')

SPECS = {}

SPECS['entree-express-baremes-3-novembre-2026'] = dict(
    title=T('Entrée express : les points pour les professions à salaire élevé', 'Express Entry: points for high-wage occupations', 'الدخول السريع: نقاط المهن ذات الأجر المرتفع'),
    sub=T('Barème publié par IRCC · en vigueur le 3 novembre 2026 (pas encore appliqué)', 'Scale published by IRCC · in force on November 3, 2026 (not yet applied)', 'السلّم المنشور من IRCC · ساري المفعول في 3 نوفمبر 2026 (لم يُطبَّق بعد)'),
    src=IRCC,
    blocks=[
        ('bars', dict(title=T('Offre d\'emploi qualifiante', 'Qualifying job offer', 'عرض عمل مؤهِّل'), lw=170, tw=520, max=100, rows=[
            (T('≥ 1,3 ×', '≥ 1.3×', '\u200e≥ 1.3 ×\u200e'), 50, pts(50), 'red'),
            (T('≥ 1,5 ×', '≥ 1.5×', '\u200e≥ 1.5 ×\u200e'), 70, pts(70), 'red'),
            (T('≥ 2 ×', '≥ 2×', '\u200e≥ 2 ×\u200e'), 100, pts(100), 'red')])),
        ('bars', dict(title=T('Au moins 12 mois d\'expérience canadienne dans la profession', 'At least 12 months of Canadian experience in the occupation', '12 شهرًا على الأقل من الخبرة الكندية في المهنة'), lw=170, tw=520, max=100, rows=[
            (T('≥ 1,3 ×', '≥ 1.3×', '\u200e≥ 1.3 ×\u200e'), 20, pts(20), 'navy'),
            (T('≥ 1,5 ×', '≥ 1.5×', '\u200e≥ 1.5 ×\u200e'), 40, pts(40), 'navy'),
            (T('≥ 2 ×', '≥ 2×', '\u200e≥ 2 ×\u200e'), 70, pts(70), 'navy')])),
        ('fine', T('« × » = salaire médian de la profession par rapport au salaire médian de l\'ensemble des travailleurs canadiens (et non le salaire du candidat).',
                   '"×" = the occupation\'s median wage compared with the median wage of all Canadian workers (not the candidate\'s own wage).',
                   '«×» = الأجر الوسيط للمهنة مقارنةً بالأجر الوسيط لجميع العاملين في كندا (وليس أجر المرشح).')),
        ('note', [
            T('Les deux voies ne s\'additionnent pas : IRCC retient la plus avantageuse.', 'The two routes are not added together: IRCC keeps the more favourable one.', 'المساران لا يُجمعان: تعتمد IRCC الأفضل للمرشح.'),
            T('Plafond du facteur d\'intégration au marché du travail : 150 points (140 avec conjoint).', 'Cap on the labour market integration factor: 150 points (140 with a spouse).', 'سقف عامل الاندماج في سوق العمل: 150 نقطة (140 مع الزوج/الزوجة).'),
            T('Une EIMT n\'est plus requise pour obtenir ces points. L\'offre doit être réelle.', 'A LMIA is no longer required to get these points. The offer must be genuine.', 'لم يعد تقييم LMIA شرطًا للحصول على هذه النقاط. يجب أن يكون العرض حقيقيًا.'),
            T('Ces points ne garantissent pas une invitation à présenter une demande.', 'These points do not guarantee an invitation to apply.', 'هذه النقاط لا تضمن دعوة لتقديم طلب.')])])

SPECS['entree-express-calendrier-3-novembre-2026'] = dict(
    title=T('Le calendrier à retenir', 'Key dates to remember', 'المواعيد التي يجب تذكّرها'),
    sub=T('D\'après les communiqués d\'IRCC du 16 octobre 2026', 'Based on IRCC\'s announcements of October 16, 2026', 'استنادًا إلى بيانات IRCC بتاريخ 16 أكتوبر 2026'),
    src=IRCC,
    blocks=[
        ('tl', [
            (T('16 octobre', 'October 16', '16 أكتوبر'), T('Annonce de la réforme par IRCC', 'Reform announced by IRCC', 'إعلان IRCC عن الإصلاح'), 'navy'),
            (T('Avant le 3 novembre', 'Before November 3', 'قبل 3 نوفمبر'), T('Mettre à jour son profil (offre d\'emploi, etc.)', 'Update your profile (job offer, etc.)', 'تحديث الملف الشخصي (عرض العمل، إلخ)'), 'navy'),
            (T('3 novembre', 'November 3', '3 نوفمبر'), T('Entrée en vigueur des nouvelles règles', 'New rules take effect', 'بدء سريان القواعد الجديدة'), 'red'),
            (T('Jusqu\'à 2 semaines', 'Up to 2 weeks', 'حتى أسبوعين'), T('Recalcul des scores, tirages suspendus', 'Scores recalculated, draws paused', 'إعادة احتساب النقاط وتعليق الجولات'), 'mid')]),
        ('note', T('<b>La date de reprise des tirages n\'est pas annoncée par IRCC.</b><br>Vérifiez toujours les règles en vigueur sur canada.ca.',
                   '<b>IRCC has not announced when draws will resume.</b><br>Always check the rules in force on canada.ca.',
                   '<b>لم تعلن IRCC موعد استئناف الجولات.</b><br>تحقّقوا دائمًا من القواعد السارية على canada.ca.'))])

SPECS['veille-resume-25-octobre-2026'] = dict(
    title=T('Veille immigration : ce qu\'il faut retenir', 'Immigration watch: what to remember', 'رصد الهجرة: أهم ما يجب تذكّره'),
    sub=T('Semaine du 25 octobre 2026 · fédéral en priorité', 'Week of October 25, 2026 · federal news first', 'أسبوع 25 أكتوبر 2026 · الأولوية للشأن الفيدرالي'),
    src=[IRCC, QC],
    blocks=[
        ('cards', [
            dict(tag=T('Décision officielle', 'Official decision', 'قرار رسمي'), title=T('Entrée express : réforme le 3 novembre', 'Express Entry: reform on November 3', 'الدخول السريع: إصلاح في 3 نوفمبر'),
                 text=T('Points supplémentaires pour une offre d\'emploi ou une expérience canadienne dans une profession à salaire élevé; EIMT non exigée pour ces points. Profil à mettre à jour avant le 3 novembre.',
                        'Extra points for a job offer or Canadian experience in a high-wage occupation; no LMIA needed for these points. Update your profile before November 3.',
                        'نقاط إضافية لعرض عمل أو خبرة كندية في مهنة ذات أجر مرتفع؛ ولا يُشترط تقييم LMIA لهذه النقاط. حدِّثوا ملفكم قبل 3 نوفمبر.')),
            dict(tag=T('À venir', 'Coming up', 'قريبًا'), tagc='g', cls='navy', title=T('Niveaux d\'immigration 2027-2029', 'Immigration levels 2027-2029', 'مستويات الهجرة 2027-2029'),
                 text=T('La ministre évoque une hausse possible; plan attendu en novembre. Aucune cible confirmée à ce jour.',
                        'The minister has mentioned a possible increase; plan expected in November. No target confirmed to date.',
                        'أشارت الوزيرة إلى زيادة محتملة؛ والخطة متوقعة في نوفمبر. لا يوجد أي هدف مؤكَّد حتى الآن.')),
            dict(tag=T('Tirages faits', 'Draws held', 'جولات أُجريت'), title=T('Octobre : quatre tirages par catégorie', 'October: four category-based draws', 'أكتوبر: أربع جولات حسب الفئة'),
                 text=T('Scores de 435 (français) à 772 (provinces). Un score ne garantit pas une invitation; prochain tirage non annoncé.',
                        'Scores from 435 (French) to 772 (provinces). A score does not guarantee an invitation; next draw not announced.',
                        'نتائج من 435 (الفرنسية) إلى 772 (المقاطعات). النتيجة لا تضمن دعوة؛ والجولة القادمة غير معلنة.')),
            dict(tag=T('Québec · 2e plan', 'Québec · background', 'كيبيك · في الخلفية'), tagc='g', cls='navy', title=T('PEQ et promesses du PQ', 'PEQ and PQ promises', 'برنامج PEQ ووعود الحزب الكيبيكي (PQ)'),
                 text=T('PEQ : demandes reçues jusqu\'au 31 octobre (décision en vigueur). Seuils réduits : promesses seulement, aucun changement formel.',
                        'PEQ: applications accepted until October 31 (decision in force). Lower thresholds: promises only, no formal change.',
                        'PEQ: استقبال الطلبات حتى 31 أكتوبر (قرار ساري). خفض الحدود الدنيا: مجرد وعود دون أي تغيير رسمي.'))], 2),
        ('strip', [
            (T('31 oct.', 'Oct 31', '31 أكتوبر'), T('Fin des demandes du premier volet du PEQ', 'End of applications for the first PEQ stream', 'نهاية استقبال طلبات المسار الأول من PEQ'), 'red'),
            (T('1er nov.', 'Nov 1', '1 نوفمبر'), T('Échéance annoncée du plan des niveaux', 'Announced deadline for the levels plan', 'الموعد المعلن لخطة المستويات'), 'navy'),
            (T('3 nov.', 'Nov 3', '3 نوفمبر'), T('Réforme d\'Entrée express, scores recalculés', 'Express Entry reform, scores recalculated', 'إصلاح الدخول السريع وإعادة احتساب النقاط'), 'red'),
            (T('Ensuite', 'After that', 'بعد ذلك'), T('Tirages suspendus jusqu\'à 2 semaines; reprise non datée', 'Draws paused for up to 2 weeks; resumption date not set', 'تعليق الجولات حتى أسبوعين؛ وموعد الاستئناف غير محدد'), 'navy')])])

SPECS['entree-express-tirages-octobre-2026'] = dict(
    title=T('Entrée express : les tirages d\'octobre 2026', 'Express Entry: the October 2026 draws', 'الدخول السريع: جولات أكتوبر 2026'),
    sub=T('Score CRS minimal et invitations', 'Minimum CRS score and invitations', 'الحد الأدنى لنتيجة CRS وعدد الدعوات'),
    src=IRCC,
    blocks=[
        ('bars', dict(lw=300, tw=420, max=772, rows=[
            (T('1er oct. · Métiers spécialisés', 'Oct 1 · Skilled trades', '1 أكتوبر · المهن الحرفية المتخصصة'), 476, '476', 'navy', inv(3500)),
            (T('13 oct. · Candidats des provinces', 'Oct 13 · Provincial nominees', '13 أكتوبر · مرشحو المقاطعات'), 772, '772', 'navy', inv(752)),
            (T('15 oct. · Expérience canadienne', 'Oct 15 · Canadian Experience Class', '15 أكتوبر · التجربة الكندية'), 519, '519', 'navy', inv(2500)),
            (T('16 oct. · Compétence en français', 'Oct 16 · French proficiency', '16 أكتوبر · الكفاءة في الفرنسية'), 435, '435', 'red', inv(5000))])),
        ('note', [CATSEUIL,
                  T('Pas de tirage listé après le 16 octobre; IRCC n\'annonce pas les tirages à l\'avance.', 'No draw listed after October 16; IRCC does not announce draws in advance.', 'لا توجد جولة مدرجة بعد 16 أكتوبر؛ فـ IRCC لا تعلن الجولات مسبقًا.'),
                  GAR])])

SPECS['entree-express-tirage-transport-28-octobre-2026'] = dict(
    title=T('Entrée express : tirage « Transport » du 28 octobre 2026', 'Express Entry: "Transport" draw of October 28, 2026', 'الدخول السريع: جولة «النقل» بتاريخ 28 أكتوبر 2026'),
    sub=T('Score CRS minimal et invitations', 'Minimum CRS score and invitations', 'الحد الأدنى لنتيجة CRS وعدد الدعوات'),
    src=IRCC,
    blocks=[
        ('stats', [
            ('150', T('invitations à présenter une demande', 'invitations to apply', 'دعوة لتقديم طلب')),
            ('477', T('score CRS minimal', 'minimum CRS score', 'الحد الأدنى لنتيجة CRS')),
            (T('4 juin', 'June 4', '4 يونيو'), T('date limite de création du profil, en 2026', 'profile creation cut-off date, in 2026', 'آخر موعد لإنشاء الملف الشخصي، في 2026'))]),
        ('bars', dict(title=T('Comparé au tirage Transport d\'août 2026', 'Compared with the August 2026 Transport draw', 'مقارنة بجولة النقل في أغسطس 2026'), lw=300, tw=460, max=477, rows=[
            (T('Août · score CRS minimal', 'August · minimum CRS score', 'أغسطس · الحد الأدنى لـ CRS'), 470, '470', 'navy', inv(300)),
            (T('28 octobre · score CRS minimal', 'October 28 · minimum CRS score', '28 أكتوبر · الحد الأدنى لـ CRS'), 477, '477', 'red', inv(150))])),
        ('note', [
            T('Il faut 12 mois d\'expérience à temps plein dans un métier admissible, au cours des 3 dernières années.', '12 months of full-time experience in an eligible occupation are required, within the last 3 years.', 'يلزم 12 شهرًا من الخبرة بدوام كامل في مهنة مؤهَّلة خلال السنوات الثلاث الأخيرة.'),
            T('Il faut aussi être admissible à l\'un des programmes d\'Entrée express (Expérience canadienne, Travailleurs qualifiés ou Métiers spécialisés).', 'You must also be eligible for one of the Express Entry programs (Canadian Experience Class, Skilled Workers or Skilled Trades).', 'ويجب أيضًا أن تكون مؤهَّلًا لأحد برامج الدخول السريع (التجربة الكندية أو العمال المهرة أو المهن الحرفية).'),
            GAR])])

SPECS['entree-express-tirages-26-28-octobre-2026'] = dict(
    title=T('Entrée express : les 3 tirages du 26 au 28 octobre 2026', 'Express Entry: the 3 draws of October 26 to 28, 2026', 'الدخول السريع: الجولات الثلاث من 26 إلى 28 أكتوبر 2026'),
    sub=T('Score CRS minimal et invitations', 'Minimum CRS score and invitations', 'الحد الأدنى لنتيجة CRS وعدد الدعوات'),
    src=IRCC,
    blocks=[
        ('bars', dict(lw=300, tw=480, max=761, rows=[
            (T('26 oct. · Candidats des provinces', 'Oct 26 · Provincial nominees', '26 أكتوبر · مرشحو المقاطعات'), 761, '761', 'navy', inv(792)),
            (T('27 oct. · Compétence en français', 'Oct 27 · French proficiency', '27 أكتوبر · الكفاءة في الفرنسية'), 407, '407', 'navy', inv(5000)),
            (T('28 oct. · Transport', 'Oct 28 · Transport', '28 أكتوبر · النقل'), 477, '477', 'red', inv(150))])),
        ('note', [CATSEUIL,
                  T('Les tirages par catégorie visent des profils précis (métier, langue, nomination provinciale).', 'Category-based draws target specific profiles (occupation, language, provincial nomination).', 'تستهدف الجولات حسب الفئة ملفات محددة (المهنة، اللغة، الترشيح الإقليمي).'),
                  GAR])])

SPECS['peq-essentiel-31-octobre-2026'] = dict(
    title=T('PEQ 2026 : l\'essentiel avant la fermeture du 31 octobre', 'PEQ 2026: the essentials before the October 31 closing', 'برنامج PEQ لعام 2026: أهم ما يجب معرفته قبل الإغلاق في 31 أكتوبر'),
    sub=T('Règles en vigueur selon quebec.ca (page mise à jour le 29 octobre 2026)', 'Rules in force according to quebec.ca (page updated on October 29, 2026)', 'القواعد السارية بحسب quebec.ca (صفحة محدَّثة في 29 أكتوبر 2026)'),
    src=QC,
    blocks=[
        ('stats', [
            (T('31 oct.', 'Oct 31', '31 أكتوبر'), T('fin de la réception des demandes, à 23 h 59 (heure de Montréal)', 'end of application intake, at 11:59 p.m. (Montréal time)', 'نهاية استقبال الطلبات، الساعة 23:59 (بتوقيت مونتريال)')),
            (T('2 ans', '2 years', 'سنتان'), T('réouverture du PEQ : du 2 juillet 2026 au 2 juillet 2028', 'PEQ reopening: July 2, 2026 to July 2, 2028', 'إعادة فتح PEQ: من 2 يوليو 2026 إلى 2 يوليو 2028')),
            (T('7 et 5', '7 and 5', '7 و5'), T('français exigé : oral niveau 7, écrit niveau 5 (échelle québécoise)', 'French required: oral level 7, written level 5 (Québec scale)', 'مستوى الفرنسية المطلوب: شفهي 7 وكتابي 5 (السلّم الكيبيكي)'))]),
        ('note', [
            T('<b>Diplômés du Québec</b> : baccalauréat, maîtrise, doctorat, DEC technique ou DEP (au moins 1 800 heures de formation).', '<b>Québec graduates</b>: bachelor\'s, master\'s, doctorate, technical DEC or DEP (at least 1,800 hours of training).', '<b>خريجو كيبيك</b>: البكالوريوس أو الماجستير أو الدكتوراه أو DEC تقني أو DEP (1,800 ساعة تدريب على الأقل).'),
            T('<b>Travailleurs temporaires</b> : au moins 2 ans d\'expérience au Québec, dans un emploi de niveau FÉER 0 à 3.', '<b>Temporary workers</b>: at least 2 years of experience in Québec, in a TEER 0 to 3 job.', '<b>العمال المؤقتون</b>: سنتان على الأقل من الخبرة في كيبيك، في وظيفة من المستوى TEER 0 إلى 3.'),
            T('Conditions à remplir en date du 19 novembre 2025. Il n\'y a pas de plafond de demandes.', 'Conditions must be met as of November 19, 2025. There is no cap on applications.', 'يجب استيفاء الشروط بتاريخ 19 نوفمبر 2025. لا يوجد سقف لعدد الطلبات.'),
            T('Remplir les critères ne garantit pas la sélection.', 'Meeting the criteria does not guarantee selection.', 'استيفاء المعايير لا يضمن الاختيار.')])])

SPECS['peq-demandes-juillet-aout-2026'] = dict(
    title=T('Demandes PEQ reçues en juillet et août 2026', 'PEQ applications received in July and August 2026', 'طلبات PEQ المستلمة في يوليو وأغسطس 2026'),
    sub=T('Demandes de sélection reçues par Québec en juillet et août 2026', 'Selection applications received by Québec in July and August 2026', 'طلبات الاختيار التي تلقّتها كيبيك في يوليو وأغسطس 2026'),
    src=QC,
    blocks=[
        ('bars', dict(lw=230, tw=640, max=12800, ticks=[0, 4000, 8000, 12000],
                      band=(8000, 12000, T('prévision de Québec avant l\'ouverture : 8 000 à 12 000 d\'ici le 31 octobre', 'Québec\'s forecast before opening: 8,000 to 12,000 by October 31', 'توقّع كيبيك قبل الافتتاح: من 8,000 إلى 12,000 بحلول 31 أكتوبر')),
                      rows=[
            (T('Diplômés du Québec', 'Québec graduates', 'خريجو كيبيك'), 7938, NT(7938), 'navy'),
            (T('Travailleurs temporaires', 'Temporary workers', 'العمال المؤقتون'), 4426, NT(4426), 'navy'),
            (T('Total', 'Total', 'المجموع'), 12364, NT(12364), 'red', None, None, 'bold')])),
        ('note', [
            T('Juillet : 10 487 demandes (6 861 diplômés et 3 626 travailleurs). Août : 1 877 (1 077 et 800).', 'July: 10,487 applications (6,861 graduates and 3,626 workers). August: 1,877 (1,077 and 800).', 'يوليو: 10,487 طلبًا (6,861 خريجًا و3,626 عاملًا). أغسطس: 1,877 (1,077 و800).'),
            T('Le total de deux mois dépasse déjà le haut de la fourchette prévue pour toute la période.', 'The two-month total already exceeds the top of the range forecast for the whole period.', 'مجموع الشهرين تجاوز بالفعل الحد الأعلى للنطاق المتوقع للفترة كلها.')])])

SPECS['peq-apres-31-octobre-2026'] = dict(
    title=T('Après le 31 octobre : ce qui est en vigueur, annoncé ou promis', 'After October 31: what is in force, announced or promised', 'بعد 31 أكتوبر: ما هو ساري وما هو معلن وما هو موعود'),
    sub=T('Ne pas confondre une règle en vigueur, une indication de Québec et une promesse électorale', 'Do not confuse a rule in force, an indication from Québec and an election promise', 'لا تخلطوا بين قاعدة سارية وإشارة من كيبيك ووعد انتخابي'),
    src=QC,
    blocks=[
        ('cards', [
            dict(cls='navy', title=T('En vigueur', 'In force', 'ساري المفعول'), ul=[
                T('La réception des demandes se termine le 31 octobre 2026 à 23 h 59.', 'Application intake ends on October 31, 2026 at 11:59 p.m.', 'ينتهي استقبال الطلبات في 31 أكتوبر 2026 الساعة 23:59.'),
                T('Les demandes reçues et conformes sont examinées par le ministère.', 'Applications received and found compliant are reviewed by the ministry.', 'تُدرَس الطلبات المستلمة والمطابقة من قبل الوزارة.'),
                T('Les délais peuvent être plus longs que d\'habitude; l\'engagement de 6 mois n\'est pas renouvelé.', 'Processing times may be longer than usual; the 6-month commitment is not renewed.', 'قد تكون مدد المعالجة أطول من المعتاد؛ ولم يُجدَّد الالتزام بمدة 6 أشهر.')]),
            dict(title=T('Indiqué par Québec', 'Indicated by Québec', 'ما أشارت إليه كيبيك'), ul=[
                T('Le PEQ est réactivé jusqu\'au 2 juillet 2028.', 'The PEQ is reactivated until July 2, 2028.', 'أُعيد تفعيل PEQ حتى 2 يوليو 2028.'),
                T('D\'autres périodes de réception pourraient être annoncées d\'ici là; rien n\'est annoncé et les critères ne sont pas précisés.', 'Other intake periods could be announced before then; nothing is announced and the criteria are not specified.', 'قد تُعلن فترات استقبال أخرى قبل ذلك؛ لكن لم يُعلن شيء ولم تُحدَّد المعايير.'),
                T('Le PSTQ se poursuit en parallèle : déclaration d\'intérêt, puis invitation avant de déposer une demande.', 'The PSTQ continues in parallel: declaration of interest, then an invitation before you can apply.', 'يستمر PSTQ بالتوازي: تصريح اهتمام ثم دعوة قبل تقديم الطلب.')]),
            dict(cls='gray', title=T('Promesses seulement', 'Promises only', 'وعود فقط'), ul=[
                T('Le Parti québécois propose environ 35 000 admissions permanentes par an.', 'The Parti québécois proposes about 35,000 permanent admissions per year.', 'يقترح الحزب الكيبيكي نحو 35,000 قبول دائم سنويًا.'),
                T('Aucune règle détaillée n\'est publiée : rien ne change aujourd\'hui.', 'No detailed rule has been published: nothing changes today.', 'لم تُنشر أي قاعدة تفصيلية: لا شيء يتغيّر اليوم.')])], 3),
        ('note', T('Vu du Maroc : le PEQ suppose des études ou un travail déjà réalisés au Québec. Il ne remplace ni l\'admission, ni le CAQ, ni le permis d\'études.',
                   'From abroad: the PEQ assumes studies or work already completed in Québec. It does not replace admission, the CAQ or the study permit.',
                   'بالنسبة للمتقدمين من الخارج: يفترض PEQ دراسة أو عملًا أُنجز فعلًا في كيبيك. وهو لا يغني عن القبول الدراسي ولا عن CAQ ولا عن تصريح الدراسة.'))])

SPECS['entree-express-points-maximum-3-novembre-2026'] = dict(
    title=T('Combien de points au maximum, selon la voie ?', 'How many points at most, depending on the route?', 'كم نقطة كحد أقصى بحسب المسار؟'),
    sub=T('Facteur d\'intégration au marché du travail, plafonné à 150 points · règles d\'IRCC au 3 novembre 2026', 'Labour market integration factor, capped at 150 points · IRCC rules as of November 3, 2026', 'عامل الاندماج في سوق العمل، بسقف 150 نقطة · قواعد IRCC اعتبارًا من 3 نوفمبر 2026'),
    src=IRCC,
    blocks=[
        ('bars', dict(lw=320, tw=620, max=165, ticks=[0, 50, 100, 150], rows=[
            (T('Offre d\'emploi qualifiante', 'Qualifying job offer', 'عرض عمل مؤهِّل'), [(100, 'red')], '100', 'red', None, T('profession à salaire élevé, ≥ 2 × le salaire médian', 'high-wage occupation, ≥ 2× the median wage', 'مهنة ذات أجر مرتفع، ≥ ضعف الأجر الوسيط')),
            (T('Expérience canadienne, avec conjoint', 'Canadian experience, with a spouse', 'خبرة كندية، مع زوج/زوجة'), [(70, 'navy'), (70, 'mid')], '140', 'navy', None, T('durée de l\'expérience 70 + salaire élevé 70', 'length of experience 70 + high wage 70', 'مدة الخبرة 70 + الأجر المرتفع 70')),
            (T('Expérience canadienne, sans conjoint', 'Canadian experience, without a spouse', 'خبرة كندية، بدون زوج/زوجة'), [(80, 'navy'), (70, 'mid')], '150', 'navy', None, T('durée de l\'expérience 80 + salaire élevé 70', 'length of experience 80 + high wage 70', 'مدة الخبرة 80 + الأجر المرتفع 70'))])),
        ('note', T('<b>À retenir :</b> les deux voies ne s\'additionnent pas, IRCC retient la plus avantageuse. Bleu foncé : points pour la durée de l\'expérience canadienne. Bleu moyen : points pour une expérience d\'au moins 12 mois (1 560 heures) dans une profession à salaire élevé.',
                   '<b>Key point:</b> the two routes are not added together; IRCC keeps the more favourable one. Dark blue: points for the length of Canadian experience. Medium blue: points for at least 12 months (1,560 hours) of experience in a high-wage occupation.',
                   '<b>الخلاصة:</b> المساران لا يُجمعان، وتعتمد IRCC الأفضل للمرشح. الأزرق الداكن: نقاط مدة الخبرة الكندية. الأزرق المتوسط: نقاط خبرة لا تقل عن 12 شهرًا (1,560 ساعة) في مهنة ذات أجر مرتفع.'))])

SPECS['entree-express-ce-qui-change-3-novembre-2026'] = dict(
    title=T('Entrée express, 3 novembre : ce qui change, ce qui reste', 'Express Entry, November 3: what changes, what stays', 'الدخول السريع، 3 نوفمبر: ما الذي يتغيّر وما الذي يبقى'),
    sub=T('D\'après la page d\'IRCC « Changes to points for Canadian work experience and job offers »', 'Based on IRCC\'s page "Changes to points for Canadian work experience and job offers"', 'استنادًا إلى صفحة IRCC بعنوان <bdi>"Changes to points for Canadian work experience and job offers"</bdi>'),
    src=IRCC,
    blocks=[
        ('two', [
            dict(title=T('Ce qui change', 'What changes', 'ما الذي يتغيّر'), ul=[
                T('Les offres d\'emploi donnent de nouveau des points : 50, 70 ou 100.', 'Job offers earn points again: 50, 70 or 100.', 'عروض العمل تمنح نقاطًا من جديد: 50 أو 70 أو 100.'),
                T('L\'EIMT n\'est plus exigée pour que l\'offre compte, et ne donne aucun point en plus.', 'A LMIA is no longer required for the offer to count, and gives no extra points.', 'لم يعد تقييم LMIA شرطًا لاحتساب العرض، ولا يمنح أي نقاط إضافية.'),
                T('Nouveaux points pour 12 mois ou plus d\'expérience canadienne à salaire élevé : 20, 40 ou 70.', 'New points for 12 months or more of Canadian experience at a high wage: 20, 40 or 70.', 'نقاط جديدة لخبرة كندية بأجر مرتفع مدتها 12 شهرًا أو أكثر: 20 أو 40 أو 70.'),
                T('Profils recalculés (jusqu\'à 2 semaines), tirages suspendus pendant ce temps.', 'Profiles recalculated (up to 2 weeks), draws paused in the meantime.', 'إعادة احتساب الملفات (حتى أسبوعين) مع تعليق الجولات خلال ذلك.')]),
            dict(title=T('Ce qui reste', 'What stays the same', 'ما الذي يبقى'), ul=[
                T('L\'offre doit être valide et IRCC en vérifie l\'authenticité.', 'The offer must be valid and IRCC checks that it is genuine.', 'يجب أن يكون العرض صالحًا وتتحقق IRCC من صحته.'),
                T('Des points en plus ne garantissent pas une invitation.', 'Extra points do not guarantee an invitation.', 'النقاط الإضافية لا تضمن دعوة.'),
                T('Pour les programmes fédéraux (travailleurs qualifiés, métiers), l\'offre d\'admissibilité peut viser un emploi FÉER 0, 1, 2 ou 3.', 'For federal programs (skilled workers, trades), the eligibility offer can be for a TEER 0, 1, 2 or 3 job.', 'بالنسبة للبرامج الفيدرالية (العمال المهرة، المهن الحرفية)، يمكن أن يتعلق عرض الأهلية بوظيفة من المستوى TEER 0 أو 1 أو 2 أو 3.'),
                T('Tant que le système en ligne n\'est pas mis à jour, IRCC demande encore de sélectionner une EIMT positive dans le profil.', 'Until the online system is updated, IRCC still asks you to select a positive LMIA in the profile.', 'إلى حين تحديث النظام الإلكتروني، لا تزال IRCC تطلب اختيار LMIA إيجابي في الملف الشخصي.')])])])

SPECS['bc-pnp-invitations-octobre-2026'] = dict(
    title=T('Colombie-Britannique : invitations par tirage, octobre 2026', 'British Columbia: invitations per draw, October 2026', 'كولومبيا البريطانية: الدعوات في كل جولة، أكتوبر 2026'),
    src='WelcomeBC (BC PNP)',
    srcx=T('Le volet Care : vétérinaire (moins de 5 invitations) n\'est pas représenté. Aucun résultat n\'est garanti.', 'The Care: veterinary stream (fewer than 5 invitations) is not shown. No result is guaranteed.', 'لم يُعرض مسار Care: الطب البيطري (أقل من 5 دعوات). لا توجد أي نتيجة مضمونة.'),
    blocks=[
        ('bars', dict(lw=340, tw=560, max=860, ticks=[0, 100, 200, 300, 400, 500, 600, 700, 800], grid=True, rows=[
            (T('Innovate : High Economic Impact (29 oct.)', 'Innovate: High Economic Impact (Oct 29)', 'Innovate: High Economic Impact (29 أكتوبر)'), 772, '772', 'red'),
            (T('Build : métiers de la construction (8 oct.)', 'Build: construction trades (Oct 8)', 'Build: مهن البناء (8 أكتوبر)'), 115, '115', 'navy'),
            (T('Care : petite enfance (8 oct.)', 'Care: early childhood (Oct 8)', 'Care: الطفولة المبكرة (8 أكتوبر)'), 86, '86', 'navy'),
            (T('Care : santé (8 oct.)', 'Care: health (Oct 8)', 'Care: الصحة (8 أكتوبر)'), 82, '82', 'navy'),
            (T('Santé rurale/éloignée, temporaire (15 oct.)', 'Rural/remote health, temporary (Oct 15)', 'الصحة في المناطق الريفية/النائية، مؤقت (15 أكتوبر)'), 16, '16', 'navy'),
            (T('Entrepreneurs, volet de base (20 oct.)', 'Entrepreneurs, base stream (Oct 20)', 'رواد الأعمال، المسار الأساسي (20 أكتوبر)'), 10, '10', 'navy')]))])

SPECS['plan-niveaux-2027-cibles'] = dict(
    title=T('Plan des niveaux 2027-2029 : cibles pour 2027', 'Immigration Levels Plan 2027-2029: targets for 2027', 'خطة مستويات الهجرة 2027-2029: أهداف عام 2027'),
    sub=T('Publié par IRCC le 5 novembre 2026 · mêmes cibles que le plan de l\'an dernier', 'Published by IRCC on November 5, 2026 · same targets as last year\'s plan', 'نشرتها IRCC في 5 نوفمبر 2026 · الأهداف نفسها كخطة العام الماضي'),
    src=IRCC,
    blocks=[
        ('bars', dict(title=T('Nouvelles arrivées visées en 2027', 'Planned new arrivals in 2027', 'الوافدون الجدد المستهدفون في 2027'), lw=227, tw=520, max=380000, rows=[
            (T('Résidents permanents', 'Permanent residents', 'المقيمون الدائمون'), 380000, NT(380000), 'red'),
            (T('Travailleurs temporaires', 'Temporary workers', 'العمال المؤقتون'), 220000, NT(220000), 'navy'),
            (T('Étudiants internationaux', 'International students', 'الطلاب الدوليون'), 150000, NT(150000), 'navy')])),
        ('fine', T('Plus de 64 % des résidents permanents visés relèvent de l\'immigration économique. Les barres sont à la même échelle.', 'More than 64% of the targeted permanent residents come through economic immigration. The bars are on the same scale.', 'أكثر من 64% من المقيمين الدائمين المستهدفين ينتمون إلى الهجرة الاقتصادية. الأعمدة على المقياس نفسه.')),
        ('note', [
            T('Ce sont des cibles du gouvernement, pas des places réservées par pays.', 'These are government targets, not spots reserved by country.', 'هذه أهداف حكومية وليست مقاعد محجوزة لكل دولة.'),
            T('Elles ne garantissent le résultat d\'aucun dossier individuel.', 'They do not guarantee the outcome of any individual file.', 'ولا تضمن نتيجة أي ملف فردي.'),
            T('Les mêmes cibles de 380 000 résidents permanents sont fixées pour 2028 et 2029.', 'The same targets of 380,000 permanent residents are set for 2028 and 2029.', 'حُدِّدت الأهداف نفسها، 380,000 مقيم دائم، لعامي 2028 و2029.')])])

SPECS['plan-niveaux-francophones-2027-2029'] = dict(
    title=T('Francophones hors Québec : la cible monte jusqu\'en 2029', 'French speakers outside Québec: the target rises through 2029', 'الناطقون بالفرنسية خارج كيبيك: الهدف يرتفع حتى 2029'),
    sub=T('Part visée des admissions de résidents permanents · plan 2027-2029 d\'IRCC', 'Targeted share of permanent resident admissions · IRCC 2027-2029 plan', 'النسبة المستهدفة من قبول المقيمين الدائمين · خطة IRCC 2027-2029'),
    src=IRCC,
    blocks=[
        ('vbars', dict(max=12, rows=[('2027', 9.5, T('9,5 %', '9.5%', '9.5%'), 'navy'), ('2028', 10.5, T('10,5 %', '10.5%', '10.5%'), 'navy'), ('2029', 12, T('12 %', '12%', '12%'), 'red')])),
        ('note', [
            T('Le français reste un atout en Entrée express et dans les voies de résidence hors Québec.', 'French remains an asset in Express Entry and in residence pathways outside Québec.', 'تبقى الفرنسية ميزة في الدخول السريع وفي مسارات الإقامة خارج كيبيك.'),
            T('Une cible ne garantit pas l\'issue d\'un dossier : chaque situation est différente.', 'A target does not guarantee the outcome of a file: every situation is different.', 'الهدف لا يضمن نتيجة الملف: فلكل حالة خصوصيتها.')])])

SPECS['plan-niveaux-mesure-2027'] = dict(
    title=T('Mesure à durée limitée 2027 : jusqu\'à 200 000 personnes', 'Time-limited measure for 2027: up to 200,000 people', 'إجراء محدود المدة لعام 2027: ما يصل إلى 200,000 شخص'),
    sub=T('Personnes déjà au Canada · annoncée par IRCC le 5 novembre 2026 · admissions supplémentaires en 2027', 'People already in Canada · announced by IRCC on November 5, 2026 · additional admissions in 2027', 'أشخاص موجودون في كندا أصلًا · أعلنتها IRCC في 5 نوفمبر 2026 · قبول إضافي في 2027'),
    src=IRCC,
    blocks=[
        ('h', T('Deux volets, jusqu\'à 100 000 personnes chacun', 'Two streams, up to 100,000 people each', 'مساران، بحد أقصى 100,000 شخص لكل منهما')),
        ('cards', [
            dict(cls='side', title=T('Volet travailleurs', 'Workers stream', 'مسار العمال'), hc='big', hl=T('Jusqu\'à 100 000 (et leur famille)', 'Up to 100,000 (and their families)', 'حتى 100,000 (مع عائلاتهم)'), hlc='red',
                 text=T('Travailleurs déjà au Canada, désignés par les provinces et territoires (hausse des allocations du PCP)', 'Workers already in Canada, nominated by the provinces and territories (increase in PNP allocations)', 'عمال موجودون في كندا بالفعل، تُرشّحهم المقاطعات والأقاليم (زيادة حصص برنامج PNP)')),
            dict(cls='side navy', title=T('Volet humanitaire', 'Humanitarian stream', 'المسار الإنساني'), hc='big', hl=T('Jusqu\'à 100 000', 'Up to 100,000', 'حتى 100,000'),
                 text=T('Dossiers humanitaires en attente depuis longtemps, voies Hong Kong et Ukraine, conjoints et enfants de Canadiens et de RP', 'Humanitarian files pending for a long time, Hong Kong and Ukraine pathways, spouses and children of Canadians and PRs', 'ملفات إنسانية معلّقة منذ مدة طويلة، ومساري هونغ كونغ وأوكرانيا، وأزواج وأبناء الكنديين والمقيمين الدائمين'))], 2),
        ('note', [
            T('Les critères détaillés et les dates d\'application n\'ont pas encore été précisés par IRCC.', 'Detailed criteria and start dates have not yet been specified by IRCC.', 'لم تحدّد IRCC بعد المعايير التفصيلية ومواعيد التطبيق.'),
            T('Il s\'agit d\'une mesure temporaire : ne présumez pas de votre admissibilité.', 'This is a temporary measure: do not assume you are eligible.', 'هذا إجراء مؤقت: لا تفترضوا أنكم مؤهَّلون.'),
            T('Chaque situation doit être évaluée individuellement.', 'Each situation must be assessed individually.', 'يجب تقييم كل حالة على حدة.')])])

SPECS['ptet-eimt-bas-salaire-duree-6-novembre-2026'] = dict(
    title=T('EIMT à bas salaire : jusqu\'à 2 ans d\'emploi', 'Low-wage LMIA: up to 2 years of employment', 'LMIA للأجور المنخفضة: ما يصل إلى سنتين من العمل'),
    sub=T('Communiqué d\'EDSC du 6 novembre 2026 · demandes déposées à partir de cette date', 'ESDC announcement of November 6, 2026 · applications submitted from that date', 'بيان ESDC بتاريخ 6 نوفمبر 2026 · الطلبات المقدَّمة اعتبارًا من هذا التاريخ'),
    src=T('EDSC (canada.ca)', 'ESDC (canada.ca)', 'ESDC (canada.ca)'),
    blocks=[
        ('bars', dict(title=T('Durée d\'emploi maximale pouvant être demandée', 'Maximum employment duration that can be requested', 'أقصى مدة عمل يمكن طلبها'), lw=227, tw=520, max=2, rows=[
            (T('Avant le 6 novembre', 'Before November 6', 'قبل 6 نوفمبر'), 1, T('1 an', '1 year', 'سنة واحدة'), 'navy'),
            (T('Depuis le 6 novembre', 'Since November 6', 'منذ 6 نوفمبر'), 2, T('jusqu\'à 2 ans', 'up to 2 years', 'حتى سنتين'), 'red')])),
        ('fine', T('Les barres sont à la même échelle. C\'est une durée maximale que l\'employeur peut demander, pas une durée accordée d\'office.', 'The bars are on the same scale. This is a maximum duration the employer may request, not a duration granted automatically.', 'الأعمدة على المقياس نفسه. هذه مدة قصوى يمكن لصاحب العمل طلبها، وليست مدة تُمنح تلقائيًا.')),
        ('note', [
            T('Mesure destinée aux employeurs : elle ne garantit ni offre d\'emploi, ni permis de travail.', 'A measure for employers: it guarantees neither a job offer nor a work permit.', 'إجراء موجّه لأصحاب العمل: لا يضمن عرض عمل ولا تصريح عمل.'),
            T('Chaque demande d\'EIMT est examinée au cas par cas par EDSC.', 'Each LMIA application is assessed case by case by ESDC.', 'تُدرس كل طلبات LMIA حالة بحالة من قبل ESDC.'),
            T('Ne payez jamais pour obtenir une offre d\'emploi ou une EIMT.', 'Never pay to obtain a job offer or a LMIA.', 'لا تدفعوا أبدًا مقابل الحصول على عرض عمل أو LMIA.')])])
