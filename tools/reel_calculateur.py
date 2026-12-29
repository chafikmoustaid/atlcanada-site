#!/usr/bin/env python3
"""Reel « Calculez votre score Entrée express » 1080x1920, 30 i/s, fond beige : l'outil du site filmé dans un téléphone.
Captures : /tmp/r (calculateur en français, largeur 360, échelle 3). Usage : python3 tools/reel_calculateur.py [apercu]"""
import base64, pathlib, subprocess, sys
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent; C = pathlib.Path('/tmp/r')
NOM = "reel-2026-12-29-calculateur-score"
D = [4.6, 6.4, 6.6, 6.2, 5.6, 6.0]; FPS, OUT = 30, .3
b64 = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
F = lambda n, f, w, u='': f"@font-face{{font-family:'{n}';font-weight:{w};{u}src:url(data:font/woff2;base64,{b64(R/'assets/fonts'/f)})}}"
face = F('Lora','lora-latin-wght-normal.woff2','400 700') + F('Source Sans 3','source-sans-3-latin-wght-normal.woff2','200 900') + F('Cairo','cairo-arabic-wght-normal.woff2','200 1000','unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF;')
head = lambda t, ta: f'<h1 class="a" data-d=".05">{t}</h1><h2 class="a" data-d=".2" dir="rtl">{ta}</h2>'
img = lambda n, i='': f'<img src="data:image/png;base64,{b64(C/(n+".png"))}" {i}>'
# k : temps:décalage vertical (px) ; x : temps de passage à la seconde image ; tap : temps, x, y dans l'image
phone = lambda k, a, b='', x='', tap='': f'<div class="ph a" data-d=".3"><div class="isl"></div><div class="sc" data-k="{k}">{img(a)}{img(b, f"""class="b" data-x="{x}" """) if b else ""}{tap}</div></div>'
item = lambda d, a, ar: f'<div class="it a" data-d="{d}"><i>✓</i><div><b>{a}</b><p dir="rtl">{ar}</p></div></div>'
S = [
 head("Entrée express :<br><em>votre score suffit-il ?</em>", "الدخول السريع: <em>هل درجتك كافية؟</em>") + item(.6,"Votre score estimé, point par point","درجتك التقديرية بالتفصيل") + item(.9,"Votre admissibilité, sur 100","أهليتك من 100") + item(1.2,"Les tirages où il aurait suffi","السحوبات التي كانت ستكفي فيها") + '<p class="lead a" data-d="1.7">Le calculateur gratuit d\'ATL&nbsp;Canada répond en deux minutes.</p><p class="lead ar a" data-d="1.85" dir="rtl">حاسبة ATL Canada المجانية تجيبك في دقيقتين.</p>',
 head("1. Répondez avec<br>des <em>boutons</em>", "1. أجب <em>بالأزرار</em>") + phone("0:0,1.2:0,3.2:1180", "form7", "form9", "4.2", '<u class="tap" data-t="4.0" style="left:336px;top:1571px"></u>'),
 head("2. Le score change<br><em>tout de suite</em>", "2. تتغير الدرجة <em>فورًا</em>") + phone("0:0,3.6:0,5:560", "res7", "res9", "1.8"),
 head("3. Comparez avec<br><em>les vrais tirages</em>", "3. قارن مع <em>السحوبات الحقيقية</em>") + phone("0:0,2:0,4.6:840", "draws"),
 head("4. Voyez comment<br><em>gagner des points</em>", "4. اعرف كيف <em>تكسب النقاط</em>") + phone("0:0,2.6:0,4.2:330", "gains"),
 head("Et vous, <em>combien ?</em>", "وأنت، <em>كم درجتك؟</em>") + '<div class="site a" data-d=".4">atlcanada.com</div><p class="lead c a" data-d=".55">Menu « Calculateur »<br>Gratuit, sans inscription</p><p class="lead ar c a" data-d=".7" dir="rtl">قائمة «الحاسبة» · مجانًا وبدون تسجيل</p><div class="cta a" data-d="1"><strong>+1 514 295 6635</strong><span>Appel ou WhatsApp · <bdi class="ar">اتصال أو واتساب</bdi></span></div><p class="lead c a" data-d="1.3">Envoyez-nous votre score,<br>nous vous disons quoi en faire.</p><p class="lead ar c a" data-d="1.45" dir="rtl">أرسل لنا درجتك ونخبرك بالخطوة التالية.</p>']
