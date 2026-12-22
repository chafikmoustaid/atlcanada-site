#!/usr/bin/env python3
"""Positionnement mondial (demande du 21 déc. 2026) : ATL Canada accompagne des clients de tous les pays, pas seulement Montréal et Casablanca.
1) textes et sur-titres, menu, données structurées ; 2) accueil : boutons du haut de page et section carte du monde ;
3) pages de services : bloc « En bref ». FR/EN/AR. Idempotent. Lancé par postprocess.sh, avant ar_typo.py et fr_en_typo.py.
Les prix des blocs « En bref » sont lus dans l'encadré « Combien ça coûte ? » de chaque page : une seule source."""
import re, glob, os, json
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
def lang(rel): return rel[:2] if rel[:3] in ('en/', 'ar/') else 'fr'
def rx(t): return re.compile(re.escape(t).replace(r'\ ', '[ \u00a0]').replace("'", "(?:'|&\\#x27;|’)"))
EYE = {'fr': 'Clients du monde entier', 'en': 'Clients worldwide', 'ar': 'زبناء من كل أنحاء العالم'}
AREA = {'fr': 'Monde entier', 'en': 'Worldwide', 'ar': 'جميع أنحاء العالم'}
ORG = {'fr': "Cabinet de consultation en immigration canadienne basé à Montréal, au service de clients du monde entier. Consultant réglementé CCIC, permis R705645.",
       'en': 'Canadian immigration consulting firm based in Montréal, serving clients worldwide. CICC-regulated consultant, licence R705645.',
       'ar': 'مكتب استشارات في الهجرة إلى كندا مقرّه مونتريال، في خدمة زبناء من جميع أنحاء العالم. مستشار مرخَّص من CCIC، ترخيص رقم R705645.'}
