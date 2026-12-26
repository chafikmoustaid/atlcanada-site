#!/usr/bin/env python3
"""Pages par pays : Algérie, Tunisie, Sénégal (FR/EN/AR), bâties sur le gabarit de la page Permis de travail. Lancé par postprocess.sh après build_renewal ; idempotent.
Faits vérifiés le 24 déc. 2026 (canada.ca) : certificats de police par pays, villes des centres de réception des demandes de visa, liste des 33 pays du projet pilote
pour étudiants francophones (Tunisie et Sénégal oui, Algérie non), AVE conditionnelle réservée au Maroc et aux Seychelles en Afrique. Honoraires lus dans /honoraires/."""
import re, os, json, html
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
SITE = 'https://www.atlcanada.com'; ISO = '2026-12-24'; e = lambda t: html.escape(t, quote=True)
SRC = {'fr': 'permis-de-travail-canada/', 'en': 'en/work-permit/', 'ar': 'ar/work-permit/'}
SLUG = {
 'ma': ('maroc/', 'immigrate-from-morocco/'),  # la page française /maroc/ est écrite à la main : seules les versions EN et AR sont générées  # un pays retiré d'ici n'a plus de page (dz mis en pause à la demande de Chafik le 24 déc. 2026)
 'tn': ('immigrer-canada-tunisie/', 'immigrate-from-tunisia/'), 'sn': ('immigrer-canada-senegal/', 'immigrate-from-senegal/')}
path = lambda c, l: SLUG[c][0] if l == 'fr' else l + '/' + SLUG[c][1]
NAME = {'fr': {'dz': 'Algérie', 'tn': 'Tunisie', 'sn': 'Sénégal', 'ma': 'Maroc'}, 'en': {'ma': 'Morocco', 'dz': 'Algeria', 'tn': 'Tunisia', 'sn': 'Senegal'}, 'ar': {'ma': 'المغرب', 'dz': 'الجزائر', 'tn': 'تونس', 'sn': 'السنغال'}}
fees = open(R + 'honoraires/index.html', encoding='utf-8').read().replace('\u00a0', ' ')
def fee(k):
    m = re.search(r'<td>' + re.escape(k) + r'</td><td[^>]*>\s*([\d ]+?) \$', fees)
    if not m: raise SystemExit('build_countries.py : prix introuvable : ' + k)
    return m.group(1)
F = [fee(k) for k in ("Permis d'études", "Permis de travail exempté d'EIMT", 'Entrée express : profil et demande de résidence permanente', "Parrainage d'un époux ou conjoint", 'Visa de visiteur')]
info = lambda items: '<div class="info-grid">' + ''.join(f'<div class="info"><h3>{a}</h3><p>{b}</p></div>' for a, b in items) + '</div>'
steps = lambda items: '<ol class="steps">\n' + ''.join(f'<li><span>{x}</span></li>\n' for x in items) + '</ol>'
sec = lambda alt, t, b: f'<section class="sp{" alt" if alt else ""}"><div class="wrap"><h2>{t}</h2>\n{b}\n</div></section>\n'
money = lambda x, l: '$' + x.replace(' ', ',') if l == 'en' else ('<bdi dir="ltr">' + x.replace(' ', '\u00a0') + '\u00a0$</bdi>' if l == 'ar' else x.replace(' ', '\u00a0') + '\u00a0$')
def cards(l, items):  # (titre, texte, lien, prix)
    lab = {'fr': 'Honoraires à partir de ', 'en': 'Our fees start at ', 'ar': 'أتعابنا ابتداءً من '}[l]; go = {'fr': 'En savoir plus →', 'en': 'Learn more →', 'ar': 'اعرف المزيد ←'}[l]
    return '<div class="cards">' + ''.join(f'<a class="card card-link" href="{u}"><h3>{a}</h3><p>{b}</p><p style="margin-top:10px"><strong>{lab}{money(F[i], l)}</strong></p><span class="go">{go}</span></a>' for i, (a, b, u) in enumerate(items)) + '</div>'

