#!/usr/bin/env python3
"""Reel « Bilan 2026 (3/3) : les provinces » 1080x1920, 30 i/s, fond bleu nuit (HTML filmé avec Playwright).
Chiffres : sources officielles (alberta.ca, princeedwardisland.ca, welcomebc.ca, canada.ca). Usage : python3 tools/reel_francais.py [apercu]"""
import base64, pathlib, subprocess, sys
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent
NOM = "reel-2026-12-31-bilan-provinces"
D = [5.6, 7.6, 7.4, 7.6, 6.4]; FPS, ANIM, OUT = 30, 2.6, 0.3
b64 = lambda p: base64.b64encode((R / p).read_bytes()).decode()
F = lambda n, f, w, u='': f"@font-face{{font-family:'{n}';font-weight:{w};{u}src:url(data:font/woff2;base64,{b64('assets/fonts/'+f)})}}"
face = F('Lora','lora-latin-wght-normal.woff2','400 700') + F('Source Sans 3','source-sans-3-latin-wght-normal.woff2','200 900') + F('Cairo','cairo-arabic-wght-normal.woff2','200 1000','unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF;')
head = lambda k, ka, t, ta: f'<div class="k a" data-d="0">{k} · <bdi class="ar" dir="rtl">{ka}</bdi></div><h1 class="a" data-d=".1">{t}</h1><h2 class="a" data-d=".25" dir="rtl">{ta}</h2>'
SRC = lambda t: f'<div class="src">{t}</div>'
hb = lambda n, lab, laba, v, mx, c, d: f'<div class="hb a" data-d="{d}"><div class="tr"><div class="hl"><span>{lab}{"" if lab==laba else " · <bdi class=ar>"+laba+"</bdi>"}</span></div><u class="{c}" data-w="{v/mx*100:.1f}" data-s="{d+.2}"></u><strong data-n="{v}" data-s="{d+.2}">0</strong></div></div>'
PEI = [26,109,101,127,113,182,195,181,195,254,308,103]
mois = ['J','F','M','A','M','J','J','A','S','O','N','D']
col = lambda k, v: f'<div class="cl a" data-d="{.5+.06*k}"><strong data-n="{v}" data-s="{.7+.06*k}">0</strong><u class="{"r" if v==308 else "n"}" data-h="{v/308*100:.1f}" data-s="{.7+.06*k}"></u><i>{mois[k]}</i></div>'
S = [
 head("BILAN 2026 · PARTIE 3", "حصيلة 2026 · الجزء 3", "Les provinces :<br><em>l'Alberta atteint<br>son allocation</em>", "المقاطعات: <em>ألبرتا تستنفد حصتها</em>")
 + '<div class="big2 a" data-d=".6"><strong data-n="104" data-s=".8">0</strong><span>tirages en Alberta en 2026<br><bdi class="ar">جولة في ألبرتا</bdi></span></div>'
 + '<p class="lead c a" data-d="1.3">Alberta, Île-du-Prince-Édouard,<br>Colombie-Britannique : les chiffres officiels.</p><p class="lead ar c a" data-d="1.45" dir="rtl">الأرقام الرسمية للمقاطعات.</p>',
 head("ALBERTA", "ألبرتا", "16 600 invitations<br>en 104 tirages", "أكثر من <bdi>16,600</bdi> دعوة")
 + hb(0,"Opportunity","Opportunity",9656,9656,'r',.45) + hb(1,"Express Entry","Express Entry",4122,9656,'n',.65) + hb(2,"Rural Renewal","Rural Renewal",1565,9656,'n',.85) + hb(3,"Santé","الصحة",1031,9656,'n',1.05)
 + '<div class="two"><div class="a" data-d="1.5"><strong>6 603</strong><span>nominations allouées<br>(6 612 émises)</span><p dir="rtl">ترشيحات مخصصة (صدر <bdi>6,612</bdi>)</p></div><div class="a" data-d="1.7"><strong>≠</strong><span>invitation / nomination</span><p dir="rtl">الدعوة ليست ترشيحًا</p></div></div>'
 + SRC("Source : alberta.ca (page AAIP du 16 décembre 2026) · <bdi class=ar>المصدر</bdi>"),
 head("ÎLE-DU-PRINCE-ÉDOUARD", "جزيرة الأمير إدوارد", "1 894 invitations<br>en 14 tirages", "<bdi>1,894</bdi> دعوة في <bdi>14</bdi> جولة")
 + '<div class="cols a" data-d=".4">' + ''.join(col(k, v) for k, v in enumerate(PEI)) + '</div>'
 + '<p class="lead c a" data-d="1.6">Pic en novembre : <b>308</b> invitations</p><p class="lead ar c a" data-d="1.75" dir="rtl">الذروة في نوفمبر: <b><bdi>308</bdi></b> دعوات</p>'
 + SRC("Source : princeedwardisland.ca · <bdi class=ar>المصدر</bdi>"),
 head("C.-B. · PLAN FÉDÉRAL", "كولومبيا البريطانية والخطة الفيدرالية", "Décembre en C.-B. :<br><em>trois rondes</em>", "ديسمبر في كولومبيا البريطانية: <em>ثلاث جولات</em>")
 + '<div class="three">' + ''.join(f'<div class="a" data-d="{.5+.2*i}"><strong>{n}</strong><span>{d}</span><p dir="rtl">{da}</p></div>' for i,(n,d,da) in enumerate((("358","3 déc.","3 ديسمبر"),("727","10 déc.","10 ديسمبر"),("273","17 déc.","17 ديسمبر")))) + '</div>'
 + '<div class="ga a" data-d="1.3"><b>Cible fédérale, candidats des provinces</b><div class="nn"><strong>91 500</strong><span>2026</span><strong>92 500</strong><span>2027</span></div><p dir="rtl">هدف ترشيح المقاطعات لعامي <bdi>2026</bdi> &nbsp;و&nbsp; <bdi>2027</bdi></p></div>'
 + SRC("Sources : welcomebc.ca · canada.ca (IRCC) · <bdi class=ar>المصادر</bdi>"),
 head("ET VOUS ?", "وأنت؟", "Quel volet<br><em>pour votre profil ?</em>", "أي مسار <em>يناسب ملفك؟</em>")
 + '<p class="lead a" data-d=".5">Une invitation arrive sans préavis : gardez votre profil et vos documents prêts.</p><p class="lead ar a" data-d=".65" dir="rtl">تصل الدعوة دون إنذار: أبقِ ملفك ووثائقك جاهزة.</p>'
 + '<div class="cta a" data-d=".9"><strong>+1 514 295 6635</strong><span>Appel ou WhatsApp · <bdi class="ar">اتصال أو واتساب</bdi></span></div><p class="lead c a" data-d="1.2">Aucune invitation garantie<br><bdi class="ar">لا توجد دعوة مضمونة</bdi></p>']
