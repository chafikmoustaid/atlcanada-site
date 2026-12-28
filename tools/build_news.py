#!/usr/bin/env python3
"""Génère la section Actualités (accueil + page /actualites/, en français seulement)
à partir de data/actualites.json, puis met à jour sitemap.xml et llms.txt.
Usage : python3 tools/build_news.py   (depuis la racine du dépôt)"""
import json, re, html, os
from datetime import date

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
SITE = 'https://www.atlcanada.com'
OG = SITE + '/assets/og-image.png?v=2'
# Règle : la dernière publication ajoutée est toujours la première en haut (à date égale, l'ordre d'ajout dans le JSON décide).
_raw = json.load(open(R + 'data/actualites.json', encoding='utf-8'))
# Espaces insécables en français : ni nombre coupé en deux (309 670), ni « : » ou « $ » en début de ligne.
for _x in _raw:
    for _k in ('title_fr', 'summary_fr', 'impact_fr'):
        _x[_k] = re.sub(r' (?=[:;?!»%$])|(?<=«) |(?<=\d) (?=\d{3}(?!\d))', '\u00a0', _x[_k])
items = [it for _, it in sorted(enumerate(_raw), key=lambda t: (t[1]['date'], t[0]), reverse=True)]
MOIS_FR = ['janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.']
MOIS_EN = ['Jan.', 'Feb.', 'Mar.', 'Apr.', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.']
MOIS_AR = ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر']
e = html.escape
# Traductions arabes (fichier séparé : id -> tag, title, summary, impact, links). Seules les entrées traduites figurent sur /ar/actualites/.
try:
    _ar = json.load(open(R + 'data/actualites_ar.json', encoding='utf-8'))
except FileNotFoundError:
    _ar = {}
def _dims(v, lang=None):
    """Choisit l'image de la langue (<nom>-en.png / <nom>-ar.png si elle existe) et lit ses vraies dimensions."""
    d = dict(v)
    src = d['src']
    if lang in ('en', 'ar') and src.lower().endswith('.png'):
        cand = src[:-4] + '-' + lang + '.png'
        if os.path.exists(R + cand.lstrip('/')):
            src = cand
    d['src'] = src
    try:
        from PIL import Image
        with Image.open(R + src.lstrip('/')) as im:
            d['width'], d['height'] = im.size
    except Exception:
        pass
    return d
for _x in items:
    _x['visuels'] = [_dims(v) for v in _x.get('visuels', [])]
def _vis(it, lang, vis):
    out = []
    for v, t in zip(it.get('visuels', []), vis or []):
        d = _dims(v, lang)
        d['alt_' + lang] = t['alt']; d['caption_' + lang] = t['caption']
        if t.get('heading'):
            d['heading_' + lang] = t['heading']; d['text_' + lang] = t['text']
        out.append(d)
    return out
AR_LINK = {'/dossiers-en-attente-ircc/': '/ar/pending-applications/', '/residence-permanente-canada/': '/ar/permanent-residence/', '/visa-visiteur-super-visa-canada/': '/ar/visitor-visa-super-visa/',
           '/immigration-quebec-canada/': '/ar/immigrate-to-quebec/', '/candidats-provinces-canada/': '/ar/provincial-nominee/', '/entree-express-canada/': '/ar/express-entry/',
           '/calculateur-entree-express/': '/ar/express-entry-calculator/', '/permis-de-travail-canada/': '/ar/work-permit/', '/parrainage-familial-canada/': '/ar/family-sponsorship/',
           '/permis-etudes-canada-maroc/': '/ar/study-permit-morocco/', '/citoyennete-canadienne/': '/ar/canadian-citizenship/'}
AR_LBL = {'/dossiers-en-attente-ircc/': 'الطلبات قيد الانتظار', '/residence-permanente-canada/': 'الإقامة الدائمة', '/visa-visiteur-super-visa-canada/': 'تأشيرة الزيارة', '/immigration-quebec-canada/': 'الهجرة إلى كيبيك', '/candidats-provinces-canada/': 'برامج المقاطعات',
          '/entree-express-canada/': 'الدخول السريع', '/calculateur-entree-express/': 'حاسبة النقاط', '/permis-de-travail-canada/': 'تصريح العمل', '/parrainage-familial-canada/': 'الكفالة العائلية',
          '/permis-etudes-canada-maroc/': 'تصريح الدراسة', '/citoyennete-canadienne/': 'المواطنة الكندية'}
items_ar = []
for _it in items:
    _t = _ar.get(_it['id'])
    if _t:
        _m = dict(_it); _m.update(tag_ar=_t['tag'], title_ar=_t['title'], summary_ar=_t['summary'], impact_ar=_t['impact'], links_ar=_t.get('links') or [], visuels=_vis(_it, 'ar', _t.get('vis')))
        items_ar.append(_m)
try:
    _en = json.load(open(R + 'data/actualites_en.json', encoding='utf-8'))
except FileNotFoundError:
    _en = {}
items_en = []
for _it in items:
    _t = _en.get(_it['id'])
    if _t:
        _m = dict(_it); _m.update(tag_en=_t['tag'], title_en=_t['title'], summary_en=_t['summary'], impact_en=_t['impact'], visuels=_vis(_it, 'en', _t.get('vis')))
        items_en.append(_m)
OFFICIAL = ('canada.ca', 'gc.ca', 'alberta.ca', 'gov.bc.ca', 'welcomebc.ca', 'quebec.ca', 'college-ic.ca', 'atlcanada.com', 'gnb.ca', 'saskatchewan.ca', 'ontario.ca', 'ourcommons.ca')

def fdate(iso, lang):
    d = date.fromisoformat(iso)
    if lang == 'ar':
        return f"{d.day} {MOIS_AR[d.month-1]} {d.year}"
    if lang == 'en':
        return f"{MOIS_EN[d.month-1]} {d.day}, {d.year}"
    return f"{'1er' if d.day == 1 else d.day} {MOIS_FR[d.month-1]} {d.year}"

# ---------- images allégées (WebP) et thèmes de filtre ----------
def thumb(src):
    """Vignette WebP de 800 px pour les listes (l'image complète reste sur la page de l'article)."""
    big = img_src(src); p = R + big.lstrip('/')
    if not big.startswith('/assets/actu/') or not os.path.exists(p): return big
    os.makedirs(R + 'assets/actu/m', exist_ok=True)
    n = 'assets/actu/m/' + os.path.splitext(os.path.basename(big))[0] + '.webp'
    if not os.path.exists(R + n) or os.path.getmtime(R + n) < os.path.getmtime(p):
        from PIL import Image
        im = Image.open(p); im = im.convert('RGB')
        if im.width > 800: im = im.resize((800, round(im.height * 800 / im.width)), Image.LANCZOS)
        im.save(R + n, 'WEBP', quality=78, method=6)
    return '/' + n if os.path.getsize(R + n) < os.path.getsize(p) else big

def img_src(src):
    """Retourne la version WebP d'une illustration PNG (créée si besoin), si elle est plus légère."""
    if not src.lower().endswith('.png') or not src.startswith('/assets/'):
        return src
    png, webp = R + src.lstrip('/'), R + src.lstrip('/')[:-4] + '.webp'
    try:
        if not os.path.exists(webp) or os.path.getmtime(webp) < os.path.getmtime(png):
            from PIL import Image
            Image.open(png).convert('RGBA' if 'A' in Image.open(png).mode else 'RGB').save(webp, 'WEBP', quality=82, method=6)
        if os.path.getsize(webp) < os.path.getsize(png):
            return src[:-4] + '.webp'
    except Exception:
        pass
    return src

import sys
sys.path.insert(0, R + 'tools')
from news_common import THEMES, themes_of, home_news, load_pages, news_url  # thèmes multiples + accueil sans les tirages (déjà dans le bandeau)

def slugify(t, n=9):
    import unicodedata
    t = unicodedata.normalize('NFKD', t.replace('œ', 'oe').replace("'", ' ').replace('’', ' ')).encode('ascii', 'ignore').decode().lower()
    return '-'.join(re.sub(r'(?<=\d)[ ,](?=\d{3})', '', t).replace('.', ' ').translate({ord(c): ' ' for c in ':;,!?()/%$«»"'}).split()[:n]).strip('-')
# Toute actualité ajoutée depuis le 22 déc. 2026 reçoit sa page si elle a assez de contenu (130 mots et plus) et existe dans les 3 langues.
# Les tirages courts restent seulement dans la page Actualités. L'adresse est enregistrée dans data/actualites_pages.json et ne change plus.
PAGES = load_pages(); _n0 = len(PAGES)
_en_ids, _ar_ids = {i['id']: i for i in items_en}, {i['id'] for i in items_ar}
for _it in items:
    if _it['id'] in PAGES or _it['date'] < '2026-12-22' or _it['id'] not in _en_ids or _it['id'] not in _ar_ids: continue
    if len((_it['summary_fr'] + ' ' + _it['impact_fr']).split()) < 130: continue
    _p = [slugify(_it['title_fr']), slugify(_en_ids[_it['id']]['title_en'])]
    for _k in (0, 1):
        if _p[_k] in {v[_k] for v in PAGES.values()}: _p[_k] += '-' + _it['date']
    PAGES[_it['id']] = _p
if len(PAGES) != _n0:
    open(R + 'data/actualites_pages.json', 'w', encoding='utf-8').write('{\n' + ',\n'.join(' ' + json.dumps(k) + ': ' + json.dumps(v) for k, v in PAGES.items()) + '\n}\n')

def card(it, lang):
    url = news_url(it['id'], lang)
    more = {'ar': 'اقرأ المزيد ←', 'en': 'Read more →'}.get(lang, 'Lire la suite →')
    th = ''
    if it.get('visuels'):
        v0 = it['visuels'][0]
        th = f'<a href="{url}" tabindex="-1" aria-hidden="true"><img class="news-thumb" src="{e(thumb(v0["src"]))}" alt="" width="{v0["width"]}" height="{v0["height"]}" loading="lazy" decoding="async"></a>'
    return (f'<article class="news-card reveal">{th}<p class="news-meta"><span class="news-tag">{e(it["tag_"+lang])}</span>'
            f'<time datetime="{it["date"]}">{fdate(it["date"], lang)}</time></p>'
            f'<h3>{e(it["title_"+lang])}</h3><p>{e(it["summary_"+lang])}</p>'
            f'<a class="more" href="{url}">{more}</a></article>')

# ---------------- accueil ----------------
idx = open(R + 'index.html', encoding='utf-8').read()
section = ('<!-- NEWS:START (généré par tools/build_news.py) -->\n'
  '  <section class="news-section" id="actualites">\n    <div class="wrap">\n'
  '      <div class="section-head reveal">\n        <p class="eyebrow">Actualités</p>\n'
  "        <h2>L'actualité de l'immigration au Canada</h2>\n"
  '        <p>Les nouvelles qui comptent pour les candidats, expliquées simplement.</p>\n      </div>\n'
  '      <div class="news-grid">\n        ' + '\n        '.join(card(i, 'fr') for i in home_news(items)) + '\n      </div>\n'
  '      <p class="news-all reveal"><a href="/actualites/">Toutes les actualités →</a></p>\n'
  '    </div>\n  </section>\n  <!-- NEWS:END -->\n')
if '<!-- NEWS:START' in idx:
    idx = re.sub(r'<!-- NEWS:START.*?<!-- NEWS:END -->\n', lambda m: section, idx, flags=re.S)
else:
    marker = '  <section class="cabinet" id="cabinet">'
    assert marker in idx
    idx = idx.replace(marker, section + '\n' + marker, 1)
if 'news.css' not in idx:
    idx = idx.replace('</head>', '<link rel="stylesheet" href="/assets/news.css">\n</head>', 1)
if 'href="/actualites/"' not in idx.split('<footer>')[1]:
    idx = idx.replace('<li><a href="/maroc/">Immigrer depuis le Maroc</a></li>', '<li><a href="/maroc/">Immigrer depuis le Maroc</a></li>\n          <li><a href="/actualites/">Actualités</a></li>', 1)
open(R + 'index.html', 'w', encoding='utf-8').write(idx)

# ---------------- pages d'archive ----------------
T = {
 'fr': dict(path='actualites/', lang='fr-CA', loc='fr_CA', dir='ltr',
   title="Actualités de l'immigration au Canada | ATL Canada",
   desc="Nouvelles de l'immigration au Canada expliquées simplement : Entrée express, résidence permanente, permis d'études et de travail. Sources vérifiables.",
   h1="L'actualité de l'immigration au Canada", lede="Les nouvelles qui comptent pour les candidats, expliquées simplement, avec leurs sources.",
   impact="Ce que cela signifie pour vous", src="Sources", home='Accueil', crumb='Actualités', cta='Prendre rendez-vous',
   note="Ces informations sont générales et ne constituent pas un avis juridique. Elles reposent sur les sources citées et peuvent changer : vérifiez toujours les règles en vigueur sur canada.ca. Pour une évaluation de votre situation, prenez rendez-vous.",
   nav=[('/', 'Accueil'), ('/maroc/', 'Depuis le Maroc')],alt='<a href="/ar/actualites/" lang="ar" hreflang="ar">العربية</a>',
   foot='Consultant réglementé en immigration canadienne (CRIC), permis R705645 du CCIC.'),
}

T['en'] = dict(path='en/news/', lang='en-CA', loc='en_CA', dir='ltr',
   title="Canadian immigration news explained simply | ATL Canada",
   desc="Canadian immigration news explained simply: Express Entry draws, permanent residence, study and work permits, fees and processing times. Official sources.",
   h1="Canadian immigration news", lede="The news that matters for applicants, explained simply, with their official sources.",
   impact="What this means for you: ", src="Sources", home='Home', crumb='News', cta='Book a consultation', fresh='Updated regularly',
   note="This information is general and is not legal advice. It rests on the cited sources and may change: always check the rules in force on canada.ca. For a personal assessment, book a consultation. No result is guaranteed.",
   nav=[('/en/', 'Home'), ('/en/fees/', 'Fees'), ('/en/express-entry-calculator/', 'Calculator')], alt='<a href="/actualites/" lang="fr" hreflang="fr-CA">Français</a> <a href="/ar/actualites/" lang="ar" hreflang="ar">العربية</a>',
   foot='Regulated Canadian immigration consultant (RCIC), CICC licence R705645.')

T['ar'] = dict(path='ar/actualites/', lang='ar-MA', loc='ar_MA', dir='rtl',
   title="أخبار الهجرة إلى كندا | ATL Canada",
   desc="مستجدات الهجرة إلى كندا مشروحة ببساطة: الدخول السريع، الإقامة الدائمة، برامج المقاطعات، تصاريح الدراسة والعمل. مع المصادر الرسمية.",
   h1="أخبار الهجرة إلى كندا", lede="أهم المستجدات للمرشحين، مشروحة ببساطة مع مصادرها الرسمية. تُنشر بالعربية مختارات من أخبارنا الأخيرة.",
   impact="ماذا يعني ذلك لك: ", src="المصادر", home='الرئيسية', crumb='الأخبار', cta='احجز موعدًا', fresh='تُحدَّث بانتظام',
   note="هذه معلومات عامة وليست استشارة قانونية. تستند إلى المصادر المذكورة وقد تتغير: تحقق دائمًا من القواعد السارية في canada.ca. ولتقييم ملفك الشخصي، اتصل بنا. النسخة الفرنسية هي المرجع الأكمل.",
   nav=[('/ar/', 'الرئيسية')], alt='<a href="/actualites/" lang="fr" hreflang="fr-CA">Français</a>',
   foot='مستشار هجرة كندية مرخَّص (CRIC)، رخصة CCIC رقم R705645.')

# liens vers la page de service concernée (ajoutés sous chaque actualité)
LIENS = [
 (('dossiers-non-finalises',), [('/dossiers-en-attente-ircc/', 'Graphique interactif des dossiers en attente'), ('/residence-permanente-canada/', 'Résidence permanente')]),
 (('visiteur', 'visa', 'super-visa'), [('/visa-visiteur-super-visa-canada/', 'Visa de visiteur')]),
 (('plan-niveaux', 'niveaux d', 'admissions'), [('/residence-permanente-canada/', 'Résidence permanente')]),
 (('peq', 'quebec', 'québec', 'csq', 'pstq'), [('/immigration-quebec-canada/', 'Immigrer au Québec')]),
 (('bc-pnp', 'pnp', 'candidats des provinces', 'colombie', 'provinc', 'ontario', 'alberta'), [('/candidats-provinces-canada/', 'Candidats des provinces')]),
 (('entree-express', 'entrée express', 'express'), [('/entree-express-canada/', 'Entrée express'), ('/calculateur-entree-express/', 'Calculateur de points')]),
 (('permis-de-travail', 'permis de travail', 'travail'), [('/permis-de-travail-canada/', 'Permis de travail')]),
 (('réfugi', 'refugi'), []),  # parrainage de réfugiés : pas de page de service correspondante
 (('parrainage',), [('/parrainage-familial-canada/', 'Parrainage familial')]),
 (('etudes', 'études', 'etudiant', 'étudiant'), [('/permis-etudes-canada-maroc/', "Permis d'études")]),
 (('citoyennet',), [('/citoyennete-canadienne/', 'Citoyenneté canadienne')]),
 (('residence-permanente', 'résidence permanente'), [('/residence-permanente-canada/', 'Résidence permanente')]),
]
def liens_for(it):
    hay = (it['id'] + ' ' + it['tag_fr'] + ' ' + it['title_fr']).lower()
    for keys, links in LIENS:
        if any(k in hay for k in keys): return links
    return []

def filters(lang, L=None):
    L = items if L is None else L
    th = THEMES.get(lang, THEMES['fr'])
    counts = {k: sum(1 for i in L if k == 'all' or k in themes_of(i)) for k, _ in th}
    chips = ''.join(f'<button type="button" class="news-chip" data-theme="{k}" aria-pressed="{"true" if k == "all" else "false"}">{e(lbl)} <span>{counts[k]}</span></button>' for k, lbl in th if counts[k])
    lab = {'ar': 'تصفية حسب الموضوع', 'en': 'Filter by topic'}.get(lang, 'Filtrer par thème')
    return f'<div class="news-filters" role="group" aria-label="{lab}" hidden>{chips}</div>'

EN_LINK = {'/dossiers-en-attente-ircc/': '/en/pending-applications/', '/residence-permanente-canada/': '/en/permanent-residence/', '/visa-visiteur-super-visa-canada/': '/en/visitor-visa/',
           '/immigration-quebec-canada/': '/en/immigrate-to-quebec/', '/candidats-provinces-canada/': '/en/provincial-nominee/', '/entree-express-canada/': '/en/express-entry/',
           '/calculateur-entree-express/': '/en/express-entry-calculator/', '/permis-de-travail-canada/': '/en/work-permit/', '/parrainage-familial-canada/': '/en/family-sponsorship/',
           '/permis-etudes-canada-maroc/': '/en/study-permit/', '/citoyennete-canadienne/': '/en/citizenship/'}
EN_LBL = {'/dossiers-en-attente-ircc/': 'Interactive chart of pending applications', '/residence-permanente-canada/': 'Permanent residence', '/visa-visiteur-super-visa-canada/': 'Visitor visa',
          '/immigration-quebec-canada/': 'Immigrate to Quebec', '/candidats-provinces-canada/': 'Provincial nominees', '/entree-express-canada/': 'Express Entry',
          '/calculateur-entree-express/': 'Points calculator', '/permis-de-travail-canada/': 'Work permit', '/parrainage-familial-canada/': 'Family sponsorship',
          '/permis-etudes-canada-maroc/': 'Study permit', '/citoyennete-canadienne/': 'Canadian citizenship'}

SRC_NAME = {'en': {'canada.ca': 'IRCC and Government of Canada (canada.ca)', 'gc.ca': 'Government of Canada (gc.ca)', 'alberta.ca': 'Government of Alberta (alberta.ca)', 'gov.bc.ca': 'Government of British Columbia (gov.bc.ca)',
                    'welcomebc.ca': 'WelcomeBC (welcomebc.ca)', 'quebec.ca': 'Government of Quebec (quebec.ca)', 'college-ic.ca': 'College of Immigration and Citizenship Consultants (college-ic.ca)', 'atlcanada.com': 'ATL Canada', 'gnb.ca': 'Government of New Brunswick (gnb.ca)', 'ontario.ca': 'Government of Ontario (ontario.ca)', 'ourcommons.ca': 'House of Commons of Canada (ourcommons.ca)'},
            'ar': {'canada.ca': 'IRCC وحكومة كندا (canada.ca)', 'gc.ca': 'حكومة كندا (gc.ca)', 'alberta.ca': 'حكومة ألبرتا (alberta.ca)', 'gov.bc.ca': 'حكومة كولومبيا البريطانية (gov.bc.ca)',
                   'welcomebc.ca': 'WelcomeBC (welcomebc.ca)', 'quebec.ca': 'حكومة كيبيك (quebec.ca)', 'college-ic.ca': 'كلية مستشاري الهجرة والمواطنة (college-ic.ca)', 'atlcanada.com': 'ATL Canada', 'gnb.ca': 'حكومة نيو برونزويك (gnb.ca)', 'ontario.ca': 'حكومة أونتاريو (ontario.ca)', 'ourcommons.ca': 'مجلس العموم الكندي (ourcommons.ca)'}}

# Appel à l'action sous chaque actualité : question, début du message WhatsApp, bouton WhatsApp, bouton évaluation, page d'évaluation
from urllib.parse import quote
WAI = re.search(r'class="fab-wa"[^>]*>(<svg.*?</svg>)', open(R + 'index.html', encoding='utf-8').read(), re.S).group(1).replace('<svg ', '<svg class="wa-ico" ', 1)
NCTA = {'fr': ('Cette nouvelle vous concerne ?', "Bonjour ATL Canada, j'ai une question sur cette actualité : ", 'En parler sur WhatsApp', 'Évaluer mon dossier', '/evaluer-mon-dossier/'),
        'en': ('Does this news affect you?', 'Hello ATL Canada, I have a question about this news: ', 'Ask us on WhatsApp', 'Assess my case', '/en/evaluate-my-case/'),
        'ar': ('هل يعنيك هذا الخبر؟', 'مرحبا ATL Canada، لدي سؤال حول هذا الخبر: ', 'اسألنا عبر واتساب', 'قيّم ملفك', '/ar/evaluate-my-case/')}
def news_cta(it, lang):
    q, msg, wa, ev, url = NCTA[lang]
    return (f'<div class="news-cta"><strong>{q}</strong><span class="nc-btns"><a class="nc-wa" href="https://wa.me/15142956635?text={quote(msg + it["title_"+lang])}" target="_blank" rel="noopener">{WAI}{wa}</a>'
            f'<a class="nc-ev" href="{url}">{ev}</a></span></div>')

def phrases(t):
    """Découpe un texte en phrases (sans couper après une abréviation courte)."""
    return [x for x in re.split(r'(?:(?<=[^\W\d_]{3}[.!?؟])|(?<=[\d)»%$][.!?؟]))\s+(?=[A-ZÀ-ÖØ-Þ«\u0600-\u06FF\d])', t) if x]
def article(it, p, lang, solo=False):
    _s = it['sources']
    _s = [x for x in _s if any(d in x['url'] for d in OFFICIAL)]
    if lang in ('ar', 'en'):
        _seen, _t2 = set(), []
        for x in _s:
            dom = next((d for d in OFFICIAL if d in x['url']), None)
            if dom in _seen: continue
            _seen.add(dom); _t2.append((x['url'], SRC_NAME[lang].get(dom, dom)))
        srcs = ' · '.join(f'<a href="{e(u)}" rel="noopener" target="_blank">{e(n)}</a>' for u, n in _t2)
    else:
        srcs = ' · '.join(f'<a href="{e(s["url"])}" rel="noopener" target="_blank">{e(s["name"])}</a>' for s in _s)
    go = ''
    _la = (it.get('links_ar') or [(AR_LINK[u], AR_LBL[u]) for u, _l in liens_for(it) if u in AR_LBL]) if lang == 'ar' else []
    if _la:
        go = '<p class="news-go">للمزيد : ' + ' · '.join(f'<a href="{u}">{e(l)}</a>' for u, l in _la) + '</p>'
    if lang == 'en' and liens_for(it):
        go = '<p class="news-go">Go further: ' + ' · '.join(f'<a href="{EN_LINK.get(u, u)}">{e(EN_LBL.get(u, l))}</a>' for u, l in liens_for(it)) + '</p>'
    if lang == 'fr' and liens_for(it):
        go = '<p class="news-go">Pour aller plus loin : ' + ' · '.join(f'<a href="{u}">{e(l)}</a>' for u, l in liens_for(it)) + '</p>'
    figs = ''.join((f'<h3>{e(v["heading_"+lang])}</h3><p>{e(v["text_"+lang])}</p>' if v.get('heading_'+lang) else '') + f'<figure class="news-figure"><img src="{e(img_src(v["src"]))}" decoding="async" alt="{e(v["alt_"+lang])}" width="{v["width"]}" height="{v["height"]}" loading="lazy">'
                   f'<figcaption>{e(v["caption_"+lang])}</figcaption></figure>' for v in it.get('visuels', []))
    ttl = e(it['title_' + lang])
    if it['id'] in PAGES:
        ttl = f'<a href="{news_url(it["id"], lang)}">{ttl}</a>'
    if solo:
        parts = phrases(it['summary_' + lang])
        body = ''.join(f'<p>{e(" ".join(parts[k:k + 2]))}</p>' for k in range(1, len(parts), 2))
        imp = it['impact_' + lang]; imp = imp[:1].upper() + imp[1:]
        return (f'{body}{figs}<h2>{e(p["impact"].strip().rstrip(":").strip())}</h2>' + ''.join(f'<p>{e(x)}</p>' for x in [' '.join(phrases(imp)[k:k + 2]) for k in range(0, len(phrases(imp)), 2)])
                + news_cta(it, lang) + go + (f'<p class="news-sources">{p["src"]}{"" if lang in ("en", "ar") else " "}: {srcs}</p>' if _s else ''))
    # Page Actualités : un résumé et un lien pour les nouvelles qui ont leur page ; les autres, courtes, se déplient sur place.
    top = (f'<article class="news-item" id="{it["id"]}" data-theme="{" ".join(themes_of(it))}"><p class="news-meta"><span class="news-tag">{e(it["tag_"+lang])}</span>'
           f'<time datetime="{it["date"]}">{fdate(it["date"], lang)}</time></p><h2>{ttl}</h2>')
    pr = phrases(it['summary_' + lang]); k, short = 1, pr[0]
    while k < len(pr) and len(short) + len(pr[k]) < 230: short += ' ' + pr[k]; k += 1
    if it['id'] in PAGES:
        v = it['visuels'][0] if it.get('visuels') else None
        img = f'<a class="ni-img" href="{news_url(it["id"], lang)}" tabindex="-1" aria-hidden="true"><img src="{e(thumb(v["src"]))}" alt="" width="{v["width"]}" height="{v["height"]}" loading="lazy" decoding="async"></a>' if v else ''
        return top.replace('class="news-item"', 'class="news-item ni-page"', 1) + f'<p>{e(short)}</p><p class="ni-more"><a href="{news_url(it["id"], lang)}">{LIST[lang][0]}</a></p>{img}</article>'
    rest = ' '.join(pr[k:]); imp = it['impact_' + lang]; imp = re.sub(r'^(?:Ce que cela signifie pour vous[ \u00a0]?: |What this means for you: |(?:ما معنى ذلك بالنسبة لك|ما يعنيه ذلك لكم|ماذا يعني ذلك لك)[ \u00a0]?: )', '', imp); imp = imp[:1].upper() + imp[1:]
    return (top + f'<p>{e(short)}</p><details class="ni-det"><summary>{LIST[lang][1]}</summary>' + (f'<p>{e(rest)}</p>' if rest else '') + figs
            + f'<div class="news-impact"><strong>{p["impact"]}</strong>{e(imp)}</div>{go}'
            + (f'<p class="news-sources">{p["src"]}{'' if lang in ('en', 'ar') else ' '}: {srcs}</p>' if _s else '') + '</details></article>')
LIST = {'fr': ('Lire la suite →', 'Voir le détail'), 'en': ('Read more →', 'See details'), 'ar': ('اقرأ المزيد ←', 'عرض التفاصيل')}
def list_cta(lang):
    q, msg, wa, ev, url = NCTA[lang]
    q = {'fr': 'Une de ces nouvelles vous concerne ?', 'en': 'Does one of these stories affect you?', 'ar': 'هل يعنيك أحد هذه الأخبار؟'}[lang]
    return (f'<div class="news-cta list-cta"><strong>{q}</strong><span class="nc-btns"><a class="nc-wa" href="https://wa.me/15142956635?text={quote(msg)}" target="_blank" rel="noopener">{WAI}{wa}</a><a class="nc-ev" href="{url}">{ev}</a></span></div>')

SHORT = json.load(open(R + 'data/actualites_titres.json', encoding='utf-8')) if os.path.exists(R + 'data/actualites_titres.json') else {}
SOLO = {'fr': ('À lire aussi', 'Toutes les actualités'), 'en': ('Read next', 'All news'), 'ar': ('اقرأ أيضًا', 'كل الأخبار')}
def solo_pages(page, p, lang, L):
    """Une page par actualité retenue (data/actualites_pages.json), à partir du gabarit de la page Actualités."""
    base = '/' + p['path']; arch = SITE + base; byid = {i['id']: i for i in L}
    for nid in PAGES:
        it = byid.get(nid)
        if not it: continue
        path = news_url(nid, lang); url = SITE + path; ti = it['title_' + lang]; parts = phrases(it['summary_' + lang])
        desc = it['summary_' + lang]
        if len(desc) > 158: desc = desc[:157].rsplit(' ', 1)[0].rstrip(' ,;:،0123456789$') + '…'
        # titre court pour Google (data/actualites_titres.json : [FR, EN, AR]) ; sinon le titre complet
        st = SHORT.get(nid, [None] * 3)[('fr', 'en', 'ar').index(lang)] or ti
        full = st + ' | ATL Canada' if len(st) <= 50 else st
        v = it['visuels'][0] if it.get('visuels') else None
        img = SITE + v['src'] if v else OG
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "NewsArticle", "@id": url + '#article', "headline": ti[:110], "description": desc, "datePublished": it['date'], "dateModified": it['date'], "inLanguage": p['lang'],
             "url": url, "mainEntityOfPage": url, "image": img, "articleSection": it['tag_' + lang], "isPartOf": {"@id": SITE + '/#website'},
             "author": {"@type": "Person", "@id": SITE + '/#chafik-moustaid', "name": "Chafik Moustaid", "url": SITE + {'en': '/en/about/', 'ar': '/ar/about/'}.get(lang, '/a-propos/')},
             "publisher": {"@type": "Organization", "@id": SITE + '/#organization', "name": "ATL Canada", "url": SITE + '/', "logo": {"@type": "ImageObject", "url": SITE + '/assets/logo.png'}},
             "citation": [s['url'] for s in it['sources'] if any(o in s['url'] for o in OFFICIAL)]},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": p['home'], "item": SITE + {'ar': '/ar/', 'en': '/en/'}.get(lang, '/')},
                {"@type": "ListItem", "position": 2, "name": p['crumb'], "item": arch}, {"@type": "ListItem", "position": 3, "name": ti, "item": url}]}]}
        th = set(themes_of(it))
        rel = sorted((i for i in L if i['id'] != nid and i['id'] in PAGES), key=lambda i: len(th & set(themes_of(i))), reverse=True)[:3]
        s = page
        s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
        s = s.replace(f'<title>{e(p["title"])}</title>', f'<title>{e(full)}</title>').replace(f'content="{e(p["title"])}"', f'content="{e(ti)}"').replace(f'content="{e(p["desc"])}"', f'content="{e(desc)}"')
        s = s.replace(f'<link rel="canonical" href="{arch}">', f'<link rel="canonical" href="{url}">').replace(f'<meta property="og:url" content="{arch}">', f'<meta property="og:url" content="{url}">')
        for l2, a2 in (('fr', '/actualites/'), ('ar', '/ar/actualites/'), ('en', '/en/news/')):
            s = re.sub(r'(<link rel="alternate" hreflang="[^"]+" href=")' + re.escape(SITE + a2) + '"', lambda m: m.group(1) + SITE + news_url(nid, l2) + '"', s)
            s = re.sub(r'(<a [^>]*?href=")' + re.escape(a2) + r'(" lang="(?:fr|en|ar)")', lambda m: m.group(1) + news_url(nid, l2) + m.group(2), s)
        s = s.replace('content="website"', 'content="article"', 1)
        if v: s = s.replace(f'content="{OG}"', f'content="{img}"').replace('og:image:width" content="1200"', f'og:image:width" content="{v["width"]}"').replace('og:image:height" content="630"', f'og:image:height" content="{v["height"]}"')
        main = (f'<main>\n<section class="pg-hero news-hero"><div class="wrap">\n  <p class="crumb"><a href="{ {"ar": "/ar/", "en": "/en/"}.get(lang, "/") }">{p["home"]}</a> › <a href="{base}">{p["crumb"]}</a></p>\n'
                f'  <p class="eyebrow">{e(it["tag_" + lang])} · <time datetime="{it["date"]}">{fdate(it["date"], lang)}</time></p>\n  <h1>{e(ti)}</h1>\n  <p class="lede">{e(parts[0])}</p>\n</div></section>\n'
                f'<section class="news-solo"><div class="wrap">\n<article class="solo">{article(it, p, lang, solo=True)}</article>\n<p class="news-disclaimer">{p["note"]}</p>\n</div></section>\n'
                f'<section class="news-section"><div class="wrap"><h2 class="solo-h">{SOLO[lang][0]}</h2><div class="news-grid">{"".join(card(i, lang).replace(" reveal", "") for i in rel)}</div>'
                f'<p class="news-all"><a href="{base}">{SOLO[lang][1]} {"←" if lang == "ar" else "→"}</a></p></div></section>\n</main>')
        s = re.sub(r'<main>.*?</main>', lambda m: main, s, flags=re.S).replace('<script src="/assets/news.js" defer></script>\n', '')
        os.makedirs(R + path.strip('/'), exist_ok=True)
        open(R + path.strip('/') + '/index.html', 'w', encoding='utf-8').write(s)

