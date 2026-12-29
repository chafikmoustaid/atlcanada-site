#!/usr/bin/env python3
"""Typographie arabe : lie chaque mot arabe très court (و، أو، في، إلى، من، على، عن، مع، ما، لا…) au mot suivant par une espace insécable,
pour qu'aucune ligne ne se termine sur un petit mot ("… تأشيرة أو / إلى إذن …"). Texte seulement (pas les balises, scripts, styles). Idempotent. Lancé par postprocess.sh."""
import re, glob, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
NB = ' '
SHORT = re.compile(r'(?<![؀-ۿݐ-ݿ])([؀-ۿ]{1,3}) (?=[؀-ۿ0-9A-Za-z(«"“]|$)')
SHORT2 = re.compile(r'(?<![\w])(و[A-Za-z0-9][^\s<>]*|[\u0600-\u06FF]{1,3}[؟?!:،]) (?=[\u0600-\u06FF0-9A-Za-z(«"“]|$)')
NUM = re.compile(r'(?<=\d)[ \u202f](?=\d{3}(?!\d))')
SKIP = re.compile(r'(<script.*?</script>|<style.*?</style>|<svg.*?</svg>|<!--.*?-->)', re.S)
TAG = re.compile(r'(<[^>]+>)')
# Nombre placé AVANT des mots latins (« 325 Emile Zola ») : sans isolation, l'arabe l'affiche de l'autre côté du nom. Demandé par Chafik le 28 déc. 2026.
LAT = r"[A-Za-zÀ-ÿ][A-Za-zÀ-ÿ'’.\-]*"
LEAD = re.compile(r"(?<![\w+$.,])(\d[\d\u00a0\u202f]*,?[ \u00a0]" + LAT + r"(?:,?[ \u00a0](?:[A-Z]\d[A-Z]|\d[A-Z]\d|" + LAT + r"))*)")
# Montants et grands nombres (« 2 150 $ », « 1 095 », « +1 514 295 6635 ») : sans isolation, l'arabe peut afficher « 150 2 ». Étendu à toutes les pages le 28 déc. 2026.
AMT = re.compile(r"(?<![\w+$.,/])((?:\+1[ \u00a0]514[ \u00a0]295[ \u00a0]6635)|\d{1,3}(?:[\u00a0\u202f]\d{3})+(?:,\d+)?(?:[ \u00a0]?\$)?|\d+(?:[.,]\d+)?[ \u00a0]?\$)(?!\d)|(?<=[\u0600-\u06FF])(\d{1,3}(?:[\u00a0\u202f]\d{3})+(?:[ \u00a0]?\$)?|\d+[ \u00a0]?\$)(?!\d)")
def montants(t): return ''.join(x if x.startswith('<bdi') else AMT.sub(lambda m: f'<bdi dir="ltr">{m.group(0)}</bdi>', x) for x in re.split(r'(<bdi dir="ltr">.*?</bdi>)', t))
def isole(s):  # seulement hors des blocs déjà en sens latin
    out, pile = [], []
    for part in SKIP.split(s):
        if SKIP.fullmatch(part): out.append(part); continue
        for t in TAG.split(part):
            if t.startswith('<'):
                m = re.match(r'<(/?)([a-z0-9]+)', t)
                if m and m.group(2) in ('bdi', 'p', 'span', 'a', 'b', 'strong', 'td', 'div', 'summary'):
                    if m.group(1): pile and pile.pop()
                    else: pile.append(m.group(2) == 'bdi' or 'dir="ltr"' in t)
                out.append(t)
            else: out.append(t if any(pile) or not re.search('[\u0600-\u06FF]', t) else montants(LEAD.sub(r'<bdi dir="ltr">\1</bdi>', t)))
    return ''.join(out)
def fix(s):
    out = []
    for part in SKIP.split(s):
        if SKIP.fullmatch(part): out.append(part); continue
        out.append(''.join(t if t.startswith('<') else NUM.sub(NB, SHORT2.sub(lambda m: m.group(1) + NB, SHORT.sub(lambda m: m.group(1) + NB, t))) for t in TAG.split(part)))
    return ''.join(out)
n = 0
for f in glob.glob(R + 'ar/**/*.html', recursive=True):
    s = open(f, encoding='utf-8').read(); t = fix(s); i = t.find('<main'); j = t.find('</main>'); t = t[:i] + isole(t[i:j]) + t[j:] if i > 0 else t
    if t != s: open(f, 'w', encoding='utf-8').write(t); n += 1
print('ar_typo : modifié', n, 'fichiers')
