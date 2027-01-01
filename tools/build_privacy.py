#!/usr/bin/env python3
"""Génère /confidentialite/index.html (politique de confidentialité) à partir de l'en-tête de la page Actualités."""
import re, os, html
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
SITE = 'https://www.atlcanada.com'
src = open(R + 'actualites/index.html', encoding='utf-8').read()
head, rest = src.split('<main>', 1)
foot = rest[rest.index('</main>'):]
TITLE = 'Politique de confidentialité | ATL Canada'
DESC = "Comment ATL Canada recueille, utilise et protège vos renseignements personnels (Loi 25 du Québec) : formulaire de contact, téléphone, WhatsApp."
url = SITE + '/confidentialite/'
e = html.escape
head = re.sub(r'<title>.*?</title>', f'<title>{e(TITLE)}</title>', head, flags=re.S)
head = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + e(DESC), head)
head = head.replace(f'{SITE}/actualites/', url)
head = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + e(TITLE), head)
head = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + e(DESC), head)
head = re.sub(r'(<meta name="twitter:title" content=")[^"]*', lambda m: m.group(1) + e(TITLE), head)
head = re.sub(r'(<meta name="twitter:description" content=")[^"]*', lambda m: m.group(1) + e(DESC), head)
head = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n?', '', head)
head = re.sub(r'<script type="application/ld\+json">.*?</script>',
  '<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebPage","name":"Politique de confidentialité","url":"%s","inLanguage":"fr-CA","isPartOf":{"@id":"%s/#website"}}</script>' % (url, SITE), head, flags=re.S)
body = '''<main>
<section class="pg-hero"><div class="wrap">
  <p class="crumbs"><a href="/">Accueil</a> › Confidentialité</p>
  <h1>Politique de confidentialité</h1>
  <p class="lede">Ce que nous recueillons, pourquoi, et comment vous gardez le contrôle de vos renseignements. Dernière mise à jour : 5 novembre 2026.</p>
</div></section>
<section class="news-page"><div class="wrap legal">
<h2>Qui sommes-nous</h2>
<p>ATL Canada est un cabinet de consultation en immigration canadienne, dont le consultant réglementé est titulaire du permis R705645 du Collège des consultants en immigration et en citoyenneté (CCIC), avec des bureaux à Montréal et à Casablanca. Pour toute question sur vos renseignements personnels, écrivez à <a href="mailto:contact@atlcanada.com">contact@atlcanada.com</a> ou appelez le <a href="tel:+15142956635">+1 514 295 6635</a>.</p>
<h2>Ce que nous recueillons</h2>
<ul>
<li><strong>Formulaire de contact</strong> : votre prénom, votre nom, votre courriel et le message que vous écrivez. Nous vous demandons de ne pas y joindre de documents d'identité ni de détails sensibles : nous vous les demanderons au besoin par un canal approprié.</li>
<li><strong>Téléphone, courriel et WhatsApp</strong> : les renseignements que vous choisissez de nous communiquer en nous écrivant ou en nous appelant.</li>
</ul>
<h2>Pourquoi nous les utilisons</h2>
<p>Uniquement pour répondre à votre demande, vous proposer un rendez-vous et, si vous devenez client, ouvrir et gérer votre dossier. Nous ne vendons pas vos renseignements et nous ne les utilisons pas pour de la publicité.</p>
<h2>Services tiers</h2>
<ul>
<li><strong>Brevo</strong> (brevo.com), un service d'envoi de courriels, transmet les messages du formulaire à notre boîte courriel. Si l'envoi ne fonctionne pas, le formulaire prépare votre message et vous nous l'envoyez vous-même, par WhatsApp ou par courriel.</li>
<li><strong>Google Fonts</strong> et <strong>Pexels</strong> fournissent les polices et certaines photos du site : votre navigateur contacte leurs serveurs, qui peuvent voir votre adresse IP.</li>
<li><strong>WhatsApp, Facebook et Instagram</strong> : si vous cliquez sur ces liens, vous quittez notre site et leurs propres politiques s'appliquent.</li>
</ul>
<p>Nous mesurons la fréquentation du site avec <strong>Vercel Web Analytics</strong>, un outil qui ne dépose aucun témoin (cookie) et ne crée aucun profil de visiteur : il compte de façon anonyme et agrégée les pages vues ainsi que les clics sur nos moyens de contact (WhatsApp, téléphone, courriel, formulaire), sans rien enregistrer du contenu de vos messages. Nous mesurons aussi la vitesse de chargement des pages avec <strong>Vercel Speed Insights</strong>, avec les mêmes garanties (aucun témoin, données anonymes). Ce site n'utilise aucun témoin de publicité.</p>
<h2>Conservation et sécurité</h2>
<p>Nous conservons vos renseignements le temps nécessaire pour traiter votre demande et assurer le suivi de votre dossier, puis nous les supprimons ou les anonymisons. Le site est servi en HTTPS avec des en-têtes de sécurité, et l'accès à notre boîte courriel est limité à l'équipe d'ATL Canada.</p>
<h2>Vos droits</h2>
<p>Vous pouvez nous demander d'accéder à vos renseignements, de les corriger, de les supprimer ou de retirer votre consentement, en nous écrivant à <a href="mailto:contact@atlcanada.com">contact@atlcanada.com</a>. Au Québec, la Loi sur la protection des renseignements personnels dans le secteur privé (Loi 25) s'applique; vous pouvez aussi vous adresser à la <a href="https://www.cai.gouv.qc.ca/" rel="noopener" target="_blank">Commission d'accès à l'information du Québec</a>.</p>
<p class="news-sources">Cette politique est une information générale et peut être mise à jour : la date en haut de page indique la dernière version.</p>
</div></section>
'''
open(R + 'confidentialite/index.html', 'w', encoding='utf-8').write(head + body + foot) if os.makedirs(R + 'confidentialite', exist_ok=True) is None else None
print('ok confidentialite')