# Ce qui change d'un pays à l'autre
D = {
'fr': {
 'dz': dict(de="d'Algérie", dep="depuis l'Algérie", hab='algériens', ville='Alger', h=6, he=5,
   police="Le document demandé est le <strong>bulletin n° 3</strong> du casier judiciaire. Vous pouvez le demander en ligne, sur le site du ministère de la Justice. S'il est délivré en arabe, prévoyez une traduction à vos frais.",
   etu="L'Algérie ne fait pas partie des 33 pays du projet pilote pour étudiants francophones. Vous passez donc par le permis d'études classique : lettre d'admission, lettre d'attestation dans la plupart des cas et preuves de fonds.",
   piege=('Compter sur le programme réservé aux francophones', "Le projet pilote d'études en français hors Québec n'est pas ouvert aux citoyens algériens. Mieux vaut le savoir avant de choisir une école."),
   q=("Les Algériens peuvent-ils profiter du projet pilote pour étudiants francophones ?", "Non. L'Algérie n'est pas dans la liste des pays admissibles. Le permis d'études classique reste ouvert, partout au Canada.")),
 'tn': dict(de='de Tunisie', dep='depuis la Tunisie', hab='tunisiens', ville='Tunis', h=6, he=5,
   police="Le document demandé est le <strong>bulletin n° 3</strong>. Il se demande au poste de police ou en ligne, sur le site du ministère de l'Intérieur, avec votre carte d'identité et un extrait de naissance. La demande en ligne reste possible si vous vivez déjà à l'étranger.",
   etu="La Tunisie fait partie des 33 pays du projet pilote pour étudiants francophones. Il vise des études postsecondaires d'au moins deux ans, données surtout en français, dans un établissement participant hors Québec. Il faut un niveau 5 en français (NCLC) et vivre hors du Canada au moment de la demande.",
   piege=("Choisir une école qui ne participe pas au projet pilote", "La lettre d'admission doit mentionner le projet pilote et venir d'un établissement participant. Sinon, votre demande suit les règles du permis d'études classique."),
   q=("Les Tunisiens peuvent-ils profiter du projet pilote pour étudiants francophones ?", "Oui. La Tunisie est dans la liste des pays admissibles. Le nombre de demandes acceptées est limité chaque année et l'établissement doit participer au projet pilote.")),
 'sn': dict(de='du Sénégal', dep='depuis le Sénégal', hab='sénégalais', ville='Dakar', h=5, he=4,
   police="Le document demandé est le <strong>bulletin n° 3</strong> du casier judiciaire. Il se demande en personne, au tribunal de votre région de résidence, avec une copie certifiée de votre carte d'identité ou de votre acte de naissance.",
   etu="Le Sénégal fait partie des 33 pays du projet pilote pour étudiants francophones. Il vise des études postsecondaires d'au moins deux ans, données surtout en français, dans un établissement participant hors Québec. Il faut un niveau 5 en français (NCLC) et vivre hors du Canada au moment de la demande.",
   piege=("Attendre pour le casier judiciaire", "Au Sénégal, la demande se fait en personne au tribunal de votre région. Si vous êtes déjà à l'étranger, organisez-la tôt avec un proche ou votre consulat."),
   q=("Les Sénégalais peuvent-ils profiter du projet pilote pour étudiants francophones ?", "Oui. Le Sénégal est dans la liste des pays admissibles. Le nombre de demandes acceptées est limité chaque année et l'établissement doit participer au projet pilote.")) },
'en': {
 'dz': dict(hab='Algerian', ville='Algiers', h=6, he=5,
   police='The document you need is <strong>Bulletin No. 3</strong> of the criminal record. You can request it online, on the Ministry of Justice website. If it is issued in Arabic, plan for a translation at your own expense.',
   etu='Algeria is not one of the 33 countries in the pilot for French-speaking students. You therefore use the regular study permit: letter of acceptance, attestation letter in most cases, and proof of funds.',
   piege=('Counting on the program for French speakers', 'The pilot for studies in French outside Quebec is not open to Algerian citizens. It is better to know this before choosing a school.'),
   q=('Can Algerians use the pilot for French-speaking students?', 'No. Algeria is not on the list of eligible countries. The regular study permit remains open, anywhere in Canada.')),
 'tn': dict(hab='Tunisian', ville='Tunis', h=6, he=5,
   police='The document you need is <strong>Bulletin No. 3</strong>. You request it at a police station or online, on the Ministry of the Interior website, with your ID card and a birth certificate. You can still apply online if you already live abroad.',
   etu='Tunisia is one of the 33 countries in the pilot for French-speaking students. It covers post-secondary studies of at least two years, given mainly in French, at a participating institution outside Quebec. You need level 5 in French (NCLC) and must live outside Canada when you apply.',
   piege=('Choosing a school that is not in the pilot', 'The letter of acceptance must mention the pilot and come from a participating institution. Otherwise, your application follows the regular study permit rules.'),
   q=('Can Tunisians use the pilot for French-speaking students?', 'Yes. Tunisia is on the list of eligible countries. The number of applications accepted each year is limited, and the institution must take part in the pilot.')),
 'sn': dict(hab='Senegalese', ville='Dakar', h=5, he=4,
   police='The document you need is <strong>Bulletin No. 3</strong> of the criminal record. You request it in person at the court of your region of residence, with a certified copy of your ID card or birth certificate.',
   etu='Senegal is one of the 33 countries in the pilot for French-speaking students. It covers post-secondary studies of at least two years, given mainly in French, at a participating institution outside Quebec. You need level 5 in French (NCLC) and must live outside Canada when you apply.',
   piege=('Leaving the police certificate until last', 'In Senegal, you apply in person at the court of your region. If you are already abroad, arrange it early with a relative or your consulate.'),
   q=('Can Senegalese citizens use the pilot for French-speaking students?', 'Yes. Senegal is on the list of eligible countries. The number of applications accepted each year is limited, and the institution must take part in the pilot.')) },
'ar': {
 'dz': dict(hab='الجزائريين', ville='الجزائر العاصمة', h=6, he=5,
   police='الوثيقة المطلوبة هي <strong>صحيفة السوابق القضائية رقم 3</strong> (Bulletin n° 3). يمكنك طلبها عبر الإنترنت على موقع وزارة العدل. وإذا سُلِّمت بالعربية، فاحسب حساب ترجمتها على نفقتك.',
   etu='الجزائر ليست ضمن البلدان الـ33 في المشروع التجريبي للطلبة الناطقين بالفرنسية. لذلك تتبع مسار تصريح الدراسة العادي: رسالة قبول، ورسالة تصديق في معظم الحالات، وما يثبت الموارد المالية.',
   piege=('الاعتماد على البرنامج المخصص للناطقين بالفرنسية', 'المشروع التجريبي للدراسة بالفرنسية خارج كيبيك غير مفتوح للمواطنين الجزائريين. من الأفضل معرفة ذلك قبل اختيار المؤسسة.'),
   q=('هل يستفيد الجزائريون من المشروع التجريبي للطلبة الناطقين بالفرنسية؟', 'لا. الجزائر ليست في قائمة البلدان المؤهلة. ويبقى تصريح الدراسة العادي متاحًا في جميع أنحاء كندا.')),
 'tn': dict(hab='التونسيين', ville='تونس العاصمة', h=6, he=5,
   police='الوثيقة المطلوبة هي <strong>البطاقة عدد 3</strong> (Bulletin n° 3). تُطلب من مركز الشرطة أو عبر موقع وزارة الداخلية، مع بطاقة التعريف ومضمون ولادة. ويبقى الطلب عبر الإنترنت ممكنًا إذا كنت تعيش خارج تونس.',
   etu='تونس من البلدان الـ33 في المشروع التجريبي للطلبة الناطقين بالفرنسية. ويخص الدراسات ما بعد الثانوية لمدة سنتين على الأقل، المقدَّمة أساسًا بالفرنسية، في مؤسسة مشارِكة خارج كيبيك. ويُشترط المستوى 5 في الفرنسية (NCLC) والإقامة خارج كندا عند تقديم الطلب.',
   piege=('اختيار مؤسسة غير مشارِكة في المشروع', 'يجب أن تذكر رسالة القبول المشروع التجريبي وأن تصدر عن مؤسسة مشارِكة. وإلا فإن طلبك يخضع لقواعد تصريح الدراسة العادي.'),
   q=('هل يستفيد التونسيون من المشروع التجريبي للطلبة الناطقين بالفرنسية؟', 'نعم. تونس في قائمة البلدان المؤهلة. وعدد الطلبات المقبولة محدود كل سنة، ويجب أن تكون المؤسسة مشارِكة في المشروع.')),
 'sn': dict(hab='السنغاليين', ville='داكار', h=5, he=4,
   police='الوثيقة المطلوبة هي <strong>صحيفة السوابق القضائية رقم 3</strong> (Bulletin n° 3). تُطلب حضوريًا من محكمة منطقة إقامتك، مع نسخة مصادق عليها من بطاقة الهوية أو عقد الميلاد.',
   etu='السنغال من البلدان الـ33 في المشروع التجريبي للطلبة الناطقين بالفرنسية. ويخص الدراسات ما بعد الثانوية لمدة سنتين على الأقل، المقدَّمة أساسًا بالفرنسية، في مؤسسة مشارِكة خارج كيبيك. ويُشترط المستوى 5 في الفرنسية (NCLC) والإقامة خارج كندا عند تقديم الطلب.',
   piege=('تأجيل طلب صحيفة السوابق', 'في السنغال، يُقدَّم الطلب حضوريًا في محكمة منطقتك. إذا كنت خارج البلد، فرتّب الأمر مبكرًا مع أحد أقاربك أو مع القنصلية.'),
   q=('هل يستفيد السنغاليون من المشروع التجريبي للطلبة الناطقين بالفرنسية؟', 'نعم. السنغال في قائمة البلدان المؤهلة. وعدد الطلبات المقبولة محدود كل سنة، ويجب أن تكون المؤسسة مشارِكة في المشروع.')) }}

