from render import T, NT, e, COL, n

IRCC = 'IRCC (canada.ca)'
EDSC = T('EDSC (canada.ca)', 'ESDC (canada.ca)', 'ESDC (canada.ca)')
SPECS = {}
ARR = lambda lang: '←' if lang == 'ar' else '→'

SPECS['express-entree-points-salaire-eleve-en-vigueur-14-novembre-2026'] = dict(
    title=T('Nouveaux points Entrée express', 'New Express Entry points', 'نقاط جديدة في الدخول السريع'),
    sub=T('En vigueur depuis le 3 novembre 2026 : profession à salaire élevé', 'In force since November 3, 2026: high-wage occupations', 'سارية منذ 3 نوفمبر 2026: المهن ذات الأجر المرتفع'),
    src=T('IRCC, canada.ca (16 octobre 2026)', 'IRCC, canada.ca (October 16, 2026)', 'IRCC، canada.ca (16 أكتوبر 2026)'),
    blocks=[('colhdr', [
        dict(head=T('Offre d\'emploi qualifiante', 'Qualifying job offer', 'عرض عمل مؤهِّل'), color='navy', bold=T('50, 70 ou 100 points', '50, 70 or 100 points', '50 أو 70 أو 100 نقطة'), lines=[
            T('selon le salaire de la profession : 1,3 fois, 1,5 fois ou 2 fois le salaire médian', 'depending on the occupation\'s wage: 1.3, 1.5 or 2 times the median wage', 'بحسب أجر المهنة: 1.3 أو 1.5 أو ضعف الأجر الوسيط'),
            T('Sans EIMT exigée pour ces points', 'No LMIA required for these points', 'دون اشتراط LMIA لهذه النقاط')]),
        dict(head=T('Expérience canadienne', 'Canadian experience', 'الخبرة الكندية'), color='red', bold=T('20, 40 ou 70 points', '20, 40 or 70 points', '20 أو 40 أو 70 نقطة'), lines=[
            T('12 mois ou plus dans une profession à salaire élevé (mêmes paliers de salaire)', '12 months or more in a high-wage occupation (same wage tiers)', '12 شهرًا أو أكثر في مهنة ذات أجر مرتفع (شرائح الأجر نفسها)'),
            T('Les deux voies ne s\'additionnent pas', 'The two routes are not added together', 'المساران لا يُجمعان')])])])

SPECS['express-entree-vu-du-maroc-14-novembre-2026'] = dict(
    title=T('Et depuis le Maroc ?', 'And from Morocco?', 'وماذا عن المتقدمين من المغرب؟'),
    sub=T('Ce que les nouveaux points changent, et ce qu\'ils ne changent pas', 'What the new points change, and what they do not', 'ما الذي تغيّره النقاط الجديدة وما الذي لا تغيّره'),
    src=IRCC,
    blocks=[('colhdr', [
        dict(head=T('Concerné par les nouveaux points', 'Affected by the new points', 'معنيّ بالنقاط الجديدة'), color='navy', bold=T('Vous avez, au Canada :', 'You have, in Canada:', 'لديكم، في كندا:'), lines=[
            T('une expérience de travail de 12 mois ou plus dans une profession à salaire élevé,', 'work experience of 12 months or more in a high-wage occupation,', 'خبرة عمل مدتها 12 شهرًا أو أكثر في مهنة ذات أجر مرتفع،'),
            T('ou une offre d\'emploi qualifiante dans une telle profession', 'or a qualifying job offer in such an occupation', 'أو عرض عمل مؤهِّل في مهنة كهذه')]),
        dict(head=T('Pas directement concerné', 'Not directly affected', 'غير معنيّ مباشرةً'), color='red', bold=T('Vous êtes au Maroc, sans l\'un ni l\'autre :', 'You are in Morocco, with neither:', 'أنتم في المغرب، ولا تملكون أيًّا منهما:'), lines=[
            T('ces points ne s\'appliquent pas à votre profil.', 'these points do not apply to your profile.', 'هذه النقاط لا تنطبق على ملفكم.'),
            T('Les autres éléments du score restent à évaluer : âge, études, langues, expérience.', 'The other elements of the score still need to be assessed: age, education, languages, experience.', 'تبقى عناصر النتيجة الأخرى قيد التقييم: العمر والدراسة واللغات والخبرة.')])])])


def _tbars(d):
    def f(lang):
        mx, tw = d['max'], 700
        out = ''
        for lab, v, c in d['rows']:
            w = tw * v / mx
            inside = w > 120
            val = n(v, lang)
            bar = (f'<div style="width:{w:.1f}px;height:30px;background:{COL[c]};border-radius:3px;color:#fff;font-weight:700;font-size:16px;display:flex;align-items:center;padding-inline-start:8px">{val if inside else ""}</div>')
            out += (f'<div style="display:grid;grid-template-columns:270px 1fr;align-items:center;margin:9px 0"><div style="font-weight:700;font-size:19px">{e(lab, lang)}</div>'
                    f'<div style="width:{tw}px;background:#e3dbc6;border-radius:3px;display:flex;align-items:center;gap:10px">{bar}{"" if inside else "<b style=font-size:16px>" + val + "</b>"}</div></div>')
        leg = ''.join(f'<span style="margin-inline-end:18px"><i style="display:inline-block;width:11px;height:11px;background:{COL[c]};margin-inline-end:6px"></i>{e(t, lang)}</span>' for t, c in d['legend'])
        return f'<div class="blk">{out}<div style="margin-top:14px;font-size:15px;color:#46506a">{leg}</div></div>'
    return f


