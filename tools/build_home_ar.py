#!/usr/bin/env python3
"""Génère l'accueil arabe (ar/index.html) à partir de l'accueil français : même structure et même charte, textes arabes, mise en page de droite à gauche.
Les métadonnées (title, description, JSON-LD) viennent de tools/home_ar_head.html. À lancer après build_news.py ; idempotent.
Les autres pages arabes reprennent leur en-tête/pied de page de tools/ar_ref.html (ancien accueil), pas de ce fichier."""
import re, os, json, html
from datetime import date
from urllib.parse import quote
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
SITE = 'https://www.atlcanada.com'
e = html.escape
fr = open(R + 'index.html', encoding='utf-8').read()
raw = json.load(open(R + 'data/actualites.json', encoding='utf-8'))
items = [it for _, it in sorted(enumerate(raw), key=lambda t: (t[1]['date'], t[0]), reverse=True)]
ar = json.load(open(R + 'data/actualites_ar.json', encoding='utf-8'))
items_ar = [dict(it, tag_ar=ar[it['id']]['tag'], title_ar=ar[it['id']]['title'], summary_ar=ar[it['id']]['summary']) for it in items if it['id'] in ar]
MO = ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر']
def fd(iso):
    d = date.fromisoformat(iso); return f'{d.day} {MO[d.month-1]} {d.year}'
def img(src):
    w = src[:-4] + '.webp' if src.lower().endswith('.png') else src
    return w if os.path.exists(R + w.lstrip('/')) else src

# --- 1. en-tête : métadonnées arabes + feuilles de style de l'accueil français ---
i = fr.index('<body')
frhead, body = fr[:i], fr[i:]
meta = open(R + 'tools/home_ar_head.html', encoding='utf-8').read()
j = frhead.index('<link rel="preconnect"')
tail = frhead[j:]
tail = tail.replace('family=Source+Sans+3:wght@400;500;600;700&display=swap', 'family=Source+Sans+3:wght@400;500;600;700&family=Cairo:wght@400;600;700&display=swap')
RTL = """<style id="rtl-home">
html[dir=rtl] body,html[dir=rtl] input,html[dir=rtl] textarea,html[dir=rtl] button{font-family:'Cairo','Source Sans 3',system-ui,sans-serif}
html[dir=rtl] h1,html[dir=rtl] h2,html[dir=rtl] h3,html[dir=rtl] h4,html[dir=rtl] .serif,html[dir=rtl] .fee-v,html[dir=rtl] .quote-panel p,html[dir=rtl] .why-card h3{font-family:'Cairo',sans-serif;line-height:1.45}
html[dir=rtl] h1{line-height:1.3;letter-spacing:0}
html[dir=rtl] .eyebrow,html[dir=rtl] .hf-eyebrow,html[dir=rtl] .cp-eyebrow{letter-spacing:0;text-transform:none}
html[dir=rtl] .hero h1{max-width:20ch}
html[dir=rtl] bdi[dir=ltr]{white-space:nowrap}
html[dir=rtl] .quote-panel p,html[dir=rtl] em,html[dir=rtl] i{font-style:normal}
</style>
"""
head = meta + tail.replace('</head>', '') .rstrip() + '\n' + RTL + '</head>\n' if '</head>' in tail else meta + tail + RTL + '</head>\n'
head = head.replace('<html lang="fr">', '<html lang="ar-MA" dir="rtl">')

# --- 2. corps ---
body = re.sub(r'\s*<!-- LIVE:START.*?<!-- LIVE:END -->\n', '\n', body, flags=re.S)
body = re.sub(r'<!-- NEWS:START.*?<!-- NEWS:END -->\n', '@@NEWS@@\n', body, flags=re.S)

def card(it):
    th = ''
    if it.get('visuels'):
        v = it['visuels'][0]
        s = v['src']; s2 = s[:-4] + '-ar.png' if s.lower().endswith('.png') else s
        if os.path.exists(R + s2.lstrip('/')): s = s2
        try:
            from PIL import Image
            with Image.open(R + s.lstrip('/')) as im: w, h = im.size
        except Exception:
            w, h = v['width'], v['height']
        th = f'<a href="/ar/actualites/#{it["id"]}" tabindex="-1" aria-hidden="true"><img class="news-thumb" src="{e(img(s))}" alt="" width="{w}" height="{h}" loading="lazy" decoding="async"></a>'
    return (f'<article class="news-card reveal">{th}<p class="news-meta"><span class="news-tag">{e(it["tag_ar"])}</span><time datetime="{it["date"]}">{fd(it["date"])}</time></p>'
            f'<h3>{e(it["title_ar"])}</h3><p>{e(it["summary_ar"])}</p><a class="more" href="/ar/actualites/#{it["id"]}">اقرأ المزيد ←</a></article>')
