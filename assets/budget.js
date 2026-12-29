/* Calculateur de budget ATL Canada. Textes et prix : attribut data-p, écrit par tools/budget_page.py. Rien n'est envoyé ni enregistré. */
(function(){
var root=document.getElementById('budget-app'); if(!root) return;
var D=JSON.parse(root.getAttribute('data-p')),T=D.t,l=root.getAttribute('data-lang'),W='https://wa.me/';
var st={g:0,o:0,sp:0,ch:0,two:0};
D.g.forEach(function(g,i){if(g.id==='pr') st.g=i;});
var q=location.hash.slice(1); D.g.forEach(function(g,i){g.o.forEach(function(o,j){if(o.id===q){st.g=i;st.o=j;}});});
function num(n){var s=String(n).replace(/\B(?=(\d{3})+(?!\d))/g,l==='en'?',':'\u00a0');return l==='en'?'$'+s:s+'\u00a0$';}
function fm(n){return l==='ar'?'<bdi dir="ltr">'+num(n)+'</bdi>':num(n);}
function chips(id,label,items,on){return '<fieldset class="bd-f" id="'+id+'"><legend>'+label+'</legend><div class="bd-c">'+items.map(function(x,i){return '<button type="button" data-k="'+id+'" data-v="'+i+'" aria-pressed="'+(i===on)+'">'+x+'</button>';}).join('')+'</div></fieldset>';}
root.innerHTML='<div class="bd-in"></div><div class="bd-out"><div class="bd-r" aria-live="polite"></div></div>';
var inp=root.firstChild,out=root.querySelector('.bd-r');
function draw(){
 var g=D.g[st.g],o=g.o[st.o],h=chips('g',T.q1,D.g.map(function(x){return x.n;}),st.g);
 if(g.o.length>1) h+=chips('o',T.q2,g.o.map(function(x){return x.n;}),st.o);
 if(o.fam) h+=chips('sp',T.sp,[T.no,T.yes],st.sp)+'<fieldset class="bd-f"><legend>'+T.ch+'</legend><div class="bd-s"><button type="button" data-k="ch" data-v="-1" aria-label="'+T.less+'"'+(st.ch<1?' disabled':'')+'>\u2212</button><strong>'+st.ch+'</strong><button type="button" data-k="ch" data-v="1" aria-label="'+T.more+'"'+(st.ch>7?' disabled':'')+'>+</button></div></fieldset>';
 if(o.two) h+=chips('two',T.two,[T.one,T.both],st.two);
 inp.innerHTML=h;
 var sp=o.fam?st.sp:0,ch=o.fam?st.ch:0,x=sp+ch,k=o.two?1+st.two:1,n=x+k;
 var hon=o.h*k-(k>1&&o.duo||0)+x*D.f.h,gov=o.g*k+sp*D.f.sp+ch*D.f.ch,bio=o.b?(n>1?D.b[1]:D.b[0]):0,tot=hon+gov+bio;
 var row=function(c,a,b){return '<li><i class="'+c+'"></i><span>'+a+'</span><strong>'+fm(b)+'</strong></li>';};
 var show=o.show==='ee'?(n<8?D.fe[n-1]:D.fe[6]+(n-7)*D.fx):o.show;
 var who=x?' ('+n+' '+T.pers+')':'';
 var msg=T.msg.replace('{p}',o.full||o.n).replace('{w}',who).replace('{t}',num(tot));
 out.innerHTML='<p class="bd-k">'+T.tot+'</p><p class="bd-v">'+fm(tot)+'</p><p class="bd-w">'+(o.full||o.n)+who+'</p>'
 +'<div class="bd-b" aria-hidden="true"><i class="c1" style="width:'+(100*hon/tot).toFixed(1)+'%"></i><i class="c2" style="width:'+(100*gov/tot).toFixed(1)+'%"></i><i class="c3" style="flex:1"></i></div>'
 +'<ul class="bd-u">'+row('c1',T.hon,hon)+row('c2',T.gov,gov)+(bio?row('c3',T.bio,bio):'')+'</ul>'
 +(show?'<p class="bd-m"><strong>'+fm(show)+'</strong> '+T.show+'</p>':'')
 +'<p class="bd-n">'+(o.plus?T.plus+' '+o.plus+'. ':'')+T.note+'</p>'
 +'<p class="bd-a"><a class="btn hc-wa" target="_blank" rel="noopener" href="'+W+'15142956635?text='+encodeURIComponent(msg)+'">'+T.cta+'</a><a class="btn bd-2" href="'+D.rdv+'">'+T.rdv+'</a></p>'
 +'<p class="bd-x"><a target="_blank" rel="noopener" href="'+W+'?text='+encodeURIComponent(T.sh+' '+location.origin+location.pathname)+'">'+T.share+'</a></p>';
}
root.addEventListener('click',function(e){
 var b=e.target.closest('button[data-k]'); if(!b) return; var k=b.getAttribute('data-k'),v=+b.getAttribute('data-v');
 if(k==='ch') st.ch=Math.max(0,Math.min(8,st.ch+v)); else st[k]=v;
 if(k==='g') st.o=0;
 draw();
 var f=root.querySelector('button[data-k="'+k+'"][data-v="'+v+'"]'); if(f&&f.disabled) f=root.querySelector('button[data-k="ch"]:not([disabled])'); if(f) f.focus({preventScroll:true});
});
draw();
})();