SUB = [  # remplacements de texte (corps, balises meta et JSON-LD)
 ("avec des bureaux à Montréal et à Casablanca, au service des candidats du Maroc, d'ailleurs et des personnes déjà au Canada.", "au service de clients du monde entier, à l'étranger ou déjà au Canada."),
 ('with offices in Montréal and Casablanca, serving candidates from Morocco and elsewhere and people already in Canada.', 'serving clients worldwide, whether abroad or already in Canada.'),
 ('بمكتبين في مونتريال والدار البيضاء، في خدمة المرشحين من المغرب ومن غيره، والمقيمين أصلًا في كندا.', 'في خدمة زبناء من جميع أنحاء العالم، سواء كانوا في الخارج أو داخل كندا.'),
 ('Servez-vous seulement les candidats du Maroc ?', 'Dans quels pays acceptez-vous des clients ?'),
 ("Non. Nous accompagnons aussi des personnes d'autres nationalités et des personnes déjà au Canada.", "Partout dans le monde, toutes nationalités confondues, y compris les personnes déjà au Canada. Les consultations se font à distance, par téléphone, WhatsApp ou Teams."),
 ('Do you serve only candidates from Morocco?', 'Which countries do you accept clients from?'),
 ('No. We also support people from other countries and people already in Canada.', 'Anywhere in the world, all nationalities, including people already in Canada. Consultations are held remotely, by phone, WhatsApp or Teams.'),
 ('هل تخدمون المرشحين المغاربة فقط؟', 'من أي بلدان تقبلون الزبناء؟'),
 ('لا. نرافق أيضًا أشخاصًا من جنسيات أخرى ومقيمين أصلًا في كندا.', 'من أي مكان في العالم ومن جميع الجنسيات، بمن فيهم المقيمون في كندا. تتم الاستشارات عن بُعد عبر الهاتف أو واتساب أو Teams.'),
 ('Travaillez-vous avec des clients hors du Canada et du Maroc ?', 'Travaillez-vous avec des clients de tous les pays ?'),
 ('Oui. Nos consultations se font aussi à distance par téléphone et visioconférence, ce qui nous permet', 'Oui. Nos consultations se font à distance, par téléphone et visioconférence, ce qui nous permet'),
 ('Do you work with clients outside Canada and Morocco?', 'Do you work with clients from every country?'),
 ('Yes. Our consultations also take place remotely by phone', 'Yes. Our consultations take place remotely, by phone'),
 ('هل تعملون مع زبناء خارج كندا والمغرب؟', 'هل تعملون مع زبناء من جميع البلدان؟'),
 ('نعم. تتم استشاراتنا أيضًا عن بُعد', 'نعم. تتم استشاراتنا عن بُعد'),
 ("Que vous partiez de l'étranger (notamment du Maroc) ou", "Que vous partiez de n'importe quel pays ou"),
 ('سواء سافرت من الخارج (لا سيما من المغرب) أو', 'سواء سافرت من أي بلد في العالم أو'),
 # accueil
 ('<p class="lede">ATL Canada accompagne les étudiants, travailleurs, familles et visiteurs à chaque étape', '<p class="lede">Où que vous soyez dans le monde, ATL Canada accompagne les étudiants, travailleurs, familles et visiteurs à chaque étape'),
 ('<p class="lede">ATL Canada supports students, workers, families and visitors at every step', '<p class="lede">Wherever you are in the world, ATL Canada supports students, workers, families and visitors at every step'),
 ('>يرافق ATL Canada الطلبة', '>أينما كنت في العالم، يرافق ATL Canada الطلبة'),
 ('الهجرة إلى كندا من المغرب مع مستشار مرخَّص | ATL Canada', 'الهجرة إلى كندا من أي بلد مع مستشار مرخَّص | ATL Canada'),
 ('مستشار هجرة مرخَّص (CCIC رقم R705645) في الدار البيضاء ومونتريال. احجز موعدًا.', 'مستشار هجرة مرخَّص (CCIC رقم R705645) يرافقك من المغرب أو من أي بلد. احجز موعدًا.'),
 # questions et liens encore centrés sur le Maroc
 ('Le service est-il réservé aux candidats du Maroc ?', 'Le service est-il ouvert à toutes les nationalités ?'),
 ("Non. Nous accompagnons aussi des personnes d'autres nationalités et des personnes déjà au Canada, par exemple", "Oui. Nous accompagnons des personnes de tous les pays, y compris celles qui sont déjà au Canada, par exemple"),
 ('Is the service reserved for candidates from Morocco?', 'Is the service open to all nationalities?'),
 ('No. We also support people of other nationalities and people already in Canada, for example', 'Yes. We support people from every country, including people already in Canada, for example'),
 ('هل الخدمة خاصة بالمرشحين من المغرب؟', 'هل الخدمة مفتوحة لجميع الجنسيات؟'),
 ('لا. نرافق أيضًا أشخاصًا من جنسيات أخرى وأشخاصًا موجودين في كندا، مثلًا', 'نعم. نرافق أشخاصًا من جميع البلدان، بمن فيهم الموجودون في كندا، مثلًا'),
 ('Puis-je consulter depuis le Maroc ou un autre pays ?', "Puis-je consulter depuis n'importe quel pays ?"),
 ('Can I consult from Morocco or another country?', 'Can I consult from any country?'),
 ('هل يمكنني الاستشارة من المغرب أو من بلد آخر؟', 'هل يمكنني الاستشارة من أي بلد؟'),
 ('الدراسة في كندا انطلاقًا من المغرب:', 'الدراسة في كندا انطلاقًا من أي بلد:'),
 ('هل يحتاج المواطن المغربي إلى تصريح دراسة؟', 'هل أحتاج إلى تصريح دراسة؟'),
 ('(البصمات والصورة) في مركز VFS Global بالمغرب.', '(البصمات والصورة) (من المغرب: في مركز VFS Global).'),
 ('بموعد مسبق في مركز VFS Global بالمغرب، وتبقى', 'بموعد مسبق (من المغرب: في مركز VFS Global)، وتبقى'),
 (' (this is the case for Moroccan citizens) when', ' when'),
 (">permis d'études depuis le Maroc</a>", ">permis d'études</a>"), (">Permis d'études depuis le Maroc</a>", ">Permis d'études</a>"),
]
SUB = [(rx(a), b) for a, b in SUB]
RAW = [  # accueil : bandeau de confiance ; menus français
 (re.compile(r'<span>Basé[ \u00a0]à[ \u00a0]<a class="loc" href="#adresses"><strong>Montréal</strong></a>, <strong>consultations[ \u00a0]à[ \u00a0]distance</strong>[ \u00a0]partout dans[ \u00a0]le[ \u00a0]monde</span>'), '<span>Clients du <strong>monde entier</strong>, <strong>consultations à distance</strong></span>'),
 (re.compile(r'<span>Based[ \u00a0]in[ \u00a0]<a class="loc" href="#adresses"><strong>Montréal</strong></a>, <strong>remote consultations</strong>[ \u00a0]worldwide</span>'), '<span>Clients <strong>worldwide</strong>, <strong>remote consultations</strong></span>'),
 (re.compile(r'<span>مقرّنا[ \u00a0]في[ \u00a0]<a class="loc" href="#adresses"><strong>مونتريال</strong></a>،[ \u00a0]و<strong>استشارات[ \u00a0]عن[ \u00a0]بُعد</strong>[ \u00a0]في[ \u00a0]جميع[ \u00a0]أنحاء[ \u00a0]العالم</span>'), '<span>زبناء من <strong>جميع أنحاء العالم</strong>، <strong>استشارات عن بُعد</strong></span>'),
 (re.compile(r'<a href="/maroc/">(?:Depuis[ \u00a0]le[ \u00a0]Maroc|Maroc)</a>'), '<a href="/a-propos/">À propos</a>'),
]
CITY = r'(?:Montréal · Casablanca|Partout[ \u00a0]dans[ \u00a0]le[ \u00a0]monde|مونتريال · الدار[ \u00a0]البيضاء)'
KEEP = ('maroc/', 'documents-maroc-immigration-canada/', 'en/moroccan-documents/', 'ar/moroccan-documents/')