for lang, p in T.items():
    L = {'ar': items_ar, 'en': items_en}.get(lang, items)
    url = f'{SITE}/{p["path"]}'
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": url + '#webpage', "url": url, "name": p['title'], "description": p['desc'], "inLanguage": p['lang'],
         "isPartOf": {"@id": SITE + '/#website'}, "publisher": {"@id": SITE + '/#organization'}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": p['home'], "item": SITE + {'ar': '/ar/', 'en': '/en/'}.get(lang, '/')},
            {"@type": "ListItem", "position": 2, "name": p['crumb'], "item": url}]},
        {"@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": n + 1, "name": it['title_'+lang], "url": SITE + news_url(it["id"], lang)} for n, it in enumerate([x for x in L if x['id'] in PAGES])]}]}
    nav = ''.join(f'<a href="{h}">{t}</a>' for h, t in p['nav'])
    fonts = 'https://fonts.googleapis.com/css2?family=Lora:wght@400;500;600&family=Source+Sans+3:wght@400;500;600;700&family=Cairo:wght@400;600;700&display=swap'
    page = f'''<!doctype html>
<html lang="{p['lang']}" dir="{p['dir']}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p['title'])}</title>
<meta name="description" content="{e(p['desc'])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="fr-CA" href="{SITE}/actualites/">
<link rel="alternate" hreflang="ar" href="{SITE}/ar/actualites/">
<link rel="alternate" hreflang="en" href="{SITE}/en/news/">
<link rel="alternate" hreflang="x-default" href="{SITE}/actualites/">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<meta name="theme-color" content="#16233D">
<link rel="icon" type="image/png" href="/assets/logo.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="ATL Canada"><meta property="og:locale" content="{p['loc']}">
<meta property="og:title" content="{e(p['title'])}"><meta property="og:description" content="{e(p['desc'])}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{OG}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(p['title'])}"><meta name="twitter:description" content="{e(p['desc'])}"><meta name="twitter:image" content="{OG}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{fonts}" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
<link rel="stylesheet" href="/assets/news.css">
<style>.pg-hero{{position:relative;overflow:hidden;background:radial-gradient(900px 340px at 85% -10%,rgba(225,35,43,.28),transparent 60%),linear-gradient(160deg,#0E1A32,#1B2D52);color:#E7ECF5;padding:64px 0 58px;border-bottom:4px solid #E1232B}}.pg-hero h1{{font-family:'Lora',serif;font-weight:600;font-size:clamp(2.2rem,5vw,3.4rem);line-height:1.12;margin:0 0 16px;color:#fff}}.pg-hero .lede{{font-size:1.2rem;max-width:none;margin:0;color:#F1F4FA}}.pg-hero .eyebrow{{display:inline-flex;align-items:center;gap:10px;color:#fff;background:#E1232B;border-radius:999px;padding:6px 14px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;font-size:.8rem;margin:0 0 18px}}.pg-hero .eyebrow::before{{display:none}}.crumb{{font-size:.9rem;margin:0 0 18px;color:#AEB9CE}}.crumb a{{color:#fff}}</style>
</head>
<body>
<div class="topbar">
  <div class="wrap">
    <div class="topbar-left"><a href="/#adresses"><strong>Montréal</strong></a> <span class="sep">·</span> <a href="/maroc/#bureaux"><strong>Casablanca</strong></a></div>
    <div class="topbar-right">
    </div>
  </div>
</div>
<header class="site">
  <div class="nav-row">
    <a class="brand" href="{ {'ar': '/ar/', 'en': '/en/'}.get(lang, '/') }"><img src="/assets/logo-b-dark.svg" alt="ATL Canada, Immigration Consulting" width="286" height="68"></a>
    <nav class="primary" aria-label="Navigation">{nav}</nav>
    <div class="nav-actions"><span class="lang">{p['alt'].replace('<a ', '<a style="color:#fff;margin:0 14px" ')}</span><a class="btn btn-solid" href="{'/en/book-consultation/' if lang == 'en' else '/#contact'}">{p['cta']}</a></div>
  </div>
</header>
<main>
<section class="pg-hero"><div class="wrap">
  <p class="crumb"><a href="{ {'ar': '/ar/', 'en': '/en/'}.get(lang, '/') }">{p['home']}</a> › {p['crumb']}</p>
  <p class="eyebrow"><span class="live-dot" aria-hidden="true"></span>{p.get("fresh", "Mis à jour régulièrement")}</p>
  <h1>{p['h1']}</h1>
  <p class="lede">{p['lede']}</p>
</div></section>
<section class="news-page"><div class="wrap">
{filters(lang, L)}
<div id="news-list">
{chr(10).join(article(i, p, lang) for i in L)}
</div>
<p class="news-more-wrap" hidden><button type="button" class="news-more-btn" id="news-more"></button></p>
{list_cta(lang)}
<p class="news-disclaimer">{p['note']}</p>
</div></section>
</main>
<footer><div class="wrap"><div class="footer-bottom"><span>© 2026 ATL Canada</span><span>{p['foot']}</span></div></div></footer>
<script src="/assets/news.js" defer></script>
</body></html>'''
    os.makedirs(R + p['path'], exist_ok=True)
    open(R + p['path'] + 'index.html', 'w', encoding='utf-8').write(page)
    solo_pages(page, p, lang, L)

