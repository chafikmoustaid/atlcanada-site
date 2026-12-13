from render import T, NT

IRCC = 'IRCC (canada.ca)'
EDSC = T('EDSC (canada.ca)', 'ESDC (canada.ca)', 'ESDC (canada.ca)')
SPECS = {}

SPECS['ptet-eimt-en-vigueur-ou-propose-6-novembre-2026'] = dict(
    title=T('EIMT à bas salaire : en vigueur ou seulement proposé', 'Low-wage LMIA: in force or only proposed', 'LMIA للأجور المنخفضة: ساري أم مجرد مقترح'),
    sub=T('Distinguer ce qui s\'applique déjà de ce qui reste un projet', 'Telling apart what already applies from what is still a proposal', 'التمييز بين ما هو مطبَّق فعلًا وما لا يزال مشروعًا'),
    src=EDSC,
    blocks=[
        ('cards', [
            dict(cls='side', title=T('En vigueur depuis le 6 novembre 2026', 'In force since November 6, 2026', 'ساري منذ 6 نوفمبر 2026'), hc='big', hl=T('Décision officielle', 'Official decision', 'قرار رسمي'), hlc='red', ul=[
                T('Demandes valables jusqu\'à 2 ans (au lieu d\'1 an)', 'Applications valid for up to 2 years (instead of 1 year)', 'طلبات صالحة لمدة تصل إلى سنتين (بدل سنة واحدة)'),
                T('Éducateurs de la petite enfance ajoutés aux exceptions, dans les régions à 6 % de chômage ou plus', 'Early childhood educators added to the exceptions, in regions with 6% unemployment or more', 'إضافة مربّي الطفولة المبكرة إلى الاستثناءات في المناطق التي تبلغ فيها البطالة 6% أو أكثر'),
                T('Autres exceptions maintenues : santé, construction, transformation alimentaire', 'Other exceptions maintained: health, construction, food processing', 'استثناءات أخرى باقية: الصحة والبناء والتصنيع الغذائي')]),
            dict(cls='side navy', title=T('Proposé pour le 1er mars 2027', 'Proposed for March 1, 2027', 'مقترح لتاريخ 1 مارس 2027'), hc='big', hl=T('Projet, non en vigueur', 'Proposal, not in force', 'مشروع غير ساري'), ul=[
                T('Accès ciblé selon la région et la profession', 'Targeted access depending on region and occupation', 'إتاحة مستهدفة بحسب المنطقة والمهنة'),
                T('Dépend de l\'adhésion des provinces et des territoires', 'Depends on the participation of the provinces and territories', 'تعتمد على مشاركة المقاطعات والأقاليم'),
                T('Pas de changement pour les régions à 6 % de chômage ou plus, sauf secteurs prioritaires', 'No change for regions with 6% unemployment or more, except priority sectors', 'لا تغيير في المناطق التي تبلغ فيها البطالة 6% أو أكثر، باستثناء القطاعات ذات الأولوية')])], 2),
        ('fine', T('Le communiqué ne mentionne pas le volet à salaire élevé. Aucun résultat individuel n\'est garanti.', 'The announcement does not mention the high-wage stream. No individual result is guaranteed.', 'لا يذكر البيان مسار الأجور المرتفعة. ولا توجد أي نتيجة فردية مضمونة.'))])

SPECS['ptet-eimt-plafonds-bas-salaire-6-novembre-2026'] = dict(
    title=T('Plafond de travailleurs à bas salaire : 10 % aujourd\'hui', 'Low-wage worker cap: 10% today', 'سقف العمال ذوي الأجور المنخفضة: 10% اليوم'),
    sub=T('Part maximale de l\'effectif d\'un employeur · une hausse à 15 % est seulement proposée', 'Maximum share of an employer\'s workforce · an increase to 15% is only proposed', 'أقصى نسبة من قوة عمل صاحب العمل · رفعها إلى 15% مجرد مقترح'),
    src=EDSC,
    blocks=[
        ('bars', dict(title=T('Plafond selon la situation', 'Cap depending on the situation', 'السقف بحسب الحالة'), lw=227, tw=520, max=20, rows=[
            (T('Règle actuelle', 'Current rule', 'القاعدة الحالية'), 10, T('10 %', '10%', '10%'), 'navy'),
            (T('Secteurs prioritaires', 'Priority sectors', 'القطاعات ذات الأولوية'), 20, T('20 %', '20%', '20%'), 'navy'),
            (T('Proposé (1er mars 2027)', 'Proposed (March 1, 2027)', 'مقترح (1 مارس 2027)'), 15, T('15 %', '15%', '15%'), 'dash')])),
        ('fine', T('Barres à la même échelle. Le plafond de 15 % viserait, sur demande de l\'employeur, les communautés choisies par une province ou un territoire, et dépend de leur adhésion.',
                   'Bars on the same scale. The 15% cap would apply, at the employer\'s request, to communities chosen by a province or territory, and depends on their participation.',
                   'الأعمدة على المقياس نفسه. سيشمل سقف 15%، بناءً على طلب صاحب العمل، المجتمعات التي تختارها مقاطعة أو إقليم، ويتوقف على مشاركتها.')),
        ('note', [
            T('Trait pointillé : mesure proposée, pas encore en vigueur.', 'Dotted outline: proposed measure, not yet in force.', 'الإطار المنقّط: إجراء مقترح لم يدخل حيز التنفيذ بعد.'),
            T('Ces règles concernent les employeurs, pas une garantie pour un candidat.', 'These rules concern employers; they are not a guarantee for a candidate.', 'هذه القواعد تخص أصحاب العمل وليست ضمانًا للمرشح.')])])