SPECS['ircc-dossiers-non-finalises-30-septembre-2026'] = dict(
    theme='b',
    title=T('Dossiers non finalisés chez IRCC : 1 508 675', 'IRCC applications not yet finalized: 1,508,675', 'الملفات غير المنجزة لدى IRCC: 1,508,675'),
    sub=T('Données au 30 septembre 2026 · page IRCC mise à jour le 17 novembre 2026', 'Data as of September 30, 2026 · IRCC page updated on November 17, 2026', 'بيانات حتى 30 سبتمبر 2026 · صفحة IRCC محدَّثة في 17 نوفمبر 2026'),
    src=T('IRCC (canada.ca), arrondi à 5 près', 'IRCC (canada.ca), rounded to the nearest 5', 'IRCC (canada.ca)، مقرَّبة إلى أقرب 5'),
    blocks=[('raw', _tbars(dict(max=322650, rows=[
        (T('Citoyenneté : attributions', 'Citizenship: grants', 'المواطنة: منح الجنسية'), 322650, 'gray'),
        (T('Visas de visiteur', 'Visitor visas', 'تأشيرات الزيارة'), 298060, 'navy'),
        (T('RP : protection', 'PR: protection', 'الإقامة الدائمة: الحماية'), 288540, 'red'),
        (T('RP : immigration économique', 'PR: economic immigration', 'الإقامة الدائمة: الهجرة الاقتصادية'), 250010, 'red'),
        (T('RP : famille', 'PR: family', 'الإقامة الدائمة: العائلة'), 168855, 'red'),
        (T('Citoyenneté : preuve', 'Citizenship: proof', 'المواطنة: إثبات الجنسية'), 130685, 'gray'),
        (T('Permis de travail', 'Work permits', 'تصاريح العمل'), 24970, 'navy'),
        (T('Permis d\'études', 'Study permits', 'تصاريح الدراسة'), 24910, 'navy')],
        legend=[(T('Séjours temporaires', 'Temporary stays', 'الإقامة المؤقتة'), 'navy'), (T('Résidence permanente', 'Permanent residence', 'الإقامة الدائمة'), 'red'), (T('Citoyenneté', 'Citizenship', 'المواطنة'), 'gray')])))])


def _cher(lang):
    A = ARR(lang)
    L = (f'<div class="card side navy" style="padding:16px 20px"><span class="tag">{e(T("Reconnu", "Recognized", "معترف بها"), lang)}</span><br>'
         f'<div style="font-family:Lora,serif;font-weight:700;font-size:44px;line-height:1.15;margin:4px 0">{e(T("CNP 41200", "NOC 41200", "NOC 41200"), lang)}</div>'
         f'<b style="font-size:20px;line-height:1.25;display:block;margin-bottom:6px">{e(T("Professeurs et chargés de cours d\'université", "University professors and lecturers", "أساتذة الجامعات والمحاضرون"), lang)}</b>'
         f'<p style="font-size:16px;color:#46506a">{e(T("Payés par une entité canadienne au moyen de bourses, subventions ou stipendes.", "Paid by a Canadian entity through scholarships, grants or stipends.", "يتقاضون أجورهم من جهة كندية عبر منح دراسية أو إعانات أو مخصصات."), lang)}</p></div>')
    btn = lambda t, c: f'<div class="btn" style="background:{COL[c]}">{e(t, lang)}</div>'
    M = (f'<div class="card side" style="border-inline-start-color:#e2252b;padding:16px 20px"><div style="color:#e2252b;font-weight:700;font-size:15px;letter-spacing:.05em;margin-bottom:6px">{e(T("CETTE EXPÉRIENCE POURRA COMPTER POUR", "THIS EXPERIENCE MAY COUNT TOWARD", "قد تُحتسب هذه الخبرة ضمن"), lang)}</div>'
         + btn(T('Catégorie de l\'expérience canadienne', 'Canadian Experience Class', 'فئة التجربة الكندية'), 'navy')
         + btn(T('Programme fédéral des travailleurs qualifiés', 'Federal Skilled Worker Program', 'برنامج العمال المهرة الفيدرالي'), 'navy')
         + btn(T('Points du système de classement global', 'Comprehensive Ranking System points', 'نقاط نظام التصنيف الشامل (CRS)'), 'red') + '</div>')
    R = (f'<div class="card side" style="border-inline-start-color:#8a93a8;padding:16px 20px"><span class="tag g">{e(T("Plus admissible", "No longer eligible", "لم تعد مؤهَّلة"), lang)}</span><br>'
         f'<div style="font-family:Lora,serif;font-weight:700;font-size:44px;line-height:1.15;margin:4px 0;color:#46506a">{e(T("CNP 41201", "NOC 41201", "NOC 41201"), lang)}</div>'
         f'<b style="font-size:20px;line-height:1.25;display:block;margin-bottom:6px">{e(T("Assistants d\'enseignement et de recherche", "Teaching and research assistants", "مساعدو التدريس والبحث"), lang)}</b>'
         f'<p style="font-size:16px;color:#46506a">{e(T("N\'est plus admissible à la catégorie des chercheurs.", "No longer eligible for the researchers category.", "لم تعد مؤهَّلة لفئة الباحثين."), lang)}</p></div>')
    ar = f'<div style="color:#e2252b;font-size:34px;font-weight:700;text-align:center">{A}</div>'
    return f'<div class="blk" style="display:grid;grid-template-columns:1fr 36px 1.05fr 1fr;gap:6px;align-items:center">{L}{ar}{M}{R}</div>'


