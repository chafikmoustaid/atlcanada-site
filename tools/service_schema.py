#!/usr/bin/env python3
"""Ajoute un nœud schema.org « Service » (fournisseur ATL Canada, zone, type de service) au JSON-LD des pages de services
(FR + équivalents EN/AR via hreflang). Idempotent. Lancé par postprocess.sh."""
import re, json, glob, os, html
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
SITE = 'https://www.atlcanada.com'
SVC = {  # slug FR : (serviceType FR, serviceType EN)
 'permis-etudes-canada-maroc': ("Permis d'études", 'Study permit'),
 'permis-de-travail-canada': ('Permis de travail', 'Work permit'),
 'renouvellement-permis-travail-canada': ('Renouvellement de permis de travail', 'Work permit renewal'),
 'residence-permanente-canada': ('Résidence permanente', 'Permanent residence'),
 'entree-express-canada': ('Entrée express', 'Express Entry'),
 'entree-express-francophone-maroc': ('Entrée express francophone', 'Francophone Express Entry'),
 'candidats-provinces-canada': ('Programme des candidats des provinces', 'Provincial Nominee Program'),
 'immigration-quebec-canada': ("Immigration au Québec", 'Immigration to Québec'),
 'parrainage-familial-canada': ('Parrainage familial', 'Family sponsorship'),
 'visa-visiteur-super-visa-canada': ('Visa visiteur et super visa', 'Visitor visa and super visa'),
 'citoyennete-canadienne': ('Citoyenneté canadienne', 'Canadian citizenship'),
 'gens-affaires-immigration-canada': ("Immigration d'affaires", 'Business immigration'),
}
LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
HL = re.compile(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">')
def page_of(f): return '/' + os.path.relpath(f, R).replace('index.html', '')
files = {page_of(f): f for f in glob.glob(R + '**/index.html', recursive=True) if '/tools/' not in f}
n = 0
for slug, (fr, en) in SVC.items():
    base = files.get('/' + slug + '/')
    if not base: continue
    alts = {c: h.replace(SITE, '') for c, h in HL.findall(open(base, encoding='utf-8').read())}
    targets = {('fr', '/' + slug + '/')}
    for c, p in alts.items():
        if p in files and p != '/' + slug + '/': targets.add((c.split('-')[0], p))
    for lang, p in targets:
        f = files[p]; s = open(f, encoding='utf-8').read()
        m = LD.search(s)
        if not m: continue
        j = json.loads(m.group(2)); g = j.get('@graph', [j])
        sid = SITE + p + '#service'
        g = [x for x in g if x.get('@id') != sid]
        h1 = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
        name = html.unescape(re.sub(r'<[^>]+>', '', h1.group(1))).replace('\u00a0', ' ').strip() if h1 else (fr if lang == 'fr' else en)
        d = re.search(r'<meta name="description" content="(.*?)"', s)
        node = {'@type': 'Service', '@id': sid, 'name': name, 'serviceType': fr if lang == 'fr' else en,
                'description': html.unescape(d.group(1)) if d else name,
                'provider': {'@id': SITE + '/#organization'},
                'areaServed': {'@type': 'Place', 'name': {'fr': 'Monde entier', 'en': 'Worldwide', 'ar': 'جميع أنحاء العالم'}[lang]},
                'availableChannel': {'@type': 'ServiceChannel', 'serviceUrl': SITE + {'fr': '/rendez-vous/', 'en': '/en/book-consultation/', 'ar': '/ar/book-consultation/'}[lang]},
                'inLanguage': lang, 'url': SITE + p}
        g.append(node)
        if '@graph' in j: j['@graph'] = g
        new = m.group(1) + json.dumps(j, ensure_ascii=False) + m.group(3)
        t = s[:m.start()] + new + s[m.end():]
        if t != s: open(f, 'w', encoding='utf-8').write(t); n += 1
print('service_schema :', n, 'pages')