SPECS['programme-rural-14-communautes-9-novembre-2026'] = dict(
    title=T('Programme rural permanent : 14 communautés', 'Permanent rural program: 14 communities', 'البرنامج الريفي الدائم: 14 مجتمعًا محليًا'),
    sub=T('Annoncé par IRCC le 9 novembre 2026 · communautés participantes par province', 'Announced by IRCC on November 9, 2026 · participating communities by province', 'أعلنته IRCC في 9 نوفمبر 2026 · المجتمعات المشاركة بحسب المقاطعة'),
    src=IRCC,
    blocks=[
        ('bars', dict(title=T('Nombre de communautés participantes', 'Number of participating communities', 'عدد المجتمعات المشاركة'), lw=227, tw=450, max=5, rows=[
            (T('Ontario', 'Ontario', 'أونتاريو'), 5, '5', 'red'),
            (T('Manitoba', 'Manitoba', 'مانيتوبا'), 3, '3', 'navy'),
            (T('Colombie-Britannique', 'British Columbia', 'كولومبيا البريطانية'), 3, '3', 'navy'),
            (T('Nouvelle-Écosse', 'Nova Scotia', 'نوفا سكوشا'), 1, '1', 'navy'),
            (T('Saskatchewan', 'Saskatchewan', 'ساسكاتشوان'), 1, '1', 'navy'),
            (T('Alberta', 'Alberta', 'ألبرتا'), 1, '1', 'navy')])),
        ('fine', T('Total : 14 communautés. D\'autres pourraient s\'ajouter, critères à communiquer plus tard.', 'Total: 14 communities. Others could be added; criteria to be communicated later.', 'المجموع: 14 مجتمعًا. قد تُضاف مجتمعات أخرى، وستُعلن المعايير لاحقًا.'))])

SPECS['programme-rural-conditions-modele-9-novembre-2026'] = dict(
    title=T('Programme rural : ce que demande le modèle actuel', 'Rural program: what the current model requires', 'البرنامج الريفي: ما يشترطه النموذج الحالي'),
    sub=T('Conditions du projet pilote, dont le programme permanent reprend le modèle', 'Conditions of the pilot, whose model the permanent program follows', 'شروط المشروع التجريبي الذي يتبع البرنامج الدائم نموذجه'),
    src=IRCC,
    blocks=[
        ('cards', [
            dict(cls='side', title=T('Employeur et communauté', 'Employer and community', 'صاحب العمل والمجتمع المحلي'), hc='big', hl=T('Deux conditions de départ', 'Two starting conditions', 'شرطان أساسيان'), hlc='red', ul=[
                T('Offre d\'emploi valide d\'un employeur désigné dans la communauté', 'Valid job offer from a designated employer in the community', 'عرض عمل صالح من صاحب عمل معتمد في المجتمع المحلي'),
                T('Recommandation de la communauté participante', 'Recommendation from the participating community', 'توصية من المجتمع المحلي المشارك'),
                T('Employeurs : secteurs prioritaires, formation obligatoire', 'Employers: priority sectors, mandatory training', 'أصحاب العمل: قطاعات ذات أولوية وتدريب إلزامي')]),
            dict(cls='side navy', title=T('Profil du candidat', 'Candidate profile', 'ملف المرشح'), hc='big', hl=T('Selon la page du pilote', 'According to the pilot\'s page', 'بحسب صفحة المشروع التجريبي'), ul=[
                T('1 an (1 560 heures) d\'expérience de travail connexe, dans les 3 dernières années', '1 year (1,560 hours) of related work experience, within the last 3 years', 'سنة واحدة (1,560 ساعة) من الخبرة العملية ذات الصلة خلال السنوات الثلاث الأخيرة'),
                T('Test de langue approuvé', 'Approved language test', 'اختبار لغة معتمد'),
                T('Diplôme canadien ou équivalent étranger', 'Canadian diploma or foreign equivalent', 'شهادة كندية أو ما يعادلها من الخارج'),
                T('Preuve de fonds suffisants', 'Proof of sufficient funds', 'إثبات توفر أموال كافية')])], 2),
        ('fine', T('Aucun résultat n\'est garanti.', 'No result is guaranteed.', 'لا توجد أي نتيجة مضمونة.'))])