SPECS['entree-express-chercheurs-professeurs-18-novembre-2026'] = dict(
    theme='b',
    title=T('Professeurs et chercheurs : ce qui change', 'Professors and researchers: what changes', 'الأساتذة والباحثون: ما الذي يتغيّر'),
    sub=T('Entrée express · avis d\'IRCC du 18 novembre 2026', 'Express Entry · IRCC notice of November 18, 2026', 'الدخول السريع · إشعار IRCC بتاريخ 18 نوفمبر 2026'),
    src=IRCC,
    blocks=[('raw', _cher),
            ('fine', T('Aucune invitation garantie · date d\'entrée en vigueur non précisée dans l\'avis', 'No invitation guaranteed · effective date not specified in the notice', 'لا توجد دعوة مضمونة · لم يُحدَّد تاريخ السريان في الإشعار'))])


def _jb(lang):
    A = ARR(lang)
    def ref(tag, big, bold, txt):
        return (f'<div class="card side navy" style="padding:16px 20px;min-height:250px"><span class="tag">{e(tag, lang)}</span>'
                f'<div style="font-family:Lora,serif;font-weight:700;font-size:38px;line-height:1.15;margin:6px 0">{e(big, lang)}</div>'
                f'<b style="font-size:19px;line-height:1.3;display:block;margin-bottom:6px">{e(bold, lang)}</b><p style="font-size:16px;color:#46506a">{e(txt, lang)}</p></div>')
    c1 = ref(T('Référence 1', 'Reference 1', 'المرجع 1'), T('Médiane Job Bank', 'Job Bank median', 'وسيط Job Bank'), T('Salaire médian du poste et de la région', 'Median wage for the position and region', 'الأجر الوسيط للوظيفة والمنطقة'), T('Relevée pour la plupart des professions.', 'Available for most occupations.', 'متوفر لمعظم المهن.'))
    c2 = ref(T('Référence 2', 'Reference 2', 'المرجع 2'), T('Salaire déjà versé', 'Wage already paid', 'الأجر المدفوع فعلًا'), T('Aux employés du même poste chez l\'employeur', 'To employees in the same position at the employer', 'لموظفي الوظيفة نفسها لدى صاحب العمل'), T('Examen annuel exigé de l\'employeur.', 'The employer must review it every year.', 'يُلزَم صاحب العمل بمراجعته سنويًا.'))
    c3 = (f'<div class="card side" style="border-inline-start-color:#e2252b;padding:16px 20px;min-height:250px"><div style="color:#e2252b;font-weight:700;font-size:15px;letter-spacing:.05em;margin-bottom:8px">{e(T("SALAIRE PRÉVALENT", "PREVAILING WAGE", "الأجر السائد"), lang)}</div>'
          f'<div class="btn" style="background:#e2252b">{e(T("Le plus élevé des deux", "The higher of the two", "الأعلى من بينهما"), lang)}</div>'
          f'<div class="btn" style="background:#15233e">{e(T("Employeurs : revoir les salaires des travailleurs étrangers d\'ici le 1er janvier 2027", "Employers: review foreign workers\' wages by January 1, 2027", "أصحاب العمل: مراجعة أجور العمال الأجانب قبل 1 يناير 2027"), lang)}</div></div>')
    pl = '<div style="color:#e2252b;font-size:34px;font-weight:700;text-align:center">+</div>'
    ar = f'<div style="color:#e2252b;font-size:34px;font-weight:700;text-align:center">{A}</div>'
    return f'<div class="blk" style="display:grid;grid-template-columns:1fr 30px 1fr 30px 1.05fr;gap:6px;align-items:center">{c1}{pl}{c2}{ar}{c3}</div>'


SPECS['job-bank-salaires-mediane-18-novembre-2026'] = dict(
    theme='b',
    title=T('Job Bank : salaires mis à jour', 'Job Bank: updated wages', 'Job Bank: تحديث الأجور'),
    sub=T('Mise à jour annuelle d\'EDSC · 18 novembre 2026 · EIMT', 'ESDC annual update · November 18, 2026 · LMIA', 'التحديث السنوي لـ ESDC · 18 نوفمبر 2026 · LMIA'),
    src=EDSC,
    blocks=[('raw', _jb)])

