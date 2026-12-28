/* Évaluer mon dossier (ATL Canada) : questions adaptées à l'objectif, orientation générale. Aucune réponse n'est envoyée ni enregistrée ;
   seul le nombre de questionnaires terminés est compté, de façon anonyme (Vercel Analytics, /clic/evaluation). */
(function(){
var root=document.getElementById('eval-app'); if(!root) return;
var l=root.getAttribute('data-lang')||'fr', LX={fr:0,en:1,ar:2}[l]||0, AR=l==='ar', EN=l==='en';
var U={
 study:['/permis-etudes-canada-maroc/','/en/study-permit/','/ar/study-permit-morocco/',"Permis d'études",'Study permit','تصريح الدراسة'],
 work:['/permis-de-travail-canada/','/en/work-permit/','/ar/work-permit/','Permis de travail','Work permit','تصريح العمل'],
 ren:['/renouvellement-permis-travail-canada/','/en/work-permit-renewal/','/ar/work-permit-renewal/','Prolonger un permis de travail','Extending a work permit','تجديد تصريح العمل'],
 pr:['/residence-permanente-canada/','/en/permanent-residence/','/ar/permanent-residence/','Résidence permanente','Permanent residence','الإقامة الدائمة'],
 ee:['/entree-express-canada/','/en/express-entry/','/ar/express-entry/','Entrée express','Express Entry','الدخول السريع'],
 eef:['/entree-express-francophone-maroc/','/en/express-entry-french/','/ar/express-entry-french/','Entrée express pour les francophones','Express Entry for French speakers','الدخول السريع للناطقين بالفرنسية'],
 pnp:['/candidats-provinces-canada/','/en/provincial-nominee/','/ar/provincial-nominee/','Candidats des provinces','Provincial nominees','برامج المقاطعات'],
 qc:['/immigration-quebec-canada/','/en/immigrate-to-quebec/','/ar/immigrate-to-quebec/','Immigrer au Québec','Immigrating to Quebec','الهجرة إلى كيبيك'],
 csq:['/csq-certificat-selection-quebec/','/en/csq-quebec-selection-certificate/','/ar/csq-quebec-selection-certificate/',"Qu'est-ce que le CSQ ?",'What is a CSQ?','ما هي شهادة CSQ؟'],
 fam:['/parrainage-familial-canada/','/en/family-sponsorship/','/ar/family-sponsorship/','Parrainage familial','Family sponsorship','الكفالة العائلية'],
 visit:['/visa-visiteur-super-visa-canada/','/en/visitor-visa/','/ar/visitor-visa-super-visa/','Visa de visiteur et super visa','Visitor visa and super visa','تأشيرة الزيارة والتأشيرة الممتازة'],
 biz:['/gens-affaires-immigration-canada/','/en/business-immigration/','/ar/business-immigration/',"Gens d'affaires",'Business immigration','هجرة رجال الأعمال'],
 cit:['/citoyennete-canadienne/','/en/citizenship/','/ar/canadian-citizenship/','Citoyenneté canadienne','Canadian citizenship','الجنسية الكندية'],
 docs:['/documents-maroc-immigration-canada/','/en/moroccan-documents/','/ar/moroccan-documents/','Documents du Maroc','Moroccan documents','وثائق المغرب المطلوبة'],
 calc:['/calculateur-entree-express/','/en/express-entry-calculator/','/ar/express-entry-calculator/','Calculer mon score Entrée express','Calculate my Express Entry score','احسب درجتك في الدخول السريع'],
 ref:['/demande-refusee-immigration-canada/','/en/refused-application/','/ar/refused-application/','Demande refusée : que faire ?','Refused application: what to do','رُفض طلبك: ماذا تفعل؟'],
 bud:['/budget-immigration-canada/','/en/budget-calculator/','/ar/budget-calculator/','Calculer mon budget','Calculate my budget','احسب ميزانيتك']};
var NO=['Non','No','لا'], YES=['Oui','Yes','نعم'];
/* question : [texte fr,en,ar], réponses : [clé, fr, en, ar] */
var Q={
 goal:[['Quel est votre objectif principal ?','What is your main goal?','ما هدفك الرئيسي؟'],[['study','Étudier au Canada','Study in Canada','الدراسة في كندا'],['work','Travailler au Canada','Work in Canada','العمل في كندا'],['pr','Obtenir la résidence permanente','Get permanent residence','الإقامة الدائمة'],['qc',"M'établir au Québec",'Settle in Quebec','الاستقرار في كيبيك'],['fam','Parrainer un proche','Sponsor a family member','كفالة فرد من العائلة'],['visit','Visiter le Canada','Visit Canada','زيارة كندا'],['biz',"Projet d'affaires",'Business project','مشروع تجاري'],['cit','Devenir citoyen canadien','Become a Canadian citizen','الجنسية الكندية']]],
 res:[['Où habitez-vous ?','Where do you live?','أين تعيش؟'],[['ma','Au Maroc','In Morocco','في المغرب'],['ca','Au Canada','In Canada','في كندا'],['xx','Dans un autre pays','In another country','في بلد آخر']]],
 age:[['Quel âge avez-vous ?','How old are you?','كم عمرك؟'],[['a','18 à 29 ans','18 to 29','18 إلى 29 سنة'],['b','30 à 35 ans','30 to 35','30 إلى 35 سنة'],['c','36 à 44 ans','36 to 44','36 إلى 44 سنة'],['d','45 ans et plus','45 and over','45 سنة فأكثر']]],
 edu:[["Quel est votre plus haut diplôme ?",'What is your highest diploma?','ما أعلى شهادة لديك؟'],[['sec','Secondaire','High school','الثانوي'],['pro','Diplôme professionnel ou technique','Professional or technical diploma','دبلوم مهني أو تقني'],['bac','Licence ou baccalauréat universitaire',"Bachelor's degree",'إجازة جامعية'],['mst','Maîtrise ou doctorat',"Master's or doctorate",'ماستر أو دكتوراه']]],
 lang:[['Quelle langue parlez-vous bien ?','Which language do you speak well?','ما اللغة التي تتقنها؟'],[['fr','Le français','French','الفرنسية'],['en',"L'anglais",'English','الإنجليزية'],['both','Les deux','Both','اللغتان معًا'],['none','Pas encore un bon niveau','Not a good level yet','ليس لدي مستوى جيد بعد']]],
 rf:[['Le Canada vous a-t-il déjà refusé une demande ?','Has Canada ever refused an application from you?','هل سبق أن رفضت كندا طلبًا لك؟'],[['no',NO[0],NO[1],NO[2]],['yes',YES[0],YES[1],YES[2]]]],
 job:[["Avez-vous un employeur au Canada ?",'Do you have an employer in Canada?','هل لديك صاحب عمل في كندا؟'],[['yes',"Oui, j'ai une offre d'emploi",'Yes, I have a job offer','نعم، لدي عرض عمل'],['ext','Je veux prolonger mon permis actuel','I want to extend my current permit','أريد تجديد تصريحي الحالي'],['no','Pas encore','Not yet','ليس بعد']]],
 who:[['Qui voulez-vous parrainer ?','Who do you want to sponsor?','من تريد كفالته؟'],[['sp','Mon époux ou conjoint','My spouse or partner','زوجي أو زوجتي'],['ch','Mon enfant','My child','ابني أو ابنتي'],['pa','Mes parents ou grands-parents','My parents or grandparents','والديّ أو أجدادي'],['ot','Une autre personne','Someone else','شخص آخر']]],
 sta:[['Quel est votre statut au Canada ?','What is your status in Canada?','ما وضعك في كندا؟'],[['cit','Citoyen canadien','Canadian citizen','مواطن كندي'],['pr','Résident permanent','Permanent resident','مقيم دائم'],['no','Un autre statut, ou aucun','Another status, or none','وضع آخر أو لا شيء']]],
 why:[['Pourquoi venez-vous au Canada ?','Why are you coming to Canada?','ما سبب زيارتك لكندا؟'],[['to','Tourisme ou visite à des amis','Tourism or visiting friends','سياحة أو زيارة أصدقاء'],['ch','Voir mon enfant ou mon petit-enfant','To see my child or grandchild','زيارة ابني أو حفيدي'],['bu','Affaires ou événement','Business or an event','أعمال أو فعالية']]],
 yr:[['Avez-vous vécu 3 ans au Canada au cours des 5 dernières années ?','Have you lived in Canada for 3 of the last 5 years?','هل عشت 3 سنوات في كندا خلال السنوات الخمس الأخيرة؟'],[['yes','Oui, comme résident permanent','Yes, as a permanent resident','نعم، بصفتي مقيمًا دائمًا'],['mix','Oui, en partie avec un permis','Yes, partly on a permit','نعم، وجزء منها بتصريح مؤقت'],['no','Pas encore','Not yet','ليس بعد']]]};
var PATH={study:['res','edu','lang','rf'],work:['res','job','lang','rf'],pr:['res','age','edu','lang'],qc:['res','edu','lang','rf'],fam:['who','sta','rf'],visit:['why','res','rf'],biz:['res','rf'],cit:['yr']};
var PT={
 nolang:["Commencez par un test de langue reconnu : TEF ou TCF pour le français, IELTS ou CELPIP pour l'anglais.",'Start with a recognized language test: TEF or TCF for French, IELTS or CELPIP for English.','ابدأ باختبار لغة معترف به: TEF أو TCF للفرنسية، وIELTS أو CELPIP للإنجليزية.'],
 qcfr:['Au Québec, le français est déterminant. Passez un test reconnu le plus tôt possible.','In Quebec, French is decisive. Take a recognized test as early as possible.','اللغة الفرنسية حاسمة في كيبيك. اجتز اختبارًا معترفًا به في أقرب وقت.'],
 age45:["À partir de 45 ans, l'âge ne donne plus de points dans Entrée express. Les programmes des provinces peuvent mieux convenir.",'From age 45, age gives no more points in Express Entry. Provincial programs may suit you better.','ابتداءً من سن 45، لا يمنح العمر نقاطًا في الدخول السريع. وقد تناسبك برامج المقاطعات أكثر.'],
 fr:['Bien parler français est un vrai atout : des tirages Entrée express sont réservés aux francophones.','Speaking French well is a real advantage: some Express Entry draws are only for French speakers.','إتقان الفرنسية ميزة حقيقية: بعض سحوبات الدخول السريع مخصصة للناطقين بها.'],
 edu:['Faites évaluer vos diplômes étrangers tôt : cette étape peut prendre plusieurs semaines.','Have your foreign diplomas assessed early: this step can take several weeks.','قيّم شهاداتك الأجنبية مبكرًا، فقد تستغرق هذه الخطوة عدة أسابيع.'],
 ca:['Vérifiez la date de fin de votre statut. La prolongation doit partir avant cette date.','Check the date your status ends. The extension must be submitted before that date.','تحقق من تاريخ انتهاء وضعك القانوني. يجب تقديم التجديد قبل ذلك التاريخ.'],
 ma:['Préparez tôt vos documents du Maroc : casier judiciaire, attestations de travail et diplômes.','Prepare your Moroccan documents early: police record, work certificates and diplomas.','جهّز وثائقك من المغرب مبكرًا: السجل العدلي وشهادات العمل والشهادات الدراسية.'],
 stu:["Il faut d'abord une admission, puis une preuve de fonds pour une année d'études.",'You first need an admission, then proof of funds for one year of study.','تحتاج أولًا إلى قبول دراسي، ثم إثبات المال لسنة دراسية.'],
 jy:["Gardez votre offre d'emploi écrite : son contenu décide du type de permis possible.",'Keep your written job offer: its content decides which type of permit is possible.','احتفظ بعرض العمل المكتوب، فمضمونه يحدد نوع التصريح الممكن.'],
 jn:["Il faut en général une offre d'un employeur canadien. Ne payez jamais pour obtenir une offre d'emploi.",'You generally need an offer from a Canadian employer. Never pay to get a job offer.','تحتاج عمومًا إلى عرض من صاحب عمل كندي. لا تدفع أبدًا مقابل الحصول على عرض عمل.'],
 rf:['Un refus ne ferme pas la porte. Gardez la lettre : les motifs guident la suite, et certains délais sont courts.','A refusal does not close the door. Keep the letter: the reasons guide what comes next, and some deadlines are short.','الرفض لا يغلق الباب. احتفظ بالرسالة، فالأسباب تحدد الخطوة التالية وبعض المهل قصيرة.'],
 pa:["Le parrainage des parents et grands-parents est en pause pour les nouvelles demandes. Le super visa leur permet de rester jusqu'à 5 ans par séjour.",'Sponsorship of parents and grandparents is paused for new applications. A super visa lets them stay up to 5 years per visit.','كفالة الوالدين والأجداد متوقفة أمام الطلبات الجديدة. وتسمح التأشيرة الممتازة لهم بالبقاء حتى 5 سنوات في كل زيارة.'],
 su:["Avec le super visa, vous pouvez rester jusqu'à 5 ans par séjour. Votre enfant doit vous inviter et avoir un revenu suffisant.",'With a super visa, you can stay up to 5 years per visit. Your child must invite you and have sufficient income.','تسمح لك التأشيرة الممتازة بالبقاء حتى 5 سنوات في كل زيارة. ويجب أن يدعوك ابنك وأن يكون دخله كافيًا.'],
 st:['Pour parrainer, il faut être citoyen canadien ou résident permanent. Commencez par votre propre statut.','To sponsor someone, you must be a Canadian citizen or permanent resident. Start with your own status.','للكفالة، يجب أن تكون مواطنًا كنديًا أو مقيمًا دائمًا. ابدأ بوضعك أنت.'],
 ot:['Frères, sœurs, oncles et cousins ne peuvent être parrainés que dans des cas très rares.','Brothers, sisters, uncles and cousins can only be sponsored in very rare cases.','لا يمكن كفالة الإخوة والأعمام وأبناء العم إلا في حالات نادرة جدًا.'],
 sp:['Rassemblez dès maintenant les preuves de votre relation : photos, messages, voyages et documents communs.','Start gathering proof of your relationship now: photos, messages, trips and shared documents.','اجمع من الآن أدلة علاقتكما: صور ورسائل ورحلات ووثائق مشتركة.'],
 ch:["L'enfant doit en général avoir moins de 22 ans et ne pas être marié.",'The child must generally be under 22 and not married.','يجب عمومًا أن يكون عمر الابن أقل من 22 سنة وألا يكون متزوجًا.'],
 vi:["Montrez clairement pourquoi vous rentrerez chez vous : travail, famille, logement.",'Show clearly why you will return home: work, family, housing.','وضّح سبب عودتك إلى بلدك: العمل والعائلة والسكن.'],
 bz:["Le visa pour démarrage d'entreprise est fermé aux nouvelles demandes. D'autres options existent dans certaines provinces.",'The Start-up Visa is closed to new applications. Other options exist in some provinces.','تأشيرة الشركات الناشئة مغلقة أمام الطلبات الجديدة. وتوجد خيارات أخرى في بعض المقاطعات.'],
 sc:['Entrée express classe les candidats selon leur score. Calculez le vôtre avant de dépenser.','Express Entry ranks candidates by score. Calculate yours before you spend anything.','يرتّب الدخول السريع المرشحين حسب درجاتهم. احسب درجتك قبل أي مصروف.'],
 cy:['Il faut 1 095 jours de présence en 5 ans, des déclarations de revenus à jour et, de 18 à 54 ans, un test.','You need 1,095 days of presence in 5 years, up-to-date tax returns and, from age 18 to 54, a test.','تحتاج إلى حضور فعلي لمدة 1095 يومًا خلال 5 سنوات، وتصاريح ضريبية محدّثة، واختبار لمن عمره بين 18 و54 سنة.'],
 cm:["Un jour passé avec un permis compte pour une demi-journée, jusqu'à un an au total.",'A day spent on a permit counts as half a day, up to one year in total.','اليوم الذي قضيته بتصريح مؤقت يُحسب نصف يوم، بحد أقصى سنة واحدة.'],
 cn:['Continuez à compter vos jours au Canada : il en faut 1 095 au cours des 5 dernières années.','Keep counting your days in Canada: you need 1,095 in the last 5 years.','واصل حساب أيامك في كندا: يلزم 1095 يومًا خلال السنوات الخمس الأخيرة.']};
var T={
 start:['Choisissez une réponse, la suite apparaît toute seule.','Choose an answer and the next question appears.','اختر جوابًا، ويظهر السؤال التالي تلقائيًا.'],
 back:['Retour','Back','رجوع'],again:['Recommencer','Start over','ابدأ من جديد'],
 title:['Votre point de départ','Your starting point','نقطة انطلاقك'],main:['À lire en premier','Read this first','اقرأ هذا أولًا'],
 pts:['Ce qui compte dans votre cas','What matters in your case','ما يهم في حالتك'],more:['À regarder aussi','Also worth a look','قد يهمك أيضًا'],
 next:['Voulez-vous une réponse sur votre cas ?','Do you want an answer about your case?','هل تريد جوابًا عن حالتك؟'],
 nx:['Envoyez vos réponses sur WhatsApp. Elles sont déjà écrites : vous pouvez les relire avant l\'envoi.','Send your answers on WhatsApp. They are already written: you can read them before sending.','أرسل إجاباتك عبر واتساب. هي مكتوبة مسبقًا، ويمكنك مراجعتها قبل الإرسال.'],
 wa:['Envoyer mes réponses','Send my answers','أرسل إجاباتي'],rdv:['Prendre rendez-vous','Book a consultation','احجز موعدًا'],
 msg:["Bonjour ATL Canada, j'ai répondu au questionnaire sur votre site.",'Hello ATL Canada, I completed the questionnaire on your website.','مرحبا ATL Canada، أجبت عن الاستبيان على موقعكم.'],
 note:["C'est une orientation générale. Personne ne peut garantir la décision du gouvernement.",'This is general guidance. No one can guarantee the government\'s decision.','هذا توجيه عام. ولا أحد يستطيع ضمان قرار الحكومة.']};
function t(k){return T[k][LX]}
function h(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function nb(s){s=h(s);if(l==='fr')s=s.replace(/ ([:?!;»])/g,'\u00a0$1');return s.replace(/(\d) (?=\d{3}|ans|semaines|jours|years|days|سن)/g,'$1\u00a0').replace(/ (\S{1,9})$/,'\u00a0$1')}
var WA='<svg class="wa-ico" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>';
var a={},i=0,done=0;
function path(){return ['goal'].concat(PATH[a.goal]||['','','',''])}
function lab(k){var o=Q[k][1].filter(function(x){return x[0]===a[k]})[0];return o?o[LX+1]:''}
function text(){return t('msg')+path().filter(function(k){return a[k]}).map(function(k){return '\n- '+Q[k][0][LX]+' '+lab(k)}).join('')+'\n'}
function advise(){
 var g=a.goal,m=g,more=[],p=[],fr=a.lang==='fr'||a.lang==='both',dip=a.edu&&a.edu!=='sec';
 if(g==='study'){p.push('stu');if(a.lang==='none')p.push('nolang');more=['bud'];if(fr)more.push('eef');}
 if(g==='work'){m=a.job==='ext'?'ren':'work';p.push(a.job==='ext'?'ca':a.job==='yes'?'jy':'jn');if(a.job==='no'){if(fr)p.push('fr');if(a.lang==='none')p.push('nolang');more=[fr?'eef':'ee','calc'];}else more=['pr','bud'];}
 if(g==='pr'){m=fr&&a.res==='ma'?'eef':'ee';if(fr)p.push('fr');if(a.lang==='none')p.push('nolang');if(a.age==='d')p.push('age45');if(dip)p.push('edu');if(p.length<2)p.push('sc');more=['calc',a.age==='d'?'pnp':fr&&m!=='eef'?'eef':'pnp','bud'];}
 if(g==='qc'){p.push('qcfr');if(dip)p.push('edu');more=['csq','bud'];}
 if(g==='fam'){if(a.sta==='no'){m='pr';p.push('st');more=['fam','ee'];}else if(a.who==='pa'){m='visit';p.push('pa');more=['fam'];}else{p.push({sp:'sp',ch:'ch',ot:'ot'}[a.who]);more=['bud','visit'];}if(a.sta==='no'&&a.who==='pa')p.push('pa');}
 if(g==='visit'){p.push(a.why==='ch'?'su':'vi');more=['bud'];}
 if(g==='biz'){p.push('bz');more=['pnp','pr'];}
 if(g==='cit'){p.push(a.yr==='no'?'cn':'cy');if(a.yr==='mix')p.push('cm');more=a.yr==='no'?['pr']:['bud'];}
 if(a.res==='ca'&&p.indexOf('ca')<0&&g!=='visit')p.push('ca');
 if(a.res==='ma'&&g!=='visit'){p.push('ma');more.push('docs');}
 if(a.rf==='yes'){p.unshift('rf');more.unshift('ref');}
 return {m:m,p:p.slice(0,4),more:more.filter(function(k,n){return k!==m&&more.indexOf(k)===n}).slice(0,4)};
}
function result(){
 var r=advise(),ar=AR?' ←':' →';
 return '<div class="ev-res"><h2 tabindex="-1">'+h(t('title'))+'</h2><a class="ev-main" href="'+U[r.m][LX]+'"><span>'+h(t('main'))+'</span><strong>'+nb(U[r.m][LX+3])+ar+'</strong></a>'
 +'<h3>'+h(t('pts'))+'</h3><ul class="ev-pts">'+r.p.map(function(k){return '<li>'+nb(PT[k][LX])+'</li>'}).join('')+'</ul>'
 +'<div class="ev-ask"><h3>'+nb(t('next'))+'</h3><p>'+nb(t('nx'))+'</p><div class="ev-cta"><a class="btn hc-wa" target="_blank" rel="noopener" href="https://wa.me/15142956635?text='+encodeURIComponent(text())+'">'+WA+h(t('wa'))+'</a><a class="btn hc-rdv" href="'+(EN?'/en/book-consultation/':AR?'/ar/book-consultation/':'/rendez-vous/')+'">'+h(t('rdv'))+'</a></div></div>'
 +'<h3>'+h(t('more'))+'</h3><div class="ev-more">'+r.more.map(function(k){return '<a href="'+U[k][LX]+'">'+nb(U[k][LX+3])+ar+'</a>'}).join('')+'</div>'
 +'<p class="note">'+nb(t('note'))+'</p><p class="ev-nav"><button type="button" class="ev-link" data-b="1">'+h(t('back'))+'</button><button type="button" class="ev-link" data-r="1">'+h(t('again'))+'</button></p></div>';
}
function render(move){
 var P=path(),n=a.goal?P.length:5;
 if(a.goal&&i>=P.length){root.innerHTML=result();if(!done&&window.va){done=1;window.va('pageview',{path:'/clic/evaluation/'+l});}}
 else{var k=P[i],q=Q[k];
  root.innerHTML='<div class="ev-step"><div class="ev-bar" aria-hidden="true"><i style="width:'+Math.round((i+1)/n*100)+'%"></i></div><p class="ev-count">'+(i===0?h(t('start')):(EN?'Question '+(i+1)+' of '+n:AR?'السؤال '+(i+1)+' من '+n:'Question '+(i+1)+' sur '+n))+'</p><h2 class="ev-q" tabindex="-1">'+nb(q[0][LX])+'</h2><div class="ev-opts">'
  +q[1].map(function(o){return '<button type="button" class="ev-opt'+(a[k]===o[0]?' on':'')+'" data-v="'+o[0]+'"><span>'+nb(o[LX+1])+'</span></button>'}).join('')+'</div>'+(i?'<p class="ev-nav"><button type="button" class="ev-link" data-b="1">'+h(t('back'))+'</button></p>':'')+'</div>';}
 if(move){var f=root.querySelector('h2');f.focus({preventScroll:true});if(root.getBoundingClientRect().top<70||a.goal&&i>=P.length)window.scrollTo({top:root.getBoundingClientRect().top+window.pageYOffset-110,behavior:'smooth'});}
}
root.addEventListener('click',function(e){
 var b=e.target.closest('button');if(!b)return;
 if(b.getAttribute('data-r')){a={};i=0;}
 else if(b.getAttribute('data-b'))i--;
 else{var k=path()[i];if(k==='goal'&&a.goal!==b.getAttribute('data-v'))a={};a[k]=b.getAttribute('data-v');i++;}
 render(1);
});
render();
})();
