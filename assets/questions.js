/* Questions et réponses : filtre instantané, sans envoi de données. */
(function(){
var i=document.getElementById('q-in');if(!i)return;
if(i.form)i.form.addEventListener('submit',function(e){e.preventDefault()});
var N=function(t){return t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f\u064b-\u065f]/g,'').replace(/[أإآ]/g,'ا').replace(/[’']/g,' ')};
var L=[].map.call(document.querySelectorAll('.q-l .faq-item'),function(d){return{d:d,t:N(d.textContent)}}),no=document.querySelector('.q-none'),ch=document.querySelector('.q-chips');
i.addEventListener('input',function(){
 var w=N(i.value).split(/\s+/).filter(function(x){return x.length>1}).map(function(x){return x.length>4?x.replace(/^ال/,''):x}),n=0;
 L.forEach(function(o){var k=w.every(function(x){return o.t.indexOf(x)>=0});o.d.hidden=!k;if(k)n++});
 document.querySelectorAll('.q-l').forEach(function(l){l.closest('section').hidden=!l.querySelector('.faq-item:not([hidden])')});
 document.querySelectorAll('.q-g').forEach(function(g){g.hidden=!g.querySelector('.faq-item:not([hidden])')});
 no.hidden=n>0;ch.hidden=w.length>0;
});
})();