SPECS['programme-rural-dates-a-retenir-9-novembre-2026'] = dict(
    title=T('Programme rural : les dates à retenir', 'Rural program: key dates', 'البرنامج الريفي: المواعيد المهمة'),
    sub=T('D\'après les pages officielles d\'IRCC', 'Based on IRCC\'s official pages', 'استنادًا إلى الصفحات الرسمية لـ IRCC'),
    src=IRCC,
    blocks=[
        ('cards', [
            dict(cls='side', title=T('9 novembre 2026', 'November 9, 2026', '9 نوفمبر 2026'), hc='big', hl=T('Annonce', 'Announcement', 'الإعلان'), hlc='red',
                 text=T('Le projet pilote devient un programme permanent d\'immigration économique.', 'The pilot becomes a permanent economic immigration program.', 'يتحول المشروع التجريبي إلى برنامج دائم للهجرة الاقتصادية.')),
            dict(cls='side navy', title=T('31 décembre 2026', 'December 31, 2026', '31 ديسمبر 2026'), hc='big', hl=T('Date limite du pilote', 'Pilot deadline', 'الموعد النهائي للمشروع التجريبي'),
                 text=T('Les recommandations du pilote datées de cette date ou avant doivent mener à une demande avant l\'expiration.', 'Pilot recommendations dated on or before this date must lead to an application before they expire.', 'يجب أن تفضي توصيات المشروع التجريبي المؤرَّخة في هذا التاريخ أو قبله إلى تقديم طلب قبل انتهاء صلاحيتها.')),
            dict(cls='side navy', title=T('1er janvier 2027', 'January 1, 2027', '1 يناير 2027'), hc='big', hl=T('Fermeture du pilote', 'Pilot closes', 'إغلاق المشروع التجريبي'),
                 text=T('IRCC invite à consulter le nouveau programme permanent.', 'IRCC invites you to check the new permanent program.', 'تدعو IRCC إلى الاطلاع على البرنامج الدائم الجديد.'))], 3),
        ('fine', T('Plus de 1 950 employeurs désignés de janvier 2025 à août 2026, selon IRCC.', 'More than 1,950 designated employers from January 2025 to August 2026, according to IRCC.', 'أكثر من 1,950 صاحب عمل معتمد من يناير 2025 إلى أغسطس 2026، بحسب IRCC.'))])

SPECS['residence-permanente-2027-total-potentiel-13-novembre-2026'] = dict(
    title=T('Total potentiel 2027 : jusqu\'à 662 000', 'Potential total for 2027: up to 662,000', 'المجموع المحتمل لعام 2027: حتى 662,000'),
    sub=T('Un calcul additionnel, pas une cible officielle du gouvernement', 'An added-up calculation, not an official government target', 'عملية جمع حسابية وليست هدفًا رسميًا للحكومة'),
    src=IRCC,
    blocks=[
        ('h', T('Comment on arrive à 662 000 résidents permanents', 'How we get to 662,000 permanent residents', 'كيف نصل إلى 662,000 مقيم دائم')),
        ('compo', dict(arrow=T('Total potentiel : 662 000 (scénario maximal, addition des trois volets)', 'Potential total: 662,000 (maximum scenario, sum of the three components)', 'المجموع المحتمل: 662,000 (السيناريو الأقصى، مجموع العناصر الثلاثة)'), segs=[
            (380000, 'navy', NT(380000), T('Cible officielle 2027-2029 (par an)', 'Official target 2027-2029 (per year)', 'الهدف الرسمي 2027-2029 (سنويًا)')),
            (200000, 'red', T('jusqu\'à 200 000', 'up to 200,000', 'حتى 200,000'), T('Mesure ponctuelle, personnes déjà au Canada', 'One-time measure, people already in Canada', 'إجراء استثنائي، لأشخاص موجودين في كندا')),
            (82000, 'gray', T('≈ 82 000', '≈ 82,000', '≈ 82,000'), T('Engagements annoncés en 2025 (estimation)', 'Commitments announced in 2025 (estimate)', 'التزامات أُعلنت في 2025 (تقدير)'))])),
        ('fine', T('Le total additionne le maximum de chaque volet. L\'objectif officiel reste 380 000 résidents permanents par an. La mesure de 200 000 est « jusqu\'à ».',
                   'The total adds up the maximum of each component. The official objective remains 380,000 permanent residents per year. The 200,000 measure is "up to".',
                   'يجمع المجموع الحد الأقصى لكل عنصر. ويبقى الهدف الرسمي 380,000 مقيم دائم سنويًا. أما إجراء الـ200,000 فهو «حتى» هذا العدد.'))])