NEWS = ('<!-- NEWS:START -->\n  <section class="news-section" id="actualites">\n    <div class="wrap">\n      <div class="section-head reveal">\n        <p class="eyebrow">الأخبار</p>\n'
        '        <h2>أخبار الهجرة إلى كندا</h2>\n        <p>الأخبار التي تهم المرشحين، مشروحة ببساطة.</p>\n      </div>\n'
        '      <div class="news-grid">\n        ' + '\n        '.join(card(i) for i in items_ar[:3]) + '\n      </div>\n'
        '      <p class="news-all reveal"><a href="/ar/actualites/">كل الأخبار ←</a></p>\n    </div>\n  </section>\n  <!-- NEWS:END -->\n')
draws = [i for i in items_ar if i['tag_ar'] == 'الدخول السريع' and ('tirage' in i['id'] or i.get('tirage'))][:3]
once = ''.join(f'<a class="ls-item" href="/ar/actualites/#{i["id"]}">{e(i["title_ar"])}<span class="ls-date">{fd(i["date"])}</span></a>' for i in draws)
STRIP = ('<!-- LIVE:START -->\n  <section class="live-strip" aria-label="آخر سحوبات الدخول السريع"><div class="ls-inner"><span class="ls-tag"><span class="live-dot" aria-hidden="true"></span>آخر السحوبات</span>'
         f'<div class="ls-track"><div class="ls-move">{once}<span class="ls-dup" aria-hidden="true">{once.replace("<a ", "<a tabindex=\"-1\" ")}</span></div></div></div></section>\n  <!-- LIVE:END -->\n')