# ---------- accueil ----------
CTA = {'fr': ('/rendez-vous/', 'Prendre rendez-vous', '/evaluer-mon-dossier/', 'Évaluer mon dossier'),
       'en': ('/en/book-consultation/', 'Book a consultation', '/en/evaluate-my-case/', 'Assess my case'),
       'ar': ('/ar/book-consultation/', 'احجز موعدًا', '/ar/evaluate-my-case/', 'قيّم ملفك')}
WORLD = {
 'fr': ('Partout dans le monde', 'Votre pays de départ ne change rien à notre accompagnement', "D'Afrique, d'Europe, d'Asie, des Amériques ou déjà au Canada : nous préparons votre dossier avec vous, à distance.",
        [('Toutes les nationalités', "Nous regardons les règles qui s'appliquent à votre pays et à votre situation."), ('Tout à distance', 'Consultation par téléphone, WhatsApp ou Teams, à une heure confirmée avec vous.'), ('En trois langues', 'Français, anglais et arabe.')],
        'Illustration : carte du monde avec des trajets de plusieurs continents vers le Canada'),
 'en': ('Worldwide', 'Wherever you start from, you get the same support', 'From Africa, Europe, Asia, the Americas or already in Canada: we prepare your application with you, remotely.',
        [('All nationalities', 'We look at the rules that apply to your country and your situation.'), ('Fully remote', 'Consultation by phone, WhatsApp or Teams, at a time confirmed with you.'), ('In three languages', 'French, English and Arabic.')],
        'Illustration: world map with routes from several continents to Canada'),
 'ar': ('في جميع أنحاء العالم', 'أينما كنت، تحظى بالمرافقة نفسها', 'من إفريقيا أو أوروبا أو آسيا أو الأمريكتين، أو من داخل كندا: نُعدّ ملفك معك عن بُعد.',
        [('جميع الجنسيات', 'ننظر في القواعد التي تنطبق على بلدك وعلى وضعك.'), ('كل شيء عن بُعد', 'استشارة عبر الهاتف أو واتساب أو Teams، في وقت نؤكده معك.'), ('بثلاث لغات', 'العربية والفرنسية والإنجليزية.')],
        'رسم توضيحي: خريطة العالم مع مسارات من عدة قارات نحو كندا'),
}
# icônes des trois puces (monde, téléphone, bulles) ; le séparateur n'est visible que si la feuille de style ne se charge pas
ICO = ('<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>',
       '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.9 2z"/></svg>',
       '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20.5l1.4-4.9A8 8 0 1 1 21 12z"/><path d="M8.5 10.5h7M8.5 14h4.5"/></svg>')
