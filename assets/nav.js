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
