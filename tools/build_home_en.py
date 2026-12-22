#!/usr/bin/env python3
"""Accueil anglais (en/index.html).
Par défaut (lancé par build_news.py) : met à jour seulement la section « News » et le bandeau « Latest draws » de en/index.html.
Les tirages Entrée express vont dans le bandeau et ne sont pas répétés dans la section (règles dans tools/news_common.py).
Option --full : regénère toute la page à partir de l'accueil français (textes traduits) ; à relire avant de publier,
car cela écrase les retouches faites directement dans en/index.html. Idempotent."""
import re, os, sys, json, html
from datetime import date
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from news_common import home_news, latest_draws, news_url
SITE = 'https://www.atlcanada.com'
e = html.escape
fr = open(R + 'index.html', encoding='utf-8').read()
raw = json.load(open(R + 'data/actualites.json', encoding='utf-8'))
items = [it for _, it in sorted(enumerate(raw), key=lambda t: (t[1]['date'], t[0]), reverse=True)]
en = json.load(open(R + 'data/actualites_en.json', encoding='utf-8'))
items_en = [dict(it, **{'tag_en': en[it['id']]['tag'], 'title_en': en[it['id']]['title'], 'summary_en': en[it['id']]['summary']}) for it in items if it['id'] in en]
MO = ['Jan.', 'Feb.', 'Mar.', 'Apr.', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.']
def fd(iso):
    d = date.fromisoformat(iso); return f'{MO[d.month-1]} {d.day}, {d.year}'
def img(src):
    w = src[:-4] + '.webp' if src.lower().endswith('.png') else src
    return w if os.path.exists(R + w.lstrip('/')) else src

# --- 1. head ---
i = fr.index('<body')
head, body = fr[:i], fr[i:]
TITLE = 'ATL Canada | Canadian immigration consultant in Montréal'
DESC = 'Immigrate to Canada from any country: study, work, permanent residence, family sponsorship. Regulated consultant (CICC, licence R705645). Book a consultation.'
head = head.replace('<html lang="fr">', '<html lang="en">')
head = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', head, flags=re.S)
head = re.sub(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")[^"]*', lambda m: m.group(1) + DESC, head)
head = re.sub(r'(<meta (?:property="og:title"|name="twitter:title") content=")[^"]*', lambda m: m.group(1) + TITLE, head)
head = head.replace('<link rel="canonical" href="https://www.atlcanada.com/">', f'<link rel="canonical" href="{SITE}/en/">')
head = head.replace('<meta property="og:locale" content="fr_CA">', '<meta property="og:locale" content="en_CA">')
head = head.replace('<meta property="og:url" content="https://www.atlcanada.com/">', f'<meta property="og:url" content="{SITE}/en/">')
# JSON-LD
m = re.search(r'<script type="application/ld\+json">(.*?)</script>', head, re.S)
g = json.loads(m.group(1))
for n in g['@graph']:
    t = n['@type']
    if n['@id'].endswith('#organization'):
        n['description'] = 'Canadian immigration consulting firm based in Montréal, serving applicants worldwide. CICC-regulated consultant, licence R705645.'
        n['hasCredential']['credentialCategory'] = 'Regulated Canadian immigration consultant (RCIC) licence'
        n['hasCredential']['recognizedBy']['name'] = 'College of Immigration and Citizenship Consultants (CICC)'
        n['areaServed'] = [{'@type': 'Country', 'name': 'Morocco'}, {'@type': 'Country', 'name': 'Canada'}]
        for o, nm in zip(n['makesOffer'], ['Study permit', 'Work permit', 'Permanent residence', 'Family sponsorship', 'Visitor visa and super visa', 'Business immigration and investors']):
            o['itemOffered']['name'] = nm
    if n['@id'].endswith('#casablanca'):
        n['name'] = 'ATL Canada, Casablanca office'; n['areaServed'] = {'@type': 'Country', 'name': 'Morocco'}
    if t == 'WebPage':
        n.update(url=SITE + '/en/', name=TITLE, description=DESC, inLanguage='en-CA'); n['@id'] = SITE + '/en/#webpage'
    if t == 'FAQPage':
        n['@id'] = SITE + '/en/#faq'; n['inLanguage'] = 'en-CA'
FAQ = [("Do I need an immigration consultant?", "No, it is not mandatory: you can file an application with IRCC yourself. A regulated consultant (RCIC/CICC) does, however, help you avoid costly mistakes, choose the right program and prepare a stronger file, which is especially useful in complex situations."),
       ("How long does a permanent residence application take?", "Times vary by program (Express Entry, provincial nominee programs, sponsorship, etc.) and change regularly with the priorities of Immigration, Refugees and Citizenship Canada (IRCC). We give you a realistic estimate as soon as your file is assessed."),
       ("What is the difference between a study permit and a work permit?", "A study permit lets you study at a designated institution and, under conditions, work part-time. A work permit lets you hold a job, with or without a designated employer depending on the type of permit. Both can, in some cases, lead to permanent residence."),
       ("What is the CICC?", "The College of Immigration and Citizenship Consultants (CICC) is the federal body that regulates immigration consultants in Canada. Only its members, identified by a licence number like ours (R705645), may provide paid immigration advice."),
       ("Do you work with clients outside Canada and Morocco?", "Yes. Our consultations also take place remotely by phone and video call, so we can support clients anywhere in the world.")]
for n in g['@graph']:
    if n['@type'] == 'FAQPage':
        n['mainEntity'] = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]
    if n['@type'] == 'WebSite': n['inLanguage'] = ['fr', 'ar', 'en']