SPECS['programme-rural-parcours-etape-par-etape-21-novembre-2026'] = dict(
    theme='b',
    title=T('Programme rural : le parcours en 6 étapes', 'Rural program: the 6-step path', 'البرنامج الريفي: المسار في 6 خطوات'),
    sub=T('Du statut d\'employeur désigné à la demande de résidence permanente', 'From designated employer status to the permanent residence application', 'من صفة صاحب العمل المعتمد إلى طلب الإقامة الدائمة'),
    src=IRCC,
    blocks=[('cards', [
        dict(cls='side navy', num=1, title=T('La communauté désigne l\'employeur', 'The community designates the employer', 'المجتمع المحلي يعتمد صاحب العمل'), text=T('Selon son besoin de main-d\'œuvre, sa réputation et sa capacité à accueillir.', 'Based on its labour needs, its reputation and its capacity to welcome newcomers.', 'بحسب حاجته إلى اليد العاملة وسمعته وقدرته على الاستقبال.')),
        dict(cls='side navy', num=2, title=T('L\'employeur se forme', 'The employer completes training', 'صاحب العمل يتلقى التدريب'), text=T('Formation obligatoire, puis ses postes sont publiés sur le site de la communauté.', 'Mandatory training, then its positions are posted on the community\'s website.', 'تدريب إلزامي، ثم تُنشر وظائفه على موقع المجتمع المحلي.')),
        dict(cls='side navy', num=3, title=T('Offre d\'emploi', 'Job offer', 'عرض العمل'), text=T('Offre valide d\'un employeur désigné, dans un secteur ou une profession prioritaire.', 'Valid offer from a designated employer, in a priority sector or occupation.', 'عرض صالح من صاحب عمل معتمد، في قطاع أو مهنة ذات أولوية.')),
        dict(cls='side navy', num=4, title=T('Demande de recommandation', 'Recommendation request', 'طلب التوصية'), text=T('C\'est l\'employeur qui l\'envoie directement à la communauté.', 'The employer sends it directly to the community.', 'صاحب العمل هو من يرسله مباشرة إلى المجتمع المحلي.')),
        dict(cls='side navy', num=5, title=T('La communauté vérifie', 'The community checks', 'المجتمع المحلي يتحقق'), text=T('Poste prioritaire, offre réelle, candidat qui remplit les exigences. Elle remet un certificat.', 'Priority position, genuine offer, candidate who meets the requirements. It issues a certificate.', 'وظيفة ذات أولوية، عرض حقيقي، مرشح يستوفي الشروط. ثم تمنح شهادة.')),
        dict(cls='side', num=6, title=T('Demande de RP à IRCC', 'PR application to IRCC', 'طلب الإقامة الدائمة إلى IRCC'), text=T('Avec le certificat de recommandation. IRCC traite la demande : rien n\'est garanti.', 'With the recommendation certificate. IRCC processes the application: nothing is guaranteed.', 'مع شهادة التوصية. تعالج IRCC الطلب: ولا شيء مضمون.'))], 3)])


def _prov(lang):
    cols = [
        (T('Colombie-Britannique', 'British Columbia', 'كولومبيا البريطانية'), 3, ['West Kootenay', 'North Okanagan Shuswap', 'Peace Liard']),
        (T('Alberta', 'Alberta', 'ألبرتا'), 1, ['Claresholm']),
        (T('Saskatchewan', 'Saskatchewan', 'ساسكاتشوان'), 1, ['Moose Jaw']),
        (T('Manitoba', 'Manitoba', 'مانيتوبا'), 3, ['Steinbach', 'Altona/Rhineland', 'Brandon']),
        (T('Ontario', 'Ontario', 'أونتاريو'), 5, ['North Bay', 'Sudbury', 'Timmins', 'Sault Ste. Marie', 'Thunder Bay']),
        (T('Nouvelle-Écosse', 'Nova Scotia', 'نوفا سكوشا'), 1, ['Pictou County'])]
    h = ''
    for nm, c, items in cols:
        pills = ''.join(f'<div class="pill" dir="ltr" style="font-weight:700;font-size:15px;margin:6px 0;padding:8px 10px;text-align:{"right" if lang == "ar" else "left"}">{x}</div>' for x in items)
        h += (f'<div style="background:#e3dbc6;border-inline-start:6px solid #15233e;border-radius:8px;padding:10px 10px 6px;align-self:start"><div style="display:flex;justify-content:space-between;align-items:flex-start;gap:6px">'
              f'<b style="font-family:Lora,serif;font-size:16px;line-height:1.15">{e(nm, lang)}</b><b style="font-family:Lora,serif;font-size:30px;color:#e2252b;line-height:1">{c}</b></div>{pills}</div>')
    return f'<div class="blk" style="display:grid;grid-template-columns:1fr .8fr .8fr 1.15fr 1.2fr .95fr;gap:8px">{h}</div>'


SPECS['programme-rural-14-communautes-par-province-21-novembre-2026'] = dict(
    theme='b',
    title=T('Les 14 communautés, province par province', 'The 14 communities, province by province', 'المجتمعات الـ14، مقاطعةً بمقاطعة'),
    sub=T('Communautés du pilote, attendues dans le programme permanent', 'Pilot communities, expected in the permanent program', 'مجتمعات المشروع التجريبي المتوقعة في البرنامج الدائم'),
    src=IRCC,
    blocks=[('raw', _prov),
            ('fine', T('Pour une nouvelle communauté : moins de 200 000 habitants et un score d\'éloignement d\'au moins 0,20 (Statistique Canada). Aucun calendrier d\'ajout n\'est annoncé.',
                       'For a new community: fewer than 200,000 residents and a remoteness score of at least 0.20 (Statistics Canada). No timeline for additions has been announced.',
                       'لإضافة مجتمع جديد: أقل من 200,000 نسمة ومؤشر نأي لا يقل عن 0.20 (إحصاءات كندا). ولم يُعلن أي جدول زمني للإضافة.'))])

