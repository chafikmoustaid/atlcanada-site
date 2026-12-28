#!/usr/bin/env python3
"""Accueil (FR/EN/AR) : bloc « Notre cabinet » (portrait, trois engagements, deux boutons). Remplace la citation sur photo de ville (28 déc. 2026).
Réécrit le bloc à chaque passage. Idempotent. Lancé après home_blocks.py."""
import re, os
REG = 'https://registre.college-ic.ca/Public-Register-FR/Licensee/Profile.aspx?ID=10629'
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
sv = lambda d: f'<span class="cb-ico"><svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg></span>'
IC = [sv('<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>'), sv('<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h4"/>'), sv('<path d="M4 12a8 8 0 1 0 2.4-5.7"/><path d="M4 4v4h4M12 8v4l3 2"/>')]
A = f'<a href="{REG}" target="_blank" rel="noopener" dir="ltr">R705645</a>'
T = {'': ('Chafik Moustaid, consultant réglementé en immigration canadienne', 'Chafik Moustaid', 'Consultant réglementé (CRIC)', 'Permis R705645', 'Notre cabinet', 'Des conseils personnalisés, à chaque étape',
          "Immigré au Canada en 2001, Chafik Moustaid est consultant réglementé (CRIC) et accompagne des clients du monde entier.",
          [('Un avis franc', "Nous vous disons ce qui est réaliste, et ce qui ne l'est pas."), ('Un prix écrit avant de commencer', 'Services et honoraires dans une entente signée.'), ("Un suivi jusqu'à la décision", 'Nous répondons avec vous aux demandes des autorités.')],
          ('/rendez-vous/', 'Prendre rendez-vous'), ('/a-propos/', 'Découvrir ATL Canada')),
     'en/': ('Chafik Moustaid, regulated Canadian immigration consultant', 'Chafik Moustaid', 'Regulated consultant (RCIC)', 'Licence R705645', 'Our firm', 'Personalized advice, at every step',
          'An immigrant to Canada himself in 2001, Chafik Moustaid is a regulated consultant (RCIC) who supports clients worldwide.',
          [('An honest opinion', 'We tell you what is realistic, and what is not.'), ('A written price before we start', 'Services and fees are set out in a signed agreement.'), ('Follow-up until the decision', 'We respond with you to requests from the authorities.')],
          ('/en/book-consultation/', 'Book a consultation'), ('/en/about/', 'About ATL Canada')),
     'ar/': ('شفيق مستعد، مستشار مرخَّص في الهجرة إلى كندا', 'شفيق مستعد', 'مستشار مرخَّص (CRIC)', 'الترخيص <bdi>R705645</bdi>', 'مكتبنا', 'نصائح شخصية، في كل مرحلة',
          'هاجر شفيق مستعد إلى كندا سنة 2001، وهو مستشار مرخَّص (CRIC) يرافق زبناء من كل أنحاء العالم.',
          [('رأي صريح', 'نخبرك بما هو واقعي وبما ليس كذلك.'), ('سعر مكتوب قبل البدء', 'الخدمات والأتعاب محددة في عقد موقَّع.'), ('متابعة حتى صدور القرار', 'نرد معك على طلبات السلطات.')],
          ('/ar/book-consultation/', 'احجز موعدًا'), ('/ar/about/', 'تعرّف على ATL Canada'))}
for p, (alt, n, ro, li, eb, h, lead, L, b1, b2) in T.items():
    f = R + p + 'index.html'; s = o = open(f, encoding='utf-8').read()
    new = (f'<section class="cabinet" id="cabinet">\n    <div class="wrap"><div class="cb-card">\n      <figure class="cb-ph"><img src="/assets/chafik-moustaid.webp" alt="{alt}" width="760" height="950" loading="lazy" decoding="async">'
           f'<figcaption><strong>{n}</strong><span>{ro}</span><span>{li.replace('R705645', A)}</span></figcaption></figure>\n      <div class="cb-copy">\n        <p class="eyebrow">{eb}</p>\n        <h2>{h}</h2>\n        <p class="cb-lead">{lead}</p>\n        <ul class="cb-l">'
           + ''.join(f'<li>{i}<div><strong>{t}</strong><span>{d}</span></div></li>' for i, (t, d) in zip(IC, L))
           + f'</ul>\n        <p class="cab-btns"><a class="btn btn-solid" href="{b1[0]}">{b1[1]}</a><a class="btn" href="{b2[0]}">{b2[1]}</a></p>\n      </div>\n    </div></div>\n  </section>')
    s, k = re.subn(r'<section class="cabinet" id="cabinet">.*?</section>', lambda m: new, s, count=1, flags=re.S)
    if not k: raise SystemExit('home_cabinet.py : bloc absent, ' + (p or 'fr'))
    if s != o: open(f, 'w', encoding='utf-8').write(s)
print('home_cabinet : ok')