SEP = {'fr': ' : ', 'en': ': ', 'ar': ': '}
def home(s, l):
    a, b, c, d = CTA[l]
    cta = f'<!-- HCTA --><div class="cta-row"><a class="btn btn-solid" href="{a}">{b}</a><a class="btn btn-outline" href="{c}">{d}</a></div><!-- /HCTA -->'
    s = re.sub(r'\n? *<!-- HCTA -->.*?<!-- /HCTA -->', '', s, flags=re.S)
    s, n = re.subn(r'(<section class="hero">.*?<p class="lede">.*?</p>)', lambda m: m.group(1) + '\n        ' + cta, s, count=1, flags=re.S)
    k, h, p, li, alt = WORLD[l]
    sec = (f'  <!-- WORLD:START -->\n  <section class="world"><div class="wrap world-in"><div class="world-copy"><p class="eyebrow">{k}</p><h2>{h}</h2><p class="world-p">{p}</p><ul>'
           + ''.join(f'<li><span class="w-ico">{ic}</span><span class="w-txt"><strong>{x}</strong><span class="w-sep" aria-hidden="true">{SEP[l]}</span><span class="w-d">{y}</span></span></li>' for ic, (x, y) in zip(ICO, li))
           + f'</ul></div><img src="/assets/monde-sombre.svg" alt="{alt}" width="1000" height="431" loading="lazy" decoding="async"></div></section>\n  <!-- WORLD:END -->\n')
    s = re.sub(r' *<!-- WORLD:START -->.*?<!-- WORLD:END -->\n', '', s, flags=re.S)
    s, q = re.subn(r'(<section class="trust">.*?</section>\n)', lambda m: m.group(1) + sec, s, count=1, flags=re.S)
    if not (n and q): raise SystemExit('worldwide.py : repère absent sur l’accueil ' + l)
    return s

# ---------- blocs « En bref » ----------
LAB = {'fr': ('En bref', 'Pour qui', "L'essentiel", 'Nos honoraires', 'De votre pays', 'à partir de', 'Devis précis après la consultation.', 'Consultation à distance, où que vous soyez, en français, en anglais ou en arabe.'),
       'en': ('At a glance', 'Who it is for', 'The essentials', 'Our fees', 'From your country', 'from', 'Exact quote after the consultation.', 'Remote consultation wherever you are, in French, English or Arabic.'),
       'ar': ('باختصار', 'لمن؟', 'الأهم', 'أتعابنا', 'من بلدك', 'ابتداءً من', 'سعر محدد بعد الاستشارة.', 'استشارة عن بُعد أينما كنت، بالعربية أو الفرنسية أو الإنجليزية.')}