SPECS['residence-permanente-2027-officiel-ou-calcul-13-novembre-2026'] = dict(
    title=T('Officiel ou calcul ?', 'Official figure or calculation?', 'رقم رسمي أم حساب؟'),
    sub=T('Ce qu\'IRCC a décidé, et ce que des analystes additionnent', 'What IRCC has decided, and what analysts add up', 'ما قرّرته IRCC وما يجمعه المحلّلون'),
    src=IRCC,
    blocks=[
        ('colhdr', [
            dict(head=T('Officiel (annoncé par IRCC)', 'Official (announced by IRCC)', 'رسمي (أعلنته IRCC)'), color='navy', bold=T('380 000 résidents permanents par an', '380,000 permanent residents per year', '380,000 مقيم دائم سنويًا'), lines=[
                T('pour 2027, 2028 et 2029', 'for 2027, 2028 and 2029', 'لأعوام 2027 و2028 و2029'),
                T('Plan des niveaux déposé le 5 novembre 2026', 'Levels plan tabled on November 5, 2026', 'خطة المستويات المقدَّمة في 5 نوفمبر 2026'),
                T('Mesure ponctuelle annoncée : jusqu\'à 200 000 personnes déjà au Canada, à traiter en 2027', 'One-time measure announced: up to 200,000 people already in Canada, to be processed in 2027', 'إجراء استثنائي معلن: حتى 200,000 شخص موجودين في كندا، تُعالج ملفاتهم في 2027')]),
            dict(head=T('Calcul d\'analystes (estimation)', 'Analysts\' calculation (estimate)', 'حساب المحلّلين (تقدير)'), color='red', bold=T('662 000 en 2027 : total potentiel', '662,000 in 2027: potential total', '662,000 في 2027: المجموع المحتمل'), lines=[
                T('380 000 + jusqu\'à 200 000 + ≈ 82 000', '380,000 + up to 200,000 + ≈ 82,000', '380,000 + حتى 200,000 + ≈ 82,000'),
                T('Addition des trois volets', 'Sum of the three components', 'مجموع العناصر الثلاثة'),
                T('Scénario maximal, pas une cible d\'IRCC', 'Maximum scenario, not an IRCC target', 'السيناريو الأقصى، وليس هدفًا لـ IRCC'),
                T('À ne pas lire comme une cible', 'Not to be read as a target', 'لا يُقرأ على أنه هدف')])])])

SPECS['residence-permanente-2027-concerne-depuis-maroc-13-novembre-2026'] = dict(
    title=T('Qui est concerné depuis le Maroc ?', 'Who is affected from Morocco?', 'من المعنيّ انطلاقًا من المغرب؟'),
    sub=T('Ce que la mesure de 2027 change, et ce qu\'elle ne change pas', 'What the 2027 measure changes, and what it does not', 'ما الذي يغيّره إجراء 2027 وما الذي لا يغيّره'),
    src=IRCC,
    blocks=[
        ('items', [
            (T('Personnes déjà au Canada', 'People already in Canada', 'الأشخاص الموجودون في كندا أصلًا'), T('Peuvent être visées par la mesure ponctuelle de 2027 (critères non publiés).', 'May be covered by the one-time 2027 measure (criteria not published).', 'قد يشملهم الإجراء الاستثنائي لعام 2027 (المعايير غير منشورة).'), 'red'),
            (T('Demande déposée depuis le Maroc', 'Application filed from Morocco', 'طلب مقدَّم من المغرب'), T('Cette mesure ne change pas les règles de leur demande.', 'This measure does not change the rules for their application.', 'هذا الإجراء لا يغيّر قواعد طلبهم.'), 'navy'),
            (T('Tout candidat', 'Every applicant', 'كل مرشح'), T('Aucun résultat n\'est garanti : une évaluation individuelle reste nécessaire.', 'No result is guaranteed: an individual assessment is still needed.', 'لا توجد أي نتيجة مضمونة: يبقى التقييم الفردي ضروريًا.'), 'navy')])])