SPECS['programme-rural-qui-fait-quoi-21-novembre-2026'] = dict(
    theme='b',
    title=T('Qui fait quoi dans le programme rural', 'Who does what in the rural program', 'من يفعل ماذا في البرنامج الريفي'),
    sub=T('IRCC, communauté, employeur désigné et candidat', 'IRCC, community, designated employer and candidate', 'IRCC والمجتمع المحلي وصاحب العمل المعتمد والمرشح'),
    src=IRCC,
    blocks=[
        ('cards', [
            dict(cls='side navy', title=T('IRCC', 'IRCC', 'IRCC'), hc='big', text=T('Reçoit la demande de résidence permanente et rend la décision.', 'Receives the permanent residence application and makes the decision.', 'تتلقى طلب الإقامة الدائمة وتتخذ القرار.')),
            dict(cls='side navy', title=T('La communauté', 'The community', 'المجتمع المحلي'), hc='big', text=T('Désigne les employeurs, fixe les secteurs et professions prioritaires, vérifie l\'offre et recommande le candidat.', 'Designates employers, sets the priority sectors and occupations, checks the offer and recommends the candidate.', 'تعتمد أصحاب العمل وتحدد القطاعات والمهن ذات الأولوية وتتحقق من العرض وتوصي بالمرشح.')),
            dict(cls='side navy', title=T('L\'employeur désigné', 'The designated employer', 'صاحب العمل المعتمد'), hc='big', text=T('Suit la formation, publie les postes, fait l\'offre d\'emploi et demande la recommandation.', 'Takes the training, posts the positions, makes the job offer and requests the recommendation.', 'يتلقى التدريب وينشر الوظائف ويقدّم عرض العمل ويطلب التوصية.')),
            dict(cls='side', title=T('Le candidat', 'The candidate', 'المرشح'), hc='big', text=T('Réunit l\'expérience, la langue, le diplôme et les fonds. Ne demande pas lui-même la recommandation.', 'Brings together the experience, language, diploma and funds. Does not request the recommendation himself.', 'يجمع الخبرة واللغة والشهادة والأموال. ولا يطلب التوصية بنفسه.'))], 4),
        ('banner', T('<b>Recruteurs désignés :</b> les pages d\'IRCC n\'en mentionnent aucun. Seuls les employeurs désignés par une communauté peuvent faire une offre. <b>Ne payez jamais</b> pour une offre d\'emploi ou une recommandation.',
                     '<b>Designated recruiters:</b> IRCC\'s pages mention none. Only employers designated by a community can make an offer. <b>Never pay</b> for a job offer or a recommendation.',
                     '<b>مكاتب التوظيف المعتمدة:</b> لا تذكر صفحات IRCC أيًّا منها. وحدهم أصحاب العمل الذين تعتمدهم مجتمع محلي يمكنهم تقديم عرض. <b>لا تدفعوا أبدًا</b> مقابل عرض عمل أو توصية.'))])


