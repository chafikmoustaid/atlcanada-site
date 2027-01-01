/* Reçoit les formulaires du site (accueil, rendez-vous) et les transmet par courriel à contact@atlcanada.com, avec Brevo.
   Réglage dans Vercel (Settings > Environment Variables) : BREVO_API_KEY. Sans cette clé, la réponse est 503 et la page propose WhatsApp ou le courriel.
   Protections : origine du site seulement, destinataire fixe, champ piège, tailles limitées, texte simple, limite par visiteur. Aucune donnée n'est conservée ni écrite dans les journaux. */
const A = 'contact@atlcanada.com';
const SITES = ['https://www.atlcanada.com', 'https://atlcanada.com'];
const vus = new Map();
const net = (x, n) => String(x == null ? '' : x).replace(/[\u0000-\u0009\u000b-\u001f\u007f]/g, ' ').trim().slice(0, n);

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  const fin = (c, ok) => res.status(c).json({ ok });
  if (req.method !== 'POST') { res.setHeader('Allow', 'POST'); return fin(405, false); }
  if (!SITES.includes(req.headers.origin || '')) return fin(403, false);
  if (!/^application\/json/.test(req.headers['content-type'] || '')) return fin(415, false);
  if (Number(req.headers['content-length'] || 0) > 12000) return fin(413, false);
  const cle = process.env.BREVO_API_KEY;
  if (!cle) return fin(503, false);
  let b; try { b = req.body; } catch (e) { return fin(400, false); }
  if (!b || typeof b !== 'object' || !Array.isArray(b.champs)) return fin(400, false);
  if (b.piege) return fin(200, true);
  const ip = net(String(req.headers['x-forwarded-for'] || '').split(',')[0], 60), t = Date.now();
  if (vus.size > 5000) vus.clear();
  const h = (vus.get(ip) || []).filter((x) => t - x < 600000);
  if (h.length >= 5) return fin(429, false);
  h.push(t); vus.set(ip, h);
  const champs = b.champs.slice(0, 14).filter(Array.isArray).map((c) => [net(c[0], 60), net(c[1], 3000)]).filter((c) => c[0] && c[1]);
  if (champs.length < 2) return fin(400, false);
  const courriel = net(b.courriel, 120), ok = /^[^\s@<>"',;]+@[^\s@<>"',;]+\.[a-z]{2,}$/i.test(courriel);
  const m = {
    sender: { name: 'Site ATL Canada', email: A }, to: [{ email: A }],
    subject: (b.type === 'rdv' ? 'Demande de rendez-vous' : 'Message') + ' depuis atlcanada.com (' + (['fr', 'en', 'ar'].includes(b.langue) ? b.langue : 'fr') + ')',
    textContent: champs.map((c) => c[0] + ' : ' + c[1]).join('\n\n'),
  };
  if (ok) m.replyTo = { email: courriel };
  try {
    const r = await fetch('https://api.brevo.com/v3/smtp/email', { method: 'POST', headers: { 'api-key': cle, 'content-type': 'application/json', accept: 'application/json' }, body: JSON.stringify(m), signal: AbortSignal.timeout(8000) });
    if (!r.ok) { console.error('contact : Brevo a répondu', r.status); return fin(502, false); }
    return fin(200, true);
  } catch (e) { console.error('contact : Brevo injoignable'); return fin(502, false); }
};
