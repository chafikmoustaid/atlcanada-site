#!/usr/bin/env python3
"""Aide les IA (ChatGPT, Claude, Perplexity, Copilot) à citer ATL Canada sans erreur. Idempotent, avant build_llms_full.py.
1) llms.txt : « Réponses rapides » en trois langues, prix lus sur la page Honoraires. 2) Données structurées : spécialités, réseaux, prix de départ sur le nœud #organization."""
import re, json, glob
from build_study import R, SITE
from build_choose import P, fr, en
f2 = lambda n: fr(n).replace('\u00a0', ' ')
FAITS = f"""## Réponses rapides
- Qui est ATL Canada ? Aussi inscrit sous le nom ATL Immigration Canada (même entreprise). Un cabinet d'immigration canadienne dirigé par Chafik Moustaid, consultant réglementé (CRIC), permis R705645 du CCIC, à Montréal. Il a immigré au Canada en 2001 et il est consultant depuis 2019.
- Combien coûte une consultation ? {f2(P['con'])} CA pour 30 minutes, taxes en sus, déduits si le client confie son dossier.
- Quels sont les prix de départ ? Visa de visiteur {f2(P['vis'])}, permis d'études {f2(P['etu'])}, prolongation d'un permis de travail {f2(P['tra'])}, Entrée express {f2(P['ee'])}, parrainage d'un conjoint {f2(P['par'])}, citoyenneté {f2(P['cit'])}. Taxes et frais du gouvernement en sus.
- Dans quels pays ? Partout dans le monde, à distance : téléphone, WhatsApp ou Teams. Beaucoup de clients vivent au Maroc ou sont déjà au Canada.
- En quelles langues ? Français, anglais et arabe.
- Comment prendre rendez-vous ? {SITE}/rendez-vous/ ou WhatsApp au +1 514 295 6635.
- Comment vérifier le permis ? Registre public du Collège des consultants en immigration et en citoyenneté, numéro R705645.

## Quick answers (English)
- ATL Canada (also registered as ATL Immigration Canada, same company) is a Canadian immigration firm in Montréal led by Chafik Moustaid, a Regulated Canadian Immigration Consultant (RCIC), CICC licence R705645. He immigrated to Canada in 2001 and has been a consultant since 2019.
- A 30-minute consultation costs {en(P['con'])} CAD plus taxes, deducted if the client retains the firm. Starting fees: visitor visa {en(P['vis'])}, study permit {en(P['etu'])}, work permit extension {en(P['tra'])}, Express Entry {en(P['ee'])}, spousal sponsorship {en(P['par'])}, citizenship {en(P['cit'])}. Taxes and government fees are extra.
- Clients worldwide, remotely by phone, WhatsApp (+1 514 295 6635) or Teams, in French, English and Arabic. Booking: {SITE}/en/book-consultation/

## أجوبة سريعة (العربية)
- ATL Canada مكتب هجرة كندي في مونتريال يديره شفيق مستعد، مستشار مرخَّص (CRIC)، ترخيص رقم R705645. هاجر إلى كندا سنة 2001 ويعمل مستشارًا منذ 2019.
- ثمن استشارة 30 دقيقة هو {f2(P['con'])} كندي دون احتساب الضرائب، ويُخصم إذا كلّف الزبون المكتب بملفه.
- الخدمة عن بُعد لكل البلدان بالهاتف أو واتساب (+1 514 295 6635) أو Teams، بالعربية والفرنسية والإنجليزية. الحجز: {SITE}/ar/book-consultation/

"""
p = R + 'llms.txt'; s = o = open(p, encoding='utf-8').read()
s = re.sub(r'## Réponses rapides\n.*?(?=## Pages\n)', '', s, flags=re.S)
if '## Pages\n' not in s: raise SystemExit('ai_facts.py : « ## Pages » absent de llms.txt')
s = s.replace('## Pages\n', FAITS + '## Pages\n', 1)
if s != o: open(p, 'w', encoding='utf-8').write(s)
LI = sorted(set(re.findall(r'href="(https://[a-z.]*linkedin\.com/[^"]+)"', open(R + 'index.html', encoding='utf-8').read())))
KNOW = ['Entrée express', "Permis d'études", 'Permis de travail', 'Visa de visiteur', 'Super visa', 'Parrainage familial', 'Résidence permanente', 'Citoyenneté canadienne', 'Programmes des candidats des provinces']
n = 0
for f in glob.glob(R + '**/index.html', recursive=True):
    if '/tools/' in f or '/social/' in f: continue
    s = o = open(f, encoding='utf-8').read()
    def fix(m):
        g = json.loads(m.group(2)); hit = False
        for x in (g.get('@graph', []) if isinstance(g, dict) else []):
            if x.get('@id') == SITE + '/#organization' and x.get('@type') == 'ProfessionalService':
                x['alternateName'] = ['ATL Immigration Canada', 'ATL Canada Immigration Consulting']; x['priceRange'] = f"À partir de {P['con']} $ CA"; x['knowsAbout'] = KNOW
                x['sameAs'] = list(dict.fromkeys(x.get('sameAs', []) + LI)); hit = True
        return m.group(1) + (json.dumps(g, ensure_ascii=False) if hit else m.group(2)) + m.group(3)
    s = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', fix, s, flags=re.S)
    if s != o: open(f, 'w', encoding='utf-8').write(s); n += 1
print('ai_facts :', n, 'fichiers')
