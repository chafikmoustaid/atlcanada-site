#!/usr/bin/env python3
"""Listes de documents à télécharger (PDF, 2 pages A4, FR/EN/AR). À lancer à la main quand un montant change :
python3 tools/pdf_listes.py   →  telecharger/*.pdf   (polices et logo du site, code QR vers WhatsApp)"""
import base64, io, pathlib, re, urllib.parse, qrcode, qrcode.image.svg
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent; O = R/'telecharger'; O.mkdir(exist_ok=True)
b64 = lambda p: base64.b64encode((R/'assets'/p).read_bytes()).decode()
F = lambda n, f, w, u='': f"@font-face{{font-family:'{n}';font-weight:{w};{u}src:url(data:font/woff2;base64,{b64('fonts/'+f)})}}"
face = F('Lora','lora-latin-wght-normal.woff2','400 700') + F('Source Sans 3','source-sans-3-latin-wght-normal.woff2','200 900') + F('Source Sans 3','source-sans-3-latin-ext-wght-normal.woff2','200 900','unicode-range:U+0100-02AF;') + F('Cairo','cairo-arabic-wght-normal.woff2','200 1000','unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF;')
VIE = [23448, 29192, 35888, 43572]; PERMIS, BIO = 150, 85   # mêmes montants que build_studypermit / build_official
MAJ = dict(fr='décembre 2026', en='December 2026', ar='ديسمبر 2026')
def mon(v, l): return f'${v:,}' if l == 'en' else f'<bdi dir="ltr">{v:,}&nbsp;$</bdi>'.replace(',', '&nbsp;')
def nb(s, l):   # pas de mot court en fin de ligne
    if l == 'ar': return re.sub(r'(?<=[ (])(من|في|أو|إلى|على|عن|مع|لا|ما|إن|كل|قبل|بعد|عند|حتى) ', '\\1\u00a0', s)
    s = re.sub(r"(?<![\w'’])(à|a|de|du|des|le|la|les|un|une|et|ou|en|si|au|aux|par|sur|ce|vos|votre|of|the|to|in|or|and|an|for|if|on|is|your|by) ", '\\1\u00a0', s)
    return re.sub(r' ([:;?!])', '\u00a0\\1', s)