# ---------------- sitemap + llms.txt ----------------
last = items[0]['date']
urls = [('/', '1.0', last), ('/maroc/', '0.9', '2026-10-09'), ('/ar/', '0.9', '2026-10-09'),
        ('/actualites/', '0.8', last), ('/en/news/', '0.8', last), ('/en/express-entry-calculator/', '0.8', '2026-12-09'), ('/en/pending-applications/', '0.7', '2026-12-09'),
        ('/permis-etudes-canada-maroc/', '0.8', '2026-10-26'), ('/entree-express-francophone-maroc/', '0.8', '2026-10-26'),
        ('/documents-maroc-immigration-canada/', '0.8', '2026-10-26'),
        ('/visa-visiteur-super-visa-canada/', '0.8', '2026-11-05'),
        ('/parrainage-familial-canada/', '0.8', '2026-11-05'),
        ('/permis-de-travail-canada/', '0.8', '2026-11-05'),
        ('/renouvellement-permis-travail-canada/', '0.8', '2026-12-22'), ('/en/work-permit-renewal/', '0.8', '2026-12-22'), ('/ar/work-permit-renewal/', '0.8', '2026-12-22'),
        *[(u, '0.9', json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'tirages.json'), encoding='utf-8'))['verifie']) for u in ('/tirages-entree-express/', '/en/express-entry-draws/', '/ar/express-entry-draws/')], ('/csq-certificat-selection-quebec/', '0.8', '2026-12-28'), ('/en/csq-quebec-selection-certificate/', '0.8', '2026-12-28'), ('/ar/csq-quebec-selection-certificate/', '0.7', '2026-12-28'), ('/frais-residence-permanente-canada/', '0.9', '2026-12-28'), ('/en/permanent-residence-fees/', '0.9', '2026-12-28'), ('/ar/permanent-residence-fees/', '0.8', '2026-12-28'), ('/consultant-immigration-casablanca/', '0.9', '2026-12-28'), ('/en/immigration-consultant-casablanca/', '0.7', '2026-12-28'), ('/ar/immigration-consultant-casablanca/', '0.9', '2026-12-28'), ('/loterie-immigration-canada/', '0.8', '2026-12-28'), ('/en/canada-visa-lottery/', '0.8', '2026-12-28'), ('/ar/canada-visa-lottery/', '0.8', '2026-12-28'), ('/etudier-au-canada-depuis-le-maroc/', '0.9', '2026-12-28'), ('/en/study-in-canada-from-morocco/', '0.9', '2026-12-28'), ('/ar/study-in-canada-from-morocco/', '0.9', '2026-12-28'), ('/en/immigrate-from-morocco/', '0.9', '2026-12-25'), ('/ar/immigrate-from-morocco/', '0.9', '2026-12-25'), ('/immigrer-canada-tunisie/', '0.8', '2026-12-24'), ('/immigrer-canada-senegal/', '0.8', '2026-12-24'), ('/en/immigrate-from-tunisia/', '0.8', '2026-12-24'), ('/en/immigrate-from-senegal/', '0.8', '2026-12-24'), ('/ar/immigrate-from-tunisia/', '0.8', '2026-12-24'), ('/ar/immigrate-from-senegal/', '0.8', '2026-12-24'),
        ('/immigration-quebec-canada/', '0.8', '2026-11-05'),
        ('/ar/visitor-visa-super-visa/', '0.8', '2026-11-05'), ('/ar/family-sponsorship/', '0.8', '2026-11-05'),
        ('/ar/work-permit/', '0.8', '2026-11-05'), ('/ar/immigrate-to-quebec/', '0.8', '2026-11-05'),
        ('/residence-permanente-canada/', '0.8', '2026-11-05'),
        ('/entree-express-canada/', '0.8', '2026-11-05'),
        ('/calculateur-entree-express/', '0.8', '2026-11-06'), ('/ar/actualites/', '0.8', last), ('/rendez-vous/', '0.8', '2026-11-23'), ('/ar/book-consultation/', '0.8', '2026-11-23'), ('/deroulement-dossier-immigration/', '0.7', '2026-11-23'), ('/ar/case-process/', '0.7', '2026-11-23'), ('/honoraires/', '0.8', '2026-11-24'), ('/budget-immigration-canada/', '0.7', '2026-11-24'), ('/ar/budget-calculator/', '0.7', '2026-11-24'), ('/cout-permis-etudes-canada/', '0.7', '2026-11-24'), ('/cout-visa-visiteur-canada/', '0.7', '2026-11-24'), ('/documents-a-preparer-immigration-canada/', '0.7', '2026-11-24'), ('/demande-refusee-immigration-canada/', '0.7', '2026-11-24'), ('/ce-qui-change-immigration-canada/', '0.7', '2026-11-24'), ('/ar/study-permit-cost/', '0.7', '2026-11-24'), ('/ar/visitor-visa-cost/', '0.7', '2026-11-24'), ('/ar/documents-checklist/', '0.7', '2026-11-24'), ('/ar/refused-application/', '0.7', '2026-11-24'), ('/ar/whats-changing/', '0.7', '2026-11-24'), ('/en/', '0.7', '2026-11-24'), ('/en/fees/', '0.7', '2026-11-24'), ('/en/official-fees/', '0.7', '2026-11-24'), ('/en/budget-calculator/', '0.7', '2026-11-24'), ('/en/book-consultation/', '0.7', '2026-11-24'), ('/en/case-process/', '0.7', '2026-11-24'), ('/en/about/', '0.7', '2026-11-24'), ('/en/study-permit/', '0.8', '2026-11-24'), ('/en/work-permit/', '0.8', '2026-11-24'), ('/en/express-entry/', '0.8', '2026-11-24'), ('/en/business-immigration/', '0.8', '2026-11-24'), ('/en/citizenship/', '0.8', '2026-11-24'), ('/en/express-entry-french/', '0.8', '2026-11-24'), ('/en/family-sponsorship/', '0.8', '2026-11-24'), ('/en/immigrate-to-quebec/', '0.8', '2026-11-24'), ('/en/moroccan-documents/', '0.8', '2026-11-24'), ('/en/permanent-residence/', '0.8', '2026-11-24'), ('/en/provincial-nominee/', '0.8', '2026-11-24'), ('/en/visitor-visa/', '0.8', '2026-11-24'),   ('/a-propos/', '0.7', '2026-11-24'), ('/ar/about/', '0.7', '2026-11-24'), ('/ar/fees/', '0.8', '2026-11-24'), ('/frais-officiels-immigration-canada/', '0.8', '2026-11-24'), ('/ar/official-fees/', '0.8', '2026-11-24'),
        ('/en/study-permit-cost/', '0.7', '2026-11-24'), ('/en/visitor-visa-cost/', '0.7', '2026-11-24'), ('/en/documents-checklist/', '0.7', '2026-11-24'), ('/en/refused-application/', '0.7', '2026-11-24'), ('/en/whats-changing/', '0.7', '2026-11-24'), ('/en/evaluate-my-case/', '0.7', '2026-11-24'), 
        ('/evaluer-mon-dossier/', '0.8', '2026-11-23'), ('/ar/evaluate-my-case/', '0.8', '2026-11-23'),
        ('/dossiers-en-attente-ircc/', '0.7', '2026-12-28'), ('/ar/pending-applications/', '0.7', '2026-12-28'), ('/consultant-immigration-canada/', '0.9', '2026-12-28'), ('/questions-immigration-canada/', '0.9', '2026-12-28'), ('/en/canada-immigration-questions/', '0.9', '2026-12-28'), ('/ar/canada-immigration-questions/', '0.9', '2026-12-28'), ('/en/canadian-immigration-consultant/', '0.9', '2026-12-28'), ('/ar/immigration-consultant-canada/', '0.9', '2026-12-28'),
        ('/candidats-provinces-canada/', '0.8', '2026-11-05'),
        ('/citoyennete-canadienne/', '0.8', '2026-11-05'),
        ('/ar/permanent-residence/', '0.8', '2026-11-05'),
        ('/ar/express-entry/', '0.8', '2026-11-05'),
        ('/ar/express-entry-calculator/', '0.8', '2026-11-06'),
        ('/ar/provincial-nominee/', '0.8', '2026-11-05'),
        ('/ar/canadian-citizenship/', '0.8', '2026-11-05'),
        ('/gens-affaires-immigration-canada/', '0.8', '2026-11-05'), ('/ar/business-immigration/', '0.8', '2026-11-05'),
        ('/confidentialite/', '0.3', '2026-11-05'), ('/en/privacy/', '0.3', '2026-12-14'), ('/ar/privacy/', '0.3', '2026-12-14'),
        ('/ar/study-permit-morocco/', '0.8', '2026-10-26'), ('/ar/express-entry-french/', '0.8', '2026-10-26'),
        ('/ar/moroccan-documents/', '0.8', '2026-10-26') ]