P = {  # page FR : (EN, AR, {langue: (pour qui, l'essentiel)}) ; faits repris du contenu de chaque page
 'permis-etudes-canada-maroc': ('study-permit', 'study-permit-morocco', {
  'fr': ("Les personnes admises dans un établissement d'enseignement désigné, à l'étranger ou déjà au Canada.", "Une lettre d'admission, une lettre d'attestation dans la plupart des cas, et des preuves de fonds."),
  'en': ('People admitted to a designated learning institution, abroad or already in Canada.', 'A letter of acceptance, an attestation letter in most cases, and proof of funds.'),
  'ar': ('للمقبولين في مؤسسة تعليمية معتمدة، سواء كانوا في الخارج أو داخل كندا.', 'رسالة قبول، ورسالة تصديق في معظم الحالات، وما يثبت الموارد المالية.')}),
 'permis-de-travail-canada': ('work-permit', 'work-permit', {
  'fr': ("Les travailleurs de toute nationalité, à l'étranger ou déjà au Canada.", "Deux types : le permis lié à un employeur, qui demande une offre d'emploi, et le permis ouvert, réservé à des situations précises."),
  'en': ('Workers of any nationality, abroad or already in Canada.', 'Two types: the employer-specific permit, which requires a job offer, and the open permit, for specific situations only.'),
  'ar': ('للعمال من أي جنسية، سواء كانوا في الخارج أو داخل كندا.', 'نوعان: تصريح مرتبط بصاحب عمل ويتطلب عرض عمل، وتصريح مفتوح لحالات محددة فقط.')}),
 'residence-permanente-canada': ('permanent-residence', 'permanent-residence', {
  'fr': ("Les personnes qui veulent s'établir au Canada : travailleurs qualifiés, diplômés, familles.", 'Plusieurs voies : Entrée express, provinces, Québec, parrainage familial et Atlantique. Le bon choix dépend de votre profil.'),
  'en': ('People who want to settle in Canada: skilled workers, graduates, families.', 'Several routes: Express Entry, provinces, Quebec, family sponsorship and Atlantic. The right one depends on your profile.'),
  'ar': ('للراغبين في الاستقرار في كندا: العمال المهرة والخريجون والأسر.', 'عدة مسارات: الدخول السريع والمقاطعات وكيبيك والكفالة الأسرية والأطلسي. والاختيار المناسب يتوقف على ملفك.')}),
 'entree-express-canada': ('express-entry', 'express-entry', {
  'fr': ("Les travailleurs qualifiés, les gens de métier et les personnes avec une expérience de travail canadienne.", 'Un profil en ligne, un score calculé par points, puis une invitation pour les candidats les mieux classés.'),
  'en': ('Skilled workers, tradespeople and people with Canadian work experience.', 'An online profile, a points-based score, then an invitation for the highest-ranked candidates.'),
  'ar': ('للعمال المهرة وأصحاب المهن ومن لديهم خبرة عمل في كندا.', 'ملف إلكتروني، ودرجة تُحسب بالنقاط، ثم دعوة للمرشحين الأعلى ترتيبًا.')}),
 'entree-express-francophone-maroc': ('express-entry-french', 'express-entry-french', {
  'fr': ("Les candidats de tous les pays qui parlent bien français, même si ce n'est pas leur langue maternelle.", "Le niveau NCLC 7 dans les quatre compétences donne jusqu'à 50 points de plus et l'accès aux tirages francophones."),
  'en': ('Candidates from any country who speak French well, even as a second language.', 'NCLC 7 in all four skills gives up to 50 extra points and access to French-language draws.'),
  'ar': ('للمرشحين من جميع البلدان الذين يتقنون الفرنسية، حتى إن لم تكن لغتهم الأم.', 'مستوى NCLC 7 في المهارات الأربع يمنح حتى 50 نقطة إضافية ويفتح باب السحوبات المخصصة للناطقين بالفرنسية.')}),
 'candidats-provinces-canada': ('provincial-nominee', 'provincial-nominee', {
  'fr': ("Les personnes dont le métier ou le projet correspond aux besoins d'une province et qui veulent s'y établir.", 'La province vous nomme, puis IRCC décide de la résidence permanente. Avec Entrée express, la nomination ajoute 600 points.'),
  'en': ("People whose occupation or project matches a province's needs and who want to settle there.", 'The province nominates you, then IRCC decides on permanent residence. With Express Entry, a nomination adds 600 points.'),
  'ar': ('لمن تتوافق مهنتهم أو مشروعهم مع حاجيات مقاطعة ويريدون الاستقرار فيها.', 'ترشّحك المقاطعة، ثم تقرر IRCC بشأن الإقامة الدائمة. ومع الدخول السريع، يضيف الترشيح 600 نقطة.')}),
 'immigration-quebec-canada': ('immigrate-to-quebec', 'immigrate-to-quebec', {
  'fr': ("Les travailleurs qualifiés qui veulent s'établir au Québec.", 'Deux temps : la sélection par le Québec (CSQ), puis la résidence permanente auprès d\'IRCC.'),
  'en': ('Skilled workers who want to settle in Quebec.', 'Two stages: selection by Quebec (CSQ), then permanent residence with IRCC.'),
  'ar': ('للعمال المهرة الراغبين في الاستقرار في كيبيك.', 'مرحلتان: الاختيار من طرف كيبيك (CSQ)، ثم الإقامة الدائمة لدى IRCC.')}),
 'parrainage-familial-canada': ('family-sponsorship', 'family-sponsorship', {
  'fr': ('Les citoyens et résidents permanents qui veulent faire venir un conjoint, un enfant à charge, un parent ou un grand-parent.', 'Prouver une relation authentique et déclarer tous les membres de la famille.'),
  'en': ('Citizens and permanent residents who want to bring a spouse or partner, a dependent child, a parent or a grandparent.', 'Prove a genuine relationship and declare every family member.'),
  'ar': ('للمواطنين والمقيمين الدائمين الراغبين في استقدام الزوج أو الابن المعال أو الوالدين أو الأجداد.', 'إثبات علاقة حقيقية والتصريح بجميع أفراد الأسرة.')}),
 'visa-visiteur-super-visa-canada': ('visitor-visa', 'visitor-visa-super-visa', {
  'fr': ('Les touristes, les proches et les voyageurs d\'affaires. Le super visa est réservé aux parents et grands-parents.', 'Le visa de visiteur convient aux séjours de 6 mois ou moins. Le super visa permet des séjours plus longs, avec une assurance médicale.'),
  'en': ('Tourists, relatives and business travellers. The super visa is for parents and grandparents only.', 'The visitor visa suits stays of 6 months or less. The super visa allows longer stays, with medical insurance.'),
  'ar': ('للسياح والأقارب ومسافري الأعمال. والتأشيرة الفائقة مخصصة للوالدين والأجداد.', 'تأشيرة الزيارة تناسب الإقامات التي لا تتجاوز 6 أشهر. والتأشيرة الفائقة تتيح إقامات أطول مع تأمين صحي.')}),
 'citoyennete-canadienne': ('citizenship', 'canadian-citizenship', {
  'fr': ('Les résidents permanents de 18 ans et plus.', '1 095 jours de présence au Canada sur 5 ans, 3 années de déclarations de revenus et, de 18 à 54 ans, une preuve de langue.'),
  'en': ('Permanent residents aged 18 and over.', '1,095 days of presence in Canada over 5 years, 3 years of tax filings and, from age 18 to 54, proof of language.'),
  'ar': ('للمقيمين الدائمين البالغين 18 سنة فأكثر.', 'إقامة فعلية في كندا مدتها 1 095 يومًا خلال 5 سنوات، وإقرارات ضريبية عن 3 سنوات، وإثبات اللغة لمن هم بين 18 و54 سنة.')}),
 'gens-affaires-immigration-canada': ('business-immigration', 'business-immigration', {
  'fr': ('Les entrepreneurs, investisseurs et travailleurs autonomes.', "Les programmes fédéraux n'acceptent plus de nouvelles demandes pour le moment. D'autres voies existent : permis de travail, Entrée express, provinces."),
  'en': ('Entrepreneurs, investors and self-employed people.', 'The federal programs are not taking new applications for now. Other routes exist: work permit, Express Entry, provinces.'),
  'ar': ('لرواد الأعمال والمستثمرين والعمال المستقلين.', 'لا تستقبل البرامج الفدرالية طلبات جديدة حاليًا. وتوجد مسارات أخرى: تصريح العمل والدخول السريع والمقاطعات.')}),
}
BRIEF = {}
for fr, (en, ar, t) in P.items():
    BRIEF[fr + '/'] = t['fr']; BRIEF['en/' + en + '/'] = t['en']; BRIEF['ar/' + ar + '/'] = t['ar']
