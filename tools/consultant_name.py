#!/usr/bin/env python3
"""Nom du consultant (Chafik Moustaid) sur les pages À propos et dans les données structurées.

- Pages À propos FR, EN, AR : nom dans « Qui nous sommes » et dans la première réponse de la FAQ.
- Toutes les pages : le nœud #organization reçoit un « founder » (Person) lié au registre du CCIC.
- llms.txt : nom dans la phrase de présentation.
Idempotent.
"""
import glob, os, re

R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
REG = 'https://registre.college-ic.ca/Public-Register-FR/Licensee/Profile.aspx?ID=10629'
NOM = 'Chafik Moustaid'
NOM_AR = 'شفيق مستعد'  # orthographe choisie par lui

PAGES = {
    'a-propos/index.html': [
        ('Le cabinet est dirigé par un consultant réglementé en immigration canadienne, membre du Collège',
         f'Le cabinet est dirigé par {NOM}, consultant réglementé en immigration canadienne (CRIC), membre du Collège'),
        ('Oui. Il est dirigé par un consultant réglementé en immigration canadienne (CCIC ',
         f'Oui. Il est dirigé par {NOM}, consultant réglementé en immigration canadienne (CCIC '),
    ],
    'en/about/index.html': [
        ('The firm is led by a regulated Canadian immigration consultant, a member of',
         f'The firm is led by {NOM}, a regulated Canadian immigration consultant (RCIC) and a member of'),
        ('Yes. It is led by a regulated Canadian immigration consultant (RCIC ',
         f'Yes. It is led by {NOM}, a regulated Canadian immigration consultant (RCIC '),
    ],
    'ar/about/index.html': [
        ('يدير المكتب مستشار هجرة كندي مرخَّص، عضو',
         f'يدير المكتب {NOM_AR}، مستشار هجرة كندي مرخَّص (CRIC)، عضو'),
        ('نعم. يديره مستشار هجرة كندي مرخَّص (CCIC ',
         f'نعم. يديره {NOM_AR}، مستشار هجرة كندي مرخَّص (CCIC '),
        (f'يدير المكتب {NOM}،', f'يدير المكتب {NOM_AR}،'),
        (f'نعم. يديره {NOM}،', f'نعم. يديره {NOM_AR}،'),
    ],
}

PERSON = ('"founder": {"@type": "Person", "@id": "https://www.atlcanada.com/#chafik-moustaid", '
          f'"name": "{NOM}", "alternateName": "{NOM_AR}", "jobTitle": "Consultant réglementé en immigration canadienne (CRIC/RCIC)", '
          '"url": "https://www.atlcanada.com/a-propos/", '
          '"hasCredential": {"@type": "EducationalOccupationalCredential", '
          '"credentialCategory": "Licence de consultant réglementé en immigration (CRIC/RCIC)", '
          '"name": "Permis CCIC R705645", "recognizedBy": {"@type": "Organization", '
          '"name": "Collège des consultants en immigration et en citoyenneté (CCIC)", "url": "https://college-ic.ca"}}, '
          f'"sameAs": ["{REG}"], "worksFor": {{"@id": "https://www.atlcanada.com/#organization"}}}}, ')
ANCRE = '"@id": "https://www.atlcanada.com/#organization", "name": "ATL Canada", '

def ecrire(p, avant, apres):
    if apres != avant:
        open(p, 'w', encoding='utf-8').write(apres)

for rel, subs in PAGES.items():
    p = os.path.join(R, rel)
    h = open(p, encoding='utf-8').read()
    n = h
    for a, b in subs:
        # les scripts de typographie mettent des espaces insécables après les mots courts
        motif = '[ \xa0]'.join(re.escape(m) for m in a.split(' '))
        n = re.sub(motif, b.replace('\\', r'\\'), n)
    ecrire(p, h, n)

for p in glob.glob(os.path.join(R, '**', 'index.html'), recursive=True):
    if os.sep + 'tools' + os.sep in p:
        continue
    h = open(p, encoding='utf-8').read()
    n = h
    if ANCRE in n and '#chafik-moustaid' not in n:
        n = n.replace(ANCRE, ANCRE + PERSON)
    n = n.replace(f'"name": "{NOM}", "jobTitle"', f'"name": "{NOM}", "alternateName": "{NOM_AR}", "jobTitle"')
    ecrire(p, h, n)

p = os.path.join(R, 'llms.txt')
h = open(p, encoding='utf-8').read()
ecrire(p, h, h.replace('Il est dirigé par un consultant réglementé en immigration canadienne (CRIC/RCIC)',
                       f'Il est dirigé par {NOM}, consultant réglementé en immigration canadienne (CRIC/RCIC)'))
