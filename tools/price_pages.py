#!/usr/bin/env python3
"""Pages de prix (frais officiels, visa de visiteur, permis d'études), FR/EN/AR : réponse chiffrée dès le haut, repères, exemples selon la famille, questions.
Choisi d'après Search Console (28 déc. 2026) : « frais ircc », « frais visa visiteur canada », « visa canada prix », « frais permis d'études », « prix ave canada ».
Montants lus dans le tableau des frais officiels ; rétablissement du statut vérifié sur la liste d'IRCC (1er déc. 2026). Lancé juste avant price_faq.py ; idempotent."""
import re, os, html
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
rd = lambda p: open(R + p + 'index.html', encoding='utf-8').read()
S = {'fr': ('frais-officiels-immigration-canada/', 'cout-visa-visiteur-canada/', 'cout-permis-etudes-canada/'),
     'en': ('en/official-fees/', 'en/visitor-visa-cost/', 'en/study-permit-cost/'), 'ar': ('ar/official-fees/', 'ar/visitor-visa-cost/', 'ar/study-permit-cost/')}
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
             ('Combien coûte la citoyenneté canadienne ?', f"{M(CIT)} pour un adulte et {M(V[25])} pour un mineur. Il n'y a pas de biométrie à payer.") ]),
      dict(h1='Frais de visa visiteur pour le Canada : le prix en 2026 et 2027', lede=f"Le prix est de {M(fam[0])} pour une personne : {M(VI)} de visa et {M(B1)} de biométrie. Le super visa coûte la même chose en frais du gouvernement.",
        tiles=[('Visa, par personne', M(VI)), ('Biométrie', M(B1)), ('Total, une personne', M(fam[0])), ('Maximum, en famille', M(fam[3]))],
        h2='Le prix selon votre famille', th=('Qui voyage ?', 'Total', 'Calcul'), rows=[('Une personne', M(fam[0]), calc[0]), ('Un couple', M(fam[1]), calc[1]), ('Une famille de quatre', M(fam[2]), calc[2]), ('Une famille de cinq ou plus', M(fam[3]), calc[3])],
        note='Frais du gouvernement, pour des demandes déposées ensemble. La biométrie est plafonnée pour une famille et reste valable 10 ans : si vous l\'avez déjà donnée, vous payez moins.',
        faq=[('Quel est le prix d\'une AVE pour le Canada ?', f"{M(AVE)} par personne, sans biométrie. L'autorisation de voyage électronique remplace le visa pour certains voyageurs seulement, selon la nationalité et les visas déjà obtenus."),
             ('Combien coûte un visa touriste pour le Canada ?', f"Le visa touriste est le visa de visiteur : {M(VI)} par personne, plus {M(B1)} de biométrie. Le prix est le même pour une ou plusieurs entrées."),
             ('Combien coûte la prolongation du séjour ?', f"{M(EXT)} par personne. Si votre statut est déjà expiré, le rétablissement coûte {M(RE[0])}.") ]),
      dict(h1="Frais du permis d'études au Canada : le prix en 2026 et 2027", lede=f"Le prix est de {M(tot[0])} en frais du gouvernement : {M(ST)} pour le permis et {M(B1)} de biométrie. Une prolongation coûte {M(ST)}.",
        tiles=[("Permis d'études", M(ST)), ('Biométrie', M(B1)), ('Total, une personne', M(tot[0])), ('Prolongation', M(ST))],
        h2='Le prix selon votre situation', th=('Votre situation', 'Total', 'Calcul'), rows=[('Première demande, une personne', M(tot[0]), f'{int(ST)} + {int(B1)}'), ('Prolongation depuis le Canada, biométrie déjà donnée', M(ST), f'{int(ST)}'), ('Étudiant et conjoint avec permis de travail ouvert', M(ST + WP + OWP + B2), f'{int(ST)} + {int(WP)} + {int(OWP)} + {int(B2)}'), ("Statut d'étudiant à rétablir", M(RE[1]), '')],
        note='Frais du gouvernement seulement. Le permis de travail du conjoint n\'est possible que pour certains programmes.',
        faq=[("Combien coûte la prolongation d'un permis d'études ?", f"{M(ST)}. En général, la biométrie donnée dans les 10 dernières années n'est pas à refaire. Si votre statut est déjà expiré, le rétablissement avec un nouveau permis coûte {M(RE[1])}."),
             ("Faut-il aussi prouver qu'on a de l'argent ?", 'Oui, et c\'est différent des frais. Hors Québec, il faut prouver au moins 23\u00a0448\u00a0$ pour une personne seule, en plus de la première année de scolarité et du transport.') ])]
    if l == 'en': return [
      dict(h1='IRCC fees list for immigrating to Canada', lede=f"A visitor visa costs {M(VI)}, a study permit {M(ST)}, a work permit {M(WP)} and permanent residence through Express Entry {M(PR)}. Biometrics are extra: {M(B1)} per person.",
        tiles=[('Visitor visa', M(VI)), ('Study permit', M(ST)), ('Work permit', M(WP)), ('Permanent residence', M(PR))],
        h2='How much will you pay in total?', th=('Your application', 'Total with biometrics'), rows=[('Visitor visa, one person', M(fam[0])), ('Study permit', M(tot[0])), ('Employer-specific work permit', M(tot[1])), ('Open work permit', M(tot[2])), ('Express Entry, one person', M(tot[3])), ('Express Entry, couple', M(tot[4])), ('Express Entry, couple with two children', M(tot[5]))],
        note='Government fees only. Biometrics are not requested from everyone: if you are exempt, the total is lower.',
        h3='Have you lost your status in Canada?', rows2=[('Restore visitor status', M(RE[0])), ('Restore student status, with a new permit', M(RE[1])), ('Restore worker status, with a new permit', M(RE[2]))], th2=('Application', 'Fee'), note2='As a rule, you must apply within 90 days of losing your status.',
        faq=[('How do I pay IRCC fees?', 'Online, by credit or debit card, on the Government of Canada website. Keep the receipt: it goes with your application. Watch out for websites that imitate IRCC.'),
             ('How much does an open work permit cost?', f"{M(WP + OWP)}: {M(WP)} for the permit and {M(OWP)} for the open work permit holder fee. Add {M(B1)} if biometrics are required."),
             ('How much does Canadian citizenship cost?', f"{M(CIT)} for an adult and {M(V[25])} for a minor. There are no biometrics to pay for.") ]),
      dict(h1='Canada visitor visa fee: the cost in 2026 and 2027', lede=f"The cost is {M(fam[0])} for one person: {M(VI)} for the visa and {M(B1)} for biometrics. The government fees for a super visa are the same.",
        tiles=[('Visa, per person', M(VI)), ('Biometrics', M(B1)), ('Total, one person', M(fam[0])), ('Family maximum', M(fam[3]))],
        h2='The cost for your family', th=('Who is travelling?', 'Total', 'Calculation'), rows=[('One person', M(fam[0]), calc[0]), ('A couple', M(fam[1]), calc[1]), ('A family of four', M(fam[2]), calc[2]), ('A family of five or more', M(fam[3]), calc[3])],
        note='Government fees, for applications submitted together. Biometrics are capped for a family and stay valid for 10 years: if you have already given them, you pay less.',
        faq=[('How much does an eTA for Canada cost?', f"{M(AVE)} per person, with no biometrics. The electronic travel authorization replaces the visa for some travellers only, depending on nationality and visas already held."),
             ('How much does a tourist visa for Canada cost?', f"A tourist visa is a visitor visa: {M(VI)} per person, plus {M(B1)} for biometrics. The price is the same for one or several entries."),
             ('How much does it cost to extend a stay?', f"{M(EXT)} per person. If your status has already expired, restoring it costs {M(RE[0])}.") ]),
      dict(h1='Canada study permit fee: the cost in 2026 and 2027', lede=f"The cost is {M(tot[0])} in government fees: {M(ST)} for the permit and {M(B1)} for biometrics. An extension costs {M(ST)}.",
        tiles=[('Study permit', M(ST)), ('Biometrics', M(B1)), ('Total, one person', M(tot[0])), ('Extension', M(ST))],
        h2='The cost for your situation', th=('Your situation', 'Total', 'Calculation'), rows=[('First application, one person', M(tot[0]), f'{int(ST)} + {int(B1)}'), ('Extension from Canada, biometrics already given', M(ST), f'{int(ST)}'), ('Student and spouse with an open work permit', M(ST + WP + OWP + B2), f'{int(ST)} + {int(WP)} + {int(OWP)} + {int(B2)}'), ('Student status to restore', M(RE[1]), '')],
        note="Government fees only. The spouse's work permit is possible for some programs only.",
        faq=[('How much does a study permit extension cost?', f"{M(ST)}. As a rule, biometrics given in the last 10 years do not have to be done again. If your status has already expired, restoring it with a new permit costs {M(RE[1])}."),
             ('Do I also have to prove I have money?', 'Yes, and that is separate from the fees. Outside Quebec, you must prove at least $23,448 for one person, on top of first-year tuition and travel.') ])]
    return [
      dict(h1='لائحة رسوم IRCC للهجرة إلى كندا', lede=f"تكلفة تأشيرة الزيارة {M(VI)}، وتصريح الدراسة {M(ST)}، وتصريح العمل {M(WP)}، والإقامة الدائمة عبر الدخول السريع {M(PR)}. وتُضاف البيانات البيومترية: {M(B1)} للشخص.",
        tiles=[('تأشيرة الزيارة', M(VI)), ('تصريح الدراسة', M(ST)), ('تصريح العمل', M(WP)), ('الإقامة الدائمة', M(PR))],
        h2='كم ستدفع في المجموع؟', th=('طلبك', 'المجموع مع البيانات البيومترية'), rows=[('تأشيرة الزيارة، شخص واحد', M(fam[0])), ('تصريح الدراسة', M(tot[0])), ('تصريح عمل مرتبط بصاحب عمل', M(tot[1])), ('تصريح عمل مفتوح', M(tot[2])), ('الدخول السريع، شخص واحد', M(tot[3])), ('الدخول السريع، زوجان', M(tot[4])), ('الدخول السريع، زوجان وطفلان', M(tot[5]))],
        note='رسوم الحكومة فقط. لا تُطلب البيانات البيومترية من الجميع: إذا كنت معفى منها، يكون المجموع أقل.',
        h3='هل فقدت وضعك القانوني في كندا؟', rows2=[('استعادة وضع الزائر', M(RE[0])), ('استعادة وضع الطالب مع تصريح جديد', M(RE[1])), ('استعادة وضع العامل مع تصريح جديد', M(RE[2]))], th2=('الطلب', 'الرسوم'), note2='عمومًا، يجب تقديم الطلب خلال 90 يومًا من فقدان الوضع القانوني.',
        faq=[('كيف أدفع رسوم IRCC؟', 'عبر الإنترنت، ببطاقة ائتمان أو بطاقة بنكية، على موقع حكومة كندا. احتفظ بالإيصال لأنه يُرفق بالطلب. واحذر من المواقع التي تقلّد موقع IRCC.'),
             ('كم تكلفة تصريح العمل المفتوح؟', f"{M(WP + OWP)}: {M(WP)} للتصريح و{M(OWP)} لرسم التصريح المفتوح. ويُضاف {M(B1)} إذا كانت البيانات البيومترية مطلوبة."),
             ('كم تكلفة الجنسية الكندية؟', f"{M(CIT)} للبالغ و{M(V[25])} للقاصر. ولا توجد رسوم للبيانات البيومترية.") ]),
      dict(h1='رسوم تأشيرة الزيارة إلى كندا في 2026 و2027', lede=f"التكلفة {M(fam[0])} لشخص واحد: {M(VI)} للتأشيرة و{M(B1)} للبيانات البيومترية. والرسوم الحكومية للسوبر فيزا هي نفسها.",
        tiles=[('التأشيرة، للشخص', M(VI)), ('البيانات البيومترية', M(B1)), ('المجموع، شخص واحد', M(fam[0])), ('الحد الأقصى للعائلة', M(fam[3]))],
        h2='التكلفة حسب عائلتك', th=('من سيسافر؟', 'المجموع', 'الحساب'), rows=[('شخص واحد', M(fam[0]), calc[0]), ('زوجان', M(fam[1]), calc[1]), ('عائلة من أربعة أفراد', M(fam[2]), calc[2]), ('عائلة من خمسة أفراد فأكثر', M(fam[3]), calc[3])],
        note='رسوم الحكومة للطلبات المقدَّمة معًا. للبيانات البيومترية حد أقصى للعائلة، وتبقى صالحة 10 سنوات: إذا سبق أن قدّمتها، تدفع أقل.',
        faq=[('كم سعر إذن السفر الإلكتروني eTA إلى كندا؟', f"{M(AVE)} للشخص، من دون بيانات بيومترية. ويحل هذا الإذن محل التأشيرة لبعض المسافرين فقط، حسب الجنسية والتأشيرات السابقة."),
             ('كم سعر التأشيرة السياحية إلى كندا؟', f"التأشيرة السياحية هي تأشيرة الزيارة: {M(VI)} للشخص، إضافة إلى {M(B1)} للبيانات البيومترية. والسعر نفسه لدخول واحد أو عدة مرات."),
             ('كم تكلفة تمديد الإقامة؟', f"{M(EXT)} للشخص. وإذا انتهى وضعك القانوني، فاستعادته تكلف {M(RE[0])}.") ]),
      dict(h1='رسوم تصريح الدراسة في كندا في 2026 و2027', lede=f"التكلفة {M(tot[0])} رسومًا حكومية: {M(ST)} للتصريح و{M(B1)} للبيانات البيومترية. ويكلف التمديد {M(ST)}.",
        tiles=[('تصريح الدراسة', M(ST)), ('البيانات البيومترية', M(B1)), ('المجموع، شخص واحد', M(tot[0])), ('التمديد', M(ST))],
        h2='التكلفة حسب وضعك', th=('وضعك', 'المجموع', 'الحساب'), rows=[('أول طلب، شخص واحد', M(tot[0]), f'{int(ST)} + {int(B1)}'), ('تمديد من داخل كندا مع بيانات بيومترية سابقة', M(ST), f'{int(ST)}'), ('طالب وزوج بتصريح عمل مفتوح', M(ST + WP + OWP + B2), f'{int(ST)} + {int(WP)} + {int(OWP)} + {int(B2)}'), ('استعادة وضع الطالب', M(RE[1]), '')],
        note='رسوم الحكومة فقط. وتصريح عمل الزوج أو الزوجة ممكن لبعض البرامج فقط.',
        faq=[('كم تكلفة تمديد تصريح الدراسة؟', f"{M(ST)}. عمومًا، لا تُعاد البيانات البيومترية المقدَّمة خلال السنوات العشر الأخيرة. وإذا انتهى وضعك القانوني، فاستعادته مع تصريح جديد تكلف {M(RE[1])}."),
             ('هل يجب أيضًا إثبات توفر المال؟', 'نعم، وهذا مختلف عن الرسوم. خارج كيبيك، يجب إثبات 23\u00a0448\u00a0$ على الأقل لشخص واحد، إضافة إلى رسوم السنة الأولى والسفر.') ])]