_d = {i['id']: i['date'] for i in items}
urls += [(news_url(k, l), '0.6', _d[k]) for k in PAGES if k in _d for l in ('fr', 'en', 'ar')]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u, pr, lm in urls:
    sm += f'  <url>\n    <loc>{SITE}{u}</loc>\n    <lastmod>{lm}</lastmod>\n    <priority>{pr}</priority>\n  </url>\n'
open(R + 'sitemap.xml', 'w').write(sm + '</urlset>\n')
ll = open(R + 'llms.txt', encoding='utf-8').read()
if '/ar/study-permit-morocco/' not in ll:
    ll = ll.replace('\n## Liens', f"- [تصريح الدراسة في كندا من المغرب (العربية)]({SITE}/ar/study-permit-morocco/): المراحل ورسالة التصديق والموارد المالية والبيانات البيومترية\n- [الدخول السريع للناطقين بالفرنسية (العربية)]({SITE}/ar/express-entry-french/): النقاط الإضافية للفرنسية والبرامج والإعداد\n- [الوثائق المغربية (العربية)]({SITE}/ar/moroccan-documents/): شهادة الشرطة (البطاقة الأنتروبومترية) والبيانات البيومترية\n\n## Liens", 1)
    open(R + 'llms.txt', 'w', encoding='utf-8').write(ll)