# Maroc : AVE possible, fiche anthropométrique, bureau à Casablanca (canada.ca, vérifié le 25 déc. 2026)
D['fr']['ma'] = dict(de='du Maroc', dep='depuis le Maroc', hab='marocains', ville='Casablanca', h=0, he=0, police='', etu='', piege=('', ''), q=('', ''))
D['en']['ma'] = dict(hab='Moroccan', ville='Casablanca', h=0, he=0,
   police='For permanent residence, the document you need is the <strong>fiche anthropométrique</strong>, issued by the police. Bulletin No. 3 from the court is not accepted. <a href="/en/moroccan-documents/" style="text-decoration:underline">See our guide to Moroccan documents</a>.',
   etu='Morocco is one of the 33 countries in the pilot for French-speaking students. It covers post-secondary studies of at least two years, given mainly in French, at a participating institution outside Quebec. You need level 5 in French (NCLC) and must live outside Canada when you apply.',
   piege=('Sending Bulletin No. 3 instead of the fiche anthropométrique', 'This is a common mix-up in Moroccan files. The bulletin from the court covers only your city of residence, so it is refused.'),
   q=('Can Moroccans use the pilot for French-speaking students?', 'Yes. Morocco is on the list of eligible countries. The number of applications accepted each year is limited, and the institution must take part in the pilot.'))