WA = quote('مرحبا ATL Canada، أرغب في الحصول على معلومات حول مشروع هجرتي إلى كندا.')
R_ = [
 ('aria-label="Navigation principale"', 'aria-label="التنقل الرئيسي"'), ('aria-label="Navigation mobile"', 'aria-label="التنقل في الهاتف"'),
 ('aria-label="Ouvrir le menu"', 'aria-label="فتح القائمة"'),
 ('alt="Logo du CCIC"', 'alt="شعار الهيئة الكندية لمستشاري الهجرة والمواطنة (CICC)"'),
 ('Votre vie au Canada commence par un dossier bien préparé.', 'حياتك في كندا تبدأ بملف مُعدّ جيدًا.'),
 ("ATL Canada accompagne les étudiants, travailleurs, familles et visiteurs à chaque étape de leur projet d'immigration, de l'évaluation initiale jusqu'à l'installation.", 'يرافق ATL Canada الطلبة والعمال والعائلات والزوار في كل مرحلة من مشروع هجرتهم، من التقييم الأولي إلى الاستقرار.'),
 ('Nous prenons en charge', 'نتكفّل بملفات'),
 ('>Étudiants étrangers<', '>الطلبة الأجانب<'), ('> Étudiants étrangers<', '>الطلبة الأجانب<'), ('> Travailleurs temporaires<', '>العمال المؤقتون<'), ('> Résidence permanente<', '>الإقامة الدائمة<'), ('> Parrainage familial<', '>الكفالة العائلية<'), ('> Visiteurs<', '>الزوار<'), ("> Gens d'affaires et investisseurs<", '>رجال الأعمال والمستثمرون<'),
 ('>Travailleurs temporaires<', '>العمال المؤقتون<'), ('>Résidence permanente<', '>الإقامة الدائمة<'), ('>Parrainage familial<', '>الكفالة العائلية<'), ('>Visiteurs<', '>الزوار<'), ("Gens d'affaires et investisseurs", 'رجال الأعمال والمستثمرون'),
 ('<strong>Consultant réglementé en immigration canadienne (CRIC)</strong>', '<strong>مستشار هجرة كندي مرخَّص (CRIC)</strong>'),
 ('title="Vérifier le permis dans le registre public du CCIC">Membre du CCIC · Permis', 'title="التحقق من الترخيص في السجل العمومي للهيئة">عضو في CCIC · ترخيص رقم'),
 ('Basé à <a class="loc" href="#adresses"><strong>Montréal</strong></a>, <strong>consultations à distance</strong> partout dans le monde', 'مقرّنا في <a class="loc" href="#adresses"><strong>مونتريال</strong></a>، و<strong>استشارات عن بُعد</strong> في جميع أنحاء العالم'),
 ('Service en <strong>français</strong>, <strong>anglais</strong> et <strong>arabe</strong>', 'خدمة بـ<strong>العربية</strong> و<strong>الفرنسية</strong> و<strong>الإنجليزية</strong>'),
 ('aria-label="Calculateur de points Entrée express"', 'aria-label="حاسبة نقاط الدخول السريع"'),
 ('Outil gratuit · 2 minutes', 'أداة مجانية · دقيقتان'), ('Quel est votre score Entrée express ?', 'كم درجتك في الدخول السريع؟'),
 ("Estimez-le avec la grille d'IRCC en vigueur depuis le 3 novembre 2026. Vos réponses restent dans votre navigateur.", 'قدّرها وفق جدول IRCC المعمول به منذ 3 نوفمبر 2026. تبقى إجاباتك داخل متصفحك.'),
 ('Évaluer mon dossier en 5 questions', 'قيّم ملفك في 5 أسئلة'), ('Calculer mon score <span aria-hidden="true">→</span>', 'احسب درجتي <span aria-hidden="true">←</span>'),
 ('<p class="eyebrow">Nos services</p>', '<p class="eyebrow">خدماتنا</p>'),
 ('Un accompagnement pour chaque étape de votre parcours', 'مرافقة في كل مرحلة من مسارك'),
 ('Que votre projet concerne des études, un emploi, une famille à réunir ou un séjour au Canada, nous adaptons notre accompagnement à votre situation.', 'سواء تعلّق مشروعك بالدراسة أو العمل أو لمّ شمل العائلة أو الإقامة في كندا، نكيّف مرافقتنا مع وضعك.'),
 ("Votre tremplin vers un avenir prometteur : nous vous accompagnons de la recherche du programme idéal à l'obtention de votre permis d'études, jusqu'à votre intégration à la vie canadienne. Permis d'études, permis de travail post-diplôme : nous couvrons chaque démarche.", 'بوابتك نحو مستقبل واعد: نرافقك من البحث عن البرنامج المناسب إلى الحصول على تصريح الدراسة، وصولًا إلى اندماجك في الحياة الكندية. تصريح الدراسة وتصريح العمل بعد التخرج: نغطي كل خطوة.'),
 ("Voir le permis d'études →", 'اطّلع على تصريح الدراسة ←'),
 ("Permis de travail ouvert ou fermé, Expérience internationale Canada, conformité de l'employeur : nous accompagnons les travailleurs et les employeurs dans leurs démarches pour recruter ou venir travailler au Canada, dans le respect des lois qui protègent chaque travailleur.", 'تصريح عمل مفتوح أو مقيَّد، وبرنامج التجربة الدولية كندا، والتزام المشغّل بالقوانين: نرافق العمال وأرباب العمل في إجراءات التوظيف أو القدوم للعمل في كندا، مع احترام القوانين التي تحمي كل عامل.'),
 ('Explorer les options de permis →', 'اكتشف خيارات التصاريح ←'),
 ("Entrée express, Programmes des candidats des provinces : la résidence permanente ouvre l'accès aux services sociaux, aux soins de santé et à la liberté de travailler et de vivre partout au pays. Nous évaluons votre admissibilité et bâtissons votre dossier.", 'الدخول السريع وبرامج مرشحي المقاطعات: تفتح الإقامة الدائمة باب الخدمات الاجتماعية والرعاية الصحية وحرية العمل والعيش في أي مكان بالبلاد. نقيّم أهليتك ونبني ملفك.'),
 ('Découvrir les voies vers la résidence permanente →', 'اكتشف مسارات الإقامة الدائمة ←'),
 ("Conjoint, conjoint de fait, parents, grands-parents ou autre proche : le système de parrainage canadien permet de réunir votre famille. Nous préparons et déposons votre dossier de parrainage avec vous.", 'الزوج أو الزوجة، والشريك في علاقة مشتركة، والوالدان، والأجداد، أو قريب آخر: يتيح نظام الكفالة الكندي لمّ شمل عائلتك. نعدّ ملف الكفالة معك ونودعه.'),
 ('Voir qui peut être parrainé →', 'اعرف من يمكن كفالته ←'),
 ("Visa visiteur, super visa pour parents et grands-parents, autorisation de voyage électronique (AVE) : que ce soit pour des vacances, des affaires ou visiter votre famille, nous préparons votre demande de séjour au Canada.", 'تأشيرة الزيارة، والتأشيرة الممتازة (Super Visa) للوالدين والأجداد، والإذن الإلكتروني للسفر (eTA): سواء للسياحة أو الأعمال أو زيارة عائلتك، نعدّ طلب إقامتك في كندا.'),
 ('Voir les conditions du visa →', 'اطّلع على شروط التأشيرة ←'),
 ("Entrepreneurs, travailleurs autonomes, cadres transférés par leur entreprise ou investisseurs : nous évaluons les options fédérales d'immigration d'affaires (démarrage d'entreprise, permis de travail pour entrepreneurs, transferts intra-entreprise, visas d'affaires). Les programmes ouverts changent régulièrement : nous vérifions avec vous ce qui est réaliste pour votre projet.", 'أصحاب المشاريع والعاملون لحسابهم الخاص والأطر المنقولة داخل شركاتها والمستثمرون: نقيّم خيارات الهجرة الفدرالية للأعمال (إطلاق مشروع، تصاريح عمل لأصحاب المشاريع، النقل داخل الشركة، تأشيرات الأعمال). تتغير البرامج المفتوحة باستمرار: نتحقق معك مما هو واقعي لمشروعك.'),
 ("Voir où en sont les programmes d'affaires →", 'اطّلع على وضع برامج الأعمال ←'),
 ('<p class="eyebrow">Notre démarche</p>', '<p class="eyebrow">منهجيتنا</p>'),
 ('Comment se déroule votre accompagnement', 'كيف تتم مرافقتك'),
 ("Un processus clair, en quatre étapes, du premier échange jusqu'à votre installation au Canada.", 'مسار واضح من أربع مراحل، من أول لقاء إلى استقرارك في كندا.'),
 ('<h3>Consultation initiale</h3>', '<h3>الاستشارة الأولى</h3>'), ('Un premier échange pour comprendre votre situation, vos objectifs et vos contraintes.', 'لقاء أول لفهم وضعك وأهدافك وإكراهاتك.'),
 ('<h3>Évaluation du dossier</h3>', '<h3>تقييم الملف</h3>'), ("Analyse de votre profil et identification des programmes d'immigration les mieux adaptés.", 'تحليل ملفك وتحديد برامج الهجرة الأنسب.'),
 ('<h3>Préparation et dépôt</h3>', '<h3>الإعداد والإيداع</h3>'), ("Constitution du dossier, vérification des pièces et dépôt de la demande auprès des autorités compétentes.", 'تكوين الملف، والتحقق من الوثائق، وإيداع الطلب لدى السلطات المختصة.'),
 ("<h3>Suivi jusqu'à l'installation</h3>", '<h3>المتابعة حتى الاستقرار</h3>'), ("Un accompagnement qui se poursuit après l'approbation, jusqu'à votre arrivée et votre installation.", 'مرافقة تستمر بعد الموافقة، إلى حين وصولك واستقرارك.'),
 ('Transparence', 'شفافية'), ("Des honoraires clairs, annoncés à l'avance", 'أتعاب واضحة تُعلن مسبقًا'),
 ("Un prix de départ par service, un devis final après la consultation, et une entente écrite avant tout paiement. Les frais du gouvernement sont distincts.", 'سعر ابتدائي لكل خدمة، وسعر نهائي بعد الاستشارة، وعقد مكتوب قبل أي دفع. ورسوم الحكومة منفصلة.'),
 ('<small>à partir de</small> 900 $', '<small>ابتداءً من</small> <bdi dir="ltr">900 $</bdi>'), ('<small>à partir de</small> 450 $', '<small>ابتداءً من</small> <bdi dir="ltr">450 $</bdi>'), ('<small>à partir de</small> 2 150 $', '<small>ابتداءً من</small> <bdi dir="ltr">2 150 $</bdi>'),
 ('frais du gouvernement : 150 $', 'رسوم الحكومة : <bdi dir="ltr">150 $</bdi>'), ('frais du gouvernement : 100 $', 'رسوم الحكومة : <bdi dir="ltr">100 $</bdi>'), ('frais du gouvernement : 1 590 $', 'رسوم الحكومة : <bdi dir="ltr">1 590 $</bdi>'),
 ('>Visa de visiteur<', '>تأشيرة الزيارة<'), ('>Entrée express<', '>الدخول السريع<'), ("<span class=\"fee-k\">Permis d'études</span>", '<span class="fee-k">تصريح الدراسة</span>'),
 ('Voir tous les honoraires', 'كل الأتعاب'), ('>Frais officiels<', '>الرسوم الرسمية<'), ('Calculer mon budget', 'احسب ميزانيتي'),
 ('alt="Lac Moraine dans les Rocheuses canadiennes"', 'alt="بحيرة مورين في جبال الروكي الكندية"'),
 ('Pourquoi le Canada', 'لماذا كندا'), ("Un pays qui investit dans ceux qui viennent s'y installer", 'بلد يستثمر في من يأتون للاستقرار فيه'),
 ("Qualité de vie, diversité culturelle, éducation reconnue mondialement, marché de l'emploi dynamique : voici ce qui attend nos clients.", 'جودة الحياة، والتنوع الثقافي، وتعليم معترف به عالميًا، وسوق شغل ديناميكي: هذا ما ينتظر زبناءنا.'),
 ('<h3>Qualité de vie exceptionnelle</h3>', '<h3>جودة حياة استثنائية</h3>'), ("Soins de santé de premier ordre, éducation de renom et environnement sécuritaire comptent parmi les critères qui placent régulièrement le Canada en tête des classements de qualité de vie.", 'الرعاية الصحية المتميزة، والتعليم العريق، والبيئة الآمنة من المعايير التي تضع كندا باستمرار في مقدمة تصنيفات جودة الحياة.'),
 ('<h3>Diversité et inclusion</h3>', '<h3>التنوع والاحتواء</h3>'), ("Un creuset de cultures où chaque identité est respectée, avec une communauté accueillante qui encourage l'échange interculturel.", 'فسيفساء ثقافات تُحترم فيها كل هوية، مع جماعة مضيافة تشجع التبادل بين الثقافات.'),
 ('<h3>Éducation reconnue mondialement</h3>', '<h3>تعليم معترف به عالميًا</h3>'), ("Des établissements d'enseignement réputés pour leur excellence, avec des diplômes appréciés sur le marché du travail international.", 'مؤسسات تعليمية مشهود لها بالتميز، وشهادات مقدَّرة في سوق الشغل الدولي.'),
 ("<h3>Marché de l'emploi dynamique</h3>", '<h3>سوق شغل ديناميكي</h3>'), ("Une économie stable et diversifiée qui recherche activement des travailleurs qualifiés dans de nombreux secteurs.", 'اقتصاد مستقر ومتنوع يبحث بنشاط عن العمال المؤهلين في قطاعات كثيرة.'),
 ('<h3>Nature et grands espaces</h3>', '<h3>الطبيعة والمساحات الشاسعة</h3>'), ("Du Pacifique à l'Atlantique, en passant par les Rocheuses et les Prairies, des paysages qui invitent à l'exploration.", 'من المحيط الهادئ إلى الأطلسي، مرورًا بجبال الروكي والبراري، مناظر تدعو إلى الاستكشاف.'),
 ('<h3>Un coût de la vie abordable</h3>', '<h3>كلفة معيشة في المتناول</h3>'), ("Des familles qui bénéficient d'un équilibre entre vie professionnelle et vie personnelle, dans des villes régulièrement classées parmi les plus vivables au monde.", 'أسر تنعم بتوازن بين الحياة المهنية والشخصية، في مدن تُصنَّف باستمرار بين الأكثر ملاءمة للعيش في العالم.'),
 ("« Nous sommes guidés par la conviction que l'immigration est une force positive pour le Canada et pour les individus qui choisissent d'y vivre. »", '« نسترشد باقتناع بأن الهجرة قوة إيجابية لكندا وللأفراد الذين يختارون العيش فيها. »'),
 ('Notre mission, ATL Canada', 'رسالتنا، ATL Canada'), ('<p class="eyebrow">Notre cabinet</p>', '<p class="eyebrow">مكتبنا</p>'),
 ('Des conseils personnalisés, à chaque étape', 'نصائح شخصية، في كل مرحلة'),
 ("Notre mission est d'aider les personnes qui souhaitent immigrer à réaliser leurs projets, avec des services de conseil professionnels, éthiques et personnalisés. Notre équipe vous guide à travers chaque étape, en commençant par une entrevue d'évaluation préliminaire qui permet d'examiner votre profil et de déterminer votre éligibilité aux différents programmes d'immigration canadiens.", 'رسالتنا مساعدة الراغبين في الهجرة على تحقيق مشاريعهم، بخدمات استشارية مهنية وأخلاقية وشخصية. يرافقك فريقنا في كل مرحلة، بدءًا بمقابلة تقييم أولي تتيح دراسة ملفك وتحديد أهليتك لمختلف برامج الهجرة الكندية.'),
 ('<summary>Étudiants étrangers</summary>', '<summary>الطلبة الأجانب</summary>'), ("Un accompagnement dédié pour un parcours académique stimulant, dans un environnement diversifié.", 'مرافقة مخصصة لمسار أكاديمي محفّز في بيئة متنوعة.'),
 ('<summary>Travailleurs temporaires</summary>', '<summary>العمال المؤقتون</summary>'), ("Une planification rigoureuse pour concrétiser un projet d'immigration professionnelle au Canada.", 'تخطيط دقيق لتحقيق مشروع هجرة مهنية إلى كندا.'),
 ('<summary>Résidence permanente</summary>', '<summary>الإقامة الدائمة</summary>'), ("Un accès facilité aux services sociaux, aux soins de santé et aux opportunités de carrière partout au pays.", 'ولوج أيسر إلى الخدمات الاجتماعية والرعاية الصحية وفرص المسار المهني في أنحاء البلاد.'),
 ('<summary>Parrainage</summary>', '<summary>الكفالة</summary>'), ("Réunir vos proches et fonder une communauté unie au sein de la société canadienne.", 'لمّ شمل أحبائك وبناء جماعة متماسكة داخل المجتمع الكندي.'),
 ('<p class="eyebrow">Questions fréquentes</p>', '<p class="eyebrow">أسئلة شائعة</p>'), ('Ce que nos clients nous demandent le plus', 'ما يسألنا عنه زبناؤنا أكثر'),
 ('<p class="eyebrow">Contact</p>', '<p class="eyebrow">اتصال</p>'), ('Discutons de votre projet', 'لنتحدث عن مشروعك'),
 ('<h3>Horaires</h3>', '<h3>ساعات العمل</h3>'), ('Lundi au vendredi : 10 h 00 – 18 h 00<br>Samedi : 10 h 00 – 12 h 30', 'من الاثنين إلى الجمعة : <bdi dir="ltr">10:00 – 18:00</bdi><br>السبت : <bdi dir="ltr">10:00 – 12:30</bdi> (بتوقيت مونتريال)'),
 ('<h3>Téléphone</h3>', '<h3>الهاتف</h3>'), ('<h3>Courriel</h3>', '<h3>البريد الإلكتروني</h3>'), ('<h3>Emplacements</h3>', '<h3>العناوين</h3>'), ('<h3>Réseaux sociaux</h3>', '<h3>شبكات التواصل</h3>'),
 ('Montréal : 8405 Viau, H1R 2T6<br>Casablanca : 325 Emile Zola', 'مونتريال : <bdi dir="ltr">8405 Viau, H1R 2T6</bdi><br>الدار البيضاء : <bdi dir="ltr">325 Emile Zola</bdi>'),
 ('value="Nouveau message depuis atlcanada.com"', 'value="New message from atlcanada.com (Arabic)"'),
 ('https://www.atlcanada.com/?envoye=1#contact', 'https://www.atlcanada.com/ar/?envoye=1#contact'),
 ('<label for="fname">Prénom</label>', '<label for="fname">الاسم الشخصي</label>'), ('<label for="lname">Nom</label>', '<label for="lname">الاسم العائلي</label>'),
 ('<label for="email">Courriel</label>', '<label for="email">البريد الإلكتروني</label>'), ('<label for="message">Votre message</label>', '<label for="message">رسالتك</label>'),
 ("J'ai lu la <a href=\"/confidentialite/\" target=\"_blank\">politique de confidentialité</a> et j'accepte que mes renseignements servent à répondre à ma demande.", 'قرأتُ <a href="/confidentialite/" target="_blank">سياسة الخصوصية</a> (بالفرنسية) وأوافق على استعمال معلوماتي للرد على طلبي.'),
 ('>Envoyer</button>', '>إرسال</button>'),
 ('Consultant réglementé en immigration canadienne (CRIC), permis', 'مستشار هجرة كندي مرخَّص (CRIC)، ترخيص رقم'), ('du Collège des consultants en immigration et en citoyenneté (CCIC).', 'لدى الهيئة الكندية لمستشاري الهجرة والمواطنة (CICC).'),
 ('<h4>Nos services</h4>', '<h4>خدماتنا</h4>'), ('<h4>Contact</h4>', '<h4>اتصل بنا</h4>'), ('<h4>Horaires</h4>', '<h4>ساعات العمل</h4>'), ('<h4>Suivez-nous</h4>', '<h4>تابعنا</h4>'),
 ('<li>Lun au Ven : 10h00 – 18h00</li>', '<li>الاثنين إلى الجمعة : <bdi dir="ltr">10:00 – 18:00</bdi></li>'), ('<li>Samedi : 10h00 – 12h30</li>', '<li>السبت : <bdi dir="ltr">10:00 – 12:30</bdi></li>'),
 ('Site conçu et hébergé indépendamment.', 'موقع مصمَّم ومستضاف بشكل مستقل.'),
 ('aria-label="Appeler" title="Appeler"', 'aria-label="اتصال" title="اتصال"'),
 ('Bonjour%20ATL%20Canada%2C%20j%27aimerais%20avoir%20des%20informations%20sur%20mon%20projet%20d%27immigration%20au%20Canada.', WA),
 ('Merci ! Votre message a bien été envoyé. Nous vous répondrons rapidement.', 'شكرًا! تم إرسال رسالتك. سنرد عليك قريبًا.'),
 ('Envoi en cours…', 'جارٍ الإرسال…'), ('Envoi impossible pour le moment. Écrivez-nous directement à contact@atlcanada.com ou appelez le +1 514 295 6635.', 'تعذّر الإرسال حاليًا. راسلنا مباشرة على contact@atlcanada.com أو اتصل بـ +1 514 295 6635.'),
]
for a, b in R_:
    body = body.replace(a, b)