def _wexp(lang):
    A = ARR(lang)
    rows = [(T('TEER 0 ou 1', 'TEER 0 or 1', 'TEER 0 أو 1'), T('TEER 0 à 3', 'TEER 0 to 3', 'TEER 0 إلى 3')), (T('TEER 2', 'TEER 2', 'TEER 2'), T('TEER 1 à 4', 'TEER 1 to 4', 'TEER 1 إلى 4')),
            (T('TEER 3 ou 4', 'TEER 3 or 4', 'TEER 3 أو 4'), T('TEER 2 à 4', 'TEER 2 to 4', 'TEER 2 إلى 4')), (T('TEER 5', 'TEER 5', 'TEER 5'), T('Même code CNP (5 chiffres)', 'Same NOC code (5 digits)', 'رمز NOC نفسه (5 أرقام)'))]
    left = (f'<div class="card side navy" style="padding:18px 22px"><h4 class="big" style="font-size:26px">{e(T("1 560 heures en 3 ans", "1,560 hours in 3 years", "1,560 ساعة خلال 3 سنوات"), lang)}</h4>'
            f'<p style="font-size:17px;color:#46506a;margin:4px 0 8px">{e(T("Trois façons d\'y arriver, travail rémunéré et lié à l\'offre :", "Three ways to get there, paid work related to the offer:", "ثلاث طرق للوصول إليها، بعمل مدفوع الأجر ومرتبط بالعرض:"), lang)}</p>'
            f'<div class="pill">{e(T("<b>30 h par semaine</b> pendant 12 mois", "<b>30 hours a week</b> for 12 months", "<b>30 ساعة أسبوعيًا</b> لمدة 12 شهرًا"), lang)}</div>'
            f'<div class="pill">{e(T("<b>15 h par semaine</b> pendant 24 mois", "<b>15 hours a week</b> for 24 months", "<b>15 ساعة أسبوعيًا</b> لمدة 24 شهرًا"), lang)}</div>'
            f'<div class="pill">{e(T("<b>Plusieurs emplois</b> additionnés", "<b>Several jobs</b> added together", "<b>عدة وظائف</b> تُجمع ساعاتها"), lang)}</div>'
            f'<p style="font-size:16px;color:#46506a;margin-top:10px">{e(T("<b>Ne comptent pas :</b> bénévolat, stage non rémunéré, travail autonome.", "<b>Do not count:</b> volunteering, unpaid internships, self-employment.", "<b>لا تُحتسب:</b> العمل التطوعي والتدريب غير المدفوع والعمل الحر."), lang)}</p></div>')
    mp = ''.join(f'<div style="display:grid;grid-template-columns:1fr 30px 1.15fr;align-items:center;gap:6px;margin:10px 0"><div class="btn" style="background:#15233e;margin:0;border-radius:20px">{e(a, lang)}</div><div style="color:#e2252b;font-weight:700;font-size:22px;text-align:center">{A}</div><div class="pill" style="margin:0;font-weight:700">{e(b, lang)}</div></div>' for a, b in rows)
    right = (f'<div class="card side" style="border-inline-start-color:#e2252b;padding:18px 22px"><h4 class="big" style="font-size:24px;line-height:1.25">{e(T("Niveau du poste offert → expérience acceptée", "Level of the job offered → experience accepted", "مستوى الوظيفة المعروضة ← الخبرة المقبولة"), lang)}</h4>{mp}</div>')
    return f'<div class="blk" style="display:grid;grid-template-columns:1fr 1.05fr;gap:20px">{left}{right}</div>'


SPECS['programme-rural-experience-de-travail-21-novembre-2026'] = dict(
    theme='b',
    title=T('Expérience de travail : ce qui compte', 'Work experience: what counts', 'الخبرة العملية: ما الذي يُحتسب'),
    sub=T('Heures, niveau du poste et expérience acceptée', 'Hours, job level and accepted experience', 'الساعات ومستوى الوظيفة والخبرة المقبولة'),
    src=IRCC,
    blocks=[('raw', _wexp)])


def _prof(lang):
    def chk(t, d):
        return f'<div class="chk"><i>✓</i><div><b>{e(t, lang)}</b><span>{e(d, lang)}</span></div></div>'
    left = (f'<div class="card side navy" style="padding:18px 22px"><h4 class="big" style="font-size:23px;line-height:1.25">{e(T("Quelles professions ? Cela dépend de la communauté", "Which occupations? It depends on the community", "أي المهن؟ يتوقف ذلك على المجتمع المحلي"), lang)}</h4>'
            f'<p style="font-size:15.5px;color:#46506a;margin:4px 0 10px">{e(T("Il n\'existe pas de liste nationale. Avant de viser un poste, vérifiez :", "There is no national list. Before targeting a position, check:", "لا توجد قائمة وطنية. قبل استهداف وظيفة، تحقّقوا من:"), lang)}</p>'
            + chk(T('Le code CNP de l\'offre', 'The offer\'s NOC code', 'رمز NOC الخاص بالعرض'), T('Est-il sur la liste des professions prioritaires de la communauté ?', 'Is it on the community\'s list of priority occupations?', 'هل هو ضمن قائمة المهن ذات الأولوية في المجتمع المحلي؟'))
            + chk(T('L\'employeur', 'The employer', 'صاحب العمل'), T('Figure-t-il sur la liste publiée par la communauté ?', 'Is it on the list published by the community?', 'هل هو مدرج في القائمة التي ينشرها المجتمع المحلي؟'))
            + chk(T('Le plafond et la période de dépôt', 'The cap and the filing period', 'السقف وفترة التقديم'), T('Les places de cette profession sont-elles encore ouvertes ?', 'Are spots for this occupation still open?', 'هل لا تزال أماكن هذه المهنة متاحة؟'))
            + chk(T('La date de la liste', 'The date of the list', 'تاريخ القائمة'), T('Les priorités sont revues chaque année et peuvent changer en cours d\'année.', 'Priorities are reviewed every year and may change during the year.', 'تُراجع الأولويات سنويًا وقد تتغيّر خلال السنة.')) + '</div>')
    right = (f'<div class="card side" style="border-inline-start-color:#e2252b;padding:18px 22px"><h4 class="big" style="font-size:23px;line-height:1.25">{e(T("Dispense d\'expérience pour certains diplômés", "Experience waiver for some graduates", "إعفاء من الخبرة لبعض الخريجين"), lang)}</h4>'
             f'<p style="font-size:16px;color:#46506a;margin:4px 0 8px">{e(T("Un diplômé d\'un établissement postsecondaire public de la communauté peut être dispensé de l\'expérience, s\'il a :", "A graduate of a public post-secondary institution in the community may be exempt from the experience requirement if they have:", "يمكن إعفاء خريج مؤسسة تعليم عالٍ عامة في المجتمع المحلي من شرط الخبرة إذا:"), lang)}</p>'
             f'<div class="pill">{e(T("terminé son programme à temps plein", "completed their program full-time", "أنهى برنامجه الدراسي بدوام كامل"), lang)}</div>'
             f'<div class="pill">{e(T("obtenu son diplôme (programme de 2 ans ou plus) dans les <b>18 derniers mois</b>", "earned their credential (2-year program or longer) in the <b>last 18 months</b>", "حصل على شهادته (برنامج مدته سنتان أو أكثر) خلال <b>الأشهر الـ18 الأخيرة</b>"), lang)}</div>'
             f'<div class="pill">{e(T("vécu dans la communauté <b>16 des 24 derniers mois</b>", "lived in the community <b>16 of the last 24 months</b>", "عاش في المجتمع المحلي <b>16 شهرًا من آخر 24 شهرًا</b>"), lang)}</div>'
             f'<p style="font-size:14.5px;color:#46506a;margin-top:8px">{e(T("Exclus : programmes surtout à distance ou en langue de la majorité, bourse avec retour au pays.", "Excluded: mostly distance programs or programs in the majority language, scholarship with return to home country.", "مستثنى: البرامج التي تُدرَّس غالبًا عن بُعد أو بلغة الأغلبية، والمنح المشروطة بالعودة إلى بلد المنشأ."), lang)}</p></div>')
    return f'<div class="blk" style="display:grid;grid-template-columns:1.05fr 1fr;gap:20px">{left}{right}</div>'