if '/permis-etudes-canada-maroc/' not in ll:
    ll = ll.replace('\n## Liens', f"- [Permis d'études depuis le Maroc]({SITE}/permis-etudes-canada-maroc/): étapes, lettre d'attestation, preuves de fonds, biométrie\n- [Entrée express pour francophones]({SITE}/entree-express-francophone-maroc/): points pour le français, programmes, préparation\n- [Documents marocains]({SITE}/documents-maroc-immigration-canada/): certificat de police (fiche anthropométrique), biométrie VFS\n\n## Liens", 1)
    open(R + 'llms.txt', 'w', encoding='utf-8').write(ll)
if '/visa-visiteur-super-visa-canada/' not in ll:
    ll = ll.replace('\n## Liens', f"- [Visa de visiteur et super visa depuis le Maroc]({SITE}/visa-visiteur-super-visa-canada/): conditions officielles, revenu de l'hôte, assurance, examen médical\n\n## Liens", 1)
    open(R + 'llms.txt', 'w', encoding='utf-8').write(ll)
if '/parrainage-familial-canada/' not in ll:
    ll = ll.replace('\n## Liens', f"- [Parrainage familial au Canada]({SITE}/parrainage-familial-canada/): qui peut être parrainé, relation authentique, déclaration de la famille\n- [Permis de travail pour le Canada]({SITE}/permis-de-travail-canada/): permis lié à un employeur, EIMT, permis ouvert\n- [Immigrer au Québec]({SITE}/immigration-quebec-canada/): sélection par le Québec, CSQ, PSTQ, état du PEQ\n\n## Liens", 1)
    open(R + 'llms.txt', 'w', encoding='utf-8').write(ll)