D['ar']['ma'] = dict(hab='المغاربة', ville='الدار البيضاء', h=0, he=0,
   police='الوثيقة المطلوبة للإقامة الدائمة هي <strong>البطاقة الأنتروبومترية</strong> (fiche anthropométrique) التي تسلمها الشرطة. أما السجل العدلي رقم 3 الصادر عن المحكمة فلا يُقبل. <a href="/ar/moroccan-documents/" style="text-decoration:underline">اطّلع على دليل الوثائق المغربية</a>.',
   etu='المغرب من البلدان الـ33 في المشروع التجريبي للطلبة الناطقين بالفرنسية. ويخص الدراسات ما بعد الثانوية لمدة سنتين على الأقل، المقدَّمة أساسًا بالفرنسية، في مؤسسة مشارِكة خارج كيبيك. ويُشترط المستوى 5 في الفرنسية (NCLC) والإقامة خارج كندا عند تقديم الطلب.',
   piege=('إرسال السجل العدلي رقم 3 بدل البطاقة الأنتروبومترية', 'خلط شائع في الملفات المغربية. فالسجل الصادر عن المحكمة لا يغطي إلا مدينة إقامتك، ولذلك يُرفض.'),
   q=('هل يستفيد المغاربة من المشروع التجريبي للطلبة الناطقين بالفرنسية؟', 'نعم. المغرب في قائمة البلدان المؤهلة. وعدد الطلبات المقبولة محدود كل سنة، ويجب أن تكون المؤسسة مشارِكة في المشروع.'))
MA = {
 'en': dict(desc='Study, work, permanent residence or a visit to Canada from Morocco: visa or eTA, fiche anthropométrique, biometrics, and our starting fees.',
   eb='Morocco · Casablanca and Montréal', lede='Do you live in Morocco and have Canada in mind? ATL Canada prepares your project with you, remotely or at our Casablanca office by appointment, from the first call until the application is submitted.',
   visa=('Visa or eTA, depending on your history', 'You generally need a visa to visit Canada. If you have held a Canadian visa in the last 10 years, or hold a valid U.S. non-immigrant visa, an electronic travel authorization (eTA) may be enough for a visit when you arrive by air.'),
   bio=('Biometrics by appointment', 'VFS Global records your fingerprints and photo in Morocco. You book the appointment online.'),
   how='How it works', step='You write to us on WhatsApp or book a consultation, by phone, by video or at our Casablanca office. We choose a time that suits you.',
   faqv=('Do Moroccan citizens need a visa for Canada?', 'Generally, yes: a visitor visa, or a study or work permit, with biometrics in most cases. There is one exception for a visit by air: an eTA may be enough if you have held a Canadian visa in the last 10 years or hold a valid U.S. non-immigrant visa.'),
   faqb=('Where do I give my fingerprints in Morocco?', 'At a VFS Global centre, by appointment booked online.'),
   faqo=('Do I have to come to your office?', 'No. Everything can be done remotely, by phone, WhatsApp or video call, in French, English or Arabic. If you prefer to meet us, our Casablanca office receives you by appointment.')),
 'ar': dict(desc='الدراسة أو العمل أو الإقامة الدائمة أو الزيارة في كندا من المغرب: التأشيرة أو الإذن الإلكتروني، والبطاقة الأنتروبومترية، والبصمات، وأسعارنا الابتدائية.',
   eb='المغرب · الدار البيضاء ومونتريال', lede='هل تعيش في المغرب وتفكر في كندا؟ يُعدّ ATL Canada مشروعك معك، عن بُعد أو في مكتبنا بالدار البيضاء بموعد مسبق، من أول مكالمة حتى تقديم الملف.',
   visa=('التأشيرة أو الإذن الإلكتروني حسب وضعك', 'تحتاج عمومًا إلى تأشيرة لزيارة كندا. وإذا سبق أن حصلت على تأشيرة كندية خلال السنوات العشر الأخيرة، أو كانت لديك تأشيرة أمريكية سارية لغير المهاجرين، فقد يكفيك الإذن الإلكتروني للسفر (eTA) للزيارة عند الوصول جوًا.'),
   bio=('البصمات بموعد مسبق', 'يسجّل مركز VFS Global بصماتك وصورتك في المغرب. ويُحجز الموعد عبر الإنترنت.'),
   how='كيف نعمل معك', step='تراسلنا عبر واتساب أو تحجز موعدًا، بالهاتف أو بمكالمة فيديو أو في مكتبنا بالدار البيضاء. نختار وقتًا يناسبك.',
   faqv=('هل يحتاج المغاربة إلى تأشيرة لكندا؟', 'عمومًا نعم: تأشيرة زيارة، أو تصريح دراسة أو عمل، مع البيانات البيومترية في معظم الحالات. وهناك استثناء للزيارة جوًا: قد يكفي الإذن الإلكتروني إذا سبق أن حصلت على تأشيرة كندية خلال السنوات العشر الأخيرة أو كانت لديك تأشيرة أمريكية سارية لغير المهاجرين.'),
   faqb=('أين أقدّم بصماتي في المغرب؟', 'في مركز VFS Global، بموعد مسبق يُحجز عبر الإنترنت.'),
   faqo=('هل يجب أن أحضر إلى مكتبكم؟', 'لا. يمكن إنجاز كل شيء عن بُعد، بالهاتف أو واتساب أو مكالمة فيديو، بالعربية أو الفرنسية أو الإنجليزية. وإذا فضّلت اللقاء، فمكتبنا بالدار البيضاء يستقبلك بموعد مسبق.'))}
