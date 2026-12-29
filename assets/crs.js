/* Calculateur de score Entrée express, grille d'IRCC du 3 novembre 2026 ; admissibilité : grille des 67 points.
   Textes et tirages : attribut data-p, écrit par tools/calc_examples.py. Rien n'est envoyé ni enregistré. */
(function(){
var root=document.getElementById('crs-app'); if(!root) return;
var D=JSON.parse(root.getAttribute('data-p')),T=D.t,l=root.getAttribute('data-lang');
/* ---- barèmes : [sans conjoint, avec conjoint] ---- */
var AGE={18:[99,90],19:[105,95],30:[105,95],31:[99,90],32:[94,85],33:[88,80],34:[83,75],35:[77,70],36:[72,65],37:[66,60],38:[61,55],39:[55,50],40:[50,45],41:[39,35],42:[28,25],43:[17,15],44:[6,5]};
var EDU=[[0,0],[30,28],[90,84],[98,91],[120,112],[128,119],[135,126],[150,140]],ECL=[0,0,1,1,1,2,2,2],SPE=[0,2,6,7,8,9,10,10],FED=[0,5,15,19,21,22,23,25];
var L1={0:[0,0],4:[6,6],5:[6,6],6:[9,8],7:[17,16],8:[23,22],9:[31,29],10:[34,32]};
var CAN=[[0,0],[40,35],[53,46],[64,56],[72,63],[80,70]],SPC=[0,5,7,8,9,10],HW=[0,20,40,70],OF=[0,50,70,100],FCL=[0,1,1,2,2,2],FYR=[0,1,2,3,4,6];
function l2(c){return c>=9?6:c>=7?3:c>=5?1:0;}
function spl(c){return c>=9?5:c>=7?3:c>=5?1:0;}
function min(a){return Math.min.apply(null,a);}
function sum(a,f){return a.reduce(function(s,c){return s+f(c);},0);}
function pair(k,c){return c===0?0:k===2?(c===2?50:25):k===1?(c===2?25:13):0;}
function one(p,first,second){
 var s=p.sp?1:0,a=p.age,age=a<18||a>44?0:a>=20&&a<=29?(s?100:110):AGE[a][s];
 var lang=Math.min(sum(first,function(c){return L1[c][s];})+Math.min(sum(second,l2),s?22:24),s?150:160);
 var work=Math.max(CAN[p.can][s]+(p.can?HW[p.hw]:0),OF[p.offer]);
 var core=age+EDU[p.edu][s]+lang+work,spouse=s?SPE[p.spedu]+Math.min(20,4*spl(p.splang))+SPC[p.spcan]:0;
 var m=min(first),lv=m>=9?2:m>=7?1:0,cv=p.can>=2?2:p.can,e=ECL[p.edu],f=FCL[p.fo];
 var tr=Math.min(100,Math.min(50,pair(lv,e)+pair(cv,e))+Math.min(50,pair(lv,f)+pair(cv,f))+(p.cert?(m>=7?50:m>=5?25:0):0));
 var fr=min(p.fr),en=min(p.en),add=Math.min(600,(p.pnp?600:0)+[0,15,30][p.study]+(fr>=7?(en>=5?50:25):0)+(p.sib?15:0));
 return {core:core,spouse:spouse,tr:tr,add:add,total:core+spouse+tr+add};
}
function score(p){var a=one(p,p.fr,p.en),b=one(p,p.en,p.fr);return a.total>=b.total?a:b;}
function fsw(p){ /* grille des 67 points ; null = condition de base absente */
 function g(first,second){
  if(min(first)<7) return -1;
  var a=p.age,y=FYR[p.fo]+p.can;
  var ad=(p.can?10:0)+(p.study===2?5:0)+(p.sib?5:0)+(p.offer?5:0)+(p.sp&&p.splang>=4?5:0)+(p.sp&&p.spcan?5:0);
  return sum(first,function(c){return c>=9?6:c===8?5:4;})+(min(second)>=5?4:0)+FED[p.edu]+(y>=6?15:y>=4?13:y>=2?11:y>=1?9:0)+(a<18||a>46?0:a<=35?12:47-a)+(p.offer?10:0)+Math.min(10,ad);
 }
 return Math.max(g(p.fr,p.en),g(p.en,p.fr));
}
root._crs={score:score,fsw:fsw};
var f4=function(n){return [n,n,n,n];};
var p={age:30,sp:0,edu:4,study:0,fr:f4(7),en:f4(5),fo:3,can:0,hw:0,offer:0,cert:0,pnp:0,sib:0,spedu:4,splang:5,spcan:0},ui={fr:0,en:0,more:0,touched:0},LV=[0,4,5,6,7,8,9,10];
/* ---- interface ---- */
function chips(k,label,items,on,help){return '<fieldset class="bd-f"><legend>'+label+'</legend><div class="bd-c">'+items.map(function(x,i){return '<button type="button" data-k="'+k+'" data-v="'+i+'" aria-pressed="'+(i===on)+'">'+x+'</button>';}).join('')+'</div>'+(help?'<p class="cr-h">'+help+'</p>':'')+'</fieldset>';}
function lang(k,label){
 var a=p[k],same=a.every(function(x){return x===a[0];}),names=[T.none].concat(LV.slice(1).map(function(n){return n===10?'10+':String(n);}));
 var h=chips(k,label,names,same?LV.indexOf(a[0]):-1).replace('</fieldset>','');
 h+='<button type="button" class="cr-t" data-t="'+k+'" aria-expanded="'+!!ui[k]+'">'+T.skills+'</button>';
 if(ui[k]) h+='<div class="cr-4">'+T.four.map(function(t,i){return '<label>'+t+'<select data-l="'+k+'" data-i="'+i+'">'+LV.map(function(n,j){return '<option value="'+n+'"'+(n===a[i]?' selected':'')+'>'+names[j]+'</option>';}).join('')+'</select></label>';}).join('')+'</div>';
 return h+'</fieldset>';
}
root.innerHTML='<div class="cr-g"><div class="bd-in"></div><div class="bd-out"><div class="bd-r" aria-live="polite"></div></div></div><div class="cr-b"></div><div class="cr-m" aria-hidden="true"></div>';
var inp=root.querySelector('.bd-in'),out=root.querySelector('.bd-r'),low=root.querySelector('.cr-b'),mini=root.querySelector('.cr-m');
function form(){
 var yn=[T.no,T.yes];
 inp.innerHTML='<fieldset class="bd-f"><legend><label for="cr-age">'+T.age+'</label></legend><div class="bd-s"><button type="button" data-k="age" data-v="-1" aria-label="'+T.less+'">\u2212</button><input id="cr-age" type="number" min="17" max="65" inputmode="numeric" value="'+p.age+'"><button type="button" data-k="age" data-v="1" aria-label="'+T.more1+'">+</button></div></fieldset>'
 +chips('edu',T.edu,T.edus,p.edu)+lang('fr',T.fr)+lang('en',T.en)+chips('fo',T.fo,T.fos,p.fo)+chips('can',T.can,T.cans,p.can)+(p.can?chips('hw',T.hw,T.tiers,p.hw):'')
 +chips('sp',T.sp,yn,p.sp)+(p.sp?'<div class="cr-n">'+chips('spedu',T.spedu,T.edus,p.spedu)+chips('splang',T.splang,[T.none].concat(LV.slice(1).map(function(n){return n===10?'10+':String(n);})),LV.indexOf(p.splang))+chips('spcan',T.spcan,T.cans,p.spcan)+'</div>':'')
 +'<button type="button" class="cr-t cr-o" data-t="more" aria-expanded="'+!!ui.more+'">'+T.other+'</button>'
 +(ui.more?'<div class="cr-n">'+chips('study',T.study,T.studies,p.study)+chips('sib',T.sib,yn,p.sib)+chips('pnp',T.pnp,yn,p.pnp)+chips('offer',T.offer,T.tiers,p.offer)+chips('cert',T.cert,yn,p.cert)+'</div>':'');
}
function n_(x){return l==='ar'?'<bdi dir="ltr">'+x+'</bdi>':x;}
function up(o){var q={};for(var k in p) q[k]=p[k];for(k in o) q[k]=o[k];return q;}
function lift(a,n){return a.map(function(x){return Math.max(x,n);});}
function gains(base){
 var c=[];function add(t,o){var g=score(up(o)).total-base;if(g>0) c.push([t,g]);}
 [['fr',7],['fr',9],['en',5],['en',7],['en',9]].forEach(function(x){if(min(p[x[0]])<x[1]){var o={};o[x[0]]=lift(p[x[0]],x[1]);add(T.g[x[0]].replace('{n}',x[1]),o);}});
 if(p.edu<4) add(T.g.ba,{edu:4}); if(p.edu===4||p.edu===5) add(T.g.ma,{edu:6});
 if(p.can<5) add(p.can?T.g.can2:T.g.can1,{can:p.can+1}); if(FCL[p.fo]===1) add(T.g.fo,{fo:3});
 return c.sort(function(a,b){return b[1]-a[1];}).slice(0,5);
}
function results(){
 var r=score(p),t=r.total,F=fsw(p),fr=min(p.fr),y=FYR[p.fo]+p.can;
 var row=function(c,a,b){return '<li><i class="'+c+'"></i><span>'+a+'</span><strong>'+n_(b)+'</strong></li>';};
 var ok=0,msg; if(p.can){ok=1;msg=T.adcan;} else if(!y) msg=T.adexp; else if(!p.edu) msg=T.adedu; else if(F<0) msg=T.adlang; else {ok=F>=67;msg=(ok?T.adok:T.adno).replace('{n}',n_(F));}
 var wide=Math.max(700,t),W=function(x){return (100*x/wide).toFixed(1)+'%';};
 var lg=function(a){var m=min(a);return m?(m===10?'10+':m):T.none.toLowerCase();};
 var wa=T.msg.replace('{t}',t).replace('{a}',p.age).replace('{d}',T.edus[p.edu]).replace('{f}',lg(p.fr)).replace('{e}',lg(p.en)).replace('{x}',T.fos[p.fo]).replace('{c}',T.cans[p.can]);
 out.innerHTML='<p class="bd-k">'+(ui.touched?T.yours:T.example)+'</p><p class="bd-v">'+n_(t)+' <small>'+T.pts+'</small></p>'
 +'<div class="bd-b" aria-hidden="true"><i class="c1" style="width:'+W(r.core)+'"></i>'+(r.spouse?'<i class="c4" style="width:'+W(r.spouse)+'"></i>':'')+'<i class="c2" style="width:'+W(r.tr)+'"></i><i class="c3" style="width:'+W(r.add)+'"></i></div>'
 +'<ul class="bd-u">'+row('c1',T.core,r.core)+(p.sp?row('c4',T.spouse,r.spouse):'')+row('c2',T.tr,r.tr)+row('c3',T.add,r.add)+'</ul>'
 +'<p class="bd-m cr-a '+(ok?'y':'x')+'"><b aria-hidden="true">'+(ok?'\u2713':'!')+'</b><span>'+msg+'</span></p>'
 +'<p class="bd-n">'+T.note+'</p><p class="bd-a"><a class="btn hc-wa" target="_blank" rel="noopener" href="https://wa.me/15142956635?text='+encodeURIComponent(wa)+'">'+T.cta+'</a><a class="btn bd-2" href="'+D.rdv+'">'+T.rdv+'</a></p>';
 var dr=D.d.map(function(d){
  var need=d.k==='fr'&&fr<7?T.nfr:d.k==='cec'&&!p.can?T.ncec:d.k==='pnp'&&!p.pnp?T.npnp:'',g=d.s-t,good=!need&&g<=0;
  return '<li class="'+(need?'n':good?'y':'x')+'"><span><strong>'+d.n+'</strong><small>'+d.d+(d.k==='san'||d.k==='met'?T.job:'')+'</small></span><em>'+n_(d.s)+'</em><b>'+(need||(good?'\u2713 '+T.enough:T.miss.replace('{n}',n_(g))))+'</b></li>';}).join('');
 var k=D.f.filter(function(s){return t>=s;}).length,G=gains(t),gm=G.length?G[0][1]:1;
 var next=score(up({age:p.age+1})).total-t;
 low.innerHTML='<div class="cr-c"><h3>'+T.dt+'</h3><ul class="cr-d">'+dr+'</ul>'+(fr>=7?'<p class="cr-p">'+T.frn.replace('{k}',n_(k)).replace('{n}',n_(D.f.length))+'</p>':'')+'</div>'
 +'<div class="cr-c"><h3>'+T.gt+'</h3>'+(G.length?'<ul class="cr-e">'+G.map(function(x){return '<li><span>'+x[0]+'</span><strong>'+n_('+'+x[1])+'</strong><i style="width:'+Math.max(4,100*x[1]/gm).toFixed(0)+'%"></i></li>';}).join('')+'</ul>':'')
 +'<p class="cr-p">'+(p.pnp?'':T.gp+' ')+(next<0?T.gage.replace('{n}',n_(-next)):'')+'</p></div>';
 mini.innerHTML=T.yours+' <b>'+n_(t)+'</b>';
}
function touch(){ui.touched=1;results();}
root.addEventListener('click',function(e){
 var t=e.target.closest('button[data-t]'); if(t){var q=t.getAttribute('data-t');ui[q]=!ui[q];form();root.querySelector('button[data-t="'+q+'"]').focus({preventScroll:true});return;}
 var b=e.target.closest('button[data-k]'); if(!b) return; var k=b.getAttribute('data-k'),v=+b.getAttribute('data-v');
 if(k==='age'){p.age=Math.max(17,Math.min(65,p.age+v));document.getElementById('cr-age').value=p.age;touch();return;}
 if(k==='fr'||k==='en') p[k]=f4(LV[v]); else if(k==='splang') p.splang=LV[v]; else p[k]=v;
 form();touch();var f=root.querySelector('button[data-k="'+k+'"][data-v="'+v+'"]');if(f) f.focus({preventScroll:true});
});
root.addEventListener('input',function(e){if(e.target.id==='cr-age'){var a=parseInt(e.target.value,10);if(a>=17&&a<=65){p.age=a;touch();}}});
root.addEventListener('change',function(e){
 if(e.target.id==='cr-age') e.target.value=p.age;
 var k=e.target.getAttribute('data-l'); if(!k) return; p[k]=p[k].slice();p[k][+e.target.getAttribute('data-i')]=+e.target.value;var i=e.target.getAttribute('data-i');form();touch();root.querySelector('select[data-l="'+k+'"][data-i="'+i+'"]').focus({preventScroll:true});
});
if('IntersectionObserver' in window){ /* rappel du score sur téléphone : seulement pendant qu'on remplit */
 var vis=[0,0],ob=new IntersectionObserver(function(x){x.forEach(function(q){vis[q.target===out?1:0]=q.isIntersecting;});mini.classList.toggle('on',!!vis[0]&&!vis[1]);},{rootMargin:'0px 0px -45% 0px'});ob.observe(inp);ob.observe(out);
}
form();results();
})();