head = head[:m.start()] + '<script type="application/ld+json">' + json.dumps(g, ensure_ascii=False) + '</script>' + head[m.end():]
head = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n?', '', head)
head = head.replace(f'<link rel="canonical" href="{SITE}/en/">', f'<link rel="canonical" href="{SITE}/en/">\n<link rel="alternate" hreflang="fr-CA" href="{SITE}/">\n<link rel="alternate" hreflang="fr-MA" href="{SITE}/maroc/">\n<link rel="alternate" hreflang="ar-MA" href="{SITE}/ar/">\n<link rel="alternate" hreflang="en" href="{SITE}/en/">\n<link rel="alternate" hreflang="x-default" href="{SITE}/">', 1)

# --- 2. corps : retirer blocs générés puis traduire ---
body = re.sub(r'\s*<!-- LIVE:START.*?<!-- LIVE:END -->\n', '\n', body, flags=re.S)
body = re.sub(r'<!-- NEWS:START.*?<!-- NEWS:END -->\n', '@@NEWS@@\n', body, flags=re.S)

def card(it):
    th = ''
    if it.get('visuels'):
        v = it['visuels'][0]
        s, w, h = v['src'], v.get('width'), v.get('height')
        s2 = s[:-4] + '-en.png' if s.lower().endswith('.png') else s  # image en anglais si elle existe
        if os.path.exists(R + s2.lstrip('/')): s = s2
        try:
            from PIL import Image
            with Image.open(R + s.lstrip('/')) as im: w, h = im.size
        except Exception:
            pass
        th = f'<a href="{news_url(it["id"], "en")}" tabindex="-1" aria-hidden="true"><img class="news-thumb" src="{e(img(s))}" alt="" width="{w}" height="{h}" loading="lazy" decoding="async"></a>'
    return (f'<article class="news-card reveal">{th}<p class="news-meta"><span class="news-tag">{e(it["tag_en"])}</span><time datetime="{it["date"]}">{fd(it["date"])}</time></p>'
            f'<h3>{e(it["title_en"])}</h3><p>{e(it["summary_en"])}</p><a class="more" href="{news_url(it["id"], "en")}">Read more →</a></article>')
NEWS = ('<!-- NEWS:START -->\n  <section class="news-section" id="actualites">\n    <div class="wrap">\n      <div class="section-head reveal">\n        <p class="eyebrow">News</p>\n'
        '        <h2>Canadian immigration news</h2>\n        <p>The news that matters for applicants, explained simply, with their official sources.</p>\n      </div>\n'
        '      <div class="news-grid">\n        ' + '\n        '.join(card(i) for i in home_news(items_en)) + '\n      </div>\n'
        '      <p class="news-all reveal"><a href="/en/news/">All news →</a></p>\n    </div>\n  </section>\n  <!-- NEWS:END -->\n')
draws = latest_draws(items_en)
once = ''.join(f'<a class="ls-item" href="{news_url(i["id"], "en")}">{e(i["title_en"])}<span class="ls-date">{fd(i["date"])}</span></a>' for i in draws)
STRIP = ('<!-- LIVE:START -->\n  <section class="live-strip" aria-label="Latest Express Entry draws"><div class="ls-inner"><span class="ls-tag"><span class="live-dot" aria-hidden="true"></span>Latest draws</span>'
         f'<div class="ls-track"><div class="ls-move">{once}<span class="ls-dup" aria-hidden="true">{once.replace("<a ", "<a tabindex=\"-1\" ")}</span></div></div></div></section>\n  <!-- LIVE:END -->\n')