def content(c, l):
    x = base(c, l)
    if c != 'ma' or l == 'fr': return x
    m, d = MA[l], D[l]['ma']; b = x['body']; x.update(desc=m['desc'], eb=m['eb'], lede=m['lede'], upd=x['upd'].replace('24', '25'))
    b[1] = (b[1][0], info([m['visa'], m['bio'], ({'en': 'The police certificate', 'ar': 'شهادة الشرطة'}[l], d['police']), ({'en': 'Studying in French', 'ar': 'الدراسة بالفرنسية'}[l], d['etu'])]))
    b[2] = (m['how'], re.sub(r'<li><span>.*?</span></li>', lambda k: f"<li><span>{m['step']}</span></li>", b[2][1], count=1))
    x['faq'] = [m['faqv'], d['q'], m['faqb'], m['faqo'], x['faq'][4]]
    return x

def base(c, l):
    d, N = D[l][c], NAME[l][c]
    if l == 'fr': return dict(
      title=f"Immigrer au Canada {d['dep']} : études, travail, RP | ATL Canada", desc=f"Études, travail, résidence permanente ou visite au Canada {d['dep']} : les voies ouvertes, le casier judiciaire, la biométrie à {d['ville']} et nos prix de départ.",
      crumb=f"Immigrer {d['dep']}", eb=f'{N} · Consultation à distance', h1=f"Immigrer au Canada {d['dep']}, avec un consultant réglementé",
      lede=f"Vous vivez en {N} et vous pensez au Canada ? ATL Canada prépare votre projet à distance, du premier appel jusqu'au dépôt du dossier." if c != 'sn' else "Vous vivez au Sénégal et vous pensez au Canada ? ATL Canada prépare votre projet à distance, du premier appel jusqu'au dépôt du dossier.",
      upd='Dernière mise à jour : 24 décembre 2026.',
      body=[('Quelle voie pour votre projet ?', cards('fr', [
          ('Étudier au Canada', "Un collège ou une université, puis, selon le programme, un permis de travail postdiplôme.", '/permis-etudes-canada-maroc/'),
          ('Travailler au Canada', "Avec une offre d'emploi hors Québec et un niveau intermédiaire à l'oral en français, votre employeur peut souvent éviter l'EIMT grâce à la Mobilité francophone.", '/permis-de-travail-canada/'),
          ('Résidence permanente', "Le français rapporte des points dans Entrée express, et des tirages sont réservés aux candidats francophones.", '/entree-express-canada/'),
          ('Rejoindre sa famille', "Conjoint, conjoint de fait, enfants à charge, parents ou grands-parents.", '/parrainage-familial-canada/'),
          ('Visiter le Canada', "Visa de visiteur pour un séjour, ou super visa pour les parents et grands-parents.", '/visa-visiteur-super-visa-canada/')])),
        (f"Ce qui est propre aux candidats {d['hab']}", info([
          ('Un visa avant le départ', "Les citoyens " + d['hab'] + " doivent obtenir un visa pour visiter le Canada. L'autorisation de voyage électronique (AVE) ne le remplace pas."),
          (f"La biométrie à {d['ville']}", f"Les empreintes et la photo se donnent au centre de réception des demandes de visa de {d['ville']}. Le rendez-vous est gratuit : ne payez personne pour l'obtenir."),
          ('Le certificat de police', d['police']), ('Les études en français', d['etu'])])),
        ('Comment ça se passe à distance', steps([
          f"Vous nous écrivez sur WhatsApp ou vous prenez rendez-vous. {'Dakar' if c == 'sn' else d['ville']} a {d['h']} heures d'avance sur Montréal en hiver et {d['he']} en été : nous choisissons une heure qui vous convient.",
          "Pendant la consultation, nous regardons votre profil et nous vous disons quelles voies sont réalistes.", "Vous recevez un prix écrit et une liste de documents adaptée à votre dossier.",
          "Vous envoyez vos pièces en ligne. Nous les vérifions, puis nous préparons et déposons la demande.", "Nous suivons le dossier avec vous jusqu'à la décision."])),
        ('Les erreurs à éviter', info([d['piege'],
          ('Payer un intermédiaire non autorisé', "Seuls un consultant réglementé, un avocat ou un notaire du Québec peuvent vous représenter contre rémunération. Vérifiez toujours le numéro de permis."),
          ('Déposer un dossier incomplet', "Une preuve de fonds mal expliquée ou un document non traduit suffit souvent à causer un refus.")]))],
      faq=[(f"Les citoyens {d['hab']} ont-ils besoin d'un visa pour le Canada ?", "Oui. Il faut un visa de visiteur, ou un permis d'études ou de travail, obtenu avant le départ, ainsi que des données biométriques dans la plupart des cas."), d['q'],
        (f"Où donner ses empreintes {d['dep']} ?", f"Au centre de réception des demandes de visa de {d['ville']}, sur rendez-vous. La prise de rendez-vous est gratuite."),
        ('Faut-il venir à votre bureau ?', "Non. Tout peut se faire à distance, par téléphone, par WhatsApp ou en visioconférence, en français, en anglais ou en arabe."),
        ('Garantissez-vous le résultat ?', "Non. La décision appartient uniquement aux autorités canadiennes. Notre rôle est de présenter un dossier complet et honnête.")])
    if l == 'en': return dict(
      title=f'Immigrate to Canada from {N}: study, work, PR | ATL Canada', desc=f"Study, work, permanent residence or a visit to Canada from {N}: your options, the police certificate, biometrics in {d['ville']} and our starting fees.",
      crumb=f'Immigrate from {N}', eb=f'{N} · Remote consultation', h1=f'Immigrate to Canada from {N}, with a regulated consultant',
      lede=f'Do you live in {N} and have Canada in mind? ATL Canada prepares your project remotely, from the first call until the application is submitted.', upd='Last updated: December 24, 2026.',
      body=[('Which route for your project?', cards('en', [
          ('Study in Canada', 'A college or a university and then, depending on the program, a post-graduation work permit.', '/en/study-permit/'),
          ('Work in Canada', 'With a job offer outside Quebec and intermediate spoken French, your employer can often avoid the LMIA through Francophone Mobility.', '/en/work-permit/'),
          ('Permanent residence', 'French earns points in Express Entry, and some draws are reserved for French-speaking candidates.', '/en/express-entry/'),
          ('Join your family', 'Spouse, common-law partner, dependent children, parents or grandparents.', '/en/family-sponsorship/'),
          ('Visit Canada', 'A visitor visa for a stay, or a super visa for parents and grandparents.', '/en/visitor-visa/')])),
        (f"What is specific to {d['hab']} applicants", info([
          ('A visa before you travel', f"{d['hab']} citizens must get a visa to visit Canada. The electronic travel authorization (eTA) does not replace it."),
          (f"Biometrics in {d['ville']}", f"You give your fingerprints and photo at the visa application centre in {d['ville']}. The appointment is free: do not pay anyone to get one."),
          ('The police certificate', d['police']), ('Studying in French', d['etu'])])),
        ('How it works remotely', steps([
          f"You write to us on WhatsApp or book a consultation. {d['ville']} is {d['h']} hours ahead of Montréal in winter and {d['he']} in summer: we choose a time that suits you.",
          'During the consultation, we look at your profile and tell you which routes are realistic.', 'You receive a written price and a document list suited to your case.',
          'You send your documents online. We check them, then prepare and submit the application.', 'We follow the case with you until the decision.'])),
        ('Mistakes to avoid', info([d['piege'],
          ('Paying an unauthorized intermediary', 'Only a regulated consultant, a lawyer or a Quebec notary can represent you for a fee. Always check the licence number.'),
          ('Submitting an incomplete file', 'Poorly explained funds or an untranslated document is often enough to cause a refusal.')]))],
      faq=[(f"Do {d['hab']} citizens need a visa for Canada?", 'Yes. You need a visitor visa, or a study or work permit, obtained before you travel, and biometrics in most cases.'), d['q'],
        (f'Where do I give my fingerprints in {N}?', f"At the visa application centre in {d['ville']}, by appointment. Booking is free."),
        ('Do I have to come to your office?', 'No. Everything can be done remotely, by phone, WhatsApp or video call, in French, English or Arabic.'),
        ('Do you guarantee the result?', 'No. The decision belongs to the Canadian authorities alone. Our role is to present a complete and honest file.')])
    return dict(
      title=f'الهجرة إلى كندا من {N}: دراسة وعمل وإقامة | ATL Canada', desc=f"الدراسة أو العمل أو الإقامة الدائمة أو الزيارة في كندا من {N}: المسارات المتاحة، وصحيفة السوابق، والبصمات في {d['ville']}، وأسعارنا الابتدائية.",
      crumb=f'الهجرة من {N}', eb=f'{N} · استشارة عن بُعد', h1=f'الهجرة إلى كندا من {N} مع مستشار مرخَّص',
      lede=f'هل تعيش في {N} وتفكر في كندا؟ يُعدّ ATL Canada مشروعك عن بُعد، من أول مكالمة حتى تقديم الملف.', upd='آخر تحديث: 24 ديسمبر 2026.',
      body=[('ما المسار المناسب لمشروعك؟', cards('ar', [
          ('الدراسة في كندا', 'كلية أو جامعة، ثم تصريح عمل بعد التخرج حسب البرنامج.', '/ar/study-permit-morocco/'),
          ('العمل في كندا', 'مع عرض عمل خارج كيبيك ومستوى متوسط في التحدث بالفرنسية، يمكن لصاحب العمل غالبًا تجنب دراسة تأثير سوق العمل (LMIA) عبر برنامج التنقل الفرنكوفوني.', '/ar/work-permit/'),
          ('الإقامة الدائمة', 'تمنح الفرنسية نقاطًا في الدخول السريع، وهناك سحوبات مخصصة للمرشحين الناطقين بها.', '/ar/express-entry/'),
          ('الالتحاق بالعائلة', 'الزوج أو الزوجة، الشريك، الأبناء المعالون، الوالدان أو الأجداد.', '/ar/family-sponsorship/'),
          ('زيارة كندا', 'تأشيرة زيارة لإقامة قصيرة، أو تأشيرة ممتازة (Super Visa) للوالدين والأجداد.', '/ar/visitor-visa-super-visa/')])),
        (f"ما يخص المرشحين {d['hab']}", info([
          ('تأشيرة قبل السفر', 'يجب الحصول على تأشيرة لزيارة كندا. ولا يحل محلها الإذن الإلكتروني للسفر (eTA).'),
          (f"البصمات في {d['ville']}", f"تُقدَّم البصمات والصورة في مركز استقبال طلبات التأشيرة في {d['ville']}. حجز الموعد مجاني: لا تدفع لأحد مقابل الحصول عليه."),
          ('شهادة الشرطة', d['police']), ('الدراسة بالفرنسية', d['etu'])])),
        ('كيف نعمل عن بُعد', steps([
          f"تراسلنا عبر واتساب أو تحجز موعدًا. توقيت {d['ville']} متقدم على مونتريال بـ {d['h']} ساعات شتاءً و{d['he']} صيفًا: نختار وقتًا يناسبك.",
          'خلال الاستشارة، ندرس وضعك ونخبرك بالمسارات الواقعية.', 'تتسلم سعرًا مكتوبًا وقائمة وثائق تناسب ملفك.',
          'ترسل وثائقك عبر الإنترنت. نراجعها، ثم نعدّ الطلب ونقدّمه.', 'نتابع الملف معك حتى صدور القرار.'])),
        ('أخطاء يجب تجنبها', info([d['piege'],
          ('الدفع لوسيط غير مرخَّص', 'لا يحق تمثيلك مقابل أجر إلا لمستشار مرخَّص أو محامٍ أو موثّق في كيبيك. تحقق دائمًا من رقم الترخيص.'),
          ('تقديم ملف ناقص', 'كثيرًا ما تكفي موارد مالية غير موضحة أو وثيقة غير مترجمة للتسبب في الرفض.')]))],
      faq=[(f"هل يحتاج المواطنون من {N} إلى تأشيرة لكندا؟", 'نعم. يجب الحصول على تأشيرة زيارة، أو تصريح دراسة أو عمل، قبل السفر، مع تقديم البيانات البيومترية في معظم الحالات.'), d['q'],
        (f'أين أقدّم بصماتي في {N}؟', f"في مركز استقبال طلبات التأشيرة في {d['ville']}، بموعد مسبق. وحجز الموعد مجاني."),
        ('هل يجب أن أحضر إلى مكتبكم؟', 'لا. يمكن إنجاز كل شيء عن بُعد، بالهاتف أو واتساب أو مكالمة فيديو، بالعربية أو الفرنسية أو الإنجليزية.'),
        ('هل تضمنون النتيجة؟', 'لا. القرار يعود إلى السلطات الكندية وحدها. ودورنا هو تقديم ملف كامل وصادق.')])

