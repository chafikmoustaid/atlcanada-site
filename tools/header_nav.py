#!/usr/bin/env python3
"""En-tête unique sur toutes les pages (22 déc. 2026) : six liens bien espacés, sous-menu « Notre cabinet », menu mobile partout,
réseaux sociaux au pied de page (et dans le menu mobile). Idempotent. Lancé par postprocess.sh après tous les scripts qui touchent au menu."""
import re, glob, os
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
T = {
 'fr': dict(b='/', news=('/actualites/', 'Actualités'), calc=('/calculateur-entree-express/', 'Calculateur'), ev=('/evaluer-mon-dossier/', 'Évaluer mon dossier'),
            fees=('/honoraires/', 'Honoraires'), serv='Nos services', cab='Notre cabinet', about=('/a-propos/', 'À propos'), cho=('/consultant-immigration-canada/', 'Choisir un consultant'), why='Pourquoi le Canada', faq=('/questions-immigration-canada/', 'Questions et réponses'), con='Contact',
            rdv=('/rendez-vous/', 'Prendre rendez-vous'), nav='Navigation principale', mob='Navigation mobile', op='Ouvrir le menu'),
 'en': dict(b='/en/', news=('/en/news/', 'News'), calc=('/en/express-entry-calculator/', 'Calculator'), ev=('/en/evaluate-my-case/', 'Assess my case'),
            fees=('/en/fees/', 'Fees'), serv='Our services', cab='Our firm', about=('/en/about/', 'About'), cho=('/en/canadian-immigration-consultant/', 'Choosing a consultant'), why='Why Canada', faq=('/en/canada-immigration-questions/', 'Questions and answers'), con='Contact',
            rdv=('/en/book-consultation/', 'Book a consultation'), nav='Main navigation', mob='Mobile navigation', op='Open the menu'),
 'ar': dict(b='/ar/', news=('/ar/actualites/', 'الأخبار'), calc=('/ar/express-entry-calculator/', 'الحاسبة'), ev=('/ar/evaluate-my-case/', 'قيّم ملفك'),
            fees=('/ar/fees/', 'الأتعاب'), serv='خدماتنا', cab='مكتبنا', about=('/ar/about/', 'من نحن'), cho=('/ar/immigration-consultant-canada/', 'كيف تختار مستشارًا'), why='لماذا كندا', faq=('/ar/canada-immigration-questions/', 'أسئلة وأجوبة'), con='اتصل بنا',
            rdv=('/ar/book-consultation/', 'احجز موعدًا'), nav='التنقل الرئيسي', mob='التنقل في الهاتف', op='فتح القائمة'),
}
DOT = '<span class="live-dot" aria-hidden="true"></span>'
n = 0
for f in glob.glob(R + '**/index.html', recursive=True):
    rel = f[len(R):]
    if rel.startswith(('tools/', 'social/')): continue
    s = o = open(f, encoding='utf-8').read()
    l = rel[:2] if rel[:3] in ('en/', 'ar/') else 'fr'; t = T[l]; home = rel in ('index.html', 'en/index.html', 'ar/index.html')
    h = re.search(r'<header class="site[^"]*">.*?</header>', s, re.S)
    lang = re.search(r'<span class="lang".*?</a></span>', h.group(0), re.S) if h else None
    soc = re.search(r'<span class="tb-social nav-social">(.*?</a>)</span>', h.group(0), re.S) if h else None
    if not (h and lang and soc) or soc.group(1).count('<a ') != 3: raise SystemExit('header_nav.py : en-tête inattendu ' + rel)
    k = '' if home else t['b']
    A = lambda u, x, c='': f'<a{" class=" + chr(34) + c + chr(34) if c else ""} href="{u}">{x}</a>'
    main = [A(t['news'][0], DOT + t['news'][1], 'nav-news'), A(*t['calc'], 'nav-calc'), A(*t['fees'], 'nav-fees'), A(k + '#services', t['serv'])]
    sub = [A(*t['about']), A(*t['cho']), A(k + '#pourquoi', t['why']), A(*t['faq'])]
    desk = '\n      '.join(main + [f'<span class="nav-sub">{A(k + "#cabinet", t["cab"])}<span class="nav-drop">{"".join(sub)}</span></span>', A(k + '#contact', t['con'])])
    mob = '\n    '.join(main[:2] + [A(*t['ev'], 'nav-eval')] + main[2:] + [A(k + '#cabinet', t['cab'])] + sub + [A(k + '#contact', t['con'])])
    head = f'''<header class="site{' site-home' if home else ''}">
  <div class="nav-row">
    <a class="brand" href="{'#top' if home else t['b']}"><img src="/assets/logo-b-dark.svg" alt="ATL Canada, Immigration Consulting" width="286" height="68"></a>
    <nav class="primary" aria-label="{t['nav']}">
      {desk}
    </nav>
    <div class="nav-actions">
      {lang.group(0)}
      <a class="btn btn-solid" href="{t['rdv'][0]}">{t['rdv'][1]}</a>
      <button class="menu-toggle" id="menuToggle" type="button" aria-label="{t['op']}" aria-controls="mobileNav" aria-expanded="false"><span></span><span></span><span></span></button>
    </div>
  </div>
  <nav class="mobile-nav" id="mobileNav" aria-label="{t['mob']}">
    {mob}
    <span class="tb-social nav-social">{soc.group(1)}</span>
  </nav>
</header>'''
    s = s.replace(h.group(0), head, 1)
    # Réseaux sociaux au pied des pages intérieures (l'accueil les a déjà)
    s = re.sub(r'<!-- FS -->.*?<!-- /FS -->', '', s, flags=re.S)
    if not home:
        i = s.index('<footer'); j = s.index('<div class="footer-bottom"', i)
        s = s[:j] + f'<!-- FS --><p class="foot-social">{soc.group(1)}</p><!-- /FS -->' + s[j:]
    if rel == 'en/index.html':  # pas de « a » seul en fin de ligne dans le titre
        s = re.sub(r'<h1>Your.*?</h1>', '<h1>Your\u00a0life <span class="h1-l">in\u00a0Canada starts\u00a0with</span> <span class="h1-l">a\u00a0<span style="white-space:nowrap">well-prepared</span> application.</span></h1>', s, count=1)
    if '/assets/nav.js' not in s: s = s.replace('</body>', '<script src="/assets/nav.js" defer></script>\n</body>', 1)
    if s != o: open(f, 'w', encoding='utf-8').write(s); n += 1
print('header_nav :', n, 'fichiers')
