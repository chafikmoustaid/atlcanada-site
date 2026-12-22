#!/usr/bin/env python3
"""Règles communes aux scripts d'actualités (accueil FR/EN/AR, bandeau « Derniers tirages », page Actualités).

- is_draw() : une actualité de tirage Entrée express. Ces actualités vont dans le bandeau « Derniers tirages »
  de l'accueil et ne sont plus répétées dans la section « Actualités » de l'accueil (pas de doublon).
- home_news() : les 3 actualités de la section « Actualités » de l'accueil (les plus récentes, hors tirages Entrée express).
- latest_draws() : les 3 tirages Entrée express du bandeau.
- themes_of() : thèmes de filtre de la page Actualités (une actualité peut en avoir plusieurs).
Pour forcer le classement d'une entrée, ajouter dans data/actualites.json : "tirage": true, ou "themes": ["etudes", ...].
"""

def _hay(it):
    return (it['id'] + ' ' + it.get('title_fr', '')).lower()


def is_draw(it):
    """Tirage (ronde d'invitations) Entrée express : étiquette « Entrée express » et « tirage » dans l'identifiant,
    « invitations » dans le titre, ou "tirage": true dans le JSON ("tirage": false pour exclure)."""
    if it.get('tag_fr') != 'Entrée express':
        return False
    if it.get('tirage') is not None:
        return bool(it['tirage'])
    return 'tirage' in it['id'] or ' invitations ' in it.get('title_fr', '').lower()


def home_news(items, n=3):
    return [i for i in items if not is_draw(i)][:n]


def latest_draws(items, n=3):
    return [i for i in items if is_draw(i)][:n]


# Thèmes de filtre de la page Actualités, dans l'ordre d'affichage.
THEMES = {
    'fr': [('all', 'Tout'), ('tirages', 'Tirages'), ('express', 'Entrée express'), ('prov', 'Provinces et Québec'),
           ('rp', 'Résidence permanente'), ('etudes', 'Études'), ('work', 'Travail'), ('chiffres', 'Chiffres et délais'), ('autre', 'Autres')],
    'en': [('all', 'All'), ('tirages', 'Draws'), ('express', 'Express Entry'), ('prov', 'Provinces and Quebec'),
           ('rp', 'Permanent residence'), ('etudes', 'Study'), ('work', 'Work'), ('chiffres', 'Figures and processing times'), ('autre', 'Other')],
    'ar': [('all', 'الكل'), ('tirages', 'السحوبات'), ('express', 'الدخول السريع'), ('prov', 'المقاطعات وكيبيك'),
           ('rp', 'الإقامة الدائمة'), ('etudes', 'الدراسة'), ('work', 'العمل'), ('chiffres', 'الأرقام ومدد المعالجة'), ('autre', 'أخرى')],
}

_TAG = {
    'Entrée express': 'express', 'Rappel': None,
    'Provinces': 'prov', 'Québec': 'prov',
    'Résidence permanente': 'rp', "Niveaux d'immigration": 'rp', 'Parrainage': 'rp',
    "Permis d'études": 'etudes',
    'Permis de travail': 'work', 'Travail': 'work', 'Professions (CNP)': 'work',
    'Statistiques': 'chiffres', 'Délais de traitement': 'chiffres', 'Résidents temporaires': 'chiffres', 'Frais IRCC': 'chiffres',
}


def themes_of(it):
    """Liste des thèmes d'une actualité (sans 'all'). 'autre' seulement si aucun autre thème ne s'applique."""
    if it.get('themes'):
        return list(it['themes'])
    h = _hay(it)
    out = []
    t = _TAG.get(it.get('tag_fr'))
    if t:
        out.append(t)
    if 'express' in h and 'express' not in out:
        out.append('express')
    if is_draw(it) or (it.get('tag_fr') == 'Provinces' and ('invitations' in h or 'tirage' in h)):
        out.insert(0, 'tirages')
    if ("permis d'études" in h or 'permis-etudes' in h) and 'etudes' not in out:
        out.append('etudes')
    return out or ['autre']

# ---------- pages individuelles ----------
import json as _json, os as _os
_PG = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), 'data', 'actualites_pages.json')
def load_pages():
    """id -> [adresse courte FR, adresse courte EN] ; l'arabe reprend l'adresse EN. Ne jamais changer une adresse déjà publiée."""
    return _json.load(open(_PG, encoding='utf-8')) if _os.path.exists(_PG) else {}
def news_url(nid, lang):
    """Page de l'actualité si elle existe, sinon son ancre dans la page Actualités."""
    base = {'ar': '/ar/actualites/', 'en': '/en/news/'}.get(lang, '/actualites/')
    p = load_pages().get(nid)
    return f'{base}{p[0 if lang == "fr" else 1]}/' if p else f'{base}#{nid}'