SPECS['programme-rural-professions-et-dispense-21-novembre-2026'] = dict(
    theme='b',
    title=T('Professions et dispense : ce qu\'il faut vérifier', 'Occupations and waiver: what to check', 'المهن والإعفاء: ما يجب التحقق منه'),
    sub=T('Chaque communauté fixe ses propres priorités', 'Each community sets its own priorities', 'كل مجتمع محلي يحدد أولوياته بنفسه'),
    src=IRCC,
    blocks=[('raw', _prof)])


def _provtab(lang):
    rows = [
        (T('Alberta', 'Alberta', 'ألبرتا'), T('Alberta Opportunity Stream, Rural Renewal, Tourism', 'Alberta Opportunity Stream, Rural Renewal, Tourism', 'Alberta Opportunity Stream وRural Renewal وTourism'), T('2 au 13 nov.', 'Nov 2 to 13', '2 إلى 13 نوفمبر'), T('547 (4 tirages)', '547 (4 draws)', '547 (4 جولات)')),
        (T('Colombie-Britannique', 'British Columbia', 'كولومبيا البريطانية'), T('Petite enfance, construction, santé, entrepreneurs', 'Early childhood, construction, health, entrepreneurs', 'الطفولة المبكرة، البناء، الصحة، رواد الأعمال'), T('13 et 17 nov.', 'Nov 13 and 17', '13 و17 نوفمبر'), '153 · 128 · 103 · 12'),
        (T('Terre-Neuve-et-Labrador', 'Newfoundland and Labrador', 'نيوفاوندلاند ولابرادور'), T('NLPNP et Atlantic Immigration Program', 'NLPNP and Atlantic Immigration Program', 'NLPNP وAtlantic Immigration Program'), T('16 et 19 nov.', 'Nov 16 and 19', '16 و19 نوفمبر'), '54 · 98'),
        (T('Nouveau-Brunswick', 'New Brunswick', 'نيو برونزويك'), T('Travailleurs qualifiés', 'Skilled workers', 'العمال المهرة'), T('13 nov.', 'Nov 13', '13 نوفمبر'), '198'),
        (T('Île-du-Prince-Édouard', 'Prince Edward Island', 'جزيرة الأمير إدوارد'), T('Labour et Entrée express', 'Labour and Express Entry', 'Labour وExpress Entry'), T('20 nov.', 'Nov 20', '20 نوفمبر'), '116'),
        (T('Manitoba', 'Manitoba', 'مانيتوبا'), T('Tirage n° 283', 'Draw no. 283', 'الجولة رقم 283'), T('5 nov.', 'Nov 5', '5 نوفمبر'), '526'),
        (T('Territoires du Nord-Ouest', 'Northwest Territories', 'الأقاليم الشمالية الغربية'), 'Employer-Driven', T('18 nov.', 'Nov 18', '18 نوفمبر'), '50')]
    hd = [T('PROVINCE', 'PROVINCE', 'المقاطعة'), T('VOLETS', 'STREAMS', 'المسارات'), T('DATES', 'DATES', 'التواريخ'), T('INVITATIONS', 'INVITATIONS', 'الدعوات')]
    th = ''.join(f'<th style="text-align:start;font-size:13px;letter-spacing:.08em;color:#46506a;padding:6px 8px;border-bottom:2.5px solid #15233e">{e(h, lang)}</th>' for h in hd)
    body = ''.join(f'<tr><td style="font-family:{"Cairo" if lang == "ar" else "Lora"},serif;font-weight:700;font-size:18px;padding:11px 8px;border-bottom:1px solid #ddd3bb;width:26%">{e(a, lang)}</td>'
                   f'<td style="font-size:15px;color:#26324c;padding:11px 8px;border-bottom:1px solid #ddd3bb;width:36%">{e(b, lang)}</td><td style="font-size:15px;color:#46506a;padding:11px 8px;border-bottom:1px solid #ddd3bb;width:15%">{e(c, lang)}</td>'
                   f'<td style="font-family:{"Cairo" if lang == "ar" else "Lora"},serif;font-weight:700;font-size:18px;padding:11px 8px;border-bottom:1px solid #ddd3bb">{e(d, lang)}</td></tr>' for a, b, c, d in rows)
    return f'<div class="blk"><table style="width:100%;border-collapse:collapse"><tr>{th}</tr>{body}</table></div>'