if '/immigration-quebec-canada/' not in ll:
    ll = ll.replace('\n## Liens', f"- [Immigrer au Québec]({SITE}/immigration-quebec-canada/): sélection par le Québec, CSQ, PSTQ, état du PEQ\n\n## Liens", 1)
    open(R + 'llms.txt', 'w', encoding='utf-8').write(ll)
if '/residence-permanente-canada/' not in ll:
    ll = ll.replace('\n## Liens', f"- [Résidence permanente : les voies possibles]({SITE}/residence-permanente-canada/): Entrée express, provinces, Québec, famille, Atlantique\n- [Calculateur de points Entrée express]({SITE}/calculateur-entree-express/): estimation du score selon la grille IRCC du 3 novembre 2026\n- [Évaluer mon dossier]({SITE}/evaluer-mon-dossier/): questionnaire de 5 questions qui oriente vers la voie d'immigration à regarder en premier\n- [Entrée express : programmes, points, changements 2026]({SITE}/entree-express-canada/): conditions, SCG, changements du 3 novembre 2026\n- [Candidats des provinces]({SITE}/candidats-provinces-canada/): deux processus, étapes\n- [Citoyenneté canadienne]({SITE}/citoyennete-canadienne/): conditions pour les adultes\n\n## Liens", 1)
    open(R + 'llms.txt', 'w', encoding='utf-8').write(ll)
