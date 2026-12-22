#!/usr/bin/env python3
"""Génère llms-full.txt : le texte intégral des pages (FR, EN, AR) en Markdown simple, pour les moteurs de réponse IA.
Les actualités (nombreuses, datées) ne sont pas incluses : seulement leur index. Idempotent. Lancé par postprocess.sh."""
import re, glob, os, html, json
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
SITE = 'https://www.atlcanada.com'
def md(frag):
    frag = re.sub(r'<(script|style|svg|nav|form|button)\b.*?</\1>', '', frag, flags=re.S)
    frag = re.sub(r'<(?:div|section)[^>]*class="[^"]*(?:fab-contact|contact-band|related|cb-b)[^"]*".*?</(?:div|section)>', '', frag, flags=re.S)
    for i in range(1, 5): frag = re.sub(r'<h%d[^>]*>(.*?)</h%d>' % (i, i), lambda m, i=i: '\n\n' + '#' * (i + 1) + ' ' + m.group(1) + '\n\n', frag, flags=re.S)
    frag = re.sub(r'<summary[^>]*>(.*?)</summary>', r'\n\n### \1\n\n', frag, flags=re.S)
    frag = re.sub(r'<li[^>]*>', '\n- ', frag); frag = re.sub(r'<br\s*/?>', '\n', frag)
    frag = re.sub(r'</(p|div|section|ul|ol|tr|details|table)>', '\n\n', frag)
    frag = re.sub(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', lambda m: '[%s](%s)' % (re.sub(r'<[^>]+>', '', m.group(2)).strip(), (SITE + m.group(1)) if m.group(1).startswith('/') else m.group(1)) if re.sub(r'<[^>]+>', '', m.group(2)).strip() else '', frag, flags=re.S)
    frag = re.sub(r'<[^>]+>', ' ', frag)
    frag = html.unescape(frag).replace('\u00a0', ' ')
    frag = re.sub(r'[ \t]+', ' ', frag); frag = re.sub(r' *\n *', '\n', frag); frag = re.sub(r'\n{3,}', '\n\n', frag)
    return frag.strip()
def page_url(f): return SITE + '/' + os.path.relpath(f, R).replace('index.html', '')
groups = {'fr': [], 'en': [], 'ar': []}
for f in sorted(glob.glob(R + '**/index.html', recursive=True)):
    rel = os.path.relpath(f, R)
    if rel.startswith(('tools/', 'social/')) or rel in ('index.html', 'en/index.html', 'ar/index.html') and False: continue
    if rel in ('actualites/index.html', 'en/news/index.html', 'ar/actualites/index.html') or ('/actualites/' in '/' + rel and rel.count('/') > 1) or rel.startswith('en/news/'): continue
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<main[^>]*>(.*?)</main>', s, re.S)
    if not m: continue
    t = re.search(r'<title>(.*?)</title>', s, re.S); title = html.unescape(t.group(1)).strip() if t else rel
    lang = 'ar' if rel.startswith('ar/') else 'en' if rel.startswith('en/') else 'fr'
    body = md(m.group(1))
    if len(body) < 200: continue
    groups[lang].append('# %s\nURL : %s\n\n%s\n' % (title, page_url(f), body))
head = ('# ATL Canada : contenu intégral du site\n\n> Cabinet de consultation en immigration canadienne basé à Montréal, au service de clients du monde entier, dirigé par Chafik Moustaid, '
        'consultant réglementé en immigration canadienne (CRIC/RCIC), permis CCIC R705645. Texte des pages du site atlcanada.com en français, anglais et arabe. '
        'Les actualités (archive datée) sont listées sur %s/actualites/. Index court : %s/llms.txt. Les décisions d\'immigration relèvent d\'IRCC et des autorités du Québec ; aucun résultat n\'est garanti.\n\n' % (SITE, SITE))
out = head
for lang, label in (('fr', 'Français'), ('en', 'English'), ('ar', 'العربية')):
    out += '\n\n---\n\n## %s\n\n' % label + '\n\n---\n\n'.join(groups[lang])
open(R + 'llms-full.txt', 'w', encoding='utf-8').write(out)
print('llms-full.txt :', len(out) // 1024, 'Ko,', sum(len(v) for v in groups.values()), 'pages')
