#!/usr/bin/env python3
"""Reel « Français 7, 8 ou 9 : combien de points ? » 1080x1920, 30 i/s, fond bleu nuit (HTML filmé avec Playwright).
Chiffres : tools/french_ee.py. Usage : python3 tools/reel_francais.py [apercu]"""
import base64, pathlib, subprocess, sys
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent
NOM = "reel-2026-12-28-francais-7-8-9-points"
D = [5.4, 7.2, 7.4, 7.4, 6.2]; FPS, ANIM, OUT = 30, 2.6, 0.3
b64 = lambda p: base64.b64encode((R / p).read_bytes()).decode()
F = lambda n, f, w, u='': f"@font-face{{font-family:'{n}';font-weight:{w};{u}src:url(data:font/woff2;base64,{b64('assets/fonts/'+f)})}}"
face = F('Lora','lora-latin-wght-normal.woff2','400 700') + F('Source Sans 3','source-sans-3-latin-wght-normal.woff2','200 900') + F('Cairo','cairo-arabic-wght-normal.woff2','200 1000','unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF;')
head = lambda k, ka, t, ta: f'<div class="k a" data-d="0">{k} · <bdi class="ar">{ka}</bdi></div><h1 class="a" data-d=".1">{t}</h1><h2 class="a" data-d=".25" dir="rtl">{ta}</h2>'
prof = lambda d: f'<div class="prof a" data-d="{d}"><b>30 ans · bac + 3 · 3 ans d\'expérience hors du Canada · anglais 5</b><p dir="rtl">30 سنة · إجازة · خبرة 3 سنوات خارج كندا · الإنجليزية 5</p></div>'
bar = lambda n, v, c: f'<div class="br a" data-d="{.5+.3*n}"><i class="lv {c}">{7+n}</i><div class="tr"><u class="{c}" data-w="{v/500*100:.1f}" data-s="{.7+.3*n}"></u></div><strong data-n="{v}" data-s="{.7+.3*n}">0</strong></div>'
dots = lambda n, v, c: f'<div class="dr a" data-d="{.5+.3*n}"><i class="lv {c}">{7+n}</i><div class="dt">' + ''.join(f'<s class="{c if i < v else ""}"></s>' for i in range(14)) + f'</div><strong>{v}<small>/14</small></strong></div>'
S = [
 head("ENTRÉE EXPRESS", "الدخول السريع", "Français 7, 8 ou 9 :<br><em>combien de points ?</em>", "الفرنسية 7 أو 8 أو 9: <em>كم نقطة؟</em>")
 + '<div class="big">' + ''.join(f'<div class="a {c}" data-d="{.5+.25*i}">{n}</div>' for i,(n,c) in enumerate((("7","r"),("8","o"),("9","g")))) + '</div>'
 + '<p class="lead c a" data-d="1.4">Deux niveaux de plus peuvent<br>tout changer pour votre projet.</p><p class="lead ar c a" data-d="1.55" dir="rtl">مستويان إضافيان قد يغيّران كل شيء.</p>',
 head("LE SCORE", "الدرجة", "Même profil,<br>trois scores", "الملف نفسه وثلاث درجات") + prof(.35) + bar(0,385,'r') + bar(1,409,'o') + bar(2,478,'g')
 + '<p class="lead c a" data-d="1.9"><b>+93 points</b> entre le niveau 7 et le niveau 9</p><p class="lead ar c a" data-d="2" dir="rtl"><b>93 نقطة</b> بين المستوى 7 والمستوى 9</p>',
 head("TIRAGES FRANCOPHONES 2026", "سحوبات 2026", "Combien de tirages<br>à votre portée ?", "كم سحبا في متناولك؟") + dots(0,1,'r') + dots(1,10,'o') + dots(2,14,'g')
 + '<div class="two"><div class="a" data-d="1.5"><strong>69&nbsp;500</strong><span>invitations en 14 tirages</span><p dir="rtl">دعوة في 14 سحبا</p></div><div class="a" data-d="1.7"><strong>382 à 435</strong><span>score minimal selon le tirage</span><p dir="rtl">أدنى درجة حسب السحب</p></div></div>',
 head("ATTENTION", "انتبه", "Le niveau 7<br><em>ne suffit pas toujours</em>", "المستوى 7 <em>لا يكفي دائما</em>")
 + '<div class="ga a" data-d=".5"><b>Niveau 7 : 64 points sur 100</b><div class="gt"><u class="r" data-w="64" data-s=".7"></u><q></q></div><p dir="rtl">المستوى 7: 64 نقطة من 100</p></div>'
 + '<div class="ga a" data-d=".9"><b>Niveau 8 : 68 points sur 100</b><div class="gt"><u class="g" data-w="68" data-s="1.1"></u><q></q></div><p dir="rtl">المستوى 8: 68 نقطة من 100</p></div>'
 + '<p class="lead a" data-d="1.5">Avant même le classement, ce profil doit avoir <b>67&nbsp;points</b> à la grille d\'admissibilité.</p><p class="lead ar a" data-d="1.65" dir="rtl">قبل الترتيب، يجب أن يجمع هذا الملف <b>67 نقطة</b> في جدول الأهلية.</p>',
 head("ET VOUS ?", "وأنت؟", "Calculez<br><em>votre score</em>", "احسب <em>درجتك</em>")
 + '<p class="lead a" data-d=".5">Calculateur gratuit, en deux minutes, sur <b>atlcanada.com</b></p><p class="lead ar a" data-d=".65" dir="rtl">حاسبة مجانية في دقيقتين على موقعنا</p>'
 + '<div class="cta a" data-d=".9"><strong>+1 514 295 6635</strong><span>Appel ou WhatsApp · <bdi class="ar">اتصال أو واتساب</bdi></span></div><p class="lead c a" data-d="1.2">En français, en anglais ou en arabe,<br>où que vous soyez.</p><p class="lead ar c a" data-d="1.3" dir="rtl">بالعربية أو الفرنسية أو الإنجليزية، أينما كنت.</p>']
