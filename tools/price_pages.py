#!/usr/bin/env python3
"""Frais officiels, FR/EN/AR : montants lus dans le tableau et questions, repris par price_faq.py et d'autres. Les pages de coût viennent de build_costs.py.
Choisi d'après Search Console (28 déc. 2026) : « frais ircc », « frais visa visiteur canada », « visa canada prix », « frais permis d'études », « prix ave canada ».
Montants lus dans le tableau des frais officiels ; rétablissement du statut vérifié sur la liste d'IRCC (1er déc. 2026). Lancé juste avant price_faq.py ; idempotent."""
import re, os, html
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
rd = lambda p: open(R + p + 'index.html', encoding='utf-8').read()
S = {'fr': ('frais-officiels-immigration-canada/',), 'en': ('en/official-fees/',), 'ar': ('ar/official-fees/',)}
G = [html.unescape(x) for x in re.findall(r'<tr><td>.*?</td><td class="num">(.*?)</td>', rd(S['fr'][0]), re.S)]
if len(G) != 28: raise SystemExit('price_pages.py : le tableau des frais officiels a changé ; revoir les numéros de lignes')
V = [float(re.sub(r'[^\d.]', '', x.replace(',', '.'))) for x in G]
VI, VF, EXT, AVE, ST, WP, OWP, B1, B2, PR, SP, CH, SPO, CIT = (V[i] for i in (0, 1, 2, 4, 5, 6, 7, 10, 11, 12, 16, 17, 19, 24))
if (VI, VF, AVE, ST, WP, OWP, B1, B2, PR, CIT) != (100, 500, 7, 150, 155, 100, 85, 170, 1590, 653): raise SystemExit('price_pages.py : un frais officiel a changé ; vérifier les textes, seo_meta.json et la ligne lue')
RE = (250.5, 400.5, 405.5)  # rétablissement : visiteur, étudiant, travailleur
def m(v, l):
    n = f'{v:,.2f}' if v != int(v) else f'{int(v):,}'
    if l == 'en': return '$' + n
    n = n.replace(',', '\u00a0').replace('.', ',') + '\u00a0$'
    return n
