"""Rendu des graphiques d'actualités ATL Canada en FR / EN / AR (PNG 1600 px de large).

Usage : python3 tools/actu_img/render.py [nom ...]   (sans argument : toutes les images)
Chaque image est décrite dans specs_*.py (textes en trois langues). Sortie :
  assets/actu/<nom>.png (FR), <nom>-en.png, <nom>-ar.png
"""
import os, sys, re, html, importlib, glob
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(ROOT, 'assets', 'actu')
W = 1100
SCALE = 1600 / W
NB = ' '  # espace fine insécable

INK, RED, MID, BEIGE, MUTED, PAPER = '#15233e', '#e2252b', '#3d5a8c', '#efe9dd', '#46506a', '#faf8f4'
COL = {'red': RED, 'navy': INK, 'mid': MID, 'gray': '#8a93a8', 'dash': 'transparent'}

def T(fr, en, ar):
    return {'fr': fr, 'en': en, 'ar': ar}

def n(v, lang, dec=0):
    """Nombre formaté : 380 000 (fr) / 380,000 (en, ar)."""
    s = f'{abs(v):,.{dec}f}'
    if lang == 'fr':
        s = s.replace(',', NB).replace('.', ',')
    return ('-' if v < 0 else '') + s

def NT(v, dec=0, suf=None):
    """Nombre trilingue ; suf = suffixe T (ex. T(' %','%','%'))."""
    r = {}
    for l in ('fr', 'en', 'ar'):
        r[l] = n(v, l, dec) + (suf[l] if suf else '')
    return r

def tx(v, lang):
    if v is None: return ''
    r = v[lang] if isinstance(v, dict) else str(v)
    return re.sub(r'(?<=\d) (?=\d{3}(?!\d))', NB, r)

def e(v, lang):
    s = html.escape(tx(v, lang))
    return s.replace('&lt;b&gt;', '<b>').replace('&lt;/b&gt;', '</b>').replace('&lt;br&gt;', '<br>').replace('&lt;bdi&gt;', '<bdi>').replace('&lt;/bdi&gt;', '</bdi>')

FOOT = {
    'fr': 'ATL Canada · Consultant réglementé CCIC R705645 · atlcanada.com',
    'en': 'ATL Canada · Regulated consultant CICC R705645 · atlcanada.com',
    'ar': 'ATL Canada · مستشار هجرة مرخَّص (CCIC رقم R705645) · atlcanada.com',
}
def bdi(s):
    return ' · '.join('<bdi>' + html.escape(p) + '</bdi>' for p in s.split(' · '))
import base64
LOGO = 'data:image/svg+xml;base64,' + base64.b64encode(open(os.path.join(ROOT, 'assets', 'logo-b.svg'), 'rb').read()).decode()
SRCW = {'fr': 'Source : ', 'en': 'Source: ', 'ar': 'المصدر: '}
SRCWS = {'fr': 'Sources : ', 'en': 'Sources: ', 'ar': 'المصادر: '}

