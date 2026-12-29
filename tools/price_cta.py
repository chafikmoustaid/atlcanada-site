#!/usr/bin/env python3
"""Pages de prix : boutons WhatsApp + rendez-vous dès le haut de la page (FR/EN/AR). Ajoute aussi assets/clics.js (comptage anonyme des
prises de contact) à toutes les pages. Idempotent. Lancé par postprocess.sh, après worldwide.py."""
import re, glob, os, hashlib
from urllib.parse import quote
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
WAI = re.search(r'class="fab-wa"[^>]*>(<svg.*?</svg>)', open(R + 'index.html', encoding='utf-8').read(), re.S).group(1).replace('<svg ', '<svg class="wa-ico" ', 1)
L = {'fr': ('Poser ma question sur WhatsApp', 'Prendre rendez-vous', '/rendez-vous/'),
     'en': ('Ask my question on WhatsApp', 'Book a consultation', '/en/book-consultation/'),
     'ar': ('اطرح سؤالك عبر واتساب', 'احجز موعدًا', '/ar/book-consultation/')}
P = {'budget-immigration-canada/': "Bonjour ATL Canada, j'ai une question sur le budget à prévoir. Mon projet : ",
     'en/budget-calculator/': 'Hello ATL Canada, I have a question about the budget I need. My plans: ',
     'ar/budget-calculator/': 'مرحبا ATL Canada، لدي سؤال حول الميزانية اللازمة. مشروعي: '}
v = hashlib.sha1(open(R + 'assets/clics.js', 'rb').read()).hexdigest()[:8]
JS = f'<script defer src="/assets/clics.js?v={v}"></script>\n'
n = 0; seen = set()
for f in glob.glob(R + '**/index.html', recursive=True):
    rel = os.path.relpath(f, R)[:-len('index.html')]
    if rel.startswith(('tools/', 'social/')): continue
    s = o = open(f, encoding='utf-8').read()
    if rel in P:
        wa, rdv, url = L[rel[:2] if rel[:3] in ('en/', 'ar/') else 'fr']
        row = (f'<!-- PCTA --><p class="hero-cta"><a class="btn hc-wa" href="https://wa.me/15142956635?text={quote(P[rel])}" target="_blank" rel="noopener">{WAI}{wa}</a>'
               f'<a class="btn hc-rdv" href="{url}">{rdv}</a></p><!-- /PCTA -->\n')
        s = re.sub(r'<!-- PCTA -->.*?<!-- /PCTA -->\n', '', s, flags=re.S)
        s, k = re.subn(r'(<section class="pg-hero">.*?<p class="lede">.*?</p>\n)', lambda m: m.group(1) + row, s, count=1, flags=re.S)
        if not k: raise SystemExit('price_cta.py : haut de page absent, ' + rel)
        seen.add(rel)
    s = re.sub(r'<script defer src="/assets/clics\.js[^"]*"></script>\n', '', s)
    s = s.replace('</body>', JS + '</body>', 1)
    if s != o: open(f, 'w', encoding='utf-8').write(s); n += 1
if set(P) - seen: raise SystemExit('price_cta.py : pages absentes ' + str(set(P) - seen))
print('price_cta :', n, 'pages')