def brief(s, l, who, key):
    s = re.sub(r'<!-- BREF -->.*?<!-- /BREF -->\n', '', s, flags=re.S)
    h, k1, k2, k3, k4, frm, quote, far = LAB[l]
    m = re.search(r'<span class="fee-v"><small>.*?</small>\s*(.*?)</span><span class="fee-s">(.*?) · ', s, re.S)
    if m: fee = f'<b>{frm} {m.group(1)}</b> ({m.group(2) if m.group(2).startswith('Canadian') else m.group(2)[:1].lower() + m.group(2)[1:]})'
    else: fee = quote
    a, b = CTA[l][:2]
    sec = (f'<!-- BREF --><section class="bref"><div class="wrap"><div class="bref-box"><div class="bref-head"><h2>{h}</h2><a class="btn btn-solid" href="{a}">{b}</a></div><dl>'
           + ''.join(f'<div><dt>{x}</dt><dd>{y}</dd></div>' for x, y in ((k1, who), (k2, key), (k3, fee), (k4, far))) + '</dl></div></div></section><!-- /BREF -->\n')
    s, n = re.subn(r'(<section class="pg-hero">.*?</section>\n)', lambda m: m.group(1) + sec, s, count=1, flags=re.S)
    if not n: raise SystemExit('worldwide.py : pg-hero absent')
    return s

LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
def ld(m, l):
    j = json.loads(m.group(2))
    for n in j.get('@graph', []):
        if n.get('@type') == 'ProfessionalService':
            n['areaServed'] = {'@type': 'Place', 'name': AREA[l]}
            if n.get('@id', '').endswith('#organization'): n['description'] = ORG[l]
    return m.group(1) + json.dumps(j, ensure_ascii=False) + m.group(3)

n = 0; seen = set()
for f in glob.glob(R + '**/index.html', recursive=True):
    rel = os.path.relpath(f, R)[:-len('index.html')]
    if rel.startswith(('tools/', 'social/')): continue
    l = lang(rel); s = o = open(f, encoding='utf-8').read()
    for a, b in SUB: s = a.sub(lambda m: b, s)
    for a, b in RAW: s = a.sub(lambda m: b, s)
    if rel not in KEEP and rel not in ('', 'en/', 'ar/'):
        s = re.sub(r'(<p class="eyebrow">)' + CITY + '</p>', lambda m: m.group(1) + EYE[l] + '</p>', s)
        s = re.sub(r'(<p class="eyebrow">[^<]*? · )(?:Montréal|مونتريال|Partout[ \u00a0]dans[ \u00a0]le[ \u00a0]monde)</p>', lambda m: m.group(1) + EYE[l] + '</p>', s)
    s = LD.sub(lambda m: ld(m, l), s)
    if rel in ('', 'en/', 'ar/'): s = home(s, l)
    if rel in BRIEF: s = brief(s, l, *BRIEF[rel]); seen.add(rel)
    if s != o: open(f, 'w', encoding='utf-8').write(s); n += 1
if set(BRIEF) - seen: raise SystemExit('worldwide.py : pages absentes ' + str(set(BRIEF) - seen))
print('worldwide :', n, 'pages')
