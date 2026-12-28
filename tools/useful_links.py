#!/usr/bin/env python3
"""Bloc « Utile pour votre dossier » sur les pages de service (coûts, refus, documents, délais, changements), trois langues,
et particularités marocaines sur /maroc/. Idempotent. Lancé par postprocess.sh après country_links.py."""
import re, os
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
T = {'fr': ('Utile pour votre dossier', 'Lire la page →'), 'en': ('Useful for your application', 'Read the page →'), 'ar': ('صفحات تفيدك في ملفك', 'اقرأ الصفحة ←')}
P = {  # clé : {langue: (adresse, titre, texte)}
 'etu': {'fr': ('/cout-permis-etudes-canada/', "Le coût d'un permis d'études", 'Frais du gouvernement, biométrie et autres dépenses à prévoir.'),
         'en': ('/en/study-permit-cost/', 'The cost of a study permit', 'Government fees, biometrics and other expenses to plan for.'),
         'ar': ('/ar/study-permit-cost/', 'تكلفة تصريح الدراسة', 'الرسوم الحكومية والبصمات والمصاريف الأخرى التي يجب توقعها.')},
 'e27': {'fr': ('/etudier-au-canada-depuis-le-maroc/', 'Étudier depuis le Maroc : calendrier 2027', 'Les étapes mois par mois pour la rentrée de septembre.'),
         'en': ('/en/study-in-canada-from-morocco/', 'Study from Morocco: 2027 calendar', 'The steps month by month for the September intake.'),
         'ar': ('/ar/study-in-canada-from-morocco/', 'الدراسة من المغرب: جدول 2027', 'الخطوات شهرًا بشهر لدخول سبتمبر.')},
 'lot': {'fr': ('/loterie-immigration-canada/', 'Loterie du Canada : vrai ou faux ?', "Ce qui existe vraiment, et comment éviter l'arnaque."),
         'en': ('/en/canada-visa-lottery/', 'Canada visa lottery: true or false?', 'What really exists, and how to avoid the scam.'),
         'ar': ('/ar/canada-visa-lottery/', 'قرعة كندا: صحيح أم خطأ؟', 'ما هو موجود فعلًا وكيف تتجنّب الاحتيال.')},
 'ren': {'fr': ('/renouvellement-permis-travail-canada/', 'Renouveler votre permis de travail', 'Quand déposer, combien payer et comment continuer à travailler.'),
         'en': ('/en/work-permit-renewal/', 'Renewing your work permit', 'When to apply, what to pay and how to keep working.'),
         'ar': ('/ar/work-permit-renewal/', 'تجديد تصريح العمل', 'متى تقدّم الطلب وكم تدفع وكيف تواصل العمل.')},
 'cit': {'fr': ('/citoyennete-canadienne/', 'La citoyenneté canadienne', 'Les conditions à remplir après la résidence permanente.'),
         'en': ('/en/citizenship/', 'Canadian citizenship', 'The requirements to meet after permanent residence.'),
         'ar': ('/ar/canadian-citizenship/', 'الجنسية الكندية', 'الشروط المطلوبة بعد الإقامة الدائمة.')},
 'gaf': {'fr': ('/gens-affaires-immigration-canada/', "Immigration des gens d'affaires", 'Où en sont les programmes pour entrepreneurs.'),
         'en': ('/en/business-immigration/', 'Business immigration', 'Where the programs for entrepreneurs stand.'),
         'ar': ('/ar/business-immigration/', 'هجرة رجال الأعمال', 'أين وصلت برامج المستثمرين ورواد الأعمال.')},
 'csq': {'fr': ('/csq-certificat-selection-quebec/', "Qu'est-ce que le CSQ ?", 'Les étapes, le coût et la durée du certificat.'),
         'en': ('/en/csq-quebec-selection-certificate/', 'What is a CSQ?', 'The steps, the cost and how long it lasts.'),
         'ar': ('/ar/csq-quebec-selection-certificate/', 'ما هي شهادة CSQ؟', 'الخطوات والتكلفة ومدة الصلاحية.')},
 'tir': {'fr': ('/tirages-entree-express/', 'Dernier tirage Entrée express', 'Le score par catégorie et tous les tirages.'),
         'en': ('/en/express-entry-draws/', 'Latest Express Entry draw', 'The score by category and every draw.'),
         'ar': ('/ar/express-entry-draws/', 'آخر سحب في الدخول السريع', 'الدرجة حسب الفئة وجميع السحوبات.')},
 'rpf': {'fr': ('/frais-residence-permanente-canada/', 'Frais de résidence permanente', 'Le montant par personne et le total pour votre famille.'),
         'en': ('/en/permanent-residence-fees/', 'Permanent residence fees', 'The amount per person and the total for your family.'),
         'ar': ('/ar/permanent-residence-fees/', 'رسوم الإقامة الدائمة', 'المبلغ للشخص والمجموع لعائلتك.')},
 'cas': {'fr': ('/consultant-immigration-casablanca/', 'Un consultant pour le Maroc', 'Consultation à distance, paiement au Maroc et prix.'),
         'en': ('/en/immigration-consultant-casablanca/', 'A consultant for Morocco', 'Remote consultation, payment in Morocco and prices.'),
         'ar': ('/ar/immigration-consultant-casablanca/', 'مستشار للمغرب', 'استشارة عن بُعد والدفع في المغرب والأسعار.')},
 'vis': {'fr': ('/cout-visa-visiteur-canada/', "Le coût d'un visa de visiteur", 'Visa de visiteur ou super visa : ce que vous payez, et à qui.'),
         'en': ('/en/visitor-visa-cost/', 'The cost of a visitor visa', 'Visitor visa or super visa: what you pay, and to whom.'),
         'ar': ('/ar/visitor-visa-cost/', 'تكلفة تأشيرة الزيارة', 'تأشيرة الزيارة أو التأشيرة الفائقة: ما الذي تدفعه، ولمن.')},
 'ref': {'fr': ('/demande-refusee-immigration-canada/', 'Demande refusée : que faire ?', 'Ce que veulent dire les motifs, vos options et leurs délais.'),
         'en': ('/en/refused-application/', 'Refused application: what to do', 'What the reasons mean, your options and their deadlines.'),
         'ar': ('/ar/refused-application/', 'رُفض طلبك: ماذا تفعل؟', 'معنى أسباب الرفض وخياراتك ومهلها.')},
 'doc': {'fr': ('/documents-a-preparer-immigration-canada/', 'Les documents à préparer', 'Ce que vous pouvez déjà réunir avant la consultation.'),
         'en': ('/en/documents-checklist/', 'Documents to prepare', 'What you can already gather before the consultation.'),
         'ar': ('/ar/documents-checklist/', 'الوثائق التي تجهّزها', 'ما يمكنك جمعه من الآن قبل الاستشارة.')},
 'att': {'fr': ('/dossiers-en-attente-ircc/', 'Dossiers en attente chez IRCC', "Les délais du moment, et quoi faire si l'attente dure."),
         'en': ('/en/pending-applications/', 'Applications pending at IRCC', 'Current times, and what to do if the wait drags on.'),
         'ar': ('/ar/pending-applications/', 'الطلبات قيد الانتظار', 'المدد الحالية وماذا تفعل إذا طال الانتظار.')},
 'chg': {'fr': ('/ce-qui-change-immigration-canada/', 'Ce qui change en immigration', 'Les nouveautés et les frais à connaître avant de déposer.'),
         'en': ('/en/whats-changing/', "What's changing in immigration", 'New rules and fees to know before you apply.'),
         'ar': ('/ar/whats-changing/', 'مستجدات الهجرة إلى كندا', 'التغييرات والرسوم التي يجب معرفتها قبل تقديم الطلب.')}}
