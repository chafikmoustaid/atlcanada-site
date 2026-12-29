#!/usr/bin/env python3
"""Reel « Faux consultants : 3 réflexes avant de payer » 1080x1920, 30 i/s, fond crème (HTML filmé avec Playwright).
Aucun chiffre d'actualité : conseils de fond. Usage : python3 tools/reel_faux_consultants.py [apercu]"""
import base64, pathlib, subprocess, sys
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent
NOM = "reel-2026-12-29-faux-consultants-3-reflexes"
D = [5.6, 6.4, 6.4, 6.4, 6.4, 6.2]; N = len(D); FPS, ANIM, OUT = 30, 2.4, 0.3
b64 = lambda p: base64.b64encode((R / p).read_bytes()).decode()
F = lambda n, f, w, u='': f"@font-face{{font-family:'{n}';font-weight:{w};{u}src:url(data:font/woff2;base64,{b64('assets/fonts/'+f)})}}"
face = F('Lora','lora-latin-wght-normal.woff2','400 700') + F('Source Sans 3','source-sans-3-latin-wght-normal.woff2','200 900') + F('Cairo','cairo-arabic-wght-normal.woff2','200 1000','unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF;') + F('Cairo','cairo-latin-wght-normal.woff2','200 1000','unicode-range:U+0000-00FF;')
head = lambda k, ka, t, ta: f'<div class="k a" data-d="0">{k} · <bdi class="ar">{ka}</bdi></div><h1 class="a" data-d=".1">{t}</h1><h2 class="a" data-d=".25" dir="rtl">{ta}</h2>'
step = lambda n, t, ta, p, pa, d: f'<div class="st a" data-d="{d}"><i>{n}</i><div><b>{t}</b><p>{p}</p></div></div><div class="sa a" data-d="{d+.15}" dir="rtl"><b>{ta}</b><p>{pa}</p></div>'
S = [
 head("ATTENTION", "انتبه", "Faux consultants :<br><em>3 réflexes</em> avant de payer", "مستشارون مزيفون: <em>ثلاث خطوات</em> قبل أن تدفع")
 + '<p class="lead a" data-d="1">Un dossier d\'immigration se confie<br>à une personne autorisée.</p><p class="lead ar a" data-d="1.15" dir="rtl">ملف الهجرة يُسلَّم لشخص مخوَّل قانونيا.</p>',
 head("RÉFLEXE 1", "الخطوة 1", "Vérifiez<br><em>le registre public</em>", "تحقق من <em>السجل العام</em>")
 + '<p class="lead a" data-d=".5">Cherchez le nom du consultant dans le registre public du Collège (CCIC) <b>avant</b> tout paiement.</p><p class="lead ar a" data-d=".65" dir="rtl">ابحث عن اسم المستشار في السجل العام للهيئة (<bdi>CCIC</bdi>) <b>قبل</b> أي دفعة.</p>'
 + '<div class="note a" data-d="1.1">Un règlement fédéral annoncé par IRCC le 6 mai 2026 renforce le traitement des plaintes, les sanctions et la transparence.<p dir="rtl">لائحة فدرالية أعلنتها الهجرة الكندية في 6 مايو 2026 تعزّز معالجة الشكاوى والعقوبات والشفافية.</p></div>',
 head("RÉFLEXE 2", "الخطوة 2", "Exigez<br><em>un contrat écrit</em>", "اطلب <em>عقدا مكتوبا</em>")
 + '<p class="lead a" data-d=".5">Services, honoraires et étapes : tout est écrit. Un reçu pour chaque paiement.</p><p class="lead ar a" data-d=".65" dir="rtl">الخدمات والأتعاب والمراحل: كل شيء مكتوب، مع إيصال لكل دفعة.</p>'
 + '<div class="note a" data-d="1.1">Pas de contrat, pas de reçu : <b>mauvais signe.</b><p dir="rtl">لا عقد ولا إيصال: <b>علامة سيئة.</b></p></div>',
 head("RÉFLEXE 3", "الخطوة 3", "Méfiez-vous<br><em>des promesses</em>", "احذر من <em>الوعود</em>")
 + '<div class="x a" data-d=".5">« Visa garanti »</div><div class="x a" data-d=".8">« Réponse assurée en X semaines »</div>'
 + '<p class="lead a" data-d="1.3"><b>Alerte rouge.</b> Personne ne peut garantir un visa, une invitation ou un délai.</p><p class="lead ar a" data-d="1.45" dir="rtl"><b>علامة إنذار.</b> لا أحد يستطيع ضمان تأشيرة أو دعوة أو موعد.</p>',
 head("EN PLUS", "وأيضا", "Gardez<br><em>le contrôle</em>", "احتفظ <em>بالتحكم</em> في ملفك")
 + '<p class="lead a" data-d=".5">Votre compte IRCC et vos documents restent à vous. Ne signez jamais un formulaire vide.</p><p class="lead ar a" data-d=".65" dir="rtl">حسابك لدى الهجرة الكندية ووثائقك بيدك. لا توقّع أبدا استمارة فارغة.</p>'
 + '<div class="note a" data-d="1.1">Un doute ? Posez la question avant de payer.<p dir="rtl">شك؟ اسأل قبل أن تدفع.</p></div>',
 head("ET VOUS ?", "وأنت؟", "Un doute ?<br><em>Parlons-en.</em>", "هل لديك شك؟ <em>تحدّث إلينا.</em>")
 + '<div class="cta a" data-d=".5"><strong>+1 514 295 6635</strong><span>Tél. et WhatsApp · <bdi class="ar">اتصال أو واتساب</bdi></span></div>'
 + '<p class="lead c a" data-d="1">Consultation en français, en anglais<br>ou en arabe, où que vous soyez.</p><p class="lead ar c a" data-d="1.15" dir="rtl">استشارة بالفرنسية أو الإنجليزية أو العربية، أينما كنت.</p>'
 + '<p class="src a" data-d="1.5">Sources : IRCC (canada.ca) · Collège des consultants (college-ic.ca)</p>']