CSS = """
@font-face{font-family:Cairo;font-weight:400;src:url(FONTS/cairo-arabic-400-normal.woff2)}
@font-face{font-family:Cairo;font-weight:600;src:url(FONTS/cairo-arabic-600-normal.woff2)}
@font-face{font-family:Cairo;font-weight:700;src:url(FONTS/cairo-arabic-700-normal.woff2)}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#faf8f4}
body{width:%(W)dpx;font-family:'Source Sans 3','Liberation Sans',Arial,sans-serif;color:#15233e;font-size:17px;line-height:1.35}
body.ar{font-family:Cairo,'Source Sans 3',sans-serif;line-height:1.55}
.page{border-top:9px solid #e2252b;padding:34px 48px 30px}
h1{font-family:Lora,Georgia,serif;font-weight:700;font-size:33px;line-height:1.2;color:#15233e}
body.ar h1{font-family:Cairo,sans-serif;font-weight:700;font-size:31px;line-height:1.45}
.sub{color:#46506a;font-size:17px;margin-top:4px}
.blk{margin-top:20px}
h3{font-size:19px;font-weight:700;margin-bottom:10px}
.row{display:grid;align-items:center;margin:0 0 14px;position:relative;z-index:1}
.row .lb{color:#46506a;font-size:18px;padding-inline-end:14px}
.row .lb small{display:block;font-size:14.5px;color:#46506a;font-weight:400;line-height:1.25}
.row .lb b{display:block;color:#15233e;font-size:19px;line-height:1.2}
.track{position:relative;height:100%%}
.bar{height:38px;border-radius:3px;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:17px}
.val{font-weight:700;font-size:20px;white-space:nowrap}
.val i{font-style:normal;font-weight:400;font-size:15px;color:#46506a;margin-inline-start:8px}
.cell{display:flex;align-items:center;gap:10px}
.axis{display:flex;justify-content:space-between;border-top:1.5px solid #9aa2b2;margin-top:2px;font-size:14px;color:#46506a;padding-top:3px}
.stats{display:grid;gap:16px}
.stat{background:#fff;border:1px solid #ece6d8;border-top:5px solid #e2252b;border-radius:6px;padding:12px 20px 14px}
.stat b{display:block;font-family:Lora,Georgia,serif;font-size:50px;line-height:1.1;color:#15233e}
body.ar .stat b{font-family:Cairo,sans-serif;font-size:44px}
.stat span{color:#46506a;font-size:16px;line-height:1.3;display:block}
.note{background:#efe9dd;border-radius:10px;padding:14px 22px;font-size:17.5px;line-height:1.4}
.note ul{list-style:none}
.note li{position:relative;padding-inline-start:20px;margin:5px 0}
.note li:before{content:'';position:absolute;inset-inline-start:0;top:.55em;width:9px;height:9px;border-radius:50%%;background:#e2252b}
.note.dash li:before{background:#15233e}
.fine{color:#46506a;font-size:14.5px;margin:6px 0 4px}
.cards{display:grid;gap:16px}
.card{background:#fff;border:1px solid #ece6d8;border-top:4px solid #e2252b;border-radius:6px;padding:14px 18px;min-height:150px}
.card .tag{display:inline-block;background:#15233e;color:#fff;font-size:13px;font-weight:700;border-radius:20px;padding:1px 11px;margin-bottom:6px}
.card .tag.g{background:#6b7590}
.card h4{font-family:Lora,Georgia,serif;font-size:21px;line-height:1.25;margin-bottom:4px}
body.ar .card h4{font-family:Cairo,sans-serif;font-size:20px}
.card p{font-size:16px;color:#26324c;line-height:1.4}
.card ul{padding-inline-start:20px;font-size:16.5px;line-height:1.4}
.card li{margin:5px 0}
.card.navy{border-top-color:#15233e}.card.gray{border-top-color:#8a93a8;background:#efe9dd}
.card.side{border-top:1px solid #ece6d8;border-inline-start:6px solid #e2252b;background:#efe9dd}
.card.side.navy{border-inline-start-color:#15233e}
.card h4.big{font-size:25px}
.card .hl{font-size:21px;font-weight:700;margin:2px 0 8px}
.card .hl.red{color:#e2252b}
.tl{display:grid;position:relative;margin-top:6px}
.tl .st{text-align:center;position:relative;padding-top:52px;padding-inline:10px}
.tl .st h5{position:absolute;top:0;inset-inline:0;font-size:20px;font-weight:700;text-align:center}
.tl .st:before{content:'';position:absolute;top:42px;inset-inline:0;height:3px;background:#15233e}
.tl .st:after{content:'';position:absolute;top:34px;left:50%%;margin-left:-10px;width:20px;height:20px;border-radius:50%%;background:#15233e}
.tl .st.red:after{background:#e2252b}.tl .st.red h5{color:#e2252b}
.tl .st.mid:after{background:#3d5a8c}
.tl .st p{font-size:16.5px;line-height:1.35;padding-top:12px}
.foot{margin-top:26px;color:#46506a;font-size:15px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.panel{border-radius:10px;padding:18px 22px}
.panel h4{font-family:Lora,Georgia,serif;font-size:24px;margin-bottom:8px}
body.ar .panel h4{font-family:Cairo,sans-serif}
.panel ul{list-style:none}
.panel li{position:relative;padding-inline-start:26px;margin:9px 0;font-size:17px;line-height:1.4}
.panel li:before{content:'';position:absolute;inset-inline-start:2px;top:.5em;width:11px;height:11px;border-radius:50%%;background:#15233e}
.panel.chg{background:#fff;border:2.5px solid #e2252b}.panel.chg li:before{background:#e2252b}
.panel.keep{background:#efe9dd}
.vb{display:flex;align-items:flex-end;gap:44px;height:290px;border-bottom:2.5px solid #15233e;padding-inline:26px;margin:12px 0 6px}
.vb div.c{width:180px;text-align:center}
.vb div.c b{display:block;font-size:26px;margin-bottom:6px}
.vb div.c u{display:block;text-decoration:none;border-radius:3px 3px 0 0}
.vl{display:flex;gap:44px;padding-inline:26px;font-size:20px;font-weight:700}
.vl span{width:180px;text-align:center}
.seg{display:flex;height:38px}
.seg div{display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:17px}
table.t{width:100%%;border-collapse:collapse;font-size:17px}
table.t th{text-align:start;font-size:14.5px;color:#46506a;font-weight:600;padding:6px 10px;border-bottom:2px solid #15233e}
table.t td{padding:9px 10px;border-bottom:1px solid #e3dccb;vertical-align:top}
table.t td.num{font-weight:700;white-space:nowrap}
table.t tr.hi td{background:#fbe9e9}
body.ar *{font-family:Cairo,'Source Sans 3',sans-serif !important}
body.b,html:has(body.b){background:#f1ebde}
body.b .page{border-top:0;padding-top:30px}
body.b .hdr{display:flex;justify-content:space-between;align-items:flex-start;gap:20px}
body.b .hdr img{height:46px;margin-top:4px}
body.b .card.side,body.b .note,body.b .panel.keep{background:#e3dbc6;border-color:#e3dbc6}
body.b .card{border-color:#e3dbc6}
body.b .foot{border-top:2px solid #15233e;padding-top:12px;margin-top:30px;font-size:14.5px}
.pill{background:#fff;border-radius:6px;padding:9px 14px;font-size:17px;margin:8px 0;line-height:1.35}
.btn{border-radius:8px;padding:10px 14px;font-weight:700;font-size:17px;color:#fff;margin:8px 0;line-height:1.3}
.stamp{display:inline-block;border:2.5px solid #15233e;font-weight:700;font-size:15px;letter-spacing:.06em;padding:3px 12px;white-space:nowrap}
.stamp.red{border-color:#e2252b;color:#e2252b}
.lg{display:grid;grid-template-columns:260px 1fr auto;gap:24px;align-items:center;border-top:2.5px solid #15233e;padding:16px 0}
.lg:last-child{border-bottom:0}
.lg .big{font-family:Lora,Georgia,serif;font-weight:700;font-size:56px;line-height:1.05}
body.ar .lg .big{font-family:Cairo,sans-serif;font-size:46px}
.lg .big small{display:block;font-family:'Source Sans 3',sans-serif;font-size:17px;color:#46506a;font-weight:700}
.lg b{font-size:22px;display:block}
.lg span.d{font-size:18px;color:#26324c}
.circ{display:inline-flex;width:30px;height:30px;border-radius:50%%;background:#15233e;color:#fff;font-weight:700;align-items:center;justify-content:center;font-size:16px;margin-bottom:6px}
.chk{display:flex;gap:12px;margin:12px 0}
.chk i{flex:none;width:32px;height:32px;border-radius:50%%;background:#e2252b;color:#fff;font-style:normal;font-weight:700;display:flex;align-items:center;justify-content:center;margin-top:2px}
.chk b{font-family:Lora,Georgia,serif;font-size:19px;display:block}
body.ar .chk b{font-family:Cairo,sans-serif}
.chk span{font-size:15.5px;color:#26324c}
"""