SPECS['provinces-tirages-novembre-2026'] = dict(
    theme='b',
    title=T('Candidats des provinces : tirages récents', 'Provincial nominees: recent draws', 'مرشحو المقاطعات: أحدث الجولات'),
    sub=T('Invitations, novembre 2026 · tirages passés, scores non comparables entre provinces', 'Invitations, November 2026 · past draws, scores not comparable between provinces', 'الدعوات، نوفمبر 2026 · جولات سابقة، والنتائج غير قابلة للمقارنة بين المقاطعات'),
    src=T('sites officiels des provinces', 'official provincial websites', 'المواقع الرسمية للمقاطعات'),
    blocks=[('raw', _provtab)])


def _timeline3(lang):
    items = [
        (T('16 OCTOBRE', 'OCTOBER 16', '16 أكتوبر'), 'navy', T('Annonce', 'Announcement', 'الإعلان'), T('IRCC annonce la réforme des points d\'Entrée express et prévient que les rondes seront suspendues pendant le recalcul des profils.', 'IRCC announces the reform of Express Entry points and warns that draws will be paused while profiles are recalculated.', 'تعلن IRCC إصلاح نقاط الدخول السريع وتنبّه إلى تعليق الجولات أثناء إعادة احتساب الملفات.'), None),
        (T('3 NOVEMBRE', 'NOVEMBER 3', '3 نوفمبر'), 'red', T('En vigueur', 'In force', 'بدء السريان'), T('Les nouvelles règles du CRS s\'appliquent. Les scores sont recalculés automatiquement (jusqu\'à deux semaines) et les invitations sont en pause.', 'The new CRS rules apply. Scores are recalculated automatically (up to two weeks) and invitations are paused.', 'تُطبَّق قواعد CRS الجديدة. تُعاد النتائج تلقائيًا (حتى أسبوعين) وتتوقف الدعوات مؤقتًا.'), None),
        (T('23 NOVEMBRE', 'NOVEMBER 23', '23 نوفمبر'), 'navy', T('Reprise', 'Resumption', 'الاستئناف'), T('invitations aux candidats avec nomination provinciale. Score CRS minimal : 673.', 'invitations to candidates with a provincial nomination. Minimum CRS score: 673.', 'دعوة لمرشحين حاصلين على ترشيح إقليمي. الحد الأدنى لنتيجة CRS: 673.'), T('1 999', '1,999', '1,999'))]
    heads = ''.join(f'<div style="color:#e2252b;font-weight:700;font-size:20px;letter-spacing:.03em">{e(h, lang)}</div>' for h, *_ in items)
    dots = ''.join('<div style="position:relative;height:26px"><div style="position:absolute;top:11px;inset-inline:-16px;height:4px;background:#15233e"></div>'
                   '<div style="position:absolute;top:2px;inset-inline-start:0;width:22px;height:22px;border-radius:50%;background:#f1ebde;border:3px solid #15233e"><div style="margin:3px;width:10px;height:10px;border-radius:50%;background:#e2252b"></div></div></div>' for _ in items)
    cards = ''
    for h, c, t, d, big in items:
        bg = f'<span style="font-family:Lora,serif;font-weight:700;font-size:44px;line-height:1">{e(big, lang)}</span> ' if big else ''
        cards += (f'<div class="card side" style="border-inline-start-color:{COL[c]};padding:16px 20px;min-height:200px"><h4 class="big" style="font-size:24px">{e(t, lang)}</h4>'
                  f'<p style="font-size:17.5px;line-height:1.45;color:#26324c;margin-top:4px">{bg}{e(d, lang)}</p></div>')
    return (f'<div class="blk" style="margin-top:36px"><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:24px">{heads}</div>'
            f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:24px;margin:6px 0 12px">{dots}</div>'
            f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:24px">{cards}</div></div>')


SPECS['entree-express-pause-reprise-23-novembre-2026'] = dict(
    theme='b',
    title=T('Entrée express : de la pause à la reprise', 'Express Entry: from pause to resumption', 'الدخول السريع: من التوقف إلى الاستئناف'),
    sub=T('Calendrier des nouvelles règles du CRS et du tirage du 23 novembre 2026', 'Timeline of the new CRS rules and the November 23, 2026 draw', 'الجدول الزمني لقواعد CRS الجديدة وجولة 23 نوفمبر 2026'),
    src=IRCC,
    blocks=[('raw', _timeline3),
            ('fine', T('Aucune invitation n\'est garantie · un tirage passé ne prédit pas le prochain', 'No invitation is guaranteed · a past draw does not predict the next one', 'لا توجد دعوة مضمونة · الجولة السابقة لا تتنبأ بالقادمة'))])
