#!/usr/bin/env python3
"""Rend chaque question compréhensible seule (une IA la lit sans le titre de la page) et remplace les réponses floues par des chiffres. FR/EN/AR.
Change la question ou la réponse à l'écran ET dans les données FAQPage. Lancé après pgp_pause.py et avant build_questions.py. Idempotent ; s'arrête si une question est introuvable.
Prix lus sur la page Honoraires, délais dans build_pending.py (DEL), scores dans data/tirages.json. « None » = garder la réponse de la page.
Les données FAQPage sont ensuite reprises de l'écran, puis chaque page du site est vérifiée."""
import re, json, html, glob
from build_study import R, SITE
from build_choose import P, fr as m, en as e
from build_pending import DEL
from build_draws import lat, frY, dt
A = lambda n: m(n)
lo, hi, las, cec = min(t[4] for t in frY), max(t[4] for t in frY), lat['fr'], lat['cec'][4]
c, w, pe, ph, _, sp, _ = DEL
Q = {
'index': [
 [("Combien de temps prend une demande de résidence permanente ?", None, f"Après le dépôt, les délais affichés par IRCC en décembre 2026 sont d'environ {c} mois pour l'Expérience canadienne, {w} mois pour les travailleurs qualifiés, {pe} à {ph} mois pour les candidats des provinces et {sp} mois pour un conjoint à l'étranger, hors Québec. Avec Entrée express, l'attente d'une invitation s'ajoute."),
  ("How long does a permanent residence application take?", None, f"Once you apply, the times IRCC posted in December 2026 are about {c} months for Canadian Experience, {w} months for skilled workers, {pe} to {ph} months for provincial nominees and {sp} months for a spouse abroad, outside Quebec. With Express Entry, waiting for an invitation comes on top."),
  ("كم يستغرق طلب الإقامة الدائمة؟", None, f"بعد إيداع الطلب، المدد التي أعلنتها IRCC في ديسمبر 2026 هي حوالي {c} أشهر للخبرة الكندية، و{w} أشهر للعمال المؤهلين، ومن {pe} إلى {ph} شهرًا لمرشحي المقاطعات، و{sp} شهرًا للزوج المقيم في الخارج خارج كيبيك. ومع الدخول السريع، يُضاف انتظار الدعوة.")],
 [("Qu'est-ce que le CCIC ?", None, "Le Collège des consultants en immigration et en citoyenneté (CCIC) réglemente les consultants en immigration au Canada. Seuls ses membres, les avocats et les notaires du Québec peuvent vous conseiller ou vous représenter contre paiement. Notre permis porte le numéro R705645."),
  ("What is the CICC?", None, "The College of Immigration and Citizenship Consultants (CICC) regulates immigration consultants in Canada. Only its members, lawyers and Quebec notaries may advise or represent you for a fee. Our licence number is R705645."),
  ("ما هي الهيئة CICC؟", None, "الهيئة الكندية لمستشاري الهجرة والمواطنة (CICC) هي الجهة التي تنظّم مهنة مستشاري الهجرة في كندا. ولا يحق تقديم المشورة أو التمثيل مقابل أجر إلا لأعضائها وللمحامين ولموثّقي كيبيك. رقم ترخيصنا هو R705645.")]],
'maroc': [
 [("Combien coûte un consultant en immigration au Maroc ?", None, f"Chez ATL Canada, la consultation de 30 minutes coûte {m(P['con'])} canadiens. Nos honoraires commencent à {m(P['vis'])} pour un visa de visiteur, {m(P['etu'])} pour un permis d'études et {m(P['ee'])} pour Entrée express. Les taxes et les frais du gouvernement s'ajoutent. Vous payez au Maroc par virement instantané."), None, None],
 [("Quel est l'avantage du français pour immigrer au Canada ?", None, f"Dans Entrée express, un niveau 7 dans les quatre compétences donne 25 ou 50 points de plus et ouvre les tirages francophones. Au dernier, il fallait {las[4]} points, contre {cec} au dernier tirage de l'Expérience canadienne."), None, None],
 [("Comment prendre rendez-vous avec ATL Canada ?", None, "Écrivez-nous sur WhatsApp ou appelez au +1 514 295 6635. Vous pouvez aussi remplir le formulaire de la page Prendre rendez-vous ou écrire à contact@atlcanada.com. La consultation se fait à distance."), None, None]],
'entree-express-canada': [
 [("Peut-on faire Entrée express sans offre d'emploi ?", None, "Oui. L'offre est obligatoire seulement pour les métiers spécialisés, si vous n'avez pas de certificat de compétence canadien. Une offre dans une profession bien payée donne toutefois des points."),
  ("Can I use Express Entry without a job offer?", None, "Yes. An offer is mandatory only for skilled trades, if you have no Canadian certificate of qualification. An offer in a well-paid occupation does earn points, though."),
  ("هل يمكن التقديم في الدخول السريع دون عرض عمل؟", None, "نعم. العرض إلزامي فقط للحرف المتخصصة إذا لم تكن لديك شهادة تأهيل كندية. لكن العرض في مهنة ذات أجر جيد يمنح نقاطًا.")],
 [("Faut-il avoir travaillé au Canada ?", "Faut-il avoir travaillé au Canada pour Entrée express ?", None), ("Do I need to have worked in Canada?", "Do I need Canadian work experience for Express Entry?", None), ("هل يجب أن أكون قد عملت في كندا؟", "هل يشترط الدخول السريع خبرة عمل في كندا؟", None)],
 [("Combien de temps faut-il ?", "Combien de temps prend Entrée express ?", None), ("How long does it take?", "How long does Express Entry take?", None), ("كم المدة؟", "كم يستغرق الدخول السريع؟", None)],
 [("Y a-t-il un âge limite ?", "Y a-t-il un âge limite pour Entrée express ?", None), ("Is there an age limit?", "Is there an age limit for Express Entry?", None), ("هل يوجد حد أقصى للسن؟", "هل يوجد حد أقصى للسن في الدخول السريع؟", None)],
 [("Que faire si mon score est trop bas ?", "Que faire si mon score Entrée express est trop bas ?", None), ("What if my score is too low?", "What if my Express Entry score is too low?", None), ("ماذا أفعل إذا كانت درجتي منخفضة؟", "ماذا أفعل إذا كانت درجتي في الدخول السريع منخفضة؟", None)]],
'entree-express-francophone-maroc': [
 [("Quel niveau de français faut-il ?", "Quel niveau de français faut-il pour Entrée express ?", None), ("What French level is needed?", "What French level is needed for Express Entry?", None), ("ما مستوى الفرنسية المطلوب؟", "ما مستوى الفرنسية المطلوب في الدخول السريع؟", None)],
 [("Quel score faut-il pour être invité ?", "Quel score faut-il à un francophone pour être invité ?", f"Lors des {len(frY)} derniers tirages francophones, il fallait entre {lo} et {hi} points. Le dernier, le {dt(las[1], 'fr')}, demandait {las[4]} points. Chaque tirage a son propre score minimal."),
  ("What score is needed to be invited?", "What score does a French speaker need to be invited?", f"In the last {len(frY)} French-language draws, the minimum was between {lo} and {hi} points. The latest, on {dt(las[1], 'en')}, required {las[4]}. Each draw has its own minimum score."),
  ("ما النتيجة اللازمة للحصول على دعوة؟", "ما الدرجة اللازمة لدعوة مرشح ناطق بالفرنسية؟", f"في آخر {len(frY)} سحبًا للناطقين بالفرنسية، تراوحت الدرجة الدنيا بين {lo} و{hi} نقطة. وتطلّب آخر سحب، يوم {dt(las[1], 'ar')}، {las[4]} نقطة. ولكل سحب درجة دنيا خاصة به.")],
 [("Faut-il passer par un consultant ?", "Faut-il un consultant pour Entrée express ?", None), ("Do I have to use a consultant?", "Do I need a consultant for Express Entry?", None), ("هل يجب المرور عبر مستشار؟", "هل يلزم مستشار للدخول السريع؟", None)]],
'cout-permis-etudes-canada': [
 [("Faut-il aussi prouver qu'on a de l'argent ?", "Faut-il prouver qu'on a de l'argent pour un permis d'études ?", None), ("Do I also have to prove I have money?", "Do I have to prove I have money for a study permit?", None), ("هل يجب أيضًا إثبات توفر المال؟", "هل يجب إثبات توفر المال لتصريح الدراسة؟", None)],
 [("Les frais sont-ils remboursés en cas de refus ?", "Le permis d'études est-il remboursé en cas de refus ?", "En général, non : les frais de 150 $ ne sont plus remboursés une fois le traitement commencé."),
  ("Are the fees refunded if the application is refused?", "Is the study permit fee refunded after a refusal?", "Usually not: the $150 fee is no longer refunded once processing has started."),
  ("هل تُسترد الرسوم عند الرفض؟", "هل تُسترد رسوم تصريح الدراسة عند الرفض؟", f"عمومًا لا: لا تُسترد رسوم {m(150)} بعد بدء معالجة الطلب.")]],
'etudier-au-canada-depuis-le-maroc': [
 [("Faut-il un test de langue ?", "Faut-il un test de langue pour étudier au Canada ?", None), ("Do I need a language test?", "Do I need a language test to study in Canada?", None), ("هل يلزم اختبار لغة؟", "هل يلزم اختبار لغة للدراسة في كندا؟", None)],
 [("Mon conjoint et mes enfants peuvent-ils venir avec moi ?", "Un étudiant peut-il venir au Canada avec son conjoint et ses enfants ?", None), ("Can my spouse and children come with me?", "Can a student bring a spouse and children to Canada?", None), ("هل يمكن أن يرافقني زوجي أو زوجتي وأطفالي؟", "هل يمكن للطالب إحضار زوجه وأطفاله إلى كندا؟", None)]],
'residence-permanente-canada': [
 [("Faut-il déjà vivre au Canada ?", "Faut-il vivre au Canada pour demander la résidence permanente ?", None), ("Do I need to live in Canada already?", "Do I need to live in Canada to apply for permanent residence?", None), ("هل يجب أن أكون مقيمًا في كندا؟", "هل يجب أن أعيش في كندا لطلب الإقامة الدائمة؟", None)],
 [("Peut-on déposer dans plusieurs voies ?", "Peut-on demander la résidence permanente par plusieurs voies ?", None), ("Can I apply through several routes?", "Can I apply for permanent residence through several routes?", None), ("هل يمكن التقديم في عدة مسارات؟", "هل يمكن طلب الإقامة الدائمة عبر عدة مسارات؟", None)],
 [("Ma famille peut-elle venir avec moi ?", "Peut-on inclure sa famille dans la résidence permanente ?", None), ("Can my family come with me?", "Can I include my family in my permanent residence application?", None), ("هل يمكن لعائلتي أن تأتي معي؟", "هل يمكن إدراج عائلتي في طلب الإقامة الدائمة؟", None)]],
'visa-visiteur-super-visa-canada': [
 [("L'assurance médicale est-elle obligatoire ?", "L'assurance médicale est-elle obligatoire pour visiter le Canada ?", None), ("Is medical insurance mandatory?", "Is medical insurance mandatory to visit Canada?", None), ("هل التأمين الصحي إلزامي؟", "هل التأمين الصحي إلزامي لزيارة كندا؟", None)],
 [("Que faire après un refus ?", "Que faire après un refus de visa de visiteur ?", None), ("What should I do after a refusal?", "What should I do if my visitor visa is refused?", None), ("ماذا أفعل بعد الرفض؟", "ماذا أفعل إذا رُفضت تأشيرة الزيارة؟", None)]],
'cout-visa-visiteur-canada': [
 [("Combien coûte la prolongation du séjour ?", "Combien coûte la prolongation d'un séjour de visiteur au Canada ?", None), ("How much does it cost to extend a stay?", "How much does it cost to extend a visitor stay in Canada?", None), ("كم تكلفة تمديد الإقامة؟", "كم تكلفة تمديد إقامة الزائر في كندا؟", None)],
 [("Une famille paie-t-elle moins cher ?", "Une famille paie-t-elle moins cher pour un visa de visiteur ?", None), ("Does a family pay less?", "Does a family pay less for visitor visas?", None), ("هل تدفع العائلة أقل؟", "هل تدفع العائلة أقل لتأشيرة الزيارة؟", None)],
 [("Les frais sont-ils remboursés en cas de refus ?", "Le visa de visiteur est-il remboursé en cas de refus ?", None), ("Are the fees refunded if the application is refused?", "Is the visitor visa fee refunded after a refusal?", None), ("هل تُسترد الرسوم عند الرفض؟", "هل تُسترد رسوم تأشيرة الزيارة عند الرفض؟", None)]],
'immigration-quebec-canada': [
 [("Combien de temps faut-il ?", "Combien de temps faut-il pour immigrer au Québec ?", None), ("How long does it take?", "How long does it take to immigrate to Quebec?", None), ("كم المدة؟", "كم تستغرق الهجرة إلى كيبيك؟", None)],
 [("Faut-il une offre d'emploi ?", "Faut-il une offre d'emploi pour immigrer au Québec ?", None), ("Do I need a job offer?", "Do I need a job offer to immigrate to Quebec?", None), ("هل يلزم عرض عمل؟", "هل يلزم عرض عمل للهجرة إلى كيبيك؟", None)]],
'frais-residence-permanente-canada': [
 [("Peut-on payer en plusieurs fois ?", "Peut-on payer la résidence permanente en plusieurs fois ?", None), ("Can I pay in instalments?", "Can I pay permanent residence fees in instalments?", None), ("هل يمكن الدفع على دفعات؟", "هل يمكن دفع رسوم الإقامة الدائمة على دفعات؟", None)]],
'frais-officiels-immigration-canada': [
 [("Quand ces frais changent-ils ?", "Quand les frais d'IRCC changent-ils ?", None), ("When do these fees change?", "When do IRCC fees change?", None), ("متى تتغير هذه الرسوم؟", "متى تتغير رسوم IRCC؟", None)]],
'budget-immigration-canada': [
 [("Peut-on emprunter l'argent à prouver ?", "Peut-on emprunter l'argent à prouver pour Entrée express ?", None), ("Can I borrow the money for proof of funds?", "Can I borrow the money for Express Entry proof of funds?", None), ("هل يمكن اقتراض المال المطلوب إثباته؟", "هل يمكن اقتراض المال المطلوب إثباته للدخول السريع؟", None)]],
'dossiers-en-attente-ircc': [
 [("Pourquoi IRCC n'a pas encore répondu ?", None, "Le plus souvent, votre demande suit simplement son cours. Sinon, il peut manquer un document, une vérification de sécurité peut être en cours, ou votre programme peut avoir atteint sa cible de l'année."), None, None]],
'citoyennete-canadienne': [
 [("Le temps passé comme étudiant compte-t-il ?", "Le temps passé comme étudiant compte-t-il pour la citoyenneté ?", None), ("Does time spent as a student count?", "Does time spent as a student count for citizenship?", None), ("هل يُحسب الوقت الذي قضيته كطالب؟", "هل يُحسب وقت الدراسة في كندا للجنسية؟", None)],
 [("Puis-je voyager pendant le traitement ?", "Puis-je voyager pendant ma demande de citoyenneté ?", None), ("Can I travel while my application is processed?", "Can I travel while my citizenship application is processed?", None), ("هل يمكنني السفر خلال معالجة الطلب؟", "هل يمكنني السفر خلال معالجة طلب الجنسية؟", None)],
 [("L'examen est-il difficile ?", "L'examen de citoyenneté est-il difficile ?", None), ("Is the test difficult?", "Is the citizenship test difficult?", None), ("هل الاختبار صعب؟", "هل اختبار الجنسية صعب؟", None)]],
'gens-affaires-immigration-canada': [
 [("Obtient-on la résidence permanente tout de suite ?", "Un entrepreneur obtient-il la résidence permanente tout de suite ?", None), ("Do I get permanent residence right away?", "Do entrepreneurs get permanent residence right away?", None), ("هل أحصل على الإقامة الدائمة فورًا؟", "هل يحصل رائد الأعمال على الإقامة الدائمة فورًا؟", None)],
 [("Ma famille peut-elle m'accompagner ?", "Un entrepreneur peut-il venir au Canada avec sa famille ?", None), ("Can my family come with me?", "Can an entrepreneur bring their family to Canada?", None), ("هل يمكن لعائلتي مرافقتي؟", "هل يمكن لرائد الأعمال إحضار عائلته إلى كندا؟", None)],
 [("Peut-on reprendre une entreprise existante ?", "Peut-on immigrer en reprenant une entreprise existante ?", None), ("Can I take over an existing business?", "Can I immigrate by taking over an existing business?", None), ("هل يمكن شراء شركة قائمة؟", "هل يمكن الهجرة بشراء شركة قائمة؟", None)]],
'deroulement-dossier-immigration': [
 [("Combien coûte un accompagnement ?", "Combien coûte un accompagnement avec ATL Canada ?", f"Nos prix commencent à {m(P['vis'])} pour un visa de visiteur, {m(P['etu'])} pour un permis d'études, {m(P['ee'])} pour Entrée express et {m(P['par'])} pour le parrainage d'un conjoint. Taxes et frais du gouvernement en sus. Votre prix final est écrit dans l'entente avant tout paiement."),
  ("How much does support cost?", "How much does it cost to work with ATL Canada?", f"Our prices start at {e(P['vis'])} for a visitor visa, {e(P['etu'])} for a study permit, {e(P['ee'])} for Express Entry and {e(P['par'])} for sponsoring a spouse. Taxes and government fees are extra. Your final price is written in the agreement before any payment."),
  ("كم تكلّف المرافقة؟", "كم تكلّف مرافقة ATL Canada؟", f"تبدأ أسعارنا من {m(P['vis'])} لتأشيرة الزيارة، و{m(P['etu'])} لتصريح الدراسة، و{m(P['ee'])} للدخول السريع، و{m(P['par'])} لكفالة الزوج. وتُضاف الضرائب والرسوم الحكومية. ويُكتب سعرك النهائي في العقد قبل أي دفع.")]],
}
flat = lambda t: re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', '', t)).replace('\u00a0', ' ').replace('\u202f', ' ')).strip()
esc = lambda t: html.escape(t, quote=False)
VIS = re.compile(r'(<details class="faq-item[^>]*>\s*<summary>)((?:(?!</summary>).)*)(</summary>\s*<p>)(.*?)(</p>)', re.S)
LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
rd = lambda p: open(R + p, encoding='utf-8').read()
def path(fr, l):
    f = 'index.html' if fr == 'index' else fr + '/index.html'
    return f if l == 0 else re.search(r'hreflang="' + ('en', 'ar')[l - 1] + r'" href="' + SITE + r'/([^"]*)"', rd(f)).group(1) + 'index.html'