# remplacements ordonnés (texte FR -> EN)
R_ = [
 ('<html lang="fr">', '<html lang="en">'),
 ('aria-label="Navigation principale"', 'aria-label="Main navigation"'), ('aria-label="Navigation mobile"', 'aria-label="Mobile navigation"'),
 ('aria-label="Ouvrir le menu"', 'aria-label="Open the menu"'),
 ('alt="Logo du CCIC"', 'alt="CICC logo"'),
 ('<a class="brand" href="#top">', '<a class="brand" href="#top">'),
 ('Votre vie au Canada commence par un dossier bien préparé.', 'Your life in Canada starts with a <span style="white-space:nowrap">well-prepared</span> application.'),
 ("ATL Canada accompagne les étudiants, travailleurs, familles et visiteurs à chaque étape de leur projet d'immigration, de l'évaluation initiale jusqu'à l'installation.", 'ATL Canada supports students, workers, families and visitors at every step of their immigration project, from the first assessment to settling in.'),
 ('Nous prenons en charge', 'We take care of'),
 ('>Étudiants étrangers<', '>International students<'), ('> Étudiants étrangers<', '>International students<'), ('> Travailleurs temporaires<', '>Temporary workers<'), ('> Résidence permanente<', '>Permanent residence<'), ('> Parrainage familial<', '>Family sponsorship<'), ('> Visiteurs<', '>Visitors<'), ("> Gens d'affaires et investisseurs<", '>Business people and investors<'), ('>Travailleurs temporaires<', '>Temporary workers<'), ('>Résidence permanente<', '>Permanent residence<'),
 ('>Parrainage familial<', '>Family sponsorship<'), ('>Visiteurs<', '>Visitors<'), ("Gens d'affaires et investisseurs", 'Business people and investors'),
 ('<strong>Consultant réglementé en immigration canadienne (CRIC)</strong>', '<strong>Regulated Canadian immigration consultant (RCIC)</strong>'),
 ('title="Vérifier le permis dans le registre public du CCIC">Membre du CCIC · Permis', 'title="Check the licence in the CICC public register">CICC member · Licence'),
 ('Basé à <a class="loc" href="#adresses"><strong>Montréal</strong></a>, <strong>consultations à distance</strong> partout dans le monde', 'Based in <a class="loc" href="#adresses"><strong>Montréal</strong></a>, <strong>remote consultations</strong> worldwide'),
 ('Service en <strong>français</strong>, <strong>anglais</strong> et <strong>arabe</strong>', 'Service in <strong>French</strong>, <strong>English</strong> and <strong>Arabic</strong>'),
 ('aria-label="Calculateur de points Entrée express"', 'aria-label="Express Entry points calculator"'),
 ('Outil gratuit · 2 minutes', 'Free tool · 2 minutes'), ('Quel est votre score Entrée express ?', 'What is your Express Entry score?'),
 ("Estimez-le avec la grille d'IRCC en vigueur depuis le 3 novembre 2026. Vos réponses restent dans votre navigateur.", 'Estimate it with the IRCC grid in force since November 3, 2026. Your answers stay in your browser.'),
 ('Évaluer mon dossier en 5 questions', 'Assess my case in 5 questions'), ('Calculer mon score', 'Calculate my score'),
 ('<p class="eyebrow">Nos services</p>', '<p class="eyebrow">Our services</p>'),
 ('Un accompagnement pour chaque étape de votre parcours', 'Support for every step of your journey'),
 ('Que votre projet concerne des études, un emploi, une famille à réunir ou un séjour au Canada, nous adaptons notre accompagnement à votre situation.', 'Whether your project involves studies, a job, a family to reunite or a stay in Canada, we adapt our support to your situation.'),
 ("Votre tremplin vers un avenir prometteur : nous vous accompagnons de la recherche du programme idéal à l'obtention de votre permis d'études, jusqu'à votre intégration à la vie canadienne. Permis d'études, permis de travail post-diplôme : nous couvrons chaque démarche.", 'Your springboard to a promising future: we support you from finding the ideal program to getting your study permit, through to settling into Canadian life. Study permit, post-graduation work permit: we cover every step.'),
 ("Voir le permis d'études →", 'See the study permit →'),
 ("Permis de travail ouvert ou fermé, Expérience internationale Canada, conformité de l'employeur : nous accompagnons les travailleurs et les employeurs dans leurs démarches pour recruter ou venir travailler au Canada, dans le respect des lois qui protègent chaque travailleur.", 'Open or employer-specific work permits, International Experience Canada, employer compliance: we support workers and employers in their steps to recruit or come to work in Canada, in line with the laws that protect every worker.'),
 ('Explorer les options de permis →', 'Explore the permit options →'),
 ("Entrée express, Programmes des candidats des provinces : la résidence permanente ouvre l'accès aux services sociaux, aux soins de santé et à la liberté de travailler et de vivre partout au pays. Nous évaluons votre admissibilité et bâtissons votre dossier.", 'Express Entry, Provincial Nominee Programs: permanent residence opens access to social services, health care and the freedom to work and live anywhere in the country. We assess your eligibility and build your file.'),
 ('Découvrir les voies vers la résidence permanente →', 'Discover the routes to permanent residence →'),
 ("Conjoint, conjoint de fait, parents, grands-parents ou autre proche : le système de parrainage canadien permet de réunir votre famille. Nous préparons et déposons votre dossier de parrainage avec vous.", 'Spouse, common-law partner, parents, grandparents or another relative: the Canadian sponsorship system lets you reunite your family. We prepare and file your sponsorship application with you.'),
 ('Voir qui peut être parrainé →', 'See who can be sponsored →'),
 ("Visa visiteur, super visa pour parents et grands-parents, autorisation de voyage électronique (AVE) : que ce soit pour des vacances, des affaires ou visiter votre famille, nous préparons votre demande de séjour au Canada.", 'Visitor visa, super visa for parents and grandparents, electronic travel authorization (eTA): whether for a holiday, business or visiting your family, we prepare your application to stay in Canada.'),
 ('Voir les conditions du visa →', 'See the visa conditions →'),
 ("Entrepreneurs, travailleurs autonomes, cadres transférés par leur entreprise ou investisseurs : nous évaluons les options fédérales d'immigration d'affaires (démarrage d'entreprise, permis de travail pour entrepreneurs, transferts intra-entreprise, visas d'affaires). Les programmes ouverts changent régulièrement : nous vérifions avec vous ce qui est réaliste pour votre projet.", 'Entrepreneurs, self-employed workers, executives transferred by their company or investors: we assess the federal business immigration options (start-up, work permits for entrepreneurs, intra-company transfers, business visas). Open programs change regularly: we check with you what is realistic for your project.'),
 ("Voir où en sont les programmes d'affaires →", 'See where business programs stand →'),
 ('<p class="eyebrow">Notre démarche</p>', '<p class="eyebrow">Our approach</p>'),
 ('Comment se déroule votre accompagnement', 'How our support works'),
 ("Un processus clair, en quatre étapes, du premier échange jusqu'à votre installation au Canada.", 'A clear four-step process, from the first conversation to your settling in Canada.'),
 ('<h3>Consultation initiale</h3>', '<h3>Initial consultation</h3>'), ('Un premier échange pour comprendre votre situation, vos objectifs et vos contraintes.', 'A first conversation to understand your situation, your goals and your constraints.'),
 ('<h3>Évaluation du dossier</h3>', '<h3>Case assessment</h3>'), ("Analyse de votre profil et identification des programmes d'immigration les mieux adaptés.", 'Analysis of your profile and identification of the most suitable immigration programs.'),
 ('<h3>Préparation et dépôt</h3>', '<h3>Preparation and filing</h3>'), ("Constitution du dossier, vérification des pièces et dépôt de la demande auprès des autorités compétentes.", 'Building the file, checking the documents and filing the application with the competent authorities.'),
 ("<h3>Suivi jusqu'à l'installation</h3>", '<h3>Follow-up until you settle in</h3>'), ("Un accompagnement qui se poursuit après l'approbation, jusqu'à votre arrivée et votre installation.", 'Support that continues after approval, until your arrival and settling in.'),
 ('Transparence', 'Transparency'), ("Des honoraires clairs, annoncés à l'avance", 'Clear fees, announced in advance'),
 ("Un prix de départ par service, un devis final après la consultation, et une entente écrite avant tout paiement. Les frais du gouvernement sont distincts.", 'A starting price per service, a final quote after the consultation, and a written agreement before any payment. Government fees are separate.'),
 ('<small>à partir de</small> 900 $', '<small>from</small> $900'), ('<small>à partir de</small> 450 $', '<small>from</small> $450'), ('<small>à partir de</small> 2 150 $', '<small>from</small> $2,150'),
 ('frais du gouvernement : 150 $', 'government fees: $150'), ('frais du gouvernement : 100 $', 'government fees: $100'), ('frais du gouvernement : 1 590 $', 'government fees: $1,590'),
 ('>Visa de visiteur<', '>Visitor visa<'), ('>Entrée express<', '>Express Entry<'), ("<span class=\"fee-k\">Permis d'études</span>", '<span class="fee-k">Study permit</span>'),
 ('Voir tous les honoraires', 'See all fees'), ('>Frais officiels<', '>Official fees<'), ('Calculer mon budget', 'Calculate my budget'),
 ('alt="Lac Moraine dans les Rocheuses canadiennes"', 'alt="Moraine Lake in the Canadian Rockies"'),
 ('Pourquoi le Canada', 'Why Canada'), ("Un pays qui investit dans ceux qui viennent s'y installer", 'A country that invests in those who come to settle there'),
 ("Qualité de vie, diversité culturelle, éducation reconnue mondialement, marché de l'emploi dynamique : voici ce qui attend nos clients.", 'Quality of life, cultural diversity, a world-renowned education, a dynamic job market: this is what awaits our clients.'),
 ('<h3>Qualité de vie exceptionnelle</h3>', '<h3>An exceptional quality of life</h3>'), ("Soins de santé de premier ordre, éducation de renom et environnement sécuritaire comptent parmi les critères qui placent régulièrement le Canada en tête des classements de qualité de vie.", 'First-class health care, renowned education and a safe environment are among the criteria that regularly place Canada at the top of quality-of-life rankings.'),
 ('<h3>Diversité et inclusion</h3>', '<h3>Diversity and inclusion</h3>'), ("Un creuset de cultures où chaque identité est respectée, avec une communauté accueillante qui encourage l'échange interculturel.", 'A melting pot of cultures where every identity is respected, with a welcoming community that encourages cross-cultural exchange.'),
 ('<h3>Éducation reconnue mondialement</h3>', '<h3>Globally recognized education</h3>'), ("Des établissements d'enseignement réputés pour leur excellence, avec des diplômes appréciés sur le marché du travail international.", 'Institutions known for their excellence, with diplomas valued on the international job market.'),
 ("<h3>Marché de l'emploi dynamique</h3>", '<h3>A dynamic job market</h3>'), ("Une économie stable et diversifiée qui recherche activement des travailleurs qualifiés dans de nombreux secteurs.", 'A stable, diversified economy actively looking for skilled workers in many sectors.'),
 ('<h3>Nature et grands espaces</h3>', '<h3>Nature and wide open spaces</h3>'), ("Du Pacifique à l'Atlantique, en passant par les Rocheuses et les Prairies, des paysages qui invitent à l'exploration.", 'From the Pacific to the Atlantic, through the Rockies and the Prairies, landscapes that invite exploration.'),
 ('<h3>Un coût de la vie abordable</h3>', '<h3>An affordable cost of living</h3>'), ("Des familles qui bénéficient d'un équilibre entre vie professionnelle et vie personnelle, dans des villes régulièrement classées parmi les plus vivables au monde.", 'Families who enjoy a balance between work and personal life, in cities regularly ranked among the most livable in the world.'),
 ("« Nous sommes guidés par la conviction que l'immigration est une force positive pour le Canada et pour les individus qui choisissent d'y vivre. »", '“We are guided by the conviction that immigration is a positive force for Canada and for the individuals who choose to live here.”'),
 ('Notre mission, ATL Canada', 'Our mission, ATL Canada'), ('<p class="eyebrow">Notre cabinet</p>', '<p class="eyebrow">Our firm</p>'),
 ('Des conseils personnalisés, à chaque étape', 'Personalized advice, at every step'),
 ("Notre mission est d'aider les personnes qui souhaitent immigrer à réaliser leurs projets, avec des services de conseil professionnels, éthiques et personnalisés. Notre équipe vous guide à travers chaque étape, en commençant par une entrevue d'évaluation préliminaire qui permet d'examiner votre profil et de déterminer votre éligibilité aux différents programmes d'immigration canadiens.", 'Our mission is to help people who wish to immigrate achieve their plans, with professional, ethical and personalized advisory services. Our team guides you through every step, starting with a preliminary assessment interview that reviews your profile and determines your eligibility for the various Canadian immigration programs.'),
 ('<summary>Étudiants étrangers</summary>', '<summary>International students</summary>'), ("Un accompagnement dédié pour un parcours académique stimulant, dans un environnement diversifié.", 'Dedicated support for a stimulating academic journey in a diverse environment.'),
 ('<summary>Travailleurs temporaires</summary>', '<summary>Temporary workers</summary>'), ("Une planification rigoureuse pour concrétiser un projet d'immigration professionnelle au Canada.", 'Rigorous planning to make a professional immigration project in Canada a reality.'),
 ('<summary>Résidence permanente</summary>', '<summary>Permanent residence</summary>'), ("Un accès facilité aux services sociaux, aux soins de santé et aux opportunités de carrière partout au pays.", 'Easier access to social services, health care and career opportunities across the country.'),
 ('<summary>Parrainage</summary>', '<summary>Sponsorship</summary>'), ("Réunir vos proches et fonder une communauté unie au sein de la société canadienne.", 'Reuniting your loved ones and building a close-knit community within Canadian society.'),
 ('<p class="eyebrow">Questions fréquentes</p>', '<p class="eyebrow">Frequently asked questions</p>'), ('Ce que nos clients nous demandent le plus', 'What our clients ask us most'),
 ('<p class="eyebrow">Contact</p>', '<p class="eyebrow">Contact</p>'), ('Discutons de votre projet', "Let's talk about your project"),
 ('<h3>Horaires</h3>', '<h3>Opening hours</h3>'), ('Lundi au vendredi : 10 h 00 – 18 h 00<br>Samedi : 10 h 00 – 12 h 30', 'Monday to Friday: 10 a.m. – 6 p.m.<br>Saturday: 10 a.m. – 12:30 p.m. (Montréal time)'),
 ('<h3>Téléphone</h3>', '<h3>Phone</h3>'), ('<h3>Courriel</h3>', '<h3>Email</h3>'), ('<h3>Emplacements</h3>', '<h3>Locations</h3>'), ('<h3>Réseaux sociaux</h3>', '<h3>Social media</h3>'),
 ('Montréal : 8405, boulevard Viau, H1R 2T6<br>Casablanca : 325 Emile Zola', 'Montréal: 8405, boulevard Viau, H1R 2T6<br>Casablanca: 325 Emile Zola'),
 ('value="Nouveau message depuis atlcanada.com"', 'value="New message from atlcanada.com (English)"'),
 ('https://www.atlcanada.com/?envoye=1#contact', 'https://www.atlcanada.com/en/?envoye=1#contact'),
 ('<label for="fname">Prénom</label>', '<label for="fname">First name</label>'), ('<label for="lname">Nom</label>', '<label for="lname">Last name</label>'),
 ('<label for="email">Courriel</label>', '<label for="email">Email</label>'), ('<label for="message">Votre message</label>', '<label for="message">Your message</label>'),
 ("J'ai lu la <a href=\"/confidentialite/\" target=\"_blank\">politique de confidentialité</a> et j'accepte que mes renseignements servent à répondre à ma demande.", 'I have read the <a href="/confidentialite/" target="_blank">privacy policy</a> (in French) and agree that my information may be used to answer my request.'),
 ('>Envoyer</button>', '>Send</button>'),
 ('Consultant réglementé en immigration canadienne (CRIC), permis', 'Regulated Canadian immigration consultant (RCIC), licence'), ('du Collège des consultants en immigration et en citoyenneté (CCIC).', 'with the College of Immigration and Citizenship Consultants (CICC).'),
 ('<h4>Nos services</h4>', '<h4>Our services</h4>'), ('<h4>Horaires</h4>', '<h4>Opening hours</h4>'), ('<h4>Suivez-nous</h4>', '<h4>Follow us</h4>'),
 ('<li>Lun au Ven : 10h00 – 18h00</li>', '<li>Mon to Fri: 10 a.m. – 6 p.m.</li>'), ('<li>Samedi : 10h00 – 12h30</li>', '<li>Saturday: 10 a.m. – 12:30 p.m.</li>'),
 ('Site conçu et hébergé indépendamment.', 'Site designed and hosted independently.'),
 ('aria-label="Appeler" title="Appeler"', 'aria-label="Call" title="Call"'),
 ('Bonjour%20ATL%20Canada%2C%20j%27aimerais%20avoir%20des%20informations%20sur%20mon%20projet%20d%27immigration%20au%20Canada.', 'Hello%20ATL%20Canada%2C%20I%27d%20like%20some%20information%20about%20my%20immigration%20project%20to%20Canada.'),
 ('Merci ! Votre message a bien été envoyé. Nous vous répondrons rapidement.', 'Thank you! Your message has been sent. We will reply shortly.'),
 ('Envoi en cours…', 'Sending…'), ('Envoi impossible pour le moment. Écrivez-nous directement à contact@atlcanada.com ou appelez le +1 514 295 6635.', 'Unable to send right now. Write to us directly at contact@atlcanada.com or call +1 514 295 6635.'),
 ('Highlight the targeted service when reached via a "Nous prenons en charge" link', 'Highlight the targeted service'),
]
# fr_en_typo.py lie les mots courts par des espaces insécables : on les retire avant de traduire (il les remet ensuite pour l'anglais)
body = body.replace('\xa0', ' ')
for a, b in R_:
    body = body.replace(a.replace('\xa0', ' '), b)
