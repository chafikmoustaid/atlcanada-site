#!/usr/bin/env python3
"""Ajoute LinkedIn (profil de Chafik Moustaid ; l'ancienne page entreprise, sans accès administrateur, n'est plus liée depuis le 22 déc. 2026) à côté de Facebook et Instagram.

- Barre du haut (tb-social), pastilles de contact (social-pills), pied de page (social-row).
- Données structurées : sameAs du fondateur (profil) ; aucun lien LinkedIn pour l'organisation tant qu'une nouvelle page n'existe pas.
- llms.txt : ligne LinkedIn sous Instagram.
Idempotent.
"""
import os, re, glob

R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OLD = 'https://www.linkedin.com/company/atl-immigration-canada/'
PRO = 'https://www.linkedin.com/in/chafik-moustaid-1a8102457/'
CO = PRO  # cible des boutons LinkedIn : à remplacer par la nouvelle page entreprise quand elle existera
REG = 'https://registre.college-ic.ca/Public-Register-FR/Licensee/Profile.aspx?ID=10629'
IG = 'https://www.instagram.com/atl_immigration_canada/'
PATH = ('M6.94 8.5H3.56V20h3.38V8.5zM5.25 3.5a1.95 1.95 0 1 0 0 3.9 1.95 1.95 0 0 0 0-3.9z'
        'M20.44 13.4c0-3.1-1.66-4.55-3.87-4.55-1.79 0-2.59.98-3.03 1.67V8.5H10.2c.04.95 0 11.5 0 11.5'
        'h3.34v-6.42c0-.34.02-.69.13-.93.27-.69.9-1.4 1.95-1.4 1.38 0 1.93 1.05 1.93 2.6V20h3.34z')
SVG = f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{PATH}"/></svg>'


def label(html):
    return 'لينكدإن' if re.search(r'<html[^>]*lang="ar', html) else 'LinkedIn'


def fix(html):
    lab = label(html)
    html = html.replace(f'"{OLD}", ', '').replace(f', "{OLD}"', '').replace(OLD, CO)
    # Barre du haut
    def tb(m):
        nxt = html[m.end():m.end() + 30]
        if 'tb-li' in nxt:
            return m.group(0)
        return (m.group(0) + f'<a class="tb-li" href="{CO}" target="_blank" rel="noopener" '
                f'aria-label="{lab}" title="{lab}">{SVG}</a>')
    html = re.sub(r'<a class="tb-ig" href="' + re.escape(IG) + r'"[^>]*>.*?</a>', tb, html, flags=re.S)
    # Pastilles de contact
    def sp(m):
        if 'sp-li' in html[m.end():m.end() + 30]:
            return m.group(0)
        return m.group(0) + f'<a class="sp-btn sp-li" href="{CO}" target="_blank" rel="noopener">{SVG}LinkedIn</a>'
    html = re.sub(r'<a class="sp-btn sp-ig" href="' + re.escape(IG) + r'"[^>]*>.*?</a>', sp, html, flags=re.S)
    # Pied de page
    def ft(m):
        if CO in html[m.end():m.end() + 160]:
            return m.group(0)
        indent = m.group(1)
        return (m.group(0) + f'\n{indent}<a class="social-btn" href="{CO}" target="_blank" rel="noopener" '
                f'aria-label="LinkedIn">{SVG}</a>')
    html = re.sub(r'([ \t]*)<a class="social-btn" href="' + re.escape(IG) + r'"[^>]*>.*?</a>', ft, html, flags=re.S)
    # Nouvelle version de la feuille de style des icônes (cache)
    html = html.replace('<link rel="stylesheet" href="/assets/icons.css">',
                        '<link rel="stylesheet" href="/assets/icons.css?v=w3">')
    # Données structurées
    if f'"{PRO}"' not in html:
        html = html.replace(f'"sameAs": ["{REG}"], "worksFor"', f'"sameAs": ["{REG}", "{PRO}"], "worksFor"')
    return html


def main():
    n = 0
    for f in glob.glob(os.path.join(R, '**', '*.html'), recursive=True):
        if os.sep + 'tools' + os.sep in os.path.relpath(f, R).join([os.sep, os.sep]):
            continue
        s = open(f, encoding='utf-8').read()
        t = fix(s)
        if t != s:
            open(f, 'w', encoding='utf-8').write(t)
            n += 1
    llms = os.path.join(R, 'llms.txt')
    s = open(llms, encoding='utf-8').read()
    if OLD in s:
        s = s.replace(OLD, CO)
        open(llms, 'w', encoding='utf-8').write(s)
        n += 1
    if CO not in s:
        s = s.replace(f'- Instagram : {IG}\n', f'- Instagram : {IG}\n- LinkedIn : {CO}\n')
        open(llms, 'w', encoding='utf-8').write(s)
        n += 1
    print(f'linkedin_links: {n} fichiers modifiés')


if __name__ == '__main__':
    main()
