/* Documents à préparer (ATL Canada) : liste par projet, progression, impression et envoi WhatsApp. Les coches restent sur l'appareil. */
(function(){
var r=document.getElementById('docs-app');if(!r)return;
var K='atl-docs',st={p:'',c:{}},tabs=[].slice.call(r.querySelectorAll('.dc-tab')),T=r.dataset;
try{st=JSON.parse(localStorage.getItem(K))||st}catch(e){}
if(!st.c)st.c={};
function has(p){return tabs.some(function(b){return b.dataset.p===p})}
var h=location.hash.slice(1);if(has(h))st.p=h;if(!has(st.p))st.p=tabs[0].dataset.p;
var box=[].slice.call(r.querySelectorAll('input[type=checkbox]'));
function save(){try{localStorage.setItem(K,JSON.stringify(st))}catch(e){}}
function vis(){return box.filter(function(i){return !i.closest('[hidden]')})}
function txt(i){return i.parentNode.querySelector('span').firstChild.textContent.replace(/\s+/g,' ').trim()}
function draw(){
 tabs.forEach(function(b){var o=b.dataset.p===st.p;b.classList.toggle('on',o);b.setAttribute('aria-pressed',o)});
 r.querySelectorAll('.dc-list[data-p]').forEach(function(d){d.hidden=d.dataset.p!==st.p});
 var v=vis(),n=v.filter(function(i){return i.checked}).length;
 r.querySelector('.dc-n').innerHTML='<bdi dir="ltr">'+n+' / '+v.length+'</bdi>';
 r.querySelector('.dc-bar i').style.width=Math.round(100*n/v.length)+'%';
 var name=tabs.filter(function(b){return b.dataset.p===st.p})[0].textContent.trim(),ok=v.filter(function(i){return i.checked}).map(txt),no=v.filter(function(i){return !i.checked}).map(txt);
 var m=T.hi+'\n'+T.proj+' '+name+'\n\n'+T.ok+(ok.length?'\n- '+ok.join('\n- '):' 0')+'\n\n'+T.no+(no.length?'\n- '+no.join('\n- '):' 0');
 r.querySelector('.dc-wa').href='https://wa.me/15142956635?text='+encodeURIComponent(m);
}
box.forEach(function(i){i.checked=!!st.c[i.id];i.addEventListener('change',function(){if(i.checked)st.c[i.id]=1;else delete st.c[i.id];save();draw()})});
tabs.forEach(function(b){b.addEventListener('click',function(){st.p=b.dataset.p;save();draw()})});
r.querySelector('.dc-print').addEventListener('click',function(){window.print()});
r.querySelector('.dc-clear').addEventListener('click',function(){st.c={};box.forEach(function(i){i.checked=false});save();draw()});
r.classList.add('js');draw();
})();