G = [  # (pages FR, EN, AR), blocs
 (('cout-permis-etudes-canada', 'en/study-permit-cost', 'ar/study-permit-cost'), 'e27 doc ref'),
 (('permis-etudes-canada-maroc', 'en/study-permit', 'ar/study-permit-morocco'), 'e27 etu cas'),
 (('visa-visiteur-super-visa-canada', 'en/visitor-visa', 'ar/visitor-visa-super-visa'), 'vis lot ref'),
 (('permis-de-travail-canada', 'en/work-permit', 'ar/work-permit'), 'ren att ref'),
 (('renouvellement-permis-travail-canada', 'en/work-permit-renewal', 'ar/work-permit-renewal'), 'doc ref chg'),
 (('residence-permanente-canada', 'en/permanent-residence', 'ar/permanent-residence'), 'rpf csq att'),
 (('entree-express-canada', 'en/express-entry', 'ar/express-entry'), 'tir rpf lot'),
 (('entree-express-francophone-maroc', 'en/express-entry-french', 'ar/express-entry-french'), 'tir rpf cas'),
 (('candidats-provinces-canada', 'en/provincial-nominee', 'ar/provincial-nominee'), 'tir rpf ren'),
 (('immigration-quebec-canada', 'en/immigrate-to-quebec', 'ar/immigrate-to-quebec'), 'csq rpf doc'),
 (('parrainage-familial-canada', 'en/family-sponsorship', 'ar/family-sponsorship'), 'rpf att ref'),
 (('citoyennete-canadienne', 'en/citizenship', 'ar/canadian-citizenship'), 'doc att chg'),
 (('gens-affaires-immigration-canada', 'en/business-immigration', 'ar/business-immigration'), 'doc ref chg'),
 (('frais-officiels-immigration-canada', 'en/official-fees', 'ar/official-fees'), 'rpf etu vis'),
 (('maroc', 'en/immigrate-from-morocco', 'ar/immigrate-from-morocco'), 'cas e27 lot'),
 (('immigrer-canada-tunisie', 'en/immigrate-from-tunisia', 'ar/immigrate-from-tunisia'), 'etu vis lot'),
 (('immigrer-canada-senegal', 'en/immigrate-from-senegal', 'ar/immigrate-from-senegal'), 'etu vis lot')]