FAQ = [("Ai-je besoin d'un consultant en immigration ?", "هل أحتاج إلى مستشار هجرة؟", "لا، ليس ذلك إلزاميًا: يمكنك إيداع طلبك بنفسك لدى IRCC. غير أن المستشار المرخَّص (RCIC/CICC) يساعدك على تفادي الأخطاء المكلفة، واختيار البرنامج المناسب، وإعداد ملف أقوى، وهو أمر مفيد خاصة في الحالات المعقدة."),
       ("Combien de temps prend une demande de résidence permanente ?", "كم يستغرق طلب الإقامة الدائمة؟", "تختلف المدة حسب البرنامج (الدخول السريع، برامج المقاطعات، الكفالة، إلخ) وتتغير باستمرار وفق أولويات وزارة الهجرة واللاجئين والمواطنة الكندية (IRCC). نعطيك تقديرًا واقعيًا منذ تقييم ملفك."),
       ("Quelle est la différence entre un permis d'études et un permis de travail ?", "ما الفرق بين تصريح الدراسة وتصريح العمل؟", "يتيح تصريح الدراسة الدراسة في مؤسسة معتمدة، والعمل بدوام جزئي وفق شروط. ويتيح تصريح العمل شغل وظيفة، مع مشغّل محدد أو بدونه حسب نوع التصريح. وقد يقود كلاهما، في بعض الحالات، إلى الإقامة الدائمة."),
       ("Qu'est-ce que le CCIC ?", "ما هي الهيئة CICC؟", "الهيئة الكندية لمستشاري الهجرة والمواطنة (CICC) هي الجهة الفدرالية التي تنظّم مهنة مستشاري الهجرة في كندا. وحدهم أعضاؤها، المعرَّفون برقم ترخيص مثل رقمنا (R705645)، مخوَّلون بتقديم مشورة في الهجرة وتمثيل الزبناء لدى IRCC مقابل أجر."),
       ("Travaillez-vous avec des clients hors du Canada et du Maroc ?", "هل تعملون مع زبناء خارج كندا والمغرب؟", "نعم. تتم استشاراتنا أيضًا عن بُعد عبر الهاتف والفيديو، ما يتيح لنا مرافقة زبناء في أي مكان في العالم.")]