def ar_num(t):  # montants dans le même ordre en arabe
    return re.sub(r'(\d[\d\u00a0]*\u00a0\$)', r'<bdi dir="ltr">\1</bdi>', esc(t))
def setfaq(s, pairs):  # données FAQPage = questions données
    def f(x):
        g = json.loads(x.group(2)); hit = False
        for n in g.get('@graph', []) if isinstance(g, dict) else []:
            if n.get('@type') == 'FAQPage': n['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in pairs]; hit = True
        return x.group(1) + (json.dumps(g, ensure_ascii=False) if hit else x.group(2)) + x.group(3)
    return LD.sub(f, s)
if __name__ == '__main__':
    n = 0
    for fr, items in Q.items():
        for l in range(3):
            todo = [it[l] for it in items if it[l]]
            if not todo: continue
            f = path(fr, l); s = o = rd(f)
            for old, new, ans in todo:
                k = {flat(old), flat(new or old)}; done = [0]
                def vis(x):
                    if flat(x.group(2)) not in k: return x.group(0)
                    done[0] += 1; return x.group(1) + (esc(new) if new else x.group(2)) + x.group(3) + ((ar_num(ans) if l == 2 else esc(ans)) if ans else x.group(4)) + x.group(5)
                s = VIS.sub(vis, s)
                if done[0] != 1: raise SystemExit(f'clear_answers.py : question introuvable ({done[0]}) {f} : {old}')
            s = setfaq(s, [(flat(x[1]), flat(x[3])) for x in VIS.findall(s)])  # données = écran, sans doublon
            if s != o: open(R + f, 'w', encoding='utf-8').write(s); n += 1
    bad = 0
    for f in glob.glob(R + '**/index.html', recursive=True):
        s = open(f, encoding='utf-8').read(); g = [y for x in LD.findall(s) for y in (json.loads(x[1]).get('@graph', []) if x[1].lstrip().startswith('{') else []) if y.get('@type') == 'FAQPage']
        if not g or 'questions' in f: continue
        a, b = [flat(q['name']) for y in g for q in y['mainEntity']], [flat(x[1]) for x in VIS.findall(s)]
        if set(a) != set(b) or len(a) != len(b): bad += 1; print('clear_answers : données sans question à l\'écran', f[len(R):], list(set(a) ^ set(b))[:3])
    print('clear_answers :', n, 'pages,', bad, 'écarts')