def css():
    return (CSS % {'W': W}).replace('FONTS', 'file://' + os.path.join(HERE, 'fonts'))

def rows_html(d, lang):
    """Barres horizontales (1 segment ou plusieurs), grille, repères et zone de fourchette."""
    lw, tw = d.get('lw', 300), d.get('tw', 480)
    tot = lambda r: sum(x[0] for x in r[1]) if isinstance(r[1], list) else r[1]
    mx = d.get('max') or max(tot(r) for r in d['rows'])
    X = lambda v: lw + tw * v / mx
    rtl = lang == 'ar'
    tr = '50%' if rtl else '-50%'
    ov = ''
    if d.get('band'):
        a, b2, lab = d['band']
        ov += (f'<div style="position:absolute;inset-inline-start:{X(a):.1f}px;width:{X(b2) - X(a):.1f}px;top:0;bottom:0;background:rgba(226,37,43,.11)"></div>'
               f'<div style="position:absolute;inset-inline-end:0;top:-26px;font-size:14.5px;font-weight:700;color:#e2252b;white-space:nowrap">{e(lab, lang)}</div>')
    for t in d.get('ticks', []):
        if d.get('grid'):
            ov += f'<div style="position:absolute;inset-inline-start:{X(t):.1f}px;top:0;bottom:24px;width:1.5px;background:#e3dccb"></div>'
    body = ''
    for r in d['rows']:
        lab, val, disp = r[0], r[1], r[2]
        color = r[3] if len(r) > 3 else 'navy'
        note = r[4] if len(r) > 4 else None
        sub = r[5] if len(r) > 5 else None
        lbl = f'<b>{e(lab, lang)}</b><small>{e(sub, lang)}</small>' if sub else e(lab, lang)
        if isinstance(val, list):
            segs = ''.join(f'<div style="width:{tw * v / mx:.1f}px;background:{COL[c]}">{v}</div>' for v, c in val)
            bar = f'<div class="seg">{segs}</div>'
        else:
            extra = ';border:2.5px dashed #e2252b' if color == 'dash' else ''
            bar = f'<div class="bar" style="width:{max(3, tw * val / mx):.1f}px;background:{COL[color]}{extra}"></div>'
        nt = ''
        if note:
            red = tx(note, lang).startswith(('◄', '►'))
            nt = f' <i style="{"color:#e2252b;font-weight:700" if red else ""}">' + e(note, lang) + '</i>'
        valh = f'<span class="val">{e(disp, lang)}{nt}</span>'
        body += (f'<div class="row" style="grid-template-columns:{lw}px 1fr"><div class="lb"{" style=font-weight:700;color:#15233e" if r[-1] == "bold" else ""}>{lbl}</div>'
                 f'<div style="display:flex;align-items:center;gap:12px">{bar}{valh}</div></div>')
    axis = ''
    if d.get('ticks'):
        axis = f'<div style="position:relative;height:24px;border-top:1.5px solid #9aa2b2;margin-inline-start:{lw}px;width:{tw}px;margin-top:-8px">'
        for t in d['ticks']:
            axis += (f'<span style="position:absolute;inset-inline-start:{tw * t / mx:.1f}px;transform:translateX({tr});top:3px;font-size:14px;color:#46506a;white-space:nowrap">'
                     f'{n(t, lang) if lang != "ar" else n(t, "en")}</span>')
        axis += '</div>'
    top = ' style="margin-top:34px"' if d.get('band') else ''
    return f'<div style="position:relative"{top}>{ov}{body}{axis}</div>'