# ---------------- versions anglaise et arabe ----------------
URLS = {'fr': SITE + '/confidentialite/', 'en': SITE + '/en/privacy/', 'ar': SITE + '/ar/privacy/'}
ALT = ''.join(f'<link rel="alternate" hreflang="{h}" href="{u}">\n' for h, u in (('fr-CA', URLS['fr']), ('en', URLS['en']), ('ar-MA', URLS['ar']), ('x-default', URLS['fr'])))
CONTACT_EN = '<a href="mailto:contact@atlcanada.com">contact@atlcanada.com</a>'
BODIES = {
'en': dict(src='en/news/index.html', out='en/privacy/index.html', old='/en/news/', title='Privacy policy | ATL Canada', lang='en-CA', name='Privacy policy',
 desc='How ATL Canada collects, uses and protects your personal information (Quebec Law 25): contact form, phone, WhatsApp.',
 body='''<main>
<section class="pg-hero"><div class="wrap">
  <p class="crumbs"><a href="/en/">Home</a> › Privacy</p>
  <h1>Privacy policy</h1>
  <p class="lede">What we collect, why, and how you stay in control of your information. Last updated: November 5, 2026. This policy is also available in <a href="/confidentialite/" lang="fr" hreflang="fr">French</a> and <a href="/ar/privacy/" lang="ar" hreflang="ar">Arabic</a>.</p>
</div></section>
<section class="news-page"><div class="wrap legal">
<h2>Who we are</h2>
<p>ATL Canada is a Canadian immigration consulting firm. Its regulated consultant holds licence R705645 of the College of Immigration and Citizenship Consultants (CICC), with offices in Montréal and Casablanca. For any question about your personal information, write to <a href="mailto:contact@atlcanada.com">contact@atlcanada.com</a> or call <a href="tel:+15142956635">+1 514 295 6635</a>.</p>
<h2>What we collect</h2>
<ul>
<li><strong>Contact form</strong>: your first name, last name, email and the message you write. Please do not attach identity documents or sensitive details: we will ask for them through an appropriate channel when needed.</li>
<li><strong>Phone, email and WhatsApp</strong>: the information you choose to share with us when you write or call.</li>
</ul>
<h2>Why we use it</h2>
<p>Only to answer your request, offer you an appointment and, if you become a client, open and manage your file. We do not sell your information and we do not use it for advertising.</p>
<h2>Third-party services</h2>
<ul>
<li><strong>Brevo</strong> (brevo.com), an email delivery service, forwards the form messages to our mailbox. If sending does not work, the form prepares your message and you send it to us yourself, by WhatsApp or by email.</li>
<li><strong>Google Fonts</strong> and <strong>Pexels</strong> provide the fonts and some photos of the site: your browser contacts their servers, which can see your IP address.</li>
<li><strong>WhatsApp, Facebook and Instagram</strong>: if you click these links, you leave our site and their own policies apply.</li>
</ul>
<p>We measure site traffic with <strong>Vercel Web Analytics</strong>, a tool that sets no cookie and creates no visitor profile: it counts, anonymously and in aggregate, page views and clicks on our contact options (WhatsApp, phone, email, form), without recording anything from your messages. We also measure page loading speed with <strong>Vercel Speed Insights</strong>, with the same guarantees (no cookie, anonymous data). This site uses no advertising cookie.</p>
<h2>Retention and security</h2>
<p>We keep your information for as long as needed to handle your request and follow up on your file, then we delete or anonymize it. The site is served over HTTPS with security headers, and access to our mailbox is limited to the ATL Canada team.</p>
<h2>Your rights</h2>
<p>You can ask us to access, correct or delete your information, or to withdraw your consent, by writing to <a href="mailto:contact@atlcanada.com">contact@atlcanada.com</a>. In Quebec, the Act respecting the protection of personal information in the private sector (Law 25) applies; you can also contact the <a href="https://www.cai.gouv.qc.ca/" rel="noopener" target="_blank">Commission d'accès à l'information du Québec</a>.</p>
<p class="news-sources">This policy is general information and may be updated: the date at the top of the page shows the latest version.</p>
</div></section>
'''),
'ar': dict(src='ar/actualites/index.html', out='ar/privacy/index.html', old='/ar/actualites/', title='سياسة الخصوصية | ATL Canada', lang='ar-MA', name='سياسة الخصوصية',
 desc='كيف تجمع ATL Canada معلوماتك الشخصية وتستخدمها وتحميها (القانون 25 في كيبيك): نموذج الاتصال والهاتف وواتساب.',
 body='''<main>
<section class="pg-hero"><div class="wrap">
  <p class="crumbs"><a href="/ar/">الرئيسية</a> › الخصوصية</p>
  <h1>سياسة الخصوصية</h1>
  <p class="lede">ما الذي نجمعه، ولماذا، وكيف تحتفظ بالتحكم في معلوماتك. آخر تحديث: 5 نوفمبر 2026. هذه السياسة متوفرة أيضًا <a href="/confidentialite/" lang="fr" hreflang="fr">بالفرنسية</a> و<a href="/en/privacy/" lang="en" hreflang="en">بالإنجليزية</a>.</p>
</div></section>
<section class="news-page"><div class="wrap legal">
<h2>من نحن</h2>
<p>ATL Canada مكتب استشارات في الهجرة الكندية، ومستشاره المرخَّص حاصل على الترخيص رقم R705645 لدى الهيئة الكندية لمستشاري الهجرة والمواطنة (CICC)، ولديه مكتبان في مونتريال والدار البيضاء. لأي سؤال حول معلوماتك الشخصية، راسلنا على <a href="mailto:contact@atlcanada.com">contact@atlcanada.com</a> أو اتصل على <a href="tel:+15142956635"><bdi dir="ltr" style="white-space:nowrap">+1 514 295 6635</bdi></a>.</p>
<h2>ما الذي نجمعه</h2>
<ul>
<li><strong>نموذج الاتصال</strong>: اسمك الشخصي واسمك العائلي وبريدك الإلكتروني والرسالة التي تكتبها. نرجو ألا ترفق بها وثائق هوية أو تفاصيل حساسة: سنطلبها منك عند الحاجة عبر قناة مناسبة.</li>
<li><strong>الهاتف والبريد الإلكتروني وواتساب</strong>: المعلومات التي تختار أن تشاركها معنا عند مراسلتنا أو الاتصال بنا.</li>
</ul>
<h2>لماذا نستخدمها</h2>
<p>فقط للرد على طلبك واقتراح موعد عليك، وإذا أصبحت زبونًا، لفتح ملفك وتدبيره. لا نبيع معلوماتك ولا نستخدمها للإعلان.</p>
<h2>الخدمات التابعة لأطراف ثالثة</h2>
<ul>
<li><strong>Brevo</strong> (brevo.com)، وهي خدمة لإرسال البريد الإلكتروني، تنقل رسائل النموذج إلى صندوق بريدنا. وإذا تعذّر الإرسال، يجهّز النموذج رسالتك وترسلها إلينا بنفسك عبر واتساب أو البريد الإلكتروني.</li>
<li><strong>Google Fonts</strong> و<strong>Pexels</strong> يوفّران الخطوط وبعض صور الموقع: يتصل متصفحك بخوادمهما، وقد ترى عنوان IP الخاص بك.</li>
<li><strong>واتساب وفيسبوك وإنستغرام</strong>: إذا نقرت على هذه الروابط فإنك تغادر موقعنا وتسري سياساتها الخاصة.</li>
</ul>
<p>نقيس عدد زيارات الموقع باستخدام <strong>Vercel Web Analytics</strong>، وهي أداة لا تضع أي ملف تعريف ارتباط (كوكي) ولا تنشئ أي ملف عن الزوار: فهي تحصي، بشكل مجهول ومجمَّع، مشاهدات الصفحات والنقرات على وسائل الاتصال بنا (واتساب والهاتف والبريد الإلكتروني والنموذج)، دون تسجيل أي شيء من محتوى رسائلكم. كما نقيس سرعة تحميل الصفحات باستخدام <strong>Vercel Speed Insights</strong>، بالضمانات نفسها (لا كوكي، وبيانات مجهولة). ولا يستخدم هذا الموقع أي كوكي إعلاني.</p>
<h2>الاحتفاظ والأمان</h2>
<p>نحتفظ بمعلوماتك للمدة اللازمة لمعالجة طلبك ومتابعة ملفك، ثم نحذفها أو نجعلها مجهولة الهوية. يُقدَّم الموقع عبر HTTPS مع ترويسات أمان، ويقتصر الولوج إلى صندوق بريدنا على فريق ATL Canada.</p>
<h2>حقوقك</h2>
<p>يمكنك أن تطلب منا الاطلاع على معلوماتك أو تصحيحها أو حذفها أو سحب موافقتك، بمراسلتنا على <a href="mailto:contact@atlcanada.com">contact@atlcanada.com</a>. في كيبيك يسري القانون المتعلق بحماية المعلومات الشخصية في القطاع الخاص (القانون 25)، ويمكنك أيضًا التوجه إلى <a href="https://www.cai.gouv.qc.ca/" rel="noopener" target="_blank" lang="fr">Commission d'accès à l'information du Québec</a>.</p>
<p class="news-sources">هذه السياسة معلومات عامة وقد تُحدَّث: يشير التاريخ في أعلى الصفحة إلى آخر نسخة.</p>
</div></section>
'''),
}
for lg, c in BODIES.items():
    src = open(R + c['src'], encoding='utf-8').read()
    h, rest = src.split('<main>', 1)
    ft = rest[rest.index('</main>'):]
    u = URLS[lg]
    h = re.sub(r'<title>.*?</title>', f'<title>{e(c["title"])}</title>', h, flags=re.S)
    h = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + e(c['desc']), h)
    h = h.replace(SITE + c['old'], u)
    for k in ('og:title', 'twitter:title'):
        h = re.sub(r'(<meta (?:property|name)="%s" content=")[^"]*' % k, lambda m: m.group(1) + e(c['title']), h)
    for k in ('og:description', 'twitter:description'):
        h = re.sub(r'(<meta (?:property|name)="%s" content=")[^"]*' % k, lambda m: m.group(1) + e(c['desc']), h)
    h = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n?', '', h)
    h = h.replace(f'<link rel="canonical" href="{u}">', f'<link rel="canonical" href="{u}">\n' + ALT.rstrip('\n'))
    h = re.sub(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebPage","name":"%s","url":"%s","inLanguage":"%s","isPartOf":{"@id":"%s/#website"}}</script>' % (c['name'], u, c['lang'], SITE), h, flags=re.S)
    os.makedirs(os.path.dirname(R + c['out']), exist_ok=True)
    open(R + c['out'], 'w', encoding='utf-8').write(h + c['body'] + ft)
    print('ok', c['out'])

# version française : alternates + mention des autres langues
fp = R + 'confidentialite/index.html'
t = open(fp, encoding='utf-8').read()
if 'hreflang="en"' not in t:
    t = t.replace(f'<link rel="canonical" href="{URLS["fr"]}">', f'<link rel="canonical" href="{URLS["fr"]}">\n' + ALT.rstrip('\n'))
t = t.replace('Dernière mise à jour : 5 novembre 2026.</p>', 'Dernière mise à jour : 5 novembre 2026. Cette politique est aussi disponible en <a href="/en/privacy/" lang="en" hreflang="en">anglais</a> et en <a href="/ar/privacy/" lang="ar" hreflang="ar">arabe</a>.</p>') if 'hreflang="ar"' not in t.split('<main>')[1] else t
open(fp, 'w', encoding='utf-8').write(t)