HTML = f"""<!doctype html><meta charset=utf-8><style>{face}
*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1920px;overflow:hidden;background:radial-gradient(900px 700px at 88% 12%,#3a1d38 0,transparent 70%),linear-gradient(170deg,#0f1a30,#1a2a4c);font-family:'Source Sans 3',Cairo;color:#fff}}
.bar{{position:absolute;inset:0 0 auto;height:14px;background:#e0242b}}.logo{{position:absolute;left:64px;top:250px;width:380px}}
.tag{{position:absolute;right:64px;top:266px;border:2px solid #ffffff55;font:700 28px 'Source Sans 3',Cairo;padding:9px 24px;border-radius:40px}}
section{{position:absolute;left:64px;right:64px;top:400px;height:1030px;display:none;flex-direction:column;justify-content:center}}section.on{{display:flex}}
.k{{color:#ff8a8f;font-weight:700;font-size:30px;letter-spacing:1.5px}}.ar{{letter-spacing:0}}
h1{{font:700 76px/1.14 Lora;margin-top:12px}}h2{{font:700 44px/1.5 'Source Sans 3',Cairo;margin:8px 0 24px}}em{{font-style:normal;color:#ff6b72}}
.r{{--c:#e5484f}}.o{{--c:#f0a23a}}.g{{--c:#2fae6d}}
.big{{display:grid;grid-template-columns:repeat(3,1fr);gap:26px;margin:16px 0 30px}}.big div{{background:var(--c);border-radius:28px;font:700 230px/1.35 Lora;text-align:center}}
.lead{{font-size:39px;line-height:1.35;margin-top:22px;text-wrap:balance}}.lead.ar{{font-weight:600;font-size:36px;line-height:1.6;margin-top:6px}}.c{{text-align:center}}
.prof{{background:#ffffff14;border:2px solid #ffffff2e;border-radius:18px;padding:16px 24px;margin-bottom:14px}}.prof b{{font-size:31px;display:block;font-weight:600}}.prof p{{font-size:29px;font-weight:600;margin-top:2px}}
.lv{{width:96px;height:96px;border-radius:22px;background:var(--c);font:700 62px/92px Lora;text-align:center;flex:none}}
.br,.dr{{display:flex;align-items:center;gap:24px;margin-top:20px}}.tr{{flex:1;height:58px;border-radius:14px;background:#ffffff1c;overflow:hidden}}.tr u,.gt u{{display:block;height:100%;width:0;background:var(--c)}}.br strong{{font:700 76px/1 Lora;width:150px;text-align:right}}
.dt{{flex:1;display:grid;grid-template-columns:repeat(7,1fr);gap:12px}}.dt s{{height:40px;border-radius:10px;background:#ffffff22}}.dt s.r,.dt s.o,.dt s.g{{background:var(--c)}}.dr strong{{font:700 76px/1 Lora;width:190px;text-align:right}}.dr small{{font-size:40px;color:#c9d3e6}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:36px}}.two div{{background:#ffffff14;border:2px solid #ffffff2e;border-radius:20px;padding:20px 24px;text-align:center}}.two strong{{font:700 60px/1.2 Lora;display:block}}.two span{{font-size:30px}}.two p{{font-size:29px;font-weight:600}}
.ga{{background:#ffffff14;border:2px solid #ffffff2e;border-radius:20px;padding:20px 26px;margin-top:16px}}.ga b{{font-size:38px}}.ga p{{font-size:32px;font-weight:600;margin-top:8px}}.gt{{position:relative;height:46px;border-radius:12px;background:#ffffff1c;margin-top:14px}}.gt u{{border-radius:12px}}.gt q{{position:absolute;left:67%;top:-10px;bottom:-10px;width:6px;background:#fff;border-radius:3px}}.gt q:before,.gt q:after{{content:none}}
.gt:after{{content:"67";position:absolute;left:calc(67% + 18px);top:0;font:700 36px/46px 'Source Sans 3'}}
.cta{{background:#128c4b;border-radius:24px;text-align:center;padding:32px;margin-top:36px}}.cta strong{{display:block;font-size:80px;line-height:1.1}}.cta span{{font-size:34px;font-weight:600}}
footer{{position:absolute;left:64px;right:64px;top:1450px;border-top:4px solid #e0242b;padding-top:24px;display:flex;gap:26px;align-items:center;font-size:32px;line-height:1.38;font-weight:600}}footer img{{width:118px;display:block}}footer b{{color:#ff8a8f}}
.dots{{position:absolute;top:1640px;left:0;right:0;display:flex;gap:18px;justify-content:center}}.dots i{{width:14px;height:14px;border-radius:9px;background:#ffffff40}}.dots i.on{{background:#e0242b}}
</style><div class=bar></div><img class=logo src="LOGO"><div class=tag>Entrée express 2026</div>
{"".join(f"<section>{s}</section>" for s in S)}
<footer><div class=cc><img src="data:image/png;base64,{b64('assets/ccic-logo.png')}"></div><div>Consultant réglementé CCIC R705645 · <bdi class=ar>مستشار معتمد</bdi><br><b>Appel ou WhatsApp : +1 514 295 6635</b><br>atlcanada.com</div></footer>
<div class=dots>{"<i></i>"*5}</div><script>
const Q=(s,r=document)=>[...r.querySelectorAll(s)],E=x=>1-Math.pow(1-Math.min(1,Math.max(0,x)),3);
function show(s,t,out){{Q('section').forEach((e,i)=>e.classList.toggle('on',i==s));Q('.dots i').forEach((e,i)=>e.classList.toggle('on',i==s));
const sec=Q('section')[s];sec.style.opacity=1-out;Q('.a',sec).forEach(e=>{{const p=E((t-e.dataset.d)/.55);e.style.opacity=p;e.style.transform=`translateY(${{(1-p)*34}}px)`}});
Q('[data-w]',sec).forEach(e=>e.style.width=e.dataset.w*E((t-e.dataset.s)/1.1)+'%');Q('[data-n]',sec).forEach(e=>e.textContent=Math.round(e.dataset.n*E((t-e.dataset.s)/1.1)))}}</script>"""
def main():
    ap = "apercu" in sys.argv; logo = 'assets/logo-b-dark.svg'
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport=dict(width=1080, height=1920)); g.set_content(HTML.replace('LOGO', f"data:image/svg+xml;base64,{b64(logo)}")); g.evaluate("document.fonts.ready"); g.wait_for_timeout(500)
        shot = lambda s, t, o=0: (g.evaluate(f"show({s},{t},{o})"), g.screenshot(type="jpeg", quality=94))[1]
        print("haut/bas (390-1440) :", [(shot(i, 9), g.evaluate("(()=>{const s=document.querySelector('section.on');const r=[...s.children].map(e=>e.getBoundingClientRect());return [Math.round(r[0].top),Math.round(r.at(-1).bottom)]})()"))[1] for i in range(5)])
        if ap:
            for i in range(5): pathlib.Path(f"/home/claude/fr/s{i}.jpg").write_bytes(shot(i, 9))
            return
        out = R / "social" / NOM; tmp = f"{out}.tmp.mp4"
        ff = subprocess.Popen(["ffmpeg","-v","error","-y","-f","image2pipe","-c:v","mjpeg","-framerate",str(FPS),"-i","-","-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-shortest","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-c:v","libx264","-crf","18","-preset","medium","-c:a","aac","-movflags","+faststart",tmp], stdin=subprocess.PIPE)
        for s, d in enumerate(D):
            hold = None
            for f in range(round(d*FPS)):
                t = f/FPS; o = max(0, (t-(d-OUT))/OUT) if s < 4 else 0
                if t < ANIM or o: img = shot(s, t, o)
                else: hold = hold or shot(s, 9); img = hold
                ff.stdin.write(img)
        ff.stdin.close(); assert ff.wait() == 0
        pathlib.Path(tmp).rename(f"{out}.mp4"); pathlib.Path(f"{out}-cover.png").write_bytes((g.evaluate("show(0,9,0)"), g.screenshot())[1])
main()