T = {
'fr': dict(file='liste-permis-etudes-canada-atl-canada.pdf', dir='ltr', tag='Liste à cocher', h1="Permis d'études au Canada", h2='Les documents à préparer',
  lede="Cochez ce que vous avez déjà, puis envoyez-nous une photo de la page sur WhatsApp : nous vous disons ce qui manque.",
  S=[("L'école", [("Lettre d'admission", "D'un établissement d'enseignement désigné."), ("Lettre d'attestation de la province", "Exigée dans la plupart des cas. Pour une demande déposée en 2027, elle doit dater de 2027."), ("CAQ", "Seulement pour étudier au Québec."), ("Diplômes et relevés de notes", ""), ("Test de langue", "Si l'école ou le programme le demande.")]),
     ("Votre identité", [("Passeport valide", "Page d'identité et pages utilisées."), ("Acte de naissance", ""), ("Photo récente aux normes", ""), ("Adresses et emplois des 10 dernières années", "Avec les mois, sans trou dans les dates."), ("Lettres de refus", "Du Canada ou d'un autre pays, même anciennes.")]),
     ("L'argent", [("Relevés bancaires des 6 derniers mois", ""), ("Origine des gros dépôts", "Salaire, épargne, vente ou don."), ("Reçu de scolarité", "Si vous avez déjà payé une partie."), ("Bourse ou prêt étudiant", "Si vous en avez un."), ("Documents de votre garant", "Si un proche paie : lettre, lien, revenus et relevés.")]),
     ("Votre projet et votre situation", [("Lettre d'explication", "Pourquoi ce programme, et la suite de votre projet."), ("Preuves de vos attaches", "Famille, emploi, logement ou entreprise dans votre pays."), ("Examen médical", "Selon votre pays et votre programme."), ("Certificat de police", "S'il vous est demandé."), ("Traductions", "Pour tout document qui n'est ni en français ni en anglais.")])],
  fh="L'argent à prouver, hors Québec", ft=('Qui part ?', 'Pour vivre un an'), fr=['Vous seul', 'Vous et une personne', 'Trois personnes', 'Quatre personnes'],
  fn="Ajoutez la première année de scolarité et le voyage. Le Québec fixe ses propres montants.",
  gh='Les frais du gouvernement', gr=["Permis d'études", 'Biométrie', 'Total, une personne'],
  oh="L'ordre à suivre", o=[("Admission", "Comparez deux ou trois programmes et déposez vos demandes."), ("Attestation", "Demandez-la à l'école dès que vous êtes admis."), ("Argent", "Réunissez vos relevés et l'origine des fonds."), ("Dépôt", "Relisez tout, déposez, puis donnez vos empreintes et votre photo."), ("Décision", "Pas de billet non remboursable avant de l'avoir reçue.")],
  eh='Quatre erreurs à éviter', e=[("Un gros dépôt sans explication", "Montrez toujours d'où vient l'argent."), ("Un programme sans lien avec votre parcours", "Expliquez clairement votre choix."), ("Un refus passé sous silence", "Le cacher est plus grave que le refus."), ("Une lettre toute faite", "La vôtre doit parler de vous.")],
  ch='Il vous manque un document ?', c="Écrivez-nous sur WhatsApp ou appelez-nous. Nous regardons votre situation et vous disons franchement par où commencer.", qr='WhatsApp', wa="Bonjour ATL Canada, voici ma liste pour un permis d'études.",
  role='Consultant réglementé en immigration · CRIC R705645', name='Chafik Moustaid', call='Appel ou WhatsApp', maj='À jour : ', legal="Liste générale : la vôtre dépend de votre pays et de votre situation. Aucun résultat n'est garanti."),
'en': dict(file='canada-study-permit-checklist-atl-canada.pdf', dir='ltr', tag='Checklist', h1='Canada study permit', h2='Documents to prepare',
  lede="Tick what you already have, then send us a photo of the page on WhatsApp: we will tell you what is missing.",
  S=[("The school", [("Letter of acceptance", "From a designated learning institution."), ("Provincial attestation letter", "Required in most cases. For an application filed in 2027, it must be issued in 2027."), ("CAQ", "Only to study in Quebec."), ("Diplomas and transcripts", ""), ("Language test", "If the school or the program asks for it.")]),
     ("Your identity", [("Valid passport", "Identity page and used pages."), ("Birth certificate", ""), ("Recent photo that meets the standards", ""), ("Addresses and jobs for the last 10 years", "With the months, and no gaps in the dates."), ("Refusal letters", "From Canada or another country, even old ones.")]),
     ("The money", [("Bank statements for the last 6 months", ""), ("Source of large deposits", "Salary, savings, sale or gift."), ("Tuition receipt", "If you have already paid part of it."), ("Scholarship or student loan", "If you have one."), ("Your sponsor's documents", "If a relative pays: letter, family link, income and statements.")]),
     ("Your plan and your situation", [("Explanation letter", "Why this program, and what comes next."), ("Proof of your ties", "Family, job, home or business in your country."), ("Medical exam", "Depending on your country and your program."), ("Police certificate", "If you are asked for one."), ("Translations", "For any document that is not in English or French.")])],
  fh='Money to prove, outside Quebec', ft=('Who is going?', 'To live for one year'), fr=['You alone', 'You and one person', 'Three people', 'Four people'],
  fn="Add the first year of tuition and travel. Quebec sets its own amounts.",
  gh='Government fees', gr=['Study permit', 'Biometrics', 'Total, one person'],
  oh='The order to follow', o=[("Admission", "Compare two or three programs and apply."), ("Attestation", "Ask the school for it as soon as you are accepted."), ("Money", "Gather your statements and the source of the funds."), ("Filing", "Review everything, file, then give your fingerprints and photo."), ("Decision", "No non-refundable ticket before you receive it.")],
  eh='Four mistakes to avoid', e=[("A large deposit with no explanation", "Always show where the money comes from."), ("A program unrelated to your background", "Explain your choice clearly."), ("A past refusal left out", "Hiding it is worse than the refusal itself."), ("A ready-made letter", "Yours must be about you.")],
  ch='Missing a document?', c="Write to us on WhatsApp or call us. We look at your situation and tell you frankly where to start.", qr='WhatsApp', wa="Hello ATL Canada, here is my checklist for a study permit.",
  role='Regulated Canadian Immigration Consultant · RCIC R705645', name='Chafik Moustaid', call='Call or WhatsApp', maj='Up to date: ', legal="General list: yours depends on your country and your situation. No result is guaranteed."),
'ar': dict(file='canada-study-permit-checklist-arabic-atl-canada.pdf', dir='rtl', tag='قائمة للتأشير', h1='تصريح الدراسة في كندا', h2='الوثائق التي يجب تحضيرها',
  lede="أشّر على ما لديك، ثم أرسل إلينا صورة الصفحة عبر واتساب، ونخبرك بما ينقصك.",
  S=[("المؤسسة التعليمية", [("رسالة القبول", "من مؤسسة تعليمية معتمدة."), ("رسالة التصديق من المقاطعة", "مطلوبة في أغلب الحالات. لطلب يودع سنة 2027، يجب أن تصدر سنة 2027."), ("شهادة CAQ", "للدراسة في كيبيك فقط."), ("الشهادات وكشوف النقط", ""), ("اختبار اللغة", "إذا طلبته المؤسسة أو البرنامج.")]),
     ("هويتك", [("جواز سفر صالح", "صفحة الهوية والصفحات المستعملة."), ("عقد الميلاد", ""), ("صورة حديثة مطابقة للمعايير", ""), ("العناوين والوظائف لآخر 10 سنوات", "مع الأشهر ودون أي فراغ في التواريخ."), ("رسائل الرفض", "من كندا أو من بلد آخر، حتى القديمة.")]),
     ("المال", [("كشوف الحساب البنكي لآخر 6 أشهر", ""), ("مصدر الإيداعات الكبيرة", "راتب أو ادخار أو بيع أو هبة."), ("وصل الرسوم الدراسية", "إذا دفعت جزءًا منها."), ("منحة أو قرض دراسي", "إن وُجد."), ("وثائق الكفيل المالي", "إذا دفع أحد أقاربك: رسالة والقرابة والدخل وكشوف الحساب.")]),
     ("مشروعك ووضعك", [("رسالة توضيح", "لماذا هذا البرنامج، وما الخطوة التالية."), ("أدلة ارتباطك ببلدك", "العائلة أو العمل أو السكن أو مشروع تجاري."), ("الفحص الطبي", "حسب بلدك وبرنامجك."), ("شهادة الشرطة", "إذا طُلبت منك."), ("الترجمات", "لكل وثيقة ليست بالفرنسية أو الإنجليزية.")])],
  fh='المال الذي يجب إثباته، خارج كيبيك', ft=('من سيسافر؟', 'للعيش سنة واحدة'), fr=['أنت وحدك', 'أنت وشخص آخر', 'ثلاثة أشخاص', 'أربعة أشخاص'],
  fn="أضف السنة الدراسية الأولى ومصاريف السفر. وتحدد كيبيك مبالغها بنفسها.",
  gh='رسوم الحكومة', gr=['تصريح الدراسة', 'البصمات', 'المجموع لشخص واحد'],
  oh='الترتيب المناسب', o=[("القبول", "قارن بين برنامجين أو ثلاثة وقدّم طلباتك."), ("رسالة التصديق", "اطلبها من المؤسسة فور قبولك."), ("المال", "اجمع كشوف الحساب وما يثبت مصدر المال."), ("الإيداع", "راجع كل شيء، وأودع الطلب، ثم قدّم بصماتك وصورتك."), ("القرار", "لا تشترِ تذكرة غير قابلة للاسترجاع قبل صدوره.")],
  eh='أربعة أخطاء يجب تجنبها', e=[("إيداع كبير دون تفسير", "بيّن دائمًا مصدر المال."), ("برنامج لا علاقة له بمسارك", "اشرح اختيارك بوضوح."), ("إخفاء رفض سابق", "إخفاؤه أخطر من الرفض نفسه."), ("رسالة جاهزة منسوخة", "يجب أن تتحدث رسالتك عنك أنت.")],
  ch='هل تنقصك وثيقة؟', c="راسلنا عبر واتساب أو اتصل بنا. ندرس وضعك ونخبرك بصراحة من أين تبدأ.", qr='واتساب', wa="مرحبًا ATL Canada، هذه قائمتي لتصريح الدراسة.",
  role='مستشار معتمد في الهجرة · <bdi dir="ltr">CRIC R705645</bdi>', name='شفيق مستعد', call='اتصال أو واتساب', maj='آخر تحديث: ', legal="هذه قائمة عامة، وتتوقف قائمتك على بلدك ووضعك. لا توجد نتيجة مضمونة."),
}
CSS = face + """@page{size:A4;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{font:400 11pt/1.36 'Source Sans 3',Cairo,sans-serif;color:#14213d;-webkit-print-color-adjust:exact}
.p{width:210mm;height:297mm;position:relative;padding:12mm 16mm 0;overflow:hidden;break-after:page}.p:last-child{break-after:auto}
.p:before{content:'';position:absolute;inset:0 0 auto;height:3mm;background:#df2029}
.top{display:flex;justify-content:space-between;align-items:center}.top img{width:48mm;display:block}.tag{border:.4mm solid #14213d44;border-radius:9mm;padding:1mm 4mm;font-weight:700;font-size:10.5pt}
h1{font:700 25pt/1.2 Lora,Cairo;margin-top:7mm}.h2{font:700 15pt/1.35 Lora,Cairo;color:#c8161f}
.lede{font-size:12pt;margin:2.5mm 0 5mm;text-wrap:balance}
.g{display:grid;grid-template-columns:1fr 1fr;gap:5mm 9mm}h3{font:700 13pt/1.3 Lora,Cairo;border-bottom:.5mm solid #df2029;padding-bottom:1.2mm;margin-bottom:2.4mm}
.i{display:flex;gap:3mm;margin-bottom:2.7mm;break-inside:avoid}.i u{flex:none;width:4.8mm;height:4.8mm;border:.45mm solid #14213d;border-radius:1mm;margin-top:.4mm}.i b{display:block;font-weight:700}.i span{display:block;color:#47536b;text-wrap:balance}
.i b,.st b,.er b{text-wrap:balance}
footer{position:absolute;left:16mm;right:16mm;bottom:9mm;border-top:.3mm solid #14213d33;padding-top:2.6mm;display:flex;align-items:center;gap:4mm;font-size:10pt;line-height:1.4}footer img{width:13mm}footer .r{margin-inline-start:auto;text-align:end;font-weight:700}
table{width:100%;border-collapse:collapse}td,th{padding:1.9mm 0;border-bottom:.25mm solid #14213d26;text-align:start}td:last-child,th:last-child{text-align:end;white-space:nowrap}td:last-child{font-weight:700}th{font-size:10pt;color:#47536b;font-weight:600}tr.t td{border:0;font-weight:700;color:#c8161f}
.nt{font-size:10.5pt;color:#47536b;margin-top:2.4mm;text-wrap:balance}
.bl{margin-top:7mm}.st{display:flex;gap:4mm;margin-bottom:2.6mm;align-items:baseline}.st i{flex:none;width:7mm;height:7mm;border-radius:50%;background:#14213d;color:#fff;font:700 11pt/7mm 'Source Sans 3';text-align:center}.st b{flex:none;width:36mm}.st span{color:#29344f}
.er{background:#f6efe3;border-radius:2.5mm;padding:3.4mm 4.5mm}.er b{display:block}.er span{color:#47536b}.g2{display:grid;grid-template-columns:1fr 1fr;gap:3.4mm}

.cta{margin-top:7mm;background:#14213d;color:#fff;border-radius:3.5mm;padding:5.5mm 6.5mm;display:flex;gap:7mm;align-items:center}.cta h3{border:0;padding:0;margin:0 0 1.5mm;font-size:15pt}.cta .n{font:700 17pt/1.4 'Source Sans 3';margin-top:1.5mm}.cta p{text-wrap:balance}.qr{margin-inline-start:auto;flex:none;background:#fff;border-radius:2mm;padding:2mm;text-align:center;color:#14213d;font:700 9pt/1.4 'Source Sans 3',Cairo}.qr svg{width:22mm;height:22mm;display:block}
a{color:inherit;text-decoration:none}.lg{font-size:10pt;color:#47536b;margin-top:4mm;text-wrap:balance}[dir=rtl] h1{font-size:24pt;line-height:1.4}[dir=rtl] body,[dir=rtl]{line-height:1.5}[dir=rtl] .i{margin-bottom:1.7mm}[dir=rtl] .bl{margin-top:6mm}[dir=rtl] .cta{margin-top:6mm}"""
def page(l, t):
    n = lambda s: nb(s, l)
    foot = lambda k: f'<footer><img src="data:image/png;base64,{b64("ccic-logo.png")}"><div><b>{t["name"]}</b> · {t["role"]}<br>{t["maj"]}{MAJ[l]}</div><div class="r"><bdi dir="ltr">+1&nbsp;514&nbsp;295&nbsp;6635</bdi><br><a href="https://www.atlcanada.com/">atlcanada.com</a> · {k}/2</div></footer>'
    top = f'<div class="top"><img src="data:image/svg+xml;base64,{b64("logo-b.svg")}"><div class="tag">{t["tag"]}</div></div>'
    url = 'https://wa.me/15142956635?text=' + urllib.parse.quote(t['wa'])
    q = qrcode.QRCode(border=0, error_correction=qrcode.ERROR_CORRECT_M); q.add_data('https://wa.me/15142956635'); b = io.BytesIO(); q.make_image(image_factory=qrcode.image.svg.SvgPathImage).save(b); svg = b.getvalue().decode().split('?>')[-1]
    secs = ''.join(f'<section><h3>{h}</h3>' + ''.join(f'<div class="i"><u></u><div><b>{n(a)}</b>{f"<span>{n(d)}</span>" if d else ""}</div></div>' for a, d in its) + '</section>' for h, its in t['S'])
    funds = f'<table><tr><th>{t["ft"][0]}</th><th>{t["ft"][1]}</th></tr>' + ''.join(f'<tr><td>{a}</td><td>{mon(v, l)}</td></tr>' for a, v in zip(t['fr'], VIE)) + f'</table><p class="nt">{n(t["fn"])}</p>'
    fees = '<table>' + ''.join(f'<tr{" class=t" if i == 2 else ""}><td>{a}</td><td>{mon(v, l)}</td></tr>' for i, (a, v) in enumerate(zip(t['gr'], [PERMIS, BIO, PERMIS+BIO]))) + '</table>'
    steps = ''.join(f'<div class="st"><i>{i}</i><b>{a}</b><span>{n(d)}</span></div>' for i, (a, d) in enumerate(t['o'], 1))
    err = ''.join(f'<div class="er"><b>{n(a)}</b><span>{n(d)}</span></div>' for a, d in t['e'])
    return f'''<!doctype html><html lang="{l}" dir="{t['dir']}"><meta charset="utf-8"><title>{t["h1"]}{" : " if l == "fr" else ": "}{t["h2"].lower()} | ATL Canada</title><style>{CSS}</style><body>
<div class="p">{top}<h1>{t["h1"]}</h1><div class="h2">{t["h2"]}</div><p class="lede">{n(t["lede"])}</p><div class="g">{secs}</div>{foot(1)}</div>
<div class="p">{top}<div class="g" style="margin-top:8mm"><section><h3>{t["fh"]}</h3>{funds}</section><section><h3>{t["gh"]}</h3>{fees}<p class="lg">{n(t["legal"])}</p></section></div>
<div class="bl"><h3>{t["oh"]}</h3>{steps}</div><div class="bl"><h3>{t["eh"]}</h3><div class="g2">{err}</div></div>
<div class="cta"><div><h3>{t["ch"]}</h3><p>{n(t["c"])}</p><div class="n"><a href="tel:+15142956635"><bdi dir="ltr">+1&nbsp;514&nbsp;295&nbsp;6635</bdi></a></div></div><a class="qr" href="{url}">{svg}{t["qr"]}</a></div>{foot(2)}</div></body></html>'''
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page()
    for l, t in T.items():
        g.set_content(re.sub(r"(?<=[a-zé])'(?=[\wéèêÉ])|(?<=\b[LlDdSsNn])'(?=[\wéèêÉ])", '’', page(l, t)) if l != 'ar' else page(l, t)); g.evaluate('document.fonts.ready'); g.emulate_media(media='print')
        for i, x in enumerate(g.evaluate('''[...document.querySelectorAll('.p')].map(p=>{const f=p.querySelector('footer').getBoundingClientRect().top;let m=0;p.querySelectorAll('section,.cta,.lg').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom));return Math.round(f-m)})'''), 1):
            print(l, 'page', i, 'marge avant le pied :', x, 'px', '' if x > 8 else '  <<< DÉBORDE')
        g.pdf(path=str(O/t['file']), prefer_css_page_size=True, print_background=True, tagged=True)