if '/gens-affaires-immigration-canada/' not in ll:
    ll = ll.replace('\n## Liens', f"- [Immigration des gens d'affaires]({SITE}/gens-affaires-immigration-canada/): état des programmes fédéraux et du Québec, autres voies\n\n## Liens", 1)
    open(R + 'llms.txt', 'w', encoding='utf-8').write(ll)
if '/actualites/' not in ll:
    ll = ll.replace('\n## Liens', f"- [Actualités de l'immigration (français)]({SITE}/actualites/): nouvelles expliquées, avec sources\n\n## Liens", 1)
    open(R + 'llms.txt', 'w', encoding='utf-8').write(ll)
if '/evaluer-mon-dossier/' not in ll:
    ll = ll.replace('\n## Liens', f"- [Évaluer mon dossier]({SITE}/evaluer-mon-dossier/): questionnaire de 5 questions qui oriente vers la voie d'immigration à regarder en premier\n\n## Liens", 1)
    open(R + 'llms.txt', 'w', encoding='utf-8').write(ll)
if '/ar/actualites/' not in ll:
    ll = ll.replace('\n## Liens', f"- [أخبار الهجرة إلى كندا (بالعربية)]({SITE}/ar/actualites/): مختارات من أحدث الأخبار مشروحة ببساطة\n\n## Liens", 1)
    open(R + 'llms.txt', 'w', encoding='utf-8').write(ll)
