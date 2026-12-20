import os, html, base64, subprocess
from playwright.sync_api import sync_playwright
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'))
FONTS=os.path.join(ROOT,'tools','actu_img','fonts')
OUT=os.path.join(ROOT,'social'); TMP=os.environ.get('TMPD','/tmp/reel1220'); os.makedirs(TMP,exist_ok=True)
def b64(p,m): return f"data:{m};base64,"+base64.b64encode(open(p,'rb').read()).decode()
LOGO=b64(os.path.join(ROOT,'assets','logo-b.svg'),'image/svg+xml')
CCIC=b64(os.path.join(ROOT,'assets','ccic-logo.png'),'image/png')
def ff(w):
    a=b64(f'{FONTS}/cairo-arabic-{w}-normal.woff2','font/woff2'); l=b64(f'{FONTS}/cairo-latin-{w}-normal.woff2','font/woff2')
    return (f"@font-face{{font-family:Cairo;font-weight:{w};src:url({a});unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF}}"
            f"@font-face{{font-family:Cairo;font-weight:{w};src:url({l});unicode-range:U+0000-00FF,U+2000-206F}}")
CSS=ff(600)+ff(700)+"""
*{box-sizing:border-box;margin:0}
body{width:1080px;height:1920px;background:#F1EBDE;color:#16233D;font-family:'Source Sans 3',sans-serif;position:relative;overflow:hidden}
.top{position:absolute;top:70px;left:70px;right:70px;display:flex;justify-content:space-between;align-items:center}
.top img{height:96px}.tag{background:#E1232B;color:#fff;font-weight:700;font-size:30px;padding:10px 26px;border-radius:40px;letter-spacing:.5px}
.main{position:absolute;top:240px;left:70px;right:70px;bottom:330px;display:flex;flex-direction:column;justify-content:center;gap:34px}
h1{font-family:Lora,serif;font-weight:700;font-size:86px;line-height:1.08;color:#16233D}
h1 em{color:#E1232B;font-style:normal}
.ar{direction:rtl;font-family:Cairo,sans-serif;font-weight:700;font-size:70px;line-height:1.35;color:#E1232B}
.bar{width:140px;height:8px;background:#E1232B;border-radius:4px}
.pt{background:#fff;border-left:10px solid #E1232B;border-radius:18px;padding:24px 32px;box-shadow:0 4px 18px #16233d1a}
.pt .f{font-size:46px;font-weight:700;line-height:1.15}
.pt .a{direction:rtl;font-family:Cairo,sans-serif;font-weight:600;font-size:40px;line-height:1.4;color:#16233D;margin-top:8px;opacity:.9}
.big{font-family:Lora,serif;font-size:120px;font-weight:700;color:#E1232B;line-height:1}
.src{font-size:30px;color:#46506a}
.srcar{direction:rtl;font-family:Cairo;font-size:28px;color:#46506a}
.foot{position:absolute;left:0;right:0;bottom:0;height:270px;background:#16233D;color:#fff;padding:36px 70px;display:flex;align-items:center;gap:36px}
.foot img{height:120px;background:#fff;border-radius:14px;padding:8px}
.foot .t{font-size:30px;line-height:1.4}.foot .t b{font-size:40px}.foot .ar2{direction:rtl;font-family:Cairo;font-size:26px;opacity:.85}
"""
def foot():
    return f"""<div class=foot><img src="{CCIC}"><div class=t>Consultant réglementé CCIC <bdi>R705645</bdi><div class=ar2>مستشار معتمد · <bdi>CCIC R705645</bdi></div>
<b>Tél. et WhatsApp : <bdi>+1 514 295 6635</bdi></b><br>atlcanada.com</div></div>"""
def page(tag,body,cover=False):
    return f"""<html><head><meta charset=utf-8><style>{CSS}</style></head><body>
<div class=top><img src="{LOGO}"><div class=tag>{tag}</div></div><div class=main>{body}</div>{foot()}</body></html>"""
def pt(f,a): return f'<div class=pt><div class=f>{f}</div><div class=a>{a}</div></div>'
S=[]
S.append(page("MISE EN GARDE · تنبيه",
 '<h1>Votre consultant est-il <em>vraiment autorisé</em> ?</h1><div class=bar></div><div class=ar>هل مستشاركم <bdi>مرخَّص</bdi> فعلًا لتمثيلكم؟</div><div class=src>Une vérification de 2 minutes avant de signer.</div><div class=srcar>تحقّق يستغرق دقيقتين قبل التوقيع.</div>'))