P = {l: build(l) for l in S}
extra_faq = {S[l][k]: P[l][k]['faq'] for l in S for k in range(3)}  # repris par price_faq.py
def tb(th, rows):
    w = lambda x: f'<bdi dir="ltr">{x}</bdi>'
    return '<div class="tbl-wrap"><table class="tbl px-t"><thead><tr>' + ''.join(f'<th>{x}</th>' for x in th) + '</tr></thead><tbody>' + ''.join('<tr><td>' + r[0] + '</td>' + ''.join(f'<td class="num px-n">{w(x) if x else ""}</td>' for x in r[1:]) + '</tr>' for r in rows) + '</tbody></table></div>'
def main():
    n = 0
    for l in S:
        for p, x in list(zip(S[l], P[l]))[1:]:  # la page Frais officiels vient de build_official.py
            s = o = rd(p); s = re.sub(r'<!-- PX\d -->.*?<!-- /PX\d -->\n?', '', s, flags=re.S)
            lede = re.sub(r'([\d\u00a0,]+\u00a0\$)', r'<bdi dir="ltr">\1</bdi>', x['lede']) if l == 'ar' else x['lede']
            s = re.sub(r'<h1>.*?</h1>', lambda _: '<h1>' + x['h1'] + '</h1>', s, count=1, flags=re.S)
            s = re.sub(r'<p class="lede">.*?</p>', lambda _: '<p class="lede">' + lede + '</p>', s, count=1, flags=re.S)
            for a, b in (('24 novembre 2026', '22 décembre 2026'), ('November 24, 2026', 'December 22, 2026'), ('24 نوفمبر 2026', '22 ديسمبر 2026')):
                s = re.sub(a.replace(' ', '[ \u00a0]'), b, s)
            s = re.sub(r'("dateModified": ?")2026-(?:11|12)-\d\d"', r'\g<1>2026-12-28"', s)
            i = s.index('<section class="sp"'); j = s.index('</section>', i) + 10
            one = '<!-- PX1 --><div class="px">' + ''.join(f'<div><span>{a}</span><strong><bdi dir="ltr">{b}</bdi></strong></div>' for a, b in x['tiles']) + '</div><!-- /PX1 -->\n'
            two = f'<!-- PX2 --><section class="sp alt"><div class="wrap"><h2>{x["h2"]}</h2>{tb(x["th"], x["rows"])}<p class="note">{x["note"]}</p>' + (f'<h3 class="px-h">{x["h3"]}</h3>{tb(x["th2"], x["rows2"])}<p class="note">{x["note2"]}</p>' if 'h3' in x else '') + '</div></section><!-- /PX2 -->\n'
            k = s.index('<div class="wrap">', i) + len('<div class="wrap">')
            rest = s[j:].lstrip('\n')
            if rest.startswith('<section class="sp alt">'): rest = rest.replace('<section class="sp alt">', '<section class="sp">', 1)
            s = s[:k] + one + s[k:j] + '\n' + two + rest
            if s != o: open(R + p + 'index.html', 'w', encoding='utf-8').write(s); n += 1
    print('price_pages :', n, 'pages')
if __name__ == '__main__': main()