if '/rendez-vous/' not in ll:
    ll = ll.replace('\n## Liens', f"- [Prendre rendez-vous]({SITE}/rendez-vous/): demande de consultation (appel, WhatsApp, Teams ou bureau)\n\n## Liens", 1)
    open(R + 'llms.txt', 'w', encoding='utf-8').write(ll)
if '/honoraires/' not in ll:
    ll = ll.replace('\n## Liens', f"- [Honoraires]({SITE}/honoraires/): prix de départ des services, devis final après consultation\n- [Frais officiels]({SITE}/frais-officiels-immigration-canada/): frais du gouvernement canadien en vigueur\n\n## Liens", 1)
    open(R + 'llms.txt', 'w', encoding='utf-8').write(ll)
if '/cout-permis-etudes-canada/' not in ll:
    ll = ll.replace('\n## Liens', f"- [Coût d'un permis d'études]({SITE}/cout-permis-etudes-canada/): frais du gouvernement et honoraires\n- [Coût d'un visa de visiteur]({SITE}/cout-visa-visiteur-canada/): frais du gouvernement et honoraires\n- [Documents à préparer]({SITE}/documents-a-preparer-immigration-canada/): liste à cocher indicative\n- [Demande refusée]({SITE}/demande-refusee-immigration-canada/): premières étapes après un refus\n- [Ce qui change]({SITE}/ce-qui-change-immigration-canada/): frais et règles\n\n## Liens", 1)
    open(R + 'llms.txt', 'w', encoding='utf-8').write(ll)
if '/en/fees/' not in ll:
    ll = ll.replace('\n## Liens', f"- [English: home]({SITE}/en/): immigration consultant in Montréal and Casablanca\n- [English: fees]({SITE}/en/fees/): starting fees and official government fees\n- [English: budget calculator]({SITE}/en/budget-calculator/): estimate of fees and government costs\n- [English: study permit]({SITE}/en/study-permit/)\n- [English: work permit]({SITE}/en/work-permit/)\n- [English: Express Entry]({SITE}/en/express-entry/)\n- [English: book a consultation]({SITE}/en/book-consultation/)\n\n## Liens", 1)
    open(R + 'llms.txt', 'w', encoding='utf-8').write(ll)
if '/en/study-permit/' not in ll:
    ll = ll.replace('\n## Liens', f"- [English: study permit]({SITE}/en/study-permit/)\n- [English: work permit]({SITE}/en/work-permit/)\n- [English: Express Entry]({SITE}/en/express-entry/)\n\n## Liens", 1)
    open(R + 'llms.txt', 'w', encoding='utf-8').write(ll)
if '/en/family-sponsorship/' not in ll:
    ll = ll.replace('\n## Liens', f"- [English: business immigration]({SITE}/en/business-immigration/)\n- [English: citizenship]({SITE}/en/citizenship/)\n- [English: express entry french]({SITE}/en/express-entry-french/)\n- [English: family sponsorship]({SITE}/en/family-sponsorship/)\n- [English: immigrate to quebec]({SITE}/en/immigrate-to-quebec/)\n- [English: moroccan documents]({SITE}/en/moroccan-documents/)\n- [English: permanent residence]({SITE}/en/permanent-residence/)\n- [English: provincial nominee]({SITE}/en/provincial-nominee/)\n- [English: visitor visa]({SITE}/en/visitor-visa/)\n\n## Liens", 1)

if '/en/study-permit-cost/' not in ll:
    ll = ll.replace('\n## Liens', "- [English: study permit cost]({S}/en/study-permit-cost/)\n- [English: visitor visa cost]({S}/en/visitor-visa-cost/)\n- [English: documents checklist]({S}/en/documents-checklist/)\n- [English: refused application]({S}/en/refused-application/)\n- [English: what is changing]({S}/en/whats-changing/)\n- [English: assess my case]({S}/en/evaluate-my-case/)\n\n## Liens".replace('{S}', SITE), 1)
    open(R + 'llms.txt', 'w', encoding='utf-8').write(ll)
if '/budget-immigration-canada/' not in ll:
    ll = ll.replace('\n## Liens', f"- [Calculateur de budget]({SITE}/budget-immigration-canada/): estimation des honoraires et des frais du gouvernement\n- [À propos]({SITE}/a-propos/): consultant réglementé, bureaux de Montréal et Casablanca\n\n## Liens", 1)
    open(R + 'llms.txt', 'w', encoding='utf-8').write(ll)
if '/deroulement-dossier-immigration/' not in ll:
    ll = ll.replace('\n## Liens', f"- [Déroulement d'un dossier]({SITE}/deroulement-dossier-immigration/): étapes de l'accompagnement et ce qu'un consultant ne peut pas promettre\n\n## Liens", 1)
    open(R + 'llms.txt', 'w', encoding='utf-8').write(ll)
_f = {i['id']: i['title_fr'] for i in items}
_blk = '## Actualités expliquées\n\n' + ''.join(f'- [{_f[k]}]({SITE}{news_url(k, "fr")}) ({_d[k]}) · [English]({SITE}{news_url(k, "en")}) · [العربية]({SITE}{news_url(k, "ar")})\n' for k in sorted((k for k in PAGES if k in _d), key=lambda k: _d[k], reverse=True)) + '\n'
ll = re.sub(r'## Actualités expliquées\n.*?(?=## Liens)', '', ll, flags=re.S).replace('## Liens', _blk + '## Liens', 1)
open(R + 'llms.txt', 'w', encoding='utf-8').write(ll)
print('ok', len(items), 'actualités,', len(PAGES), 'pages individuelles')

# post-traitement automatique (design, contacts, confidentialité) : évite qu'une régénération n'écrase les ajouts
import subprocess
subprocess.run(['python3', R + 'tools/build_home_en.py'], check=False)
subprocess.run(['python3', R + 'tools/build_home_ar.py'], check=False)
subprocess.run(['sh', R + 'tools/postprocess.sh'], check=False)
