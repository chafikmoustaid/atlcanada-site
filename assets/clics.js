/* Compte de façon anonyme les prises de contact (WhatsApp, appel, courriel, formulaire). Chaque clic apparaît dans Vercel Analytics > Pages
   sous l'adresse /clic/<type>/<page d'origine>. Aucun témoin, aucune donnée personnelle ; un seul comptage par type et par page ouverte. */
(function () {
  var vu = {}, page = location.pathname.replace(/^\/|\/$/g, '') || 'accueil';
  function compter(type) {
    if (vu[type] || !window.va) return;
    vu[type] = 1;
    window.va('pageview', { path: '/clic/' + type + '/' + page });
  }
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest && ev.target.closest('a[href]'); if (!a) return;
    var h = a.getAttribute('href');
    if (/^https:\/\/(wa\.me|api\.whatsapp\.com)\/\d/.test(h)) compter('whatsapp');
    else if (/^tel:/.test(h)) compter('appel');
    else if (/\.pdf$/.test(h)) compter('liste-pdf');
    else if (/^mailto:/.test(h)) compter('courriel');
  }, true);
  document.addEventListener('submit', function (ev) {
    if (/^\/api\/contact/.test(ev.target.getAttribute('action') || '')) compter('formulaire');
  }, true);
})();