def block(b, lang):
    k = b[0]
    d = b[1] if len(b) > 1 else None
    if k == 'h':
        return f'<div class="blk"><h3>{e(d, lang)}</h3></div>'
    if k == 'bars':
        head = f'<h3>{e(d["title"], lang)}</h3>' if d.get('title') else ''
        return f'<div class="blk">{head}{rows_html(d, lang)}</div>'
    if k == 'stats':
        cols = len(d)
        h = ''.join(f'<div class="stat"><b>{e(a, lang)}</b><span>{e(c, lang)}</span></div>' for a, c in d)
        return f'<div class="blk stats" style="grid-template-columns:repeat({cols},1fr)">{h}</div>'
    if k == 'cards':
        cols = b[2] if len(b) > 2 else 2
        h = ''
        for c in d:
            cls = c.get('cls', '')
            num = f'<span class="circ">{c["num"]}</span><br>' if c.get('num') else ''
            tag = f'<span class="tag {c.get("tagc","")}">{e(c["tag"], lang)}</span><br>' if c.get('tag') else ''
            ttl = f'<h4 class="{c.get("hc","")}">{e(c["title"], lang)}</h4>' if c.get('title') else ''
            hl = f'<div class="hl {c.get("hlc","")}">{e(c["hl"], lang)}</div>' if c.get('hl') else ''
            txt = f'<p>{e(c["text"], lang)}</p>' if c.get('text') else ''
            ul = '<ul>' + ''.join(f'<li>{e(x, lang)}</li>' for x in c['ul']) + '</ul>' if c.get('ul') else ''
            h += f'<div class="card {cls}" style="{c.get("style","")}">{num}{tag}{ttl}{hl}{txt}{ul}</div>'
        return f'<div class="blk cards" style="grid-template-columns:repeat({cols},1fr)">{h}</div>'
    if k == 'banner':
        return f'<div class="blk" style="background:#15233e;color:#fff;border-inline-start:8px solid #e2252b;border-radius:10px;padding:16px 22px;font-size:18px;line-height:1.45">{e(d, lang)}</div>'
    if k == 'tl':
        h = ''.join(f'<div class="st {s[2] if len(s) > 2 else ""}"><h5>{e(s[0], lang)}</h5><p>{e(s[1], lang)}</p></div>' for s in d)
        return f'<div class="blk tl" style="grid-template-columns:repeat({len(d)},1fr)">{h}</div>'
    if k == 'note':   # puces dans encadré beige
        cls = 'note dash' if (len(b) > 2 and b[2] == 'dash') else 'note'
        if isinstance(d, list):
            return f'<div class="blk {cls}"><ul>' + ''.join(f'<li>{e(x, lang)}</li>' for x in d) + '</ul></div>'
        return f'<div class="blk {cls}">{e(d, lang)}</div>'
    if k == 'fine':
        return f'<div class="fine">{e(d, lang)}</div>'
    if k == 'two':
        L, R = d
        def pan(p, cls):
            return f'<div class="panel {cls}"><h4>{e(p["title"], lang)}</h4><ul>' + ''.join(f'<li>{e(x, lang)}</li>' for x in p['ul']) + '</ul></div>'
        return f'<div class="blk two">{pan(L, "chg")}{pan(R, "keep")}</div>'
    if k == 'vbars':
        mx = d.get('max') or max(r[1] for r in d['rows'])
        wide = d.get('wide')
        def barstyle(c, h):
            if c == 'hatch':
                return f'height:{h:.0f}px;background:repeating-linear-gradient(135deg,#f0cfc5 0 9px,#f1ebde 9px 18px);border:3px dashed #e2252b;border-bottom:0'
            if c == 'outline':
                return f'height:{h:.0f}px;background:transparent;border:4px solid #15233e;border-bottom:0'
            return f'height:{h:.0f}px;background:{COL[c]}'
        cw = 210 if wide else 180
        gap = 24 if wide else 44
        cols = ''.join(f'<div class="c" style="width:{cw}px"><b style="color:{"#e2252b" if r[3] in ("red", "hatch") else "#15233e"};font-family:Lora,serif;font-size:{32 if wide else 26}px">{e(r[2], lang)}</b><u style="{barstyle(r[3], 250 * r[1] / mx)}"></u></div>' for r in d['rows'])
        labs = ''.join(f'<span style="width:{cw}px">{e(r[0], lang)}' + (f'<br><small style="font-weight:400;font-size:16px;color:#46506a">{e(r[4], lang)}</small>' if len(r) > 4 else '') + '</span>' for r in d['rows'])
        jc = d.get("jc", "flex-start")
        return (f'<div class="blk"><div class="vb" style="justify-content:{jc};gap:{gap}px;height:{300 if wide else 290}px">{cols}</div>'
                f'<div class="vl" style="justify-content:{jc};gap:{gap}px">{labs}</div></div>')
    if k == 'ledger':
        out = ''
        for r in d:
            big, small, col, head, desc, stamp = r[0], r[1], r[2], r[3], r[4], r[5]
            sc = ' red' if (len(r) > 6 and r[6] == 'red') else ''
            sm = f'<small>{e(small, lang)}</small>' if small else ''
            out += (f'<div class="lg"><div class="big" style="color:{COL[col]}">{sm}{e(big, lang)}</div><div><b>{e(head, lang)}</b><span class="d">{e(desc, lang)}</span></div>'
                    f'<div><span class="stamp{sc}">{e(stamp, lang)}</span></div></div>')
        return f'<div class="blk">{out}</div>'
    if k == 'strip':
        cols = ''.join(f'<div style="border-top:5px solid {COL[x[2]]};padding-top:6px"><b style="font-size:19px">{e(x[0], lang)}</b><div style="font-size:15.5px;color:#26324c;line-height:1.35;margin-top:2px">{e(x[1], lang)}</div></div>' for x in d)
        return f'<div class="blk" style="display:grid;grid-template-columns:repeat({len(d)},1fr);gap:0 0">{cols}</div>'
    if k == 'compo':
        tot = sum(x[0] for x in d['segs'])
        segs = ''.join(f'<div style="flex:{x[0]};background:{COL[x[1]]};color:#fff;font-weight:700;font-size:19px;display:flex;align-items:center;justify-content:center;height:84px;border-radius:4px;margin:0 1.5px">{e(x[2], lang)}</div>' for x in d['segs'])
        labs = ''.join(f'<div style="flex:{x[0]};text-align:center;font-size:16px;color:#26324c;padding:0 6px;min-width:0">{e(x[3], lang)}</div>' for x in d['segs'])
        return (f'<div class="blk"><div style="text-align:center;font-weight:700;font-size:17px;border-bottom:2px solid #15233e;padding-bottom:4px;margin-bottom:8px">{e(d["arrow"], lang)}</div>'
                f'<div style="display:flex">{segs}</div><div style="display:flex;margin-top:14px">{labs}</div></div>')
    if k == 'colhdr':
        h = ''
        for c in d:
            lines = ''.join(f'<div style="margin:10px 0;font-size:17px;color:#46506a">{e(x, lang)}</div>' for x in c['lines'])
            h += (f'<div style="background:#fff;border-radius:4px;overflow:hidden;border:1px solid #ece6d8"><div style="background:{COL[c["color"]]};color:#fff;font-weight:700;font-size:21px;padding:10px 18px">{e(c["head"], lang)}</div>'
                  f'<div style="padding:12px 18px 14px"><div style="font-weight:700;font-size:20px;margin-bottom:6px">{e(c["bold"], lang)}</div>{lines}</div></div>')
        return f'<div class="blk" style="display:grid;grid-template-columns:1fr 1fr;gap:20px">{h}</div>'
    if k == 'items':
        h = ''.join(f'<div style="border-inline-start:7px solid {COL[x[2]]};padding:4px 0 4px 22px;padding-inline-start:20px;padding-left:0;margin:20px 0;border-radius:3px"><div style="padding-inline-start:20px"><b style="font-size:24px;display:block">{e(x[0], lang)}</b><span style="font-size:18px;color:#46506a">{e(x[1], lang)}</span></div></div>' for x in d)
        return f'<div class="blk">{h}</div>'
    if k == 'table':
        head = ''.join(f'<th>{e(h, lang)}</th>' for h in d['head'])
        body = ''
        for r in d['rows']:
            hi = ' class="hi"' if (isinstance(r, dict) and r.get('hi')) else ''
            cells = r['c'] if isinstance(r, dict) else r
            body += f'<tr{hi}>' + ''.join(f'<td class="{"num" if i in d.get("num", ()) else ""}">{e(c, lang)}</td>' for i, c in enumerate(cells)) + '</tr>'
        return f'<div class="blk"><table class="t"><tr>{head}</tr>{body}</table></div>'
    if k == 'raw':
        return d(lang) if callable(d) else d
    raise ValueError(k)