S.append(page("ÉTAPE 1 · الخطوة 1",
 '<h1>Qui a le droit de vous <em>représenter</em> ?</h1><div class=bar></div>'+
 pt("Consultant en immigration réglementé (CICC)","مستشار هجرة مرخَّص لدى <bdi>CICC</bdi>")+
 pt("Avocat ou parajuriste d'un barreau canadien","محامٍ أو مساعد قانوني مسجَّل في نقابة كندية")+
 pt("Notaire du Québec (pour les dossiers du Québec)","موثّق في كيبيك (لملفات كيبيك)")+
 '<div class=src>Contre rémunération, la représentation auprès d\'IRCC est réservée à ces professionnels.</div>'))
S.append(page("ÉTAPE 2 · الخطوة 2",
 '<h1>Cherchez son nom dans le <em>registre public</em></h1><div class=bar></div>'+
 pt("Registre public du CICC (college-ic.ca)","السجل العام لدى <bdi>CICC</bdi> على الموقع <bdi>college-ic.ca</bdi>")+
 pt("Vérifiez le nom, le numéro de permis et le statut « actif »","تأكّدوا من الاسم ورقم الرخصة وحالة الرخصة «سارية»")+
 pt("Pas dans le registre ? Ne lui confiez pas votre dossier","غير مسجَّل؟ لا تسلّموه ملفكم")))
S.append(page("SIGNAUX D'ALARME · علامات تحذير",
 '<h1>À <em>éviter</em> absolument</h1><div class=bar></div>'+
 pt("Une promesse de visa ou de résultat garanti","وعد بتأشيرة أو بنتيجة مضمونة")+
 pt("Aucun contrat écrit, aucun reçu","لا عقد مكتوب ولا إيصال")+
 pt("On vous conseille de cacher des faits ou de fournir de faux documents","يطلب منكم إخفاء معلومات أو تقديم وثائق مزوّرة")+
 pt("On vous fait signer un formulaire vide","يُطلب منكم توقيع نموذج فارغ")))
S.append(page("VOS DROITS · حقوقكم",
 '<h1>Vous restez <em>responsable</em> de votre dossier</h1><div class=bar></div>'+
 pt("Lisez tout avant de signer et gardez une copie","اقرؤوا كل شيء قبل التوقيع واحتفظوا بنسخة")+
 pt("Une fausse déclaration peut entraîner une interdiction de territoire de 5 ans","التصريح الكاذب قد يؤدي إلى منع من دخول كندا لمدة <bdi>5</bdi> سنوات")+
 '<div class=src>Sources : IRCC (canada.ca), « Utiliser un représentant » · CICC (college-ic.ca)</div><div class=srcar>المصادر: <bdi>IRCC</bdi>، <bdi>CICC</bdi></div>'))
S.append(page("CONSULTATION · استشارة",
 '<h1>Un doute sur votre <em>dossier</em> ?</h1><div class=bar></div><div class=ar>هل لديكم شك بخصوص ملفكم؟ لنراجعه معًا.</div>'+
 pt("Consultation avec un consultant réglementé","استشارة مع مستشار معتمد")+
 '<div class=src>Information générale : aucun résultat, visa ou délai n\'est garanti.</div><div class=srcar>معلومات عامة: لا توجد نتيجة أو تأشيرة أو مدة مضمونة.</div>'))
cover=page("MISE EN GARDE · تنبيه",
 '<h1 style="font-size:96px">Votre consultant est-il <em>vraiment autorisé</em> ?</h1><div class=bar></div><div class=ar style="font-size:78px">هل مستشاركم <bdi>مرخَّص</bdi> فعلًا؟</div><div class=src>Vérifiez-le au registre public du CICC.</div><div class=srcar>تحقّقوا من السجل العام لدى <bdi>CICC</bdi>.</div>')
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    for i,h in enumerate(S+[cover]):
        pg.set_content(h); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
        pg.screenshot(path=f'{TMP}/s{i}.png')
    b.close()
import shutil; shutil.copy(f'{TMP}/s6.png',f'{OUT}/reel-2026-12-20-verifier-consultant-cover.png')
D=6.5;X=0.5
cmd=['ffmpeg','-y']
for i in range(6): cmd+=['-loop','1','-t',str(D+X),'-i',f'{TMP}/s{i}.png']
f='';last='0:v'
for i in range(1,6):
    f+=f"[{last}][{i}:v]xfade=transition=fade:duration={X}:offset={i*D}[v{i}];";last=f'v{i}'
cmd+=['-filter_complex',f.rstrip(';'),'-map',f'[{last}]','-r','30','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',f'{OUT}/reel-2026-12-20-verifier-consultant.mp4']
subprocess.run(cmd,check=True,capture_output=True)