# FAQ du corps
for (qf, af), (qe, ae) in zip([
  ("Ai-je besoin d'un consultant en immigration ?", None), ("Combien de temps prend une demande de résidence permanente ?", None), ("Quelle est la différence entre un permis d'études et un permis de travail ?", None), ("Qu'est-ce que le CCIC ?", None), ("Travaillez-vous avec des clients hors du Canada et du Maroc ?", None)], FAQ):
    body = re.sub(r'(<summary>)' + re.escape(qf) + r'(</summary>\s*<p>).*?(</p>)', lambda m: m.group(1) + qe + m.group(2) + (ae.replace('R705645', '<a class="ccic-link" href="https://registre.college-ic.ca/Public-Register-FR/Licensee/Profile.aspx?ID=10629" target="_blank" rel="noopener">R705645</a>') if 'CICC' in qe else ae) + m.group(3), body, flags=re.S)
# FR-only menu (reconstruit)
NAV = ('<a class="nav-news" href="/en/news/"><span class="live-dot" aria-hidden="true"></span>News</a><a class="nav-calc" href="/en/express-entry-calculator/">Calculator</a><a class="nav-eval" href="/en/evaluate-my-case/">Assess</a><a class="nav-fees" href="/en/fees/">Fees</a>')
body = re.sub(r'<a class="nav-news".*?<a class="nav-fees"[^>]*>[^<]*</a>', lambda m: NAV, body, flags=re.S)
body = body.replace('<a href="#services">Nos services</a>', '<a href="#services">Our services</a>').replace('<a href="#pourquoi">Pourquoi le Canada</a>', '<a href="#pourquoi">Why Canada</a>')
body = body.replace('<a href="#cabinet">Notre cabinet</a>', '<a href="#cabinet">Our firm</a>').replace('<a href="#faq">Questions fréquentes</a>', '<a href="#faq">FAQ</a>')
body = body.replace('<a href="/maroc/">Depuis le Maroc</a>', '<a href="/en/about/">About</a>').replace('<a href="#contact">Contact</a>', '<a href="#contact">Contact</a>')
body = body.replace('<a class="btn btn-solid" href="#contact">Prendre rendez-vous</a>', '<a class="btn btn-solid" href="/en/book-consultation/">Book a consultation</a>')
# sélecteur de langue
body = re.sub(r'<span class="lang" style="color:#fff">.*?</a></span>', '<span class="lang" style="color:#fff"><a style="color:#fff;margin:0 10px" href="/" lang="fr" hreflang="fr"><span class="l-code">FR</span></a><a style="color:#fff;margin:0 14px" href="/ar/" lang="ar" hreflang="ar"><span class="l-code">العربية</span></a></span>', body, count=1, flags=re.S)
# liens FR -> EN
LINKS = {'/permis-etudes-canada-maroc/': '/en/study-permit/', '/permis-de-travail-canada/': '/en/work-permit/', '/residence-permanente-canada/': '/en/permanent-residence/',
  '/parrainage-familial-canada/': '/en/family-sponsorship/', '/visa-visiteur-super-visa-canada/': '/en/visitor-visa/', '/gens-affaires-immigration-canada/': '/en/business-immigration/',
  '/honoraires/': '/en/fees/', '/frais-officiels-immigration-canada/': '/en/official-fees/', '/budget-immigration-canada/': '/en/budget-calculator/', '/entree-express-canada/': '/en/express-entry/',
  '/entree-express-francophone-maroc/': '/en/express-entry-french/', '/documents-maroc-immigration-canada/': '/en/moroccan-documents/', '/immigration-quebec-canada/': '/en/immigrate-to-quebec/',
  '/candidats-provinces-canada/': '/en/provincial-nominee/', '/citoyennete-canadienne/': '/en/citizenship/', '/calculateur-entree-express/': '/en/express-entry-calculator/',
  '/evaluer-mon-dossier/': '/en/evaluate-my-case/', '/rendez-vous/': '/en/book-consultation/', '/deroulement-dossier-immigration/': '/en/case-process/', '/a-propos/': '/en/about/', '/actualites/': '/en/news/'}