from urllib.parse import quote
def cta(l, c, s):
    svg = re.search(r'class="fab-wa"[^>]*>(<svg.*?</svg>)', s, re.S).group(1).replace('<svg ', '<svg class="wa-ico" ', 1); N = NAME[l][c]
    a, b, u, m = {'fr': ('Écrire sur WhatsApp', 'Prendre rendez-vous', '/rendez-vous/', f'Bonjour ATL Canada, je vous écris {D["fr"][c]["de"]}. Mon projet au Canada : '),
                  'en': ('Message us on WhatsApp', 'Book a consultation', '/en/book-consultation/', f'Hello ATL Canada, I am writing from {N}. My project in Canada: '),
                  'ar': ('راسلنا عبر واتساب', 'احجز موعدًا', '/ar/book-consultation/', f'مرحبا ATL Canada، أراسلكم من {N}. مشروعي في كندا: ')}[l]
    return f'<div class="hero-cta"><a class="btn hc-wa" href="https://wa.me/15142956635?text={quote(m)}" target="_blank" rel="noopener">{svg}{a}</a><a class="btn hc-rdv" href="{u}">{b}</a></div>'
HOME = {'fr': ('/', 'Accueil'), 'en': ('/en/', 'Home'), 'ar': ('/ar/', 'الرئيسية')}
for c in SLUG:
    for l in SRC:
        if c == 'ma' and l == 'fr': continue
        x = content(c, l); s = open(R + SRC[l] + 'index.html', encoding='utf-8').read(); dst = '/' + path(c, l); url = SITE + dst
        ot = re.search(r'<title>(.*?)</title>', s).group(1); od = re.search(r'<meta name="description" content="(.*?)"', s).group(1)
        i, j = s.index('<main>'), s.index('</main>'); head, main, foot = s[:i], s[i:j], s[j:]
        trust = re.search(r'<section class="sp(?: alt)?"[^>]*><div class="wrap"><div class="trustbox">.*?</section>\n?', main, re.S).group(0)
        office = re.search(r'<section class="sp" id="bureaux">.*?</section>', main, re.S).group(0)
        head = head.replace(f'content="{ot}"', f'content="{e(x["title"])}"').replace(f'<title>{ot}</title>', f'<title>{e(x["title"])}</title>').replace(f'content="{od}"', f'content="{e(x["desc"])}"')
        for k in SRC:
            head = head.replace(f'href="{SITE}/{SRC[k]}"', f'href="{SITE}/{path(c, k)}"').replace(f'content="{SITE}/{SRC[k]}"', f'content="{SITE}/{path(c, k)}"')
            head = re.sub(r'(<a (?=[^>]*lang=")[^>]*href=")/' + re.escape(SRC[k]) + '"', lambda m: m.group(1) + '/' + path(c, k) + '"', head)
        g = json.loads(re.search(r'ld\+json">(.*?)</script>', head, re.S).group(1))
        g['@graph'] = [n for n in g['@graph'] if n['@type'] in ('ProfessionalService', 'WebSite')] + [
            {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': x['title'], 'description': x['desc'], 'inLanguage': l, 'dateModified': ISO, 'isPartOf': {'@id': SITE + '/#website'}, 'about': {'@id': SITE + '/#organization'}},
            {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'name': a, 'item': SITE + b} for n, (a, b) in enumerate([(HOME[l][1], HOME[l][0]), (x['crumb'], dst)])]},
            {'@type': 'FAQPage', '@id': url + '#faq', 'inLanguage': l, 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in x['faq']]}]
        head = re.sub(r'(ld\+json">).*?(</script>)', lambda m: m.group(1) + json.dumps(g, ensure_ascii=False) + m.group(2), head, count=1, flags=re.S)
        others = [(content(k, l)['crumb'], '/' + path(k, l)) for k in SLUG if k != c]
        m2 = (f'<main>\n<section class="pg-hero"><div class="wrap">\n  <p class="crumb"><a href="{HOME[l][0]}">{HOME[l][1]}</a> › {x["crumb"]}</p>\n  <p class="eyebrow">{x["eb"]}</p>\n  <h1>{x["h1"]}</h1>\n  <p class="lede">{x["lede"]}</p>\n  {cta(l, c, s)}\n</div></section>\n'
              + ''.join(sec(k % 2 == 0, t, b) for k, (t, b) in enumerate(x['body'])) + trust.replace('class="sp"', 'class="sp alt"')
              + f'<section class="sp" id="faq"><div class="wrap"><h2>{ {"fr": "Questions fréquentes", "en": "Frequently asked questions", "ar": "أسئلة شائعة"}[l]}</h2><div class="faq-list">' + ''.join(f'<details class="faq-item"{" open" if k == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for k, (q, a) in enumerate(x['faq']))
              + f'</div></div></section>\n<section class="sp alt"><div class="wrap">\n<p class="note" style="margin-top:0">{x["upd"]}</p>\n<div class="related" style="display:flex;flex-wrap:wrap;gap:12px">' + ''.join(f'<a class="btn btn-outline" style="color:var(--ink);border-color:var(--ink)" href="{u}">{t}</a>' for t, u in others) + '</div></div></section>\n' + office + '\n')
        os.makedirs(R + path(c, l), exist_ok=True); open(R + path(c, l) + 'index.html', 'w', encoding='utf-8').write(head + m2 + foot)
p = R + 'maroc/index.html'; s = o = open(p, encoding='utf-8').read()  # la page française déclare ses deux traductions
s = re.sub(r'(?:<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n)+', ''.join(f'<link rel="alternate" hreflang="{k}" href="{SITE}/{path("ma", v)}">\n' for k, v in (('fr', 'fr'), ('en', 'en'), ('ar', 'ar'), ('x-default', 'fr'))), s, count=1)
if 'class="hero-cta"' not in s: s = re.sub(r'(<p class="lede">.*?</p>\n)', lambda m: m.group(1) + '  ' + cta('fr', 'ma', s) + '\n', s, count=1, flags=re.S)
if s != o: open(p, 'w', encoding='utf-8').write(s)
print('build_countries :', 3 * len(SLUG) - 1, 'pages')

# Liens vers ces pages : page Maroc et réponse « clients de tous les pays » de l'accueil (pieds de page : country_links.py)
L = lambda l: [(NAME[l][c], '/' + path(c, l)) for c in SLUG]
TXT = {'fr': "Voir nos pages par pays : ", 'en': 'See our country pages: ', 'ar': 'اطّلع على صفحاتنا حسب البلد: '}
for f, l in (('index.html', 'fr'), ('en/index.html', 'en'), ('ar/index.html', 'ar')):
    s = o = open(R + f, encoding='utf-8').read(); s = re.sub(r'<!-- PAYS -->.*?<!-- /PAYS -->', '', s, flags=re.S)
    lk = L(l)
    add = '<!-- PAYS --><p>' + TXT[l] + ('، ' if l == 'ar' else ', ').join(f'<a href="{u}" style="text-decoration:underline">{t}</a>' for t, u in lk) + '.</p><!-- /PAYS -->'
    k = s.rindex('</details>', 0, s.index('</section>', s.index('id="faq"'))); s = s[:k] + add + s[k:]
    if s != o: open(R + f, 'w', encoding='utf-8').write(s)