for qf, qa, aa in FAQ:
    aa = aa.replace('R705645', '<a class="ccic-link" href="https://registre.college-ic.ca/Public-Register-FR/Licensee/Profile.aspx?ID=10629" target="_blank" rel="noopener">R705645</a>')
    body, n = re.subn(r'(<summary>)' + re.escape(qf) + r'(</summary>\s*<p>).*?(</p>)', lambda m: m.group(1) + qa + m.group(2) + aa + m.group(3), body, flags=re.S)
    assert n == 1, qf
# badge du permis : le numéro reste en caractères latins
body = body.replace('ترخيص رقم <span class="ccic-num">', 'ترخيص رقم <span class="ccic-num" dir="ltr">')
# menu
NAV = ('<a class="nav-news" href="/ar/actualites/"><span class="live-dot" aria-hidden="true"></span>الأخبار</a><a class="nav-calc" href="/ar/express-entry-calculator/">الحاسبة</a><a class="nav-eval" href="/ar/evaluate-my-case/">قيّم ملفك</a><a class="nav-fees" href="/ar/fees/">الأتعاب</a>')
body = re.sub(r'<a class="nav-news".*?<a class="nav-fees"[^>]*>[^<]*</a>', lambda m: NAV, body, flags=re.S)
body = body.replace('<a href="#services">Nos services</a>', '<a href="#services">خدماتنا</a>').replace('<a href="#pourquoi">Pourquoi le Canada</a>', '<a href="#pourquoi">لماذا كندا</a>')
body = body.replace('<a href="#cabinet">Notre cabinet</a>', '<a href="#cabinet">مكتبنا</a>').replace('<a href="#faq">Questions fréquentes</a>', '<a href="#faq">الأسئلة الشائعة</a>')
body = body.replace('<a href="/maroc/">Depuis le Maroc</a>', '<a href="/ar/about/">من نحن</a>').replace('<a href="#contact">Contact</a>', '<a href="#contact">اتصل بنا</a>')
body = body.replace('<a class="btn btn-solid" href="#contact">Prendre rendez-vous</a>', '<a class="btn btn-solid" href="/ar/book-consultation/">احجز موعدًا</a>')
body = re.sub(r'<span class="lang" style="color:#fff">.*?</a></span>', '<span class="lang" style="color:#fff"><a style="color:#fff;margin:0 10px" href="/en/" hreflang="en" lang="en"><span class="l-code">EN</span></a><a style="color:#fff;margin:0 14px" href="/" lang="fr" hreflang="fr"><span class="l-code">FR</span></a></span>', body, count=1, flags=re.S)
LINKS = {'/permis-etudes-canada-maroc/': '/ar/study-permit-morocco/', '/permis-de-travail-canada/': '/ar/work-permit/', '/residence-permanente-canada/': '/ar/permanent-residence/',
  '/parrainage-familial-canada/': '/ar/family-sponsorship/', '/visa-visiteur-super-visa-canada/': '/ar/visitor-visa-super-visa/', '/gens-affaires-immigration-canada/': '/ar/business-immigration/',
  '/honoraires/': '/ar/fees/', '/frais-officiels-immigration-canada/': '/ar/official-fees/', '/budget-immigration-canada/': '/ar/budget-calculator/', '/entree-express-canada/': '/ar/express-entry/',
  '/entree-express-francophone-maroc/': '/ar/express-entry-french/', '/documents-maroc-immigration-canada/': '/ar/moroccan-documents/', '/immigration-quebec-canada/': '/ar/immigrate-to-quebec/',
  '/candidats-provinces-canada/': '/ar/provincial-nominee/', '/citoyennete-canadienne/': '/ar/canadian-citizenship/', '/calculateur-entree-express/': '/ar/express-entry-calculator/',
  '/evaluer-mon-dossier/': '/ar/evaluate-my-case/', '/rendez-vous/': '/ar/book-consultation/', '/deroulement-dossier-immigration/': '/ar/case-process/', '/a-propos/': '/ar/about/', '/actualites/': '/ar/actualites/'}
