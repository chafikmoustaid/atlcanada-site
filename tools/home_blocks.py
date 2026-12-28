#!/usr/bin/env python3
"""Accueil (FR/EN/AR) : panneau de confiance (permis, clients, langues) et bloc du calculateur Entrée express avec aperçu.
Réécrit les deux blocs à chaque passage. Idempotent. Lancé par postprocess.sh après home_hero.py, avant les scripts de typographie."""
import re, os, sys, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from home_icons import IC
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
REG = 'https://registre.college-ic.ca/Public-Register-FR/Licensee/Profile.aspx?ID=10629'
sv = lambda d: f'<svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
GLOBE = sv('<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>')
CHAT = sv('<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20.5l1.4-4.9A8 8 0 1 1 21 12z"/><path d="M8.5 10.5h7M8.5 14h4.5"/>')
CHECK = sv('<path d="m5 12.5 4.5 4.5L19 7.5"/>')
# Exemple calculé avec assets/crs.js (25 déc. 2026) : 30 ans, maîtrise, NCLC 9, CLB 6, 3 ans à l'étranger, sans conjoint = 518. À refaire si la grille change.
# Le total affiché (1 270) est le maximum de la grille utilisée par assets/crs.js : le changer ici si la grille change.
T = {'': dict(alt='Logo du CCIC', role='Consultant réglementé (CRIC)', mem='Membre du CCIC · Permis', ver='Vérifier au registre',
              w1='Clients du monde entier', w2='Consultations à distance', l1='Service en trois langues', l2='Français, anglais et arabe',
              al='Calculateur de points Entrée express', eb='Outil gratuit · 2 minutes', h='Quel est votre score Entrée express ?',
              p='Découvrez où vous vous situez avant de vous lancer.', li=["Grille d'IRCC en vigueur depuis le 3\u00a0novembre\u00a02026", 'Sans inscription', 'Vos réponses restent dans votre navigateur'],
              c=('/calculateur-entree-express/', 'Calculer mon score'), e=('/evaluer-mon-dossier/', 'Évaluer mon dossier en 5\u00a0questions'),
              s='Exemple de score', x="30\u00a0ans, maîtrise, français\u00a0NCLC\u00a09, anglais\u00a0NCLC\u00a06, trois\u00a0ans d'expérience à\u00a0l'étranger", of='sur 1\u00a0270', f=['Âge', 'Études', 'Langues', 'Expérience'], ar='→'),
     'en/': dict(alt='CICC logo', role='Regulated consultant (RCIC)', mem='CICC member · Licence', ver='Check the register',
                 w1='Clients worldwide', w2='Remote consultations', l1='Service in three languages', l2='French, English and Arabic',
                 al='Express Entry points calculator', eb='Free tool · 2 minutes', h='What is your Express Entry score?',
                 p='See where you stand before you start.', li=['IRCC grid in force since November\u00a03,\u00a02026', 'No sign-up', 'Your answers stay in your browser'],
                 c=('/en/express-entry-calculator/', 'Calculate my score'), e=('/en/evaluate-my-case/', 'Assess my case in 5\u00a0questions'),
                 s='Sample score', x='Age\u00a030, master’s degree, French\u00a0NCLC\u00a09, English\u00a0CLB\u00a06, three\u00a0years of work experience abroad', of='out of 1,270', f=['Age', 'Education', 'Languages', 'Experience'], ar='→'),
     'ar/': dict(alt='شعار الهيئة الكندية لمستشاري الهجرة والمواطنة (CICC)', role='مستشار هجرة مرخَّص (CRIC)', mem='عضو في CCIC · ترخيص رقم', ver='تحقق من السجل',
                 w1='زبناء من جميع أنحاء العالم', w2='استشارات عن بُعد', l1='خدمة بثلاث لغات', l2='العربية والفرنسية والإنجليزية',
                 al='حاسبة نقاط الدخول السريع', eb='أداة مجانية · دقيقتان', h='كم درجتك في الدخول السريع؟',
                 p='اعرف موقعك قبل أن تبدأ.', li=['جدول IRCC المعمول به منذ 3\u00a0نوفمبر\u00a02026', 'بدون تسجيل', 'تبقى إجاباتك داخل متصفحك'],
                 c=('/ar/express-entry-calculator/', 'احسب درجتي'), e=('/ar/evaluate-my-case/', 'قيّم ملفك في 5\u00a0أسئلة'),
                 s='مثال على الدرجة', x='30\u00a0سنة، ماجستير، الفرنسية\u00a0مستوى\u00a09، الإنجليزية\u00a0مستوى\u00a06، ثلاث\u00a0سنوات خبرة خارج\u00a0كندا', of='من أصل 1\u00a0270', f=['العمر', 'الدراسة', 'اللغات', 'الخبرة'], ar='←')}