def page(spec, lang):
    rtl = lang == 'ar'
    srcs = spec.get('src')
    line1 = ''
    if srcs:
        word = SRCWS if (isinstance(srcs, list) and len(srcs) > 1) else SRCW
        line1 = word[lang] + (', '.join(tx(x, lang) for x in srcs) if isinstance(srcs, list) else tx(srcs, lang))
        if spec.get('srcx'):
            line1 += '. ' + tx(spec['srcx'], lang)
    if line1 and spec.get('srcx'):
        foot = bdi(line1) + '<br>' + bdi(FOOT[lang])
    elif line1:
        foot = bdi(line1 + ' · ' + FOOT[lang])
    else:
        foot = bdi(FOOT[lang])
    body = ''.join(block(b, lang) for b in spec['blocks'])
    ttl = f'<h1>{e(spec["title"], lang)}</h1>' + (f'<div class="sub">{e(spec["sub"], lang)}</div>' if spec.get('sub') else '')
    if spec.get('theme') == 'b':
        head = f'<div class="hdr"><div>{ttl}</div><img src="{LOGO}"></div>'
    else:
        head = ttl
    sub = f'<div class="sub">{e(spec["sub"], lang)}</div>' if spec.get('sub') else ''
    return (f'<!doctype html><html lang="{lang}" dir="{"rtl" if rtl else "ltr"}"><head><meta charset="utf-8"><style>{css()}</style></head>'
            f'<body class="{lang}{" b" if spec.get("theme") == "b" else ""}"><div class="page">{head}{body}<div class="foot">{foot}</div></div></body></html>')

def load_specs():
    sp = {}
    for f in sorted(glob.glob(os.path.join(HERE, 'specs_*.py'))):
        m = importlib.import_module('specs_' + os.path.basename(f)[6:-3])
        sp.update(m.SPECS)
    return sp

def main():
    sys.path.insert(0, HERE)
    sp = load_specs()
    names = sys.argv[1:] or list(sp)
    with sync_playwright() as p:
        br = p.chromium.launch()
        ctx = br.new_context(viewport={'width': W, 'height': 800}, device_scale_factor=SCALE)
        pg = ctx.new_page()
        for nm in names:
            for lang in ('fr', 'en', 'ar'):
                pg.set_content(page(sp[nm], lang), wait_until='load')
                pg.evaluate('document.fonts.ready')
                h = pg.evaluate('document.querySelector(".page").getBoundingClientRect().height')
                pg.set_viewport_size({'width': W, 'height': int(h) + 1})
                suffix = '' if lang == 'fr' else '-' + lang
                pg.screenshot(path=os.path.join(OUT, nm + suffix + '.png'), clip={'x': 0, 'y': 0, 'width': W, 'height': h}, full_page=False)
            print('ok', nm)
        br.close()

if __name__ == '__main__':
    main()