for a, b in LINKS.items(): body = body.replace('href="%s"' % a, 'href="%s"' % b)
# pied de page : liste de liens EN (reprend la liste EN existante)
FOOT = [('/en/study-permit/', 'Study permit'), ('/en/work-permit/', 'Work permit'), ('/en/permanent-residence/', 'Permanent residence'), ('/en/family-sponsorship/', 'Family sponsorship'), ('/en/visitor-visa/', 'Visitor visa'),
        ('/en/business-immigration/', 'Business immigration'), ('/en/express-entry/', 'Express Entry'), ('/en/express-entry-french/', 'Express Entry (French)'), ('/en/provincial-nominee/', 'Provincial nominees'),
        ('/en/immigrate-to-quebec/', 'Immigrate to Quebec'), ('/en/citizenship/', 'Citizenship'), ('/en/moroccan-documents/', 'Moroccan documents'), ('/en/express-entry-calculator/', 'Express Entry points calculator'),
        ('/en/evaluate-my-case/', 'Assess my case'), ('/en/pending-applications/', 'Applications pending at IRCC'), ('/en/news/', 'News'), ('/en/book-consultation/', 'Book a consultation'), ('/en/case-process/', 'How a case works'),
        ('/en/fees/', 'Fees'), ('/en/official-fees/', 'Official fees'), ('/en/budget-calculator/', 'Budget calculator'), ('/en/about/', 'About'), ('/en/privacy/', 'Privacy'),
        ('/', 'Immigration au Canada (Français)'), ('/ar/', 'الهجرة إلى كندا (بالعربية)')]