CAB = {'': (('/a-propos/', 'Découvrir ATL Canada'), ('/rendez-vous/', 'Prendre rendez-vous')), 'en/': (('/en/about/', 'About ATL Canada'), ('/en/book-consultation/', 'Book a consultation')),
       'ar/': (('/ar/about/', 'تعرّف على ATL Canada'), ('/ar/book-consultation/', 'احجز موعدًا'))}
HCSS = '<link rel="stylesheet" href="/assets/home.css?v=' + hashlib.sha1(open(R + 'assets/home.css', 'rb').read()).hexdigest()[:8] + '">\n'
def sections(s, p):
    # icônes des services identiques à celles du haut de page
    for k, d in IC.items():
        s, n = re.subn(r'(<div class="service-row reveal" id="' + k + r'">\s*<h3>)<svg.*?</svg>', lambda m: m.group(1) + f'<svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg>', s, count=1, flags=re.S)
        if not n: raise SystemExit('home_blocks.py : service absent, ' + k)
    s = re.sub(r'[ \u00a0]([→←])</a>', lambda m: '\u00a0' + m.group(1) + '</a>', s)
    # cabinet : l'accordéon répétait les services ; deux boutons à la place
    (a, b), (c, d) = CAB[p]
    btn = f'<p class="cab-btns"><a class="btn btn-solid" href="{c}">{d}</a><a class="btn" href="{a}">{b}</a></p>'
    s = re.sub(r'<div class="accordion">.*?</div>(?=\s*</div>\s*</div>\s*</section>)', lambda m: btn, s, count=1, flags=re.S)
    s = re.sub(r'<p class="cab-btns">.*?</p>', lambda m: btn, s, count=1, flags=re.S)
    for sec in ('why', 'cabinet', 'contact'):
        i = s.index(f'<section class="{sec}"'); j = s.index('</section>', i)
        s = s[:i] + re.sub(r'<h2 style="[^"]*">', '<h2>', s[i:j]) + s[j:]
    s = re.sub(r'<link rel="stylesheet" href="/assets/home\.css[^>]*>\n?', '', s)
    return s.replace('</head>', HCSS + '</head>', 1)
for p, t in T.items():
    f = R + p + 'index.html'; s = o = open(f, encoding='utf-8').read()
    trust = (f'<section class="trust"><div class="wrap"><div class="tr-panel">'
             f'<div class="tr-it tr-main"><img src="/assets/ccic-logo-180.webp" alt="{t["alt"]}" width="60" height="60"><div><strong>{t["role"]}</strong>'
             f'<span class="tr-lic">{t["mem"]} <b dir="ltr">R705645</b></span><a href="{REG}" target="_blank" rel="noopener">{t["ver"]} <span aria-hidden="true">{t["ar"]}</span></a></div></div>'
             f'<div class="tr-it"><span class="tr-ico">{GLOBE}</span><div><strong>{t["w1"]}</strong><span>{t["w2"]}</span></div></div>'
             f'<div class="tr-it"><span class="tr-ico">{CHAT}</span><div><strong>{t["l1"]}</strong><span>{t["l2"]}</span></div></div>'
             f'</div></div></section>\n')
    calc = (f'<section class="calc-promo" aria-label="{t["al"]}"><div class="wrap"><div class="cph"><div class="cph-copy"><p class="cph-eb">{t["eb"]}</p><h2>{t["h"]}</h2><p class="cph-p">{t["p"]}</p>'
            f'<ul>{"".join(f"<li>{CHECK}<span>{x}</span></li>" for x in t["li"])}</ul>'
            f'<div class="cph-btns"><a class="cph-b1" href="{t["c"][0]}">{t["c"][1]} <span aria-hidden="true">{t["ar"]}</span></a><a class="cph-b2" href="{t["e"][0]}">{t["e"][1]}</a></div></div>'
            f'<a class="cph-view" href="{t["c"][0]}" tabindex="-1" aria-hidden="true"><span class="cv-l">{t["s"]}</span>'
            f'<span class="cv-g"><svg viewBox="0 0 220 122"><path class="g0" d="M16 110a94 94 0 0 1 188 0" pathLength="100"/><path class="g1" d="M16 110a94 94 0 0 1 188 0" pathLength="100"/></svg><b>518</b><i>{t["of"]}</i></span>'
            f'<span class="cv-f">{"".join(f"<span>{x}<em></em></span>" for x in t["f"])}</span><span class="cv-x">{t["x"]}</span></a></div></div></section>')
    s, a = re.subn(r'<section class="trust">.*?</section>\n', lambda m: trust, s, count=1, flags=re.S)
    s, b = re.subn(r'<section class="calc-promo".*?</section>', lambda m: calc, s, count=1, flags=re.S)
    if not (a and b): raise SystemExit('home_blocks.py : bloc absent, ' + (p or 'fr'))
    s = sections(s, p)
    if s != o: open(f, 'w', encoding='utf-8').write(s)
print('home_blocks : ok')