for a, b in LINKS.items(): body = body.replace('href="%s"' % a, 'href="%s"' % b)
FOOT = [('/ar/study-permit-morocco/', 'تصريح الدراسة'), ('/ar/work-permit/', 'تصريح العمل'), ('/ar/permanent-residence/', 'الإقامة الدائمة'), ('/ar/express-entry/', 'الدخول السريع'),
        ('/ar/express-entry-calculator/', 'حاسبة الدخول السريع'), ('/ar/evaluate-my-case/', 'قيّم ملفك'), ('/ar/book-consultation/', 'احجز موعدًا'), ('/ar/case-process/', 'سير الملف'),
        ('/ar/fees/', 'الأتعاب'), ('/ar/official-fees/', 'الرسوم الرسمية'), ('/ar/budget-calculator/', 'حاسبة الميزانية'), ('/ar/about/', 'من نحن'), ('/ar/actualites/', 'الأخبار'),
        ('/ar/express-entry-french/', 'الدخول السريع للناطقين بالفرنسية'), ('/ar/provincial-nominee/', 'المرشحون الإقليميون'), ('/ar/immigrate-to-quebec/', 'كيبيك'),
        ('/ar/family-sponsorship/', 'الكفالة الأسرية'), ('/ar/visitor-visa-super-visa/', 'الزيارة والتأشيرة الفائقة'), ('/ar/canadian-citizenship/', 'الجنسية'),
        ('/ar/business-immigration/', 'رجال الأعمال'), ('/ar/moroccan-documents/', 'الوثائق المغربية'), ('/confidentialite/', 'Confidentialité'),
        ('/', 'Immigration au Canada (Français)'), ('/en/', 'Immigration to Canada (English)')]
li = ''.join(f'<li><a href="{h}"' + (' lang="fr" hreflang="fr"' if h in ('/', '/confidentialite/') else ' lang="en" hreflang="en"' if h == '/en/' else '') + f'>{t}</a></li>\n          ' for h, t in FOOT)
body = re.sub(r'(<h4>خدماتنا</h4>\s*<ul>\s*).*?(</ul>)', lambda m: m.group(1) + li + m.group(2), body, count=1, flags=re.S)
body = body.replace('<span>© 2026 ATL Canada</span>', '<span dir="ltr">© 2026 ATL Canada</span>')
body = body.replace('src="assets/', 'src="/assets/')
body = body.replace('@@NEWS@@', NEWS)
body = body.replace('  <section class="hero">', STRIP + '\n  <section class="hero">', 1)
out = head + body
open(R + 'ar/index.html', 'w', encoding='utf-8').write(out)
print('ar/index.html', len(out), 'octets')