li = ''.join(f'<li><a href="{h}"' + (' lang="ar" hreflang="ar"' if h == '/ar/' else ' lang="fr" hreflang="fr"' if h == '/' else '') + f'>{t}</a></li>\n          ' for h, t in FOOT)
body = re.sub(r'(<h4>Our services</h4>\s*<ul>\s*).*?(</ul>)', lambda m: m.group(1) + li + m.group(2), body, count=1, flags=re.S)
body = body.replace('src="assets/', 'src="/assets/')
body = body.replace('@@NEWS@@', NEWS)
body = body.replace('  <section class="hero">', STRIP + '\n  <section class="hero">', 1)

def update_in_place(path, news, strip):
    """Mise à jour normale : remplace seulement les blocs NEWS et LIVE de la page existante (comme build_news.py pour l'accueil français),
    sans regénérer le reste, pour ne jamais écraser les corrections faites à la main sur la page."""
    t = open(path, encoding='utf-8').read()
    t, a = re.subn(r'<!-- NEWS:START.*?<!-- NEWS:END -->\n', lambda m: news, t, count=1, flags=re.S)
    t, b = re.subn(r'<!-- LIVE:START.*?<!-- LIVE:END -->\n', lambda m: strip, t, count=1, flags=re.S)
    if not a:
        raise SystemExit(path + ' : bloc <!-- NEWS:START --> introuvable')
    if not b:
        t = t.replace('  <section class="hero">', strip + '\n  <section class="hero">', 1)
    open(path, 'w', encoding='utf-8').write(t)
    print(path[len(R):], 'mis à jour (actualités et tirages)')

if '--full' in sys.argv:
    open(R + 'en/index.html', 'w', encoding='utf-8').write(head + body)
    print('en/index.html', len(head + body), 'octets (page complète)')
else:
    update_in_place(R + 'en/index.html', NEWS, STRIP)
