/* Dossiers en attente (ATL Canada) : données dans #gx-data, voir tools/build_pending.py */
(function(){
var X=JSON.parse(document.getElementById('gx-data').textContent),D=X.d,GN=X.g,SUB=X.s,ST=X.t,TOT=ST.all,S=X.sep;
var COL={temp:'#16233D',pr:'#E1232B',cit:'#6B7A99'};
var f='all',m='n',sel=null,shown=0,raf;
var $=function(i){return document.getElementById(i)};
var fmt=function(n){return String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g,S)};
var pct=function(x){var v=(x*100).toFixed(1);return S===','?v+'%':v.replace('.',',')+'\u202f%'};
function rows(){return D.filter(function(x){return f==='all'||x.g===f}).sort(function(a,b){return b.v-a.v})}
function count(to){cancelAnimationFrame(raf);var n=$('gx-n');
 if(matchMedia('(prefers-reduced-motion:reduce)').matches){shown=to;n.textContent=fmt(to);return}
 var from=shown,t0=performance.now();(function s(t){var k=Math.min(1,(t-t0)/500);shown=from+(to-from)*(1-Math.pow(1-k,3));n.textContent=fmt(shown);if(k<1)raf=requestAnimationFrame(s)})(t0)}
function render(){
 var R=rows(),sum=ST[f],max=R[0].v,den=(m==='n')?max:sum;
 count(sum);$('gx-sub').textContent=SUB[f];
 $('gx-stack').innerHTML=R.map(function(x){return '<div style="flex:'+x.v+' 1 0;background:'+COL[x.g]+'" title="'+x.l+'"></div>'}).join('');
 var h='';R.forEach(function(x){var w=Math.max(0.8,x.v/den*100),txt=(m==='n')?fmt(x.v):pct(x.v/sum),out=w<18;
  h+='<button type="button" class="gx-row'+(sel===x.id?' sel':'')+'" data-id="'+x.id+'" aria-label="'+x.l+' : '+fmt(x.v)+', '+pct(x.v/sum)+'"><span class="gx-lab">'+x.l+'<small>'+GN[x.g]+'</small></span><span class="gx-track"><span class="gx-bar" style="width:'+w+'%;background:'+COL[x.g]+'"></span><span class="gx-val'+(out?' out':'')+'" style="'+(out?'inset-inline-start:calc('+w+'% + 8px)':'')+'"><bdi dir="ltr">'+txt+'</bdi></span></span></button>'});
 $('gx-chart').innerHTML=h;
 if(sel&&!R.some(function(x){return x.id===sel}))sel=null;detail(R,sum)}
function detail(R,sum){var x=D.filter(function(y){return y.id===sel})[0],el=$('gx-detail');
 if(!x){el.innerHTML='<b>'+X.tap[0]+'</b><p>'+X.tap[1]+'</p>';return}
 el.innerHTML='<b>'+x.l+' · <bdi dir="ltr">'+fmt(x.v)+'</bdi></b><p>'+x.d+' '+X.part.replace('#1','<bdi dir="ltr">'+pct(x.v/sum)+'</bdi>').replace('#2','<bdi dir="ltr">'+pct(x.v/TOT)+'</bdi>')+'</p>'}
document.querySelectorAll('.gx-tabs button').forEach(function(b){b.addEventListener('click',function(){f=b.dataset.f;document.querySelectorAll('.gx-tabs button').forEach(function(c){c.setAttribute('aria-pressed',c===b)});render()})});
document.querySelectorAll('.gx-mode button').forEach(function(b){b.addEventListener('click',function(){m=b.dataset.m;document.querySelectorAll('.gx-mode button').forEach(function(c){c.setAttribute('aria-pressed',c===b)});render()})});
$('gx-chart').addEventListener('click',function(e){var r=e.target.closest('.gx-row');if(!r)return;sel=(sel===r.dataset.id)?null:r.dataset.id;render();var n=document.querySelector('.gx-row.sel');if(n)n.focus({preventScroll:true})});
shown=0;render();
})();
