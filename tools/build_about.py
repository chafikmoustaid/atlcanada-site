#!/usr/bin/env python3
"""« À propos » (FR/EN/AR), aux adresses existantes. Gabarit : build_study.gen ; portrait ajouté ensuite par photo_apropos.py. Idempotent.
Faits donnés par Chafik le 28 déc. 2026 : immigré au Canada en 2001, consultant depuis 2019 (il a refusé la phrase « J'aime aider les gens », trop simple). Ne rien ajouter sans lui demander."""
import re, json
from build_study import R, info, a_, gen
prose = lambda *p: '<div class="prose">' + ''.join(f'<p>{x}</p>' for x in p) + '</div>'
REG = 'https://registre.college-ic.ca/Public-Register-FR/Licensee/Profile.aspx?ID=10629'
facts = lambda L: '<link rel="stylesheet" href="/assets/steps.css"><ul class="ab-f">' + ''.join(f'<li><strong>{a}</strong><span>{b}</span></li>' for a, b in L) + '</ul>'
X = {
'fr': dict(home=('/', 'Accueil'), crumb='À propos', title='À propos : consultant réglementé en immigration | ATL Canada',
  desc="Immigré au Canada en 2001 et consultant depuis 2019, Chafik Moustaid dirige ATL Canada (CCIC R705645) et accompagne des clients du monde entier.",
  eb='Clients du monde entier', h1="À propos d'ATL Canada", lede='Un cabinet dirigé par un consultant réglementé qui a lui-même immigré au Canada.',
  wa=('Écrire à Chafik', 'Bonjour, j\'aimerais parler de mon projet au Canada. Mon projet : .'), rdv=('/rendez-vous/', 'Prendre rendez-vous'),
  body=[('J\'ai fait ce chemin avant vous', prose("Je m'appelle Chafik Moustaid. J'ai immigré au Canada en 2001. Je sais ce que c'est que de tout quitter pour recommencer dans un nouveau pays.",
      "Depuis 2019, comme consultant en immigration, je mets cette expérience au service d'étudiants, de travailleurs et de familles du monde entier.",
      f'Je suis consultant réglementé (CRIC), membre du Collège des consultants en immigration et en citoyenneté (CCIC). Mon permis R705645 se vérifie dans le <a href="{REG}" target="_blank" rel="noopener">registre public</a>.')
      + facts([('2001', 'Arrivée au Canada'), ('2019', 'Début comme consultant'), ('3 langues', 'Français, anglais, arabe')])),
   ('Qui nous accompagnons', info([('Étudiants', 'Permis d\'études, prolongation et permis de travail après le diplôme.'), ('Travailleurs', 'Premier permis de travail, renouvellement et changement d\'employeur.'), ('Familles', 'Parrainage d\'un conjoint, d\'un enfant ou de parents, et super visa.'), ('Futurs résidents permanents', 'Entrée express, programmes des provinces et du Québec.'), ('Visiteurs', 'Vacances, visite à des proches ou voyage d\'affaires.'), ('Personnes déjà au Canada', 'Prolonger, changer ou rétablir un statut avant qu\'il soit trop tard.')])),
   ('Notre façon de travailler', prose('Nous commençons par vous écouter. Ensuite, nous vous disons franchement ce qui est réaliste, ce qu\'il faut préparer et combien cela coûte.', 'Le prix est écrit dans une entente que vous signez avant tout paiement. Voyez ' + a_('/deroulement-dossier-immigration/', 'les six étapes d\'un dossier') + ' et ' + a_('/honoraires/', 'nos honoraires') + '.')),
   ('Ce que nous ne faisons pas', prose('Nous ne garantissons ni un résultat ni un délai : la décision appartient uniquement à IRCC et aux autorités du Québec.', 'Nous ne promettons pas d\'offre d\'emploi et nous n\'achetons pas de documents. Si une voie n\'est pas réaliste pour vous, nous vous le disons.'))],
  fh='Questions fréquentes', faq=[('ATL Canada est-il un cabinet réglementé ?', 'Oui. Il est dirigé par Chafik Moustaid, consultant réglementé en immigration canadienne (CCIC R705645). Son permis se vérifie au registre public du Collège.'),
   ('Qui est Chafik Moustaid ?', 'Le consultant réglementé (CRIC) qui dirige ATL Canada. Il a immigré au Canada en 2001 et il est consultant en immigration depuis 2019.'),
   ('Dans quels pays acceptez-vous des clients ?', 'Partout dans le monde, toutes nationalités confondues, y compris les personnes déjà au Canada.'),
   ('Où sont vos bureaux ?', 'À Montréal (8405, boulevard Viau, Québec H1R 2T6) et à Casablanca (325 Emile Zola, à titre indicatif). Les consultations se font à distance, par téléphone, WhatsApp ou Teams.'),
   ('En quelle langue se fait le suivi ?', 'En français, en anglais et en arabe, à votre choix.')],
  rel=[('/deroulement-dossier-immigration/', "Déroulement d'un dossier"), ('/evaluer-mon-dossier/', 'Évaluer mon dossier'), ('/honoraires/', 'Nos honoraires')], upd='Dernière mise à jour : 28 décembre 2026.'),
'en': dict(home=('/en/', 'Home'), crumb='About', title='About ATL Canada: a regulated immigration consultant | ATL Canada',
  desc='An immigrant to Canada himself in 2001 and a consultant since 2019, Chafik Moustaid leads ATL Canada (RCIC R705645) and supports clients worldwide.',
  eb='Clients worldwide', h1='About ATL Canada', lede='A firm led by a regulated consultant who immigrated to Canada himself.',
  wa=('Write to Chafik', 'Hello, I would like to talk about my plans for Canada. My project: .'), rdv=('/en/book-consultation/', 'Book a consultation'),
  body=[('I took this road before you', prose('My name is Chafik Moustaid. I immigrated to Canada in 2001. I know what it is like to leave everything and start again in a new country.',
      'Since 2019, as an immigration consultant, I have put that experience to work for students, workers and families around the world.',
      f'I am a Regulated Canadian Immigration Consultant (RCIC) and a member of the College of Immigration and Citizenship Consultants (CICC). My licence R705645 can be checked in the <a href="{REG}" target="_blank" rel="noopener">public register</a>.')
      + facts([('2001', 'Arrived in Canada'), ('2019', 'Started as a consultant'), ('3 languages', 'English, French, Arabic')])),
   ('Who we support', info([('Students', 'Study permits, extensions and work permits after graduation.'), ('Workers', 'First work permit, renewal and change of employer.'), ('Families', 'Sponsoring a spouse, a child or parents, and the super visa.'), ('Future permanent residents', 'Express Entry, provincial and Quebec programs.'), ('Visitors', 'Holidays, visiting relatives or business trips.'), ('People already in Canada', 'Extending, changing or restoring status before it is too late.')])),
   ('How we work', prose('We start by listening to you. Then we tell you frankly what is realistic, what to prepare and what it costs.', 'The price is written in an agreement that you sign before any payment. See ' + a_('/en/case-process/', 'the six steps of a case') + ' and ' + a_('/en/fees/', 'our fees') + '.')),
   ('What we do not do', prose('We do not guarantee a result or a timeline: the decision belongs solely to IRCC and the Quebec authorities.', 'We do not promise job offers and we do not buy documents. If a route is not realistic for you, we tell you.'))],
  fh='Frequently asked questions', faq=[('Is ATL Canada a regulated firm?', "Yes. It is led by Chafik Moustaid, a regulated Canadian immigration consultant (RCIC R705645). His licence can be checked in the College's public register."),
   ('Who is Chafik Moustaid?', 'The regulated consultant (RCIC) who leads ATL Canada. He immigrated to Canada in 2001 and has been an immigration consultant since 2019.'),
   ('Which countries do you accept clients from?', 'Anywhere in the world, all nationalities, including people already in Canada.'),
   ('Where are your offices?', 'In Montréal (8405, boulevard Viau, Québec H1R 2T6) and Casablanca (325 Emile Zola, for reference only). Consultations are held remotely, by phone, WhatsApp or Teams.'),
   ('Which languages do you work in?', 'English, French and Arabic, as you prefer.')],
  rel=[('/en/case-process/', 'How a case works'), ('/en/evaluate-my-case/', 'Assess my case'), ('/en/fees/', 'Our fees')], upd='Last updated: December 28, 2026.'),
'ar': dict(home=('/ar/', 'الرئيسية'), crumb='من نحن', title='من نحن: ATL Canada مستشار هجرة مرخَّص | ATL Canada',
  desc='هاجر شفيق مستعد إلى كندا سنة 2001 ويعمل مستشارًا منذ 2019. يدير ATL Canada (ترخيص R705645) ويرافق زبناء من كل أنحاء العالم.',
  eb='زبناء من كل أنحاء العالم', h1='من نحن', lede='مكتب يديره مستشار مرخَّص هاجر هو نفسه إلى كندا.',
  wa=('راسل شفيق', 'مرحبا، أود التحدث عن مشروعي في كندا. مشروعي: .'), rdv=('/ar/book-consultation/', 'احجز موعدًا'),
  body=[('سلكتُ هذا الطريق قبلك', prose('اسمي شفيق مستعد. هاجرت إلى كندا سنة 2001، وأعرف معنى أن تترك كل شيء لتبدأ من جديد في بلد آخر.',
      'ومنذ 2019، أضع هذه التجربة، بصفتي مستشارًا في الهجرة، في خدمة الطلاب والعمال والعائلات من كل أنحاء العالم.',
      f'أنا مستشار هجرة كندي مرخَّص (CRIC)، وعضو في الهيئة الكندية لمستشاري الهجرة والمواطنة (CICC/CCIC). يمكنك التحقق من ترخيصي رقم R705645 في <a href="{REG}" target="_blank" rel="noopener">السجل العمومي</a>.')
      + facts([('2001', 'الوصول إلى كندا'), ('2019', 'بداية العمل مستشارًا'), ('3 لغات', 'العربية والفرنسية والإنجليزية')])),
   ('من نرافق؟', info([('الطلاب', 'تصريح الدراسة وتمديده وتصريح العمل بعد التخرج.'), ('العمال', 'أول تصريح عمل وتجديده وتغيير صاحب العمل.'), ('العائلات', 'كفالة الزوج أو الأبناء أو الوالدين، والتأشيرة الممتازة.'), ('الراغبون في الإقامة الدائمة', 'الدخول السريع وبرامج المقاطعات وكيبيك.'), ('الزوار', 'عطلة أو زيارة الأقارب أو رحلة عمل.'), ('المقيمون في كندا', 'تمديد الوضع أو تغييره أو استعادته قبل فوات الأوان.')])),
   ('طريقة عملنا', prose('نبدأ بالاستماع إليك، ثم نخبرك بصراحة بما هو واقعي وبما يجب تحضيره وبالتكلفة.', 'يُكتب السعر في عقد توقّعه قبل أي دفع. اطّلع على ' + a_('/ar/case-process/', 'مراحل الملف الست') + ' وعلى ' + a_('/ar/fees/', 'أتعابنا') + '.')),
   ('ما لا نفعله', prose('لا نضمن نتيجة ولا مدة، فالقرار يعود حصريًا إلى IRCC وسلطات كيبيك.', 'لا نعد بعقد عمل ولا نشتري وثائق. وإذا لم يكن المسار واقعيًا لك، نخبرك بذلك بصراحة.'))],
  fh='أسئلة شائعة', faq=[('هل ATL Canada مكتب مرخَّص؟', 'نعم. يديره شفيق مستعد، مستشار هجرة كندي مرخَّص (CCIC R705645)، ويمكن التحقق من ترخيصه في السجل العمومي للهيئة.'),
   ('من هو شفيق مستعد؟', 'المستشار المرخَّص (CRIC) الذي يدير ATL Canada. هاجر إلى كندا سنة 2001 ويعمل مستشارًا في الهجرة منذ 2019.'),
   ('من أي بلدان تقبلون الزبناء؟', 'من أي مكان في العالم ومن جميع الجنسيات، بمن فيهم المقيمون في كندا.'),
   ('أين مكاتبكم؟', 'في مونتريال (8405, boulevard Viau, Québec H1R 2T6) وفي الدار البيضاء (325 Emile Zola، للاستئناس فقط). وتتم الاستشارات عن بُعد بالهاتف أو واتساب أو Teams.'),
   ('بأي لغات تعملون؟', 'بالعربية والفرنسية والإنجليزية، حسب اختيارك.')],
  rel=[('/ar/case-process/', 'مراحل الملف'), ('/ar/evaluate-my-case/', 'قيّم ملفك'), ('/ar/fees/', 'أتعابنا')], upd='آخر تحديث: 28 ديسمبر 2026.')}
DST = {'fr': 'a-propos/', 'en': 'en/about/', 'ar': 'ar/about/'}
gen(X, DST, '2026-12-28')
for l, d in DST.items():  # page « À propos » pour les moteurs : liée à la personne
    f = R + d + 'index.html'; s = open(f, encoding='utf-8').read()
    def fix(m):
        g = json.loads(m.group(2))
        for n in g['@graph']:
            if n['@type'] == 'WebPage': n['@type'] = 'AboutPage'; n['mainEntity'] = {'@id': 'https://www.atlcanada.com/#chafik-moustaid'}
        return m.group(1) + json.dumps(g, ensure_ascii=False) + m.group(3)
    open(f, 'w', encoding='utf-8').write(re.sub(r'(ld\+json">)(.*?)(</script>)', fix, s, count=1, flags=re.S))
print('build_about : 3 pages')