HTML = f"""<!doctype html><meta charset=utf-8><style>{face}
*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1920px;overflow:hidden;background:radial-gradient(900px 700px at 90% 8%,#f9e3d3 0,transparent 70%),linear-gradient(170deg,#f8f2e7,#eadfca);font-family:'Source Sans 3',Cairo;color:#14213d}}
.bar{{position:absolute;inset:0 0 auto;height:14px;background:#df2029}}.logo{{position:absolute;left:64px;top:236px;width:380px}}
.tag{{position:absolute;right:64px;top:256px;border:2px solid #14213d55;font:700 28px 'Source Sans 3';padding:9px 24px;border-radius:40px}}
section{{position:absolute;left:64px;right:64px;top:380px;height:1060px;display:none;overflow:hidden}}section.on{{display:block}}section.mid.on{{display:flex;flex-direction:column;justify-content:center}}
h1{{font:700 74px/1.14 Lora}}h2{{font:700 44px/1.5 'Source Sans 3',Cairo;margin:6px 0 24px}}em{{font-style:normal;color:#c8161f}}.ar{{letter-spacing:0}}
.ph{{position:absolute;left:96px;top:276px;width:760px;height:1200px;border:16px solid #14213d;border-radius:76px;background:#eef3fa;overflow:hidden;box-shadow:0 30px 70px rgba(20,33,61,.28)}}
  .ph:before{{content:'';position:absolute;z-index:2;left:0;right:0;top:0;height:62px;background:#eef3fa}}
.isl{{position:absolute;z-index:3;top:16px;left:50%;width:180px;height:34px;margin-left:-90px;border-radius:30px;background:#14213d}}
.sc{{position:absolute;left:14px;top:66px;width:700px}}.sc img{{width:700px;display:block;border-radius:40px}}.sc img.b{{position:absolute;left:0;top:0;opacity:0}}
.tap{{position:absolute;width:120px;height:120px;margin:-60px;border-radius:50%;background:rgba(223,32,41,.35);border:6px solid #df2029;opacity:0}}
.it{{display:flex;gap:26px;align-items:center;background:#fff;border-radius:24px;padding:20px 28px;margin-top:18px;box-shadow:0 10px 26px rgba(20,33,61,.09)}}.it i{{flex:none;width:72px;height:72px;border-radius:50%;background:#1d9a57;color:#fff;font:700 44px/72px 'Source Sans 3';text-align:center}}.it div{{flex:1}}.it b{{font-size:40px;line-height:1.2;display:block}}.it p{{font-size:34px;font-weight:600;line-height:1.5;text-align:left}}
.lead{{font-size:41px;line-height:1.35;margin-top:30px;text-wrap:balance}}.lead.ar{{font-weight:600;font-size:37px;line-height:1.6;margin-top:6px}}.c{{text-align:center}}
.site{{background:#14213d;color:#fff;border-radius:28px;text-align:center;font:700 92px/1.7 Lora;margin-top:14px}}
.cta{{background:#128c4b;color:#fff;border-radius:28px;text-align:center;padding:30px;margin-top:32px}}.cta strong{{display:block;font-size:82px;line-height:1.1}}.cta span{{font-size:35px;font-weight:600}}
footer{{position:absolute;left:64px;right:64px;top:1450px;border-top:4px solid #df2029;padding-top:22px;display:flex;gap:26px;align-items:center;font-size:32px;line-height:1.38;font-weight:600}}footer img{{width:118px;display:block}}footer b{{color:#c8161f}}
.dots{{position:absolute;top:1640px;left:0;right:0;display:flex;gap:18px;justify-content:center}}.dots i{{width:14px;height:14px;border-radius:9px;background:#14213d33}}.dots i.on{{background:#df2029}}
</style><div class=bar></div><img class=logo src="data:image/svg+xml;base64,{b64(R/'assets/logo-b.svg')}"><div class=tag>Outil gratuit · <bdi class=ar>أداة مجانية</bdi></div>
{"".join(f'<section class="{"mid" if i in (0,5) else ""}">{s}</section>' for i, s in enumerate(S))}
<footer><div><img src="data:image/png;base64,{b64(R/'assets/ccic-logo.png')}"></div><div>Consultant réglementé CCIC R705645 · <bdi class=ar>مستشار معتمد</bdi><br><b>Appel ou WhatsApp : +1 514 295 6635</b><br>atlcanada.com</div></footer>
<div class=dots>{"<i></i>"*6}</div><script>
const Q=(s,r=document)=>[...r.querySelectorAll(s)],c=x=>Math.min(1,Math.max(0,x)),E=x=>1-Math.pow(1-c(x),3),I=x=>{{x=c(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}};
function show(s,t,out){{Q('section').forEach((e,i)=>e.classList.toggle('on',i==s));Q('.dots i').forEach((e,i)=>e.classList.toggle('on',i==s));
const S=Q('section')[s];S.style.opacity=1-out;Q('.a',S).forEach(e=>{{const p=E((t-e.dataset.d)/.55);e.style.opacity=p;e.style.transform=`translateY(${{(1-p)*(e.className.includes('ph')?120:34)}}px)`}});
Q('.sc',S).forEach(e=>{{const K=e.dataset.k.split(',').map(x=>x.split(':').map(Number));let y=K[K.length-1][1];for(let i=0;i<K.length-1;i++)if(t>=K[i][0]&&t<K[i+1][0])y=K[i][1]+(K[i+1][1]-K[i][1])*I((t-K[i][0])/(K[i+1][0]-K[i][0]));e.style.transform=`translateY(${{-y}}px)`}});
Q('img.b',S).forEach(e=>e.style.opacity=c((t-e.dataset.x)/.25));Q('.tap',S).forEach(e=>{{const q=(t-e.dataset.t)/.7;e.style.opacity=q<0||q>1?0:Math.sin(q*Math.PI);e.style.transform=`scale(${{1.5-.7*c(q*1.5)}})`}})}}</script>"""
def main():
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport=dict(width=1080, height=1920)); g.set_content(HTML); g.evaluate("document.fonts.ready"); g.wait_for_timeout(600)
        shot = lambda s, t, o=0: (g.evaluate(f"show({s},{t},{o})"), g.screenshot(type="jpeg", quality=93))[1]
        if "apercu" in sys.argv:
            for n, (s, t) in enumerate([(0,4),(1,1),(1,4.35),(2,1.2),(2,5.8),(3,1.8),(3,5.4),(4,5),(5,5)]): pathlib.Path(f"/tmp/r/v{n}.jpg").write_bytes(shot(s, t))
            print([g.evaluate(f"(()=>{{show({s},9,0);const r=[...document.querySelector('section.on').children].map(e=>e.getBoundingClientRect());return [Math.round(r[0].top),Math.round(r.at(-1).bottom)]}})()") for s in (0,5)]); return
        out = R / "social" / NOM; tmp = f"{out}.tmp.mp4"
        ff = subprocess.Popen(["ffmpeg","-v","error","-y","-f","image2pipe","-c:v","mjpeg","-framerate",str(FPS),"-i","-","-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-shortest","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-c:v","libx264","-crf","18","-preset","medium","-c:a","aac","-movflags","+faststart",tmp], stdin=subprocess.PIPE)
        for s, d in enumerate(D):
            last = None
            for f in range(round(d*FPS)):
                t = f/FPS; o = max(0, (t-(d-OUT))/OUT) if s < len(D)-1 else 0
                if s in (0, len(D)-1) and t > 2.6 and not o: last = last or shot(s, 9); im = last
                else: im = shot(s, t, o)
                ff.stdin.write(im)
        ff.stdin.close(); assert ff.wait() == 0
        pathlib.Path(tmp).rename(f"{out}.mp4"); g.evaluate("show(0,9,0)"); g.screenshot(path=f"{out}-cover.png")
main()