HTML = f"""<!doctype html><meta charset=utf-8><style>{face}
*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1920px;overflow:hidden;background:#f1ebde;font-family:'Source Sans 3',Cairo;color:#16233d}}
.bar{{position:absolute;inset:0 0 auto;height:14px;background:#e1232b}}.logo{{position:absolute;left:64px;top:230px;width:380px}}
.tag{{position:absolute;right:64px;top:250px;border:2px solid #16233d55;font:700 28px 'Source Sans 3',Cairo;padding:9px 24px;border-radius:40px}}
section{{position:absolute;left:64px;right:64px;top:400px;height:1030px;display:none;flex-direction:column;justify-content:center}}section.on{{display:flex}}
.k{{color:#e1232b;font-weight:700;font-size:30px;letter-spacing:1.5px}}.ar{{letter-spacing:0}}
h1{{font:700 76px/1.14 Lora;margin-top:12px}}h2{{font:700 44px/1.5 'Source Sans 3',Cairo;margin:8px 0 24px}}em{{font-style:normal;color:#e1232b}}
.lead{{font-size:40px;line-height:1.36;margin-top:22px;text-wrap:balance}}.lead.ar{{font-weight:600;font-size:37px;line-height:1.6;margin-top:6px}}.c{{text-align:center}}
.note{{background:#fff;border:2px solid #16233d22;border-left:10px solid #e1232b;border-radius:18px;padding:20px 26px;margin-top:34px;font-size:33px;line-height:1.35}}.note p{{font-weight:600;font-size:31px;line-height:1.55;margin-top:6px}}
.x{{background:#16233d;color:#fff;border-radius:20px;padding:22px 28px;margin-top:16px;font:700 42px/1.25 Lora;border-left:12px solid #e1232b}}
.cta{{background:#128c4b;color:#fff;border-radius:24px;text-align:center;padding:32px;margin-top:30px}}.cta strong{{display:block;font-size:80px;line-height:1.1}}.cta span{{font-size:34px;font-weight:600}}
.src{{margin-top:34px;font-size:27px;text-align:center;color:#16233dcc}}
footer{{position:absolute;left:64px;right:64px;top:1450px;border-top:4px solid #e1232b;padding-top:24px;display:flex;gap:26px;align-items:center;font-size:32px;line-height:1.38;font-weight:600}}footer img{{width:118px;display:block}}footer b{{color:#e1232b}}
.dots{{position:absolute;top:1650px;left:0;right:0;display:flex;gap:18px;justify-content:center}}.dots i{{width:14px;height:14px;border-radius:9px;background:#16233d33}}.dots i.on{{background:#e1232b}}
</style><div class=bar></div><img class=logo src="LOGO"><div class=tag>Consultants · <bdi class=ar>مستشارون</bdi></div>
{"".join(f"<section>{s}</section>" for s in S)}
<footer><div class=cc><img src="data:image/png;base64,{b64('assets/ccic-logo.png')}"></div><div>Consultant réglementé CCIC R705645 · <bdi class=ar>مستشار معتمد</bdi><br><b>Tél. et WhatsApp : +1 514 295 6635</b><br>atlcanada.com</div></footer>
<div class=dots>{"<i></i>"*N}</div><script>
const Q=(s,r=document)=>[...r.querySelectorAll(s)],E=x=>1-Math.pow(1-Math.min(1,Math.max(0,x)),3);
function show(s,t,out){{Q('section').forEach((e,i)=>e.classList.toggle('on',i==s));Q('.dots i').forEach((e,i)=>e.classList.toggle('on',i==s));
const sec=Q('section')[s];sec.style.opacity=1-out;Q('.a',sec).forEach(e=>{{const p=E((t-e.dataset.d)/.55);e.style.opacity=p;e.style.transform=`translateY(${{(1-p)*34}}px)`}})}}</script>"""
def main():
    ap = "apercu" in sys.argv; logo = 'assets/logo-b.svg'
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport=dict(width=1080, height=1920)); g.set_content(HTML.replace('LOGO', f"data:image/svg+xml;base64,{b64(logo)}")); g.evaluate("document.fonts.ready"); g.wait_for_timeout(500)
        shot = lambda s, t, o=0: (g.evaluate(f"show({s},{t},{o})"), g.screenshot(type="jpeg", quality=94))[1]
        print("haut/bas (400-1430) :", [(shot(i, 9), g.evaluate("(()=>{const s=document.querySelector('section.on');const r=[...s.children].map(e=>e.getBoundingClientRect());return [Math.round(r[0].top),Math.round(r.at(-1).bottom)]})()"))[1] for i in range(N)])
        if ap:
            d = pathlib.Path("/tmp/claude-0/-home-claude-atlcanada-site/21d6603b-3cf5-58e2-adb9-d92bb477af94/scratchpad/prev"); d.mkdir(exist_ok=True)
            for i in range(N): (d / f"s{i}.jpg").write_bytes(shot(i, 9))
            return
        out = R / "social" / NOM; tmp = f"{out}.tmp.mp4"
        ff = subprocess.Popen(["ffmpeg","-v","error","-y","-f","image2pipe","-c:v","mjpeg","-framerate",str(FPS),"-i","-","-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-shortest","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-c:v","libx264","-crf","18","-preset","veryfast","-c:a","aac","-movflags","+faststart",tmp], stdin=subprocess.PIPE)
        for s, d in enumerate(D):
            hold = None
            for f in range(round(d*FPS)):
                t = f/FPS; o = max(0, (t-(d-OUT))/OUT) if s < N-1 else 0
                if t < ANIM or o: img = shot(s, t, o)
                else: hold = hold or shot(s, 9); img = hold
                ff.stdin.write(img)
        ff.stdin.close(); assert ff.wait() == 0
        pathlib.Path(tmp).rename(f"{out}.mp4"); pathlib.Path(f"{out}-cover.png").write_bytes((g.evaluate("show(0,9,0)"), g.screenshot())[1])
main()
