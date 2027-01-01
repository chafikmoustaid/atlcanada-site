// Menu mobile des pages intérieures (l'accueil a son propre script) et boutons flottants de l'accueil, affichés après le haut de page
(function(){
  var h=document.querySelector('header.site'); if(!h) return;
  if(h.classList.contains('site-home')){
    var up=function(){document.documentElement.classList.toggle('past-hero',window.scrollY>320)};
    window.addEventListener('scroll',up,{passive:true}); up(); return;
  }
  var b=document.getElementById('menuToggle'),m=document.getElementById('mobileNav'); if(!b||!m) return;
  var set=function(o){m.classList.toggle('is-open',o);b.setAttribute('aria-expanded',o?'true':'false')};
  b.addEventListener('click',function(){set(!m.classList.contains('is-open'))});
  m.addEventListener('click',function(e){if(e.target.closest('a'))set(false)});
})();

/* Envoi des formulaires : par /api/contact, sinon le message est préparé et le visiteur l'envoie en un clic par WhatsApp ou par courriel. Aucune demande n'est perdue. */
window.ATLenvoi=function(o){
  var L=o.langue,T={
   fr:['Votre message est prêt','Dernière étape : choisissez comment nous l\'envoyer.','Envoyer par WhatsApp','Envoyer par courriel'],
   en:['Your message is ready','One last step: choose how to send it to us.','Send by WhatsApp','Send by email'],
   ar:['رسالتك جاهزة','بقيت خطوة واحدة: اختر كيف ترسلها إلينا.','أرسل عبر واتساب','أرسل بالبريد الإلكتروني']}[L];
  function secours(){
    var tx=o.intro+'\n'+o.champs.map(function(c){return '- '+c[0]+' : '+c[1]}).join('\n'),d=document.createElement('div');
    if(!document.getElementById('ec-css')){var y=document.createElement('style');y.id='ec-css';y.textContent='.envoi-choix{background:#EEF3FA;border:1px solid #CFDAEA;border-radius:14px;padding:20px 22px;margin-top:6px}.envoi-choix p{margin:0;color:var(--ink-soft)}.envoi-choix .ec-t{font-weight:700;font-size:1.15rem;color:#16233D;outline:none;margin-bottom:4px}.ec-b{display:flex;flex-wrap:wrap;gap:12px;margin-top:16px}.ec-b .btn{min-height:48px;display:inline-flex;align-items:center;justify-content:center;font-weight:700;text-decoration:none}.ec-b .ec-wa{background:#25D366;border:1px solid #25D366;color:#0B2A18}.ec-b .ec-em{background:#16233D;border:1px solid #16233D;color:#fff}@media (max-width:640px){.ec-b .btn{width:100%}}';document.head.appendChild(y)}
    d.className='envoi-choix';d.setAttribute('role','status');
    var h=document.createElement('p'),p=document.createElement('p'),g=document.createElement('div');h.className='ec-t';h.tabIndex=-1;h.textContent=T[0];p.textContent=T[1];g.className='ec-b';
    [['ec-wa','https://wa.me/15142956635?text='+encodeURIComponent(tx.slice(0,1800)),T[2]],['ec-em','mailto:contact@atlcanada.com?subject='+encodeURIComponent(o.sujet)+'&body='+encodeURIComponent(tx.slice(0,1800).replace(/\n/g,'\r\n')),T[3]]].forEach(function(x,i){
      var a=document.createElement('a');a.className='btn '+x[0];a.href=x[1];a.textContent=x[2];if(!i){a.target='_blank';a.rel='noopener'}g.appendChild(a)});
    d.appendChild(h);d.appendChild(p);d.appendChild(g);
    var v=o.zone.querySelector('.envoi-choix');if(v)v.remove();o.zone.appendChild(d);h.focus({preventScroll:true});d.scrollIntoView({behavior:'smooth',block:'center'});
  }
  var c=window.AbortController?new AbortController():null,t=c&&setTimeout(function(){c.abort()},10000);
  return fetch('/api/contact',{method:'POST',headers:{'Content-Type':'application/json'},signal:c?c.signal:undefined,body:JSON.stringify({type:o.type,langue:L,champs:o.champs,courriel:o.courriel||'',piege:o.piege||''})})
   .then(function(r){return r.json()}).then(function(d){if(!d||d.ok!==true)throw 0;return true}).catch(function(){secours();return false}).then(function(r){clearTimeout(t);return r});
};