U = 'style="text-decoration:underline"'
MA = '''<!-- MA --><section class="sp alt"><div class="wrap"><h2>Ce qui est propre aux candidats marocains</h2>
<div class="cards" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr))"><div class="card"><h3>Visa ou AVE, selon votre parcours</h3><p>Il faut en général un visa pour visiter le Canada. Si vous avez eu un visa de visiteur canadien dans les 10 dernières années, ou si vous avez un visa américain de non-immigrant valide, une AVE peut suffire pour une visite en avion.</p></div><div class="card"><h3>La biométrie sur rendez-vous</h3><p>Le centre VFS Global prend vos empreintes et votre photo au Maroc. Le rendez-vous se réserve en ligne.</p></div><div class="card"><h3>La fiche anthropométrique</h3><p>C'est le certificat de police demandé pour la résidence permanente. Le bulletin n° 3 du tribunal est refusé. <a href="/documents-maroc-immigration-canada/" ''' + U + '''>Voir le guide des documents marocains</a>.</p></div><div class="card"><h3>Les études en français</h3><p>Le Maroc fait partie des 33 pays du projet pilote pour étudiants francophones : études d'au moins deux ans, hors Québec, dans un établissement participant, avec un niveau 5 en français (NCLC).</p></div></div>
</div></section><!-- /MA -->
'''
n = 0
for pages, keys in G:
    for l, d in zip(('fr', 'en', 'ar'), pages):
        f = f'{R}{d}/index.html'; s = o = open(f, encoding='utf-8').read()
        s = re.sub(r'<!-- UTILE -->.*?<!-- /UTILE -->\n?', '', s, flags=re.S); s = re.sub(r'<!-- MA -->.*?<!-- /MA -->\n?', '', s, flags=re.S)
        ks = [k for k in keys.split() if l in P[k]]
        if len(ks) < 3: ks.append('ref')   # pas de page « dossiers en attente » en arabe
        b = f'<!-- UTILE --><section class="sp utile"><div class="wrap"><h2>{T[l][0]}</h2><div class="utile-g">' + ''.join(f'<a class="utile-c" href="{P[k][l][0]}"><strong>{P[k][l][1]}</strong><span>{P[k][l][2]}</span><em>{T[l][1]}</em></a>' for k in ks) + '</div></div></section><!-- /UTILE -->\n'
        j = s.index('</section>', s.index('id="faq"')) + len('</section>'); j += s[j:j + 1] == '\n'
        s = s[:j] + b + s[j:]
        if d == 'maroc': j = re.search(r'<section class="sp(?: alt)?"><div class="wrap"><h2>Comment[ \u00a0]ça', s).start(); s = s[:j] + MA.replace('sp alt', 'sp') + re.sub(r'<section class="sp(?: alt)?">', '<section class="sp alt">', s[j:], count=1)
        if s != o: open(f, 'w', encoding='utf-8').write(s); n += 1
print('useful_links :', n, 'fichiers')