HTML = f"""<!doctype html><meta charset=utf-8><style>{face}
*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1920px;overflow:hidden;background:radial-gradient(900px 700px at 88% 12%,#3a1d38 0,transparent 70%),linear-gradient(170deg,#0f1a30,#1a2a4c);font-family:'Source Sans 3',Cairo;color:#fff}}
.bar{{position:absolute;inset:0 0 auto;height:14px;background:#e0242b}}.logo{{position:absolute;left:64px;top:250px;width:380px}}
.tag{{position:absolute;right:64px;top:266px;border:2px solid #ffffff55;font:700 28px 'Source Sans 3',Cairo;padding:9px 24px;border-radius:40px}}
section{{position:absolute;left:64px;right:64px;top:400px;height:940px;display:none;flex-direction:column;justify-content:center}}section.on{{display:flex}}
.k{{color:#ff8a8f;font-weight:700;font-size:30px;letter-spacing:1.5px}}.ar{{letter-spacing:0}}
h1{{font:700 76px/1.14 Lora;margin-top:12px}}h2{{font:700 44px/1.5 'Source Sans 3',Cairo;margin:8px 0 24px}}em{{font-style:normal;color:#ff6b72}}
.r{{--c:#e5484f}}.o{{--c:#f0a23a}}.g{{--c:#2fae6d}}
.big{{display:grid;grid-template-columns:repeat(3,1fr);gap:26px;margin:16px 0 30px}}.big div{{background:var(--c);border-radius:28px;font:700 230px/1.35 Lora;text-align:center}}
.lead{{font-size:39px;line-height:1.35;margin-top:22px;text-wrap:balance}}.lead.ar{{font-weight:600;font-size:36px;line-height:1.6;margin-top:6px}}.c{{text-align:center}}
.prof{{background:#ffffff14;border:2px solid #ffffff2e;border-radius:18px;padding:16px 24px;margin-bottom:14px}}.prof b{{font-size:31px;display:block;font-weight:600}}.prof p{{font-size:29px;font-weight:600;margin-top:2px}}
.lv{{width:96px;height:96px;border-radius:22px;background:var(--c);font:700 62px/92px Lora;text-align:center;flex:none}}
.br,.dr{{display:flex;align-items:center;gap:24px;margin-top:20px}}.tr{{flex:1;height:58px;border-radius:14px;background:#ffffff1c;overflow:hidden}}.tr u,.gt u{{display:block;height:100%;width:0;background:var(--c)}}.br strong{{font:700 76px/1 Lora;width:150px;text-align:right}}
.dt{{flex:1;display:grid;grid-template-columns:repeat(7,1fr);gap:12px}}.dt s{{height:40px;border-radius:10px;background:#ffffff22}}.dt s.r,.dt s.o,.dt s.g{{background:var(--c)}}.dr strong{{font:700 76px/1 Lora;width:190px;text-align:right}}.dr small{{font-size:40px;color:#c9d3e6}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:20px}}.two div{{background:#ffffff14;border:2px solid #ffffff2e;border-radius:20px;padding:20px 24px;text-align:center}}.two strong{{font:700 46px/1.2 Lora;display:block}}.two span{{font-size:27px;display:block}}.two p{{font-size:26px;font-weight:600}}
.ga{{background:#ffffff14;border:2px solid #ffffff2e;border-radius:20px;padding:20px 26px;margin-top:16px}}.ga b{{font-size:38px}}.ga p{{font-size:32px;font-weight:600;margin-top:8px}}.gt{{position:relative;height:46px;border-radius:12px;background:#ffffff1c;margin-top:14px}}.gt u{{border-radius:12px}}.gt q{{position:absolute;left:67%;top:-10px;bottom:-10px;width:6px;background:#fff;border-radius:3px}}.gt q:before,.gt q:after{{content:none}}
.gt:after{{content:"67";position:absolute;left:calc(67% + 18px);top:0;font:700 36px/46px 'Source Sans 3'}}
.cta{{background:#128c4b;border-radius:24px;text-align:center;padding:32px;margin-top:36px}}.cta strong{{display:block;font-size:80px;line-height:1.1}}.cta span{{font-size:34px;font-weight:600}}
.hb{{margin-top:8px}}.hl{{position:absolute;left:16px;top:0;z-index:2;font-size:28px;line-height:50px;font-weight:700}}.hb .tr{{position:relative;height:50px}}.hb .tr strong{{position:absolute;right:18px;top:0;font:700 38px/50px Lora}}.hb .tr u.n{{--c:#5b7bb8}}
.big2{{display:flex;align-items:center;gap:30px;margin:30px 0 6px}}.big2 strong{{font:700 220px/1 Lora;color:#ff6b72}}.big2 span{{font-size:38px;line-height:1.4;font-weight:600}}
.cols{{display:flex;align-items:flex-end;gap:12px;height:430px;margin:20px 0 80px;border-bottom:4px solid #ffffff55}}.cl{{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%;position:relative}}.cl strong{{font:700 30px/1.3 Lora}}.cl u{{display:block;width:100%;height:0;border-radius:8px 8px 0 0;background:#5b7bb8}}.cl u.r{{background:#e5484f}}.cl i{{position:absolute;bottom:-52px;font:700 32px 'Source Sans 3';font-style:normal}}
.three{{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin:10px 0 20px}}.three div{{background:#ffffff14;border:2px solid #ffffff2e;border-radius:20px;padding:20px 12px;text-align:center}}.three strong{{font:700 88px/1.1 Lora;display:block;color:#ff8a8f}}.three span{{font-size:34px;font-weight:700;display:block}}.three p{{font-size:30px;font-weight:600}}
.nn{{display:grid;grid-template-columns:auto 1fr auto 1fr;align-items:baseline;gap:10px 16px;margin-top:10px}}.nn strong{{font:700 64px/1.1 Lora}}.nn span{{font-size:34px;font-weight:600;color:#c9d3e6}}
.src{{margin-top:22px;font-size:26px;color:#c9d3e6;font-weight:600}}
footer{{position:absolute;left:64px;right:64px;top:1450px;border-top:4px solid #e0242b;padding-top:24px;display:flex;gap:26px;align-items:center;font-size:32px;line-height:1.38;font-weight:600}}footer img{{width:118px;display:block}}footer b{{color:#ff8a8f}}
.dots{{position:absolute;top:1640px;left:0;right:0;display:flex;gap:18px;justify-content:center}}.dots i{{width:14px;height:14px;border-radius:9px;background:#ffffff40}}.dots i.on{{background:#e0242b}}
</style><div class=bar></div><img class=logo src="LOGO"><div class=tag>Bilan 2026 · 3/3</div>
{"".join(f"<section>{s}</section>" for s in S)}
<footer><div class=cc><img src="data:image/png;base64,{b64('assets/ccic-logo.png')}"></div><div>Consultant réglementé CCIC R705645 · <bdi class=ar>مستشار معتمد</bdi><br><b>Appel ou WhatsApp : +1 514 295 6635</b><br>atlcanada.com</div></footer>
<div class=dots>{"<i></i>"*5}</div><script>
const Q=(s,r=document)=>[...r.querySelectorAll(s)],E=x=>1-Math.pow(1-Math.min(1,Math.max(0,x)),3);
function show(s,t,out){{Q('section').forEach((e,i)=>e.classList.toggle('on',i==s));Q('.dots i').forEach((e,i)=>e.classList.toggle('on',i==s));
const sec=Q('section')[s];sec.style.opacity=1-out;Q('.a',sec).forEach(e=>{{const p=E((t-e.dataset.d)/.55);e.style.opacity=p;e.style.transform=`translateY(${{(1-p)*34}}px)`}});
Q('[data-w]',sec).forEach(e=>e.style.width=e.dataset.w*E((t-e.dataset.s)/1.1)+'%');Q('[data-h]',sec).forEach(e=>e.style.height=e.dataset.h*E((t-e.dataset.s)/1.1)*.78+'%');Q('[data-n]',sec).forEach(e=>e.textContent=Math.round(e.dataset.n*E((t-e.dataset.s)/1.1)).toLocaleString('fr-FR'))}}</script>"""
def main():
    ap = "apercu" in sys.argv; logo = 'assets/logo-b-dark.svg'
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport=dict(width=1080, height=1920)); g.set_content(HTML.replace('LOGO', f"data:image/svg+xml;base64,{b64(logo)}")); g.evaluate("document.fonts.ready"); g.wait_for_timeout(500)
        shot = lambda s, t, o=0: (g.evaluate(f"show({s},{t},{o})"), g.screenshot(type="jpeg", quality=94))[1]
        print("haut/bas (390-1440) :", [(shot(i, 9), g.evaluate("(()=>{const s=document.querySelector('section.on');const r=[...s.children].map(e=>e.getBoundingClientRect());return [Math.round(r[0].top),Math.round(r.at(-1).bottom)]})()"))[1] for i in range(5)])
        if ap:
            for i in range(5): pathlib.Path(f"/tmp/claude-0/-home-claude-atlcanada-site/2b79505a-99b6-54c1-b006-7c2b21c64f02/scratchpad/s{i}.jpg").write_bytes(shot(i, 9))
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
