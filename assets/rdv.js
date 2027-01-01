/* Prise de rendez-vous (ATL Canada) : envoi par FormSubmit, comme le formulaire de contact. */
(function(){
var root=document.getElementById('rdv-app'); if(!root) return;
var AR=root.getAttribute('data-lang')==='ar', EN=root.getAttribute('data-lang')==='en';
var WA='<svg class="wa-ico" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>';
var SE={
 fn:'First name',ln:'Last name',ph:'Phone or WhatsApp (with country code)',em:'Email (optional)',co:'Country where you live',co_o:['Canada','Morocco','France','Tunisia','Senegal','Ivory Coast','Cameroon','Lebanon','Egypt','United Arab Emirates','Belgium','Mexico'],top:'Consultation topic',
 top_o:['General review of my situation','Studying in Canada','Working in Canada','Permanent residence (Express Entry, provinces)','Immigrating to Quebec','Family sponsorship','Visit or super visa','Citizenship','Other'],
 mode:'Consultation format',mode_o:['Phone call','WhatsApp','Video call (Teams)'],
 day:'Preferred day',day_h:'Choose a day',nm:'Name',wa:'Send by WhatsApp instead',done:'Request received',again:'We will contact you at the number you gave us. For a quick answer, write to us on WhatsApp.',wam:'Hello ATL Canada, I would like to book a consultation.',
 msg:'Anything useful for us to know (optional)',mp:'Your plans, and the time that suits you where you live',cons:'I have read the <a href="/en/privacy/" target="_blank">privacy policy</a> and agree that my information is used to answer my request.',
 send:'Send my appointment request',sending:'Sending…',ok:'Thank you! We have your request and will contact you shortly to confirm the time.',
 ko:'Unable to send right now. Email us at contact@atlcanada.com or call +1 514 295 6635.',
 auto:'Thank you for your request. We have received your appointment request with ATL Canada and will contact you soon to confirm the time. This is not yet a confirmed appointment. For urgent matters: +1 514 295 6635 (call or WhatsApp).',note:'This request is not a confirmed appointment: we will contact you to set the time.',subj:'New appointment request (English) from atlcanada.com'
};
var S=EN?SE:AR?{
 fn:'الاسم الشخصي',ln:'الاسم العائلي',ph:'رقم الهاتف أو واتساب (مع رمز البلد)',em:'البريد الإلكتروني (اختياري)',co:'البلد الذي تعيش فيه',co_o:['كندا','المغرب','فرنسا','تونس','السنغال','مصر','لبنان','الإمارات العربية المتحدة','المملكة العربية السعودية','قطر','بلجيكا','إسبانيا'],top:'موضوع الاستشارة',
 top_o:['تقييم عام لملفي','الدراسة في كندا','العمل في كندا','الإقامة الدائمة (الدخول السريع، المقاطعات)','الهجرة إلى كيبيك','كفالة فرد من العائلة','زيارة أو تأشيرة فائقة','الجنسية','موضوع آخر'],
 mode:'طريقة الاستشارة',mode_o:['مكالمة هاتفية','واتساب','فيديو (Teams)'],
 day:'اليوم المفضل',day_h:'اختر يومًا',nm:'الاسم',wa:'أرسل عبر واتساب بدلًا من ذلك',done:'وصلنا طلبك',again:'سنتصل بك على الرقم الذي أدخلته. وللحصول على رد سريع، راسلنا عبر واتساب.',wam:'مرحبا ATL Canada، أريد حجز استشارة.',
 msg:'ما يهمنا أن نعرفه عن وضعك (اختياري)',mp:'مشروعك، والوقت الذي يناسبك في بلدك',cons:'قرأت <a href="/ar/privacy/" target="_blank">سياسة الخصوصية</a> وأوافق على استخدام معلوماتي للرد على طلبي.',
 send:'أرسل طلب الموعد',sending:'جارٍ الإرسال…',ok:'شكرًا! وصلنا طلبك. سنتصل بك لتأكيد الموعد في أقرب وقت.',
 ko:'تعذّر الإرسال حاليًا. راسلنا على contact@atlcanada.com أو اتصل على +1 514 295 6635.',
 auto:'شكرًا لطلبكم. وصلنا طلب موعدكم مع ATL Canada، وسنتصل بكم قريبًا لتأكيد الوقت. هذا الطلب ليس موعدًا مؤكدًا بعد. للاستعجال: +1 514 295 6635 (اتصال أو واتساب).',note:'هذا الطلب ليس موعدًا مؤكدًا: نتصل بك لتأكيد الوقت.',subj:'طلب موعد جديد (النسخة العربية) من atlcanada.com'
}:{
 fn:'Prénom',ln:'Nom',ph:'Téléphone ou WhatsApp (avec l\'indicatif du pays)',em:'Courriel (facultatif)',co:'Pays où vous vivez',co_o:['Canada','Maroc','France','Tunisie','Sénégal',"Côte d'Ivoire",'Cameroun','Liban','Belgique','Suisse','Émirats arabes unis','Mexique'],top:'Sujet de la consultation',
 top_o:['Évaluation générale de mon dossier','Études au Canada','Travail au Canada','Résidence permanente (Entrée express, provinces)','Immigration au Québec','Parrainage familial','Visite ou super visa','Citoyenneté','Autre sujet'],
 mode:'Mode de consultation',mode_o:['Appel téléphonique','WhatsApp','Visioconférence (Teams)'],
 day:'Jour souhaité',day_h:'Choisissez un jour',nm:'Nom',wa:'Envoyer plutôt par WhatsApp',done:'Demande bien reçue',again:'Nous vous contacterons au numéro que vous avez donné. Pour une réponse rapide, écrivez-nous sur WhatsApp.',wam:'Bonjour ATL Canada, je voudrais réserver une consultation.',
 msg:'Ce qu\'il est utile que nous sachions (facultatif)',mp:'Votre projet, et l\'heure qui vous arrange chez vous',cons:'J\'ai lu la <a href="/confidentialite/" target="_blank">politique de confidentialité</a> et j\'accepte que mes renseignements servent à répondre à ma demande.',
 send:'Envoyer ma demande',sending:'Envoi en cours…',ok:'Merci ! Votre demande est bien reçue. Nous vous contacterons rapidement pour confirmer l\'heure.',
 ko:'Envoi impossible pour le moment. Écrivez-nous à contact@atlcanada.com ou appelez le +1 514 295 6635.',
 auto:'Merci pour votre demande. Nous avons bien reçu votre demande de rendez-vous avec ATL Canada et nous vous contactons bientôt pour confirmer l\'heure. Ce n\'est pas encore un rendez-vous confirmé. Pour une urgence : +1 514 295 6635 (appel ou WhatsApp).',note:'Cette demande n\'est pas un rendez-vous confirmé : nous vous contactons pour fixer l\'heure.',subj:'Nouvelle demande de rendez-vous depuis atlcanada.com'
};
var LOC=EN?'en-CA':AR?'ar-u-nu-latn':'fr-CA';
function days(){var o='<option value="">'+S.day_h+'</option>',d=new Date(),n=0;d.setHours(12,0,0,0);
 while(n<24){d.setDate(d.getDate()+1);if(d.getDay()===0||(d.getMonth()===0&&d.getDate()===1)||(d.getMonth()===11&&d.getDate()===25))continue;
  var t=d.toLocaleDateString(LOC,{weekday:'long',day:'numeric',month:'long'});if(!AR)t=t.charAt(0).toUpperCase()+t.slice(1);
  o+='<option value="'+t+'">'+t+'</option>';n++}
 return o}
/* Tous les pays, nommés par le navigateur dans la langue de la page ; Canada et Maroc en premier. La saisie libre reste possible. Navigateur ancien : courte liste co_o. */
function pays(){try{var L=AR?'ar':EN?'en':'fr',n=new Intl.DisplayNames([L],{type:'region'}),c='AF ZA AL DZ DE AD AO AG SA AR AM AU AT AZ BS BH BD BB BE BZ BJ BT BY MM BO BA BW BR BN BG BF BI KH CM CA CV CF CL CN CY CO KM CG CD KR KP CR CI HR CU DK DJ DM EG AE EC ER ES EE SZ US ET FJ FI FR GA GM GE GH GR GD GT GN GQ GW GY HT HN HK HU IN ID IQ IR IE IS IL IT JM JP JO KZ KE KG KI XK KW LA LS LV LB LR LY LI LT LU MK MG MY MW MV ML MT MA MH MU MR MX FM MD MC MN ME MZ NA NR NP NI NE NG NO NZ OM UG UZ PK PW PS PA PG PY NL PE PH PL PT QA RO GB RU RW KN LC SM VC SB SV WS ST SN RS SC SL SG SK SI SO SD SS LK SE CH SR SY TJ TW TZ TD CZ TH TL TG TO TT TN TM TR TV UA UY VU VA VE VN YE ZM ZW'.split(' '),t=['CA','MA'];
return t.map(function(x){return n.of(x)}).concat(c.filter(function(x){return t.indexOf(x)<0}).map(function(x){return n.of(x)}).sort(function(a,b){return a.localeCompare(b,L)}))}catch(e){return S.co_o}}
function opt(a){return a.map(function(x){return '<option>'+x+'</option>'}).join('')}
root.innerHTML='<form id="rdv-form" class="rdv-form" action="https://formsubmit.co/contact@atlcanada.com" method="POST">'
+'<input type="hidden" name="_subject" value="'+S.subj+'"><input type="hidden" name="_template" value="table"><input type="hidden" name="_autoresponse" value="'+S.auto+'"><input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">'
+'<div class="rdv-row"><div><label for="r-fn">'+S.fn+'</label><input id="r-fn" name="prenom" required autocomplete="given-name"></div><div><label for="r-ln">'+S.ln+'</label><input id="r-ln" name="nom" required autocomplete="family-name"></div></div>'
+'<div class="rdv-row"><div><label for="r-ph">'+S.ph+'</label><input id="r-ph" name="telephone" type="tel" required autocomplete="tel" dir="ltr"></div><div><label for="r-em">'+S.em+'</label><input id="r-em" name="email" type="email" autocomplete="email" dir="ltr"></div></div>'
+'<div class="rdv-row"><div><label for="r-co">'+S.co+'</label><input id="r-co" name="pays" list="r-cl" required autocomplete="country-name" placeholder="'+(AR?'اكتب اسم بلدك':EN?'Type your country':'Tapez votre pays')+'"><datalist id="r-cl">'+opt(pays())+'</datalist></div><div><label for="r-tp">'+S.top+'</label><select id="r-tp" name="sujet">'+opt(S.top_o)+'</select></div></div>'
+'<div class="rdv-row"><div><label for="r-md">'+S.mode+'</label><select id="r-md" name="mode">'+opt(S.mode_o)+'</select></div><div><label for="r-dy">'+S.day+'</label><select id="r-dy" name="jour" required>'+days()+'</select></div></div>'
+'<div><label for="r-ms">'+S.msg+'</label><textarea id="r-ms" name="message" rows="4" placeholder="'+S.mp+'"></textarea></div>'
+'<label class="rdv-consent"><input type="checkbox" name="consentement" value="oui" required><span>'+S.cons+'</span></label>'
+'<div class="rdv-go"><button class="btn btn-solid" type="submit">'+S.send+'</button><button class="btn rdv-wa" type="button" id="rdv-wa">'+WA+S.wa+'</button></div><p class="help">'+S.note+'</p><p id="rdv-status" role="status" aria-live="polite" class="rdv-status"></p></form>';
var f=root.querySelector('#rdv-form'),st=f.querySelector('#rdv-status'),bt=f.querySelector('button[type=submit]');
function say(m,ok){st.textContent=m;st.style.color=ok?'#2F6B3A':'#B5342A'}
/* sujet proposé d'après la page d'où vient le visiteur */
[[/permis-etudes|etudier-au|study/,1],[/permis-de-travail|renouvellement|work-permit/,2],[/residence-perm|entree-express|express-entry|permanent-res|candidats-prov|provincial|calculat/,3],[/quebec|csq/,4],[/parrainage|sponsorship/,5],[/visiteur|visitor/,6],[/citoyen|citizenship/,7]].some(function(x){
 if(document.referrer.indexOf(location.origin)===0&&x[0].test(document.referrer.slice(location.origin.length))){f.querySelector('#r-tp').selectedIndex=x[1];return true}});
function waUrl(){var v=function(n){var e=f.elements[n];return e&&e.value?e.value.trim():''},L=function(id){return f.querySelector('label[for='+id+']').textContent.replace(/ \(.*\)/,'')};
 var o=S.wam,nm=(v('prenom')+' '+v('nom')).trim(); if(nm)o+='\n- '+S.nm+' : '+nm;
 [['pays','r-co'],['sujet','r-tp'],['mode','r-md'],['jour','r-dy'],['message','r-ms']].forEach(function(x){if(v(x[0]))o+='\n- '+L(x[1])+' : '+v(x[0])});
 return 'https://wa.me/15142956635?text='+encodeURIComponent(o)}
f.querySelector('#rdv-wa').addEventListener('click',function(){if(window.va)window.va('pageview',{path:'/clic/whatsapp/'+location.pathname.replace(/^\/|\/$/g,'')});window.open(waUrl(),'_blank','noopener')});
f.addEventListener('submit',function(e){
 if(!window.fetch||!window.FormData) return;
 e.preventDefault(); bt.disabled=true; say(S.sending,true);
 fetch('https://formsubmit.co/ajax/contact@atlcanada.com',{method:'POST',headers:{'Accept':'application/json'},body:new FormData(f)})
 .then(function(r){return r.json()}).then(function(d){
  if(d&&(d.success===true||d.success==='true')){var u=waUrl();root.innerHTML='<div class="rdv-form rdv-done" role="status"><h2 tabindex="-1">'+S.done+'</h2><p>'+S.again+'</p><a class="btn rdv-wa" target="_blank" rel="noopener" href="'+u+'">'+WA+'WhatsApp</a></div>';root.querySelector('h2').focus({preventScroll:true});window.scrollTo({top:root.getBoundingClientRect().top+window.pageYOffset-120,behavior:'smooth'})}else throw 0;
 }).catch(function(x){
  /* réponse négative du service : message d'erreur. Envoi direct impossible (réseau, bloqueur) : envoi classique du formulaire, pour ne jamais perdre une demande. */
  if(x===0){say(S.ko,false);return}
  var n=document.createElement('input');n.type='hidden';n.name='_next';n.value=location.origin+(AR?'/ar/':EN?'/en/':'/')+'?envoye=1#contact';f.appendChild(n);HTMLFormElement.prototype.submit.call(f);
 }).then(function(){bt.disabled=false});
});
})();