T = {}
def build(l):
    M = lambda v: m(v, l)
    fam = [VI + B1, 2 * VI + B2, 4 * VI + B2, VF + B2]
    calc = [f'{int(a)} + {int(b)}' for a, b in ((VI, B1), (2 * VI, B2), (4 * VI, B2), (VF, B2))]
    tot = [ST + B1, WP + B1, WP + OWP + B1, PR + B1, PR + SP + B2, PR + SP + 2 * CH + B2]
    if l == 'fr': return [
      dict(h1='Liste des frais IRCC pour immigrer au Canada', lede=f"Un visa de visiteur coûte {M(VI)}, un permis d'études {M(ST)}, un permis de travail {M(WP)} et la résidence permanente par Entrée express {M(PR)}. La biométrie s'ajoute : {M(B1)} par personne.",
        tiles=[('Visa de visiteur', M(VI)), ("Permis d'études", M(ST)), ('Permis de travail', M(WP)), ('Résidence permanente', M(PR))],
        h2='Combien allez-vous payer au total ?', th=('Votre demande', 'Total, biométrie comprise'), rows=[('Visa de visiteur, une personne', M(fam[0])), ("Permis d'études", M(tot[0])), ('Permis de travail lié à un employeur', M(tot[1])), ('Permis de travail ouvert', M(tot[2])), ('Entrée express, une personne', M(tot[3])), ('Entrée express, couple', M(tot[4])), ('Entrée express, couple et deux enfants', M(tot[5]))],
        note='Frais du gouvernement seulement. La biométrie n\'est pas demandée à tout le monde : si vous en êtes dispensé, le total est plus bas.',
        h3='Vous avez perdu votre statut au Canada ?', rows2=[('Rétablir le statut de visiteur', M(RE[0])), ("Rétablir le statut d'étudiant, avec un nouveau permis", M(RE[1])), ('Rétablir le statut de travailleur, avec un nouveau permis', M(RE[2]))], th2=('Demande', 'Frais'), note2='En général, la demande doit être faite dans les 90 jours qui suivent la perte du statut.',
        faq=[('Comment payer les frais IRCC ?', "En ligne, par carte de crédit ou de débit, sur le site du gouvernement du Canada. Gardez le reçu : il se joint à la demande. Méfiez-vous des sites qui imitent celui d'IRCC."),
             ('Combien coûte un permis de travail ouvert ?', f"{M(WP + OWP)} : {M(WP)} pour le permis et {M(OWP)} de frais de permis ouvert. Ajoutez {M(B1)} si la biométrie est exigée."),
             ('Combien coûte la citoyenneté canadienne ?', f"{M(CIT)} pour un adulte et {M(V[25])} pour un mineur. Il n'y a pas de biométrie à payer.") ])]
    if l == 'en': return [
      dict(h1='IRCC fees list for immigrating to Canada', lede=f"A visitor visa costs {M(VI)}, a study permit {M(ST)}, a work permit {M(WP)} and permanent residence through Express Entry {M(PR)}. Biometrics are extra: {M(B1)} per person.",
        tiles=[('Visitor visa', M(VI)), ('Study permit', M(ST)), ('Work permit', M(WP)), ('Permanent residence', M(PR))],
        h2='How much will you pay in total?', th=('Your application', 'Total with biometrics'), rows=[('Visitor visa, one person', M(fam[0])), ('Study permit', M(tot[0])), ('Employer-specific work permit', M(tot[1])), ('Open work permit', M(tot[2])), ('Express Entry, one person', M(tot[3])), ('Express Entry, couple', M(tot[4])), ('Express Entry, couple with two children', M(tot[5]))],
        note='Government fees only. Biometrics are not requested from everyone: if you are exempt, the total is lower.',
        h3='Have you lost your status in Canada?', rows2=[('Restore visitor status', M(RE[0])), ('Restore student status, with a new permit', M(RE[1])), ('Restore worker status, with a new permit', M(RE[2]))], th2=('Application', 'Fee'), note2='As a rule, you must apply within 90 days of losing your status.',
        faq=[('How do I pay IRCC fees?', 'Online, by credit or debit card, on the Government of Canada website. Keep the receipt: it goes with your application. Watch out for websites that imitate IRCC.'),
             ('How much does an open work permit cost?', f"{M(WP + OWP)}: {M(WP)} for the permit and {M(OWP)} for the open work permit holder fee. Add {M(B1)} if biometrics are required."),
             ('How much does Canadian citizenship cost?', f"{M(CIT)} for an adult and {M(V[25])} for a minor. There are no biometrics to pay for.") ])]
    return [
      dict(h1='لائحة رسوم IRCC للهجرة إلى كندا', lede=f"تكلفة تأشيرة الزيارة {M(VI)}، وتصريح الدراسة {M(ST)}، وتصريح العمل {M(WP)}، والإقامة الدائمة عبر الدخول السريع {M(PR)}. وتُضاف البيانات البيومترية: {M(B1)} للشخص.",
        tiles=[('تأشيرة الزيارة', M(VI)), ('تصريح الدراسة', M(ST)), ('تصريح العمل', M(WP)), ('الإقامة الدائمة', M(PR))],
        h2='كم ستدفع في المجموع؟', th=('طلبك', 'المجموع مع البيانات البيومترية'), rows=[('تأشيرة الزيارة، شخص واحد', M(fam[0])), ('تصريح الدراسة', M(tot[0])), ('تصريح عمل مرتبط بصاحب عمل', M(tot[1])), ('تصريح عمل مفتوح', M(tot[2])), ('الدخول السريع، شخص واحد', M(tot[3])), ('الدخول السريع، زوجان', M(tot[4])), ('الدخول السريع، زوجان وطفلان', M(tot[5]))],
        note='رسوم الحكومة فقط. لا تُطلب البيانات البيومترية من الجميع: إذا كنت معفى منها، يكون المجموع أقل.',
        h3='هل فقدت وضعك القانوني في كندا؟', rows2=[('استعادة وضع الزائر', M(RE[0])), ('استعادة وضع الطالب مع تصريح جديد', M(RE[1])), ('استعادة وضع العامل مع تصريح جديد', M(RE[2]))], th2=('الطلب', 'الرسوم'), note2='عمومًا، يجب تقديم الطلب خلال 90 يومًا من فقدان الوضع القانوني.',
        faq=[('كيف أدفع رسوم IRCC؟', 'عبر الإنترنت، ببطاقة ائتمان أو بطاقة بنكية، على موقع حكومة كندا. احتفظ بالإيصال لأنه يُرفق بالطلب. واحذر من المواقع التي تقلّد موقع IRCC.'),
             ('كم تكلفة تصريح العمل المفتوح؟', f"{M(WP + OWP)}: {M(WP)} للتصريح و{M(OWP)} لرسم التصريح المفتوح. ويُضاف {M(B1)} إذا كانت البيانات البيومترية مطلوبة."),
             ('كم تكلفة الجنسية الكندية؟', f"{M(CIT)} للبالغ و{M(V[25])} للقاصر. ولا توجد رسوم للبيانات البيومترية.") ])]
P = {l: build(l) for l in S}
extra_faq = {S[l][k]: P[l][k]['faq'] for l in S for k in range(1)}  # repris par price_faq.py
def tb(th, rows):
    w = lambda x: f'<bdi dir="ltr">{x}</bdi>'
    return '<div class="tbl-wrap"><table class="tbl px-t"><thead><tr>' + ''.join(f'<th>{x}</th>' for x in th) + '</tr></thead><tbody>' + ''.join('<tr><td>' + r[0] + '</td>' + ''.join(f'<td class="num px-n">{w(x) if x else ""}</td>' for x in r[1:]) + '</tr>' for r in rows) + '</tbody></table></div>'
