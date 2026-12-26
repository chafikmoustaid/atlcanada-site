import sys,os,re,json,html,glob
"""Corrections SEO du 17 déc. 2026, à relancer après toute génération (idempotent) :
titres et descriptions (tools/seo_meta.json), fil d'Ariane sans « Immigrer depuis le Maroc »,
langue des pages (fr, en, ar ; fr-MA seulement pour /maroc/) et hreflang réciproques.
Appelé par tools/postprocess.sh avant ar_typo.py et fr_en_typo.py."""
HERE=os.path.dirname(os.path.abspath(__file__))
root=sys.argv[1] if len(sys.argv)>1 else os.path.dirname(HERE)
M=json.load(open(sys.argv[2] if len(sys.argv)>2 else os.path.join(HERE,'seo_meta.json'),encoding='utf-8'))
SITE='https://www.atlcanada.com'
HOMES={'/','/en/','/ar/'}
FR_GEN_CRUMB={'/candidats-provinces-canada/','/citoyennete-canadienne/','/entree-express-canada/','/gens-affaires-immigration-canada/','/immigration-quebec-canada/','/residence-permanente-canada/'}
KEEP_MA={'/maroc/','/documents-maroc-immigration-canada/','/ar/','/ar/moroccan-documents/'}
def url_of(f): return '/'+os.path.relpath(f,root).replace('index.html','')
files=[f for f in glob.glob(root+'/**/index.html',recursive=True) if '/tools/' not in f and '/social/' not in f]
pages={url_of(f):f for f in files}
log=[]
def jstr(s): return json.dumps(s,ensure_ascii=False)
def esc(s): return html.escape(s,quote=True)
# --- clusters
LINK=re.compile(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">\n?')
parent={}
def find(x):
    parent.setdefault(x,x)
    while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
    return x
def union(a,b): parent[find(a)]=find(b)
xdef={}
for u,f in pages.items():
    s=open(f,encoding='utf-8').read()
    for code,href in LINK.findall(s):
        v=href.replace(SITE,'')
        if code=='x-default': xdef[u]=v; continue
        if '/maroc/' in (u,v) and (u in HOMES or v in HOMES): continue  # /maroc/ a ses propres traductions depuis le 25 déc. 2026
        union(u,v)
    find(u)
clusters={}
for u in pages: clusters.setdefault(find(u),set()).add(u)
def code(u):
    if u.startswith('/en/'): return 'en'
    if u.startswith('/ar/'): return 'ar'
    return 'fr'
for r,c in clusters.items():
    codes=[code(u) for u in c]
    if len(codes)!=len(set(codes)): sys.exit('conflict '+str(c))
for u,f in sorted(pages.items()):
    s=open(f,encoding='utf-8').read(); o=s
    m=M.get(u,{})
    # titles
    if 't' in m:
        oe=re.search(r'<title>(.*?)</title>',s).group(1); ot=html.unescape(oe); nt=m['t']
    if 't' in m and ot.replace('\u00a0',' ').replace('\u202f',' ')!=nt:
        s=s.replace(f'<title>{oe}</title>',f'<title>{esc(nt)}</title>')
        s=s.replace(f'content="{oe}"',f'content="{esc(nt)}"')
        s=s.replace(f'content="{esc(ot)}"',f'content="{esc(nt)}"')
        s=s.replace(jstr(ot),jstr(nt))
        assert ot not in s and oe not in s, (u,'title left')
    if 'd' in m:
        oe=re.search(r'<meta name="description" content="(.*?)"',s).group(1); od=html.unescape(oe); nd=m['d']
    if 'd' in m and od.replace('\u00a0',' ').replace('\u202f',' ')!=nd:
        s=s.replace(f'content="{oe}"',f'content="{esc(nd)}"')
        s=s.replace(jstr(od),jstr(nd))
        assert oe not in s, (u,'desc left')
    h1now=re.search(r'<h1[^>]*>(.*?)</h1>',s,re.S)
    if 'h1' in m and not (h1now and html.unescape(h1now.group(1)).replace('\u00a0',' ').replace('\u202f',' ')==m['h1']):
        s,n=re.subn(r'(<h1[^>]*>).*?(</h1>)',lambda x:x.group(1)+esc(m['h1']).replace('&#x27;',"'")+x.group(2),s,count=1); assert n==1
    # breadcrumbs
    if u in FR_GEN_CRUMB:
        s=re.sub(r'<a href="/maroc/">Immigrer depuis le[\s\u00a0]Maroc</a> › ','',s)
    if u.startswith('/ar/') and u!='/ar/':
        s=re.sub(r'<a href="/ar/">الهجرة[\s\u00a0]من[\s\u00a0]المغرب</a> › ','',s)
        s=s.replace('<p class="crumb"><a href="/">الرئيسية</a>','<p class="crumb"><a href="/ar/">الرئيسية</a>')
    def fixbc(mm):
        items=json.loads('['+mm.group(1)+']')
        items=[i for i in items if not (i.get('item') in (SITE+'/maroc/',) and u in FR_GEN_CRUMB) and not (u.startswith('/ar/') and u!='/ar/' and i.get('name')=='الهجرة من المغرب' and 'immigrate-from-morocco' not in i.get('item',''))]
        for k,i in enumerate(items,1):
            i['position']=k
            if u.startswith('/ar/') and u!='/ar/' and i.get('name')=='الرئيسية': i['item']=SITE+'/ar/'
        return '"BreadcrumbList", "itemListElement": '+json.dumps(items,ensure_ascii=False)
    s=re.sub(r'"BreadcrumbList", "itemListElement": \[(.*?)\]',fixbc,s)
    # language
    if u not in KEEP_MA:
        s=s.replace('<html lang="fr-MA"','<html lang="fr"').replace('<html lang="ar-MA"','<html lang="ar"')
        s=s.replace('"inLanguage": "fr-MA"','"inLanguage": "fr"').replace('"inLanguage": "ar-MA"','"inLanguage": "ar"')
        s=s.replace('og:locale" content="fr_MA"','og:locale" content="fr_CA"').replace('og:locale" content="ar_MA"','og:locale" content="ar_AR"')
    # hreflang
    c=clusters[find(u)]
    if len(c)>1:
        x=xdef.get(u) or next((v for v in c if code(v)=='fr' ),None)
        order={'fr':0,'fr-MA':1,'en':2,'ar':3}
        block=''.join(f'<link rel="alternate" hreflang="{code(v)}" href="{SITE}{v}">\n' for v in sorted(c,key=lambda v:order[code(v)]))
        block+=f'<link rel="alternate" hreflang="x-default" href="{SITE}{x}">\n'
        first=LINK.search(s)
        if first:
            s=s[:first.start()]+'\x00'+s[first.start():]
            s=LINK.sub('',s).replace('\x00',block)
        else:
            s,n=re.subn(r'(<link rel="canonical" href="[^"]*">\n?)',lambda x:x.group(1)+('' if x.group(1).endswith('\n') else '\n')+block,s,count=1)
    if m and ('t' in m or 'd' in m):
        tt=html.unescape(re.search(r'<title>(.*?)</title>',s).group(1)); dd=html.unescape(re.search(r'<meta name="description" content="(.*?)"',s).group(1))
        def fixwp(mm):
            d=json.loads(mm.group(1))
            for n in d.get('@graph',[]):
                if n.get('@type')=='WebPage' or (isinstance(n.get('@type'),str) and n['@type'] in ('CollectionPage',)):
                    if 't' in m: n['name']=m['t']
                    if 'd' in m: n['description']=m['d']
            return '<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False)+'</script>'
        s=re.sub(r'<script type="application/ld\+json">(\{"@context".*?)</script>',fixwp,s,flags=re.S)
        # balises de partage (Facebook, X) alignées sur le titre et la description
        for k,v in (('og:title',m.get('t')),('twitter:title',m.get('t')),('og:description',m.get('d')),('twitter:description',m.get('d'))):
            if v: s=re.sub(r'(<meta (?:property|name)="%s" content=")[^"]*(")'%k,lambda x:x.group(1)+esc(v)+x.group(2),s)
    if s!=o:
        open(f,'w',encoding='utf-8').write(s); log.append(u)
print('modified',len(log))
