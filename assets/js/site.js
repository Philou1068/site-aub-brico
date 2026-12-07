/* AUB'Brico Multiservices — petits plus en JavaScript.
   Le site reste complet et lisible si ce fichier ne se charge pas. */
(function(){
  var MOIS=['Janvier','Février','Mars','Avril','Mai','Juin','Juillet','Août','Septembre','Octobre','Novembre','Décembre'];
  var SAISONS={
    hiver:{mot:'Hiver',titre:"En hiver, je m'occupe de…",photo:'assets/img/haie-cypres.webp',leg:"Taille d'une haie de cyprès et de thuyas.",
      taches:[['Taille des haies et arbustes','Hors période de gel.'],['Ramassage des dernières feuilles','Pelouse et allées dégagées.'],["Petits travaux à l'intérieur",'Meubles à monter, étagères, luminaires.'],['Petites réparations',"Une chasse d'eau qui fuit, un joint à changer."]]},
    printemps:{mot:'Printemps',titre:"Au printemps, je m'occupe de…",photo:'assets/img/massif.webp',leg:"Entretien d'un massif.",
      taches:[['Premières tontes','La pelouse repart : on la reprend en main.'],['Massifs et plantations','Préparation du terrain, semis, rempotage.'],['Débroussaillage',"Les coins oubliés de l'hiver."],['Désherbage','Allées et massifs propres.']]},
    ete:{mot:'Été',titre:"En été, je m'occupe de…",photo:'assets/img/parc.webp',leg:'Une grande pelouse entretenue.',
      taches:[['Tonte régulière','Y compris les grands terrains au tracteur-tondeuse.'],['Arrosage','Pendant vos absences.'],['Entretien des massifs','Fleurs fanées, désherbage.'],['Petits travaux',"Ce qu'on garde pour l'été dans la maison."]]},
    automne:{mot:'Automne',titre:"En automne, je m'occupe de…",photo:'assets/img/maison-jardin.webp',leg:"Un jardin prêt pour l'hiver.",
      taches:[['Ramassage des feuilles','Pelouse, allées et terrasses.'],['Taille des haies',"La dernière de l'année."],["Plantations d'automne",'La bonne saison pour planter.'],['Dernières tontes',"Avant le repos de l'hiver."]]}
  };
  function saisonDuMois(m){return (m===11||m<2)?'hiver':m<5?'printemps':m<8?'ete':'automne'}
  function txt(id,v){var e=document.getElementById(id);if(e)e.textContent=v}

  var MOIS_EXEMPLE={hiver:11,printemps:3,ete:6,automne:9};
  function montrerConseil(m){document.querySelectorAll('.conseil[data-mois]').forEach(function(a){a.classList.toggle('actif',a.getAttribute('data-mois')===String(m))})}
  function appliquerSaison(s,etiquette){
    var d=SAISONS[s];document.body.setAttribute('data-saison',s);
    txt('saison-date',etiquette);txt('saison-mot-texte',d.mot);txt('saison-titre-texte',d.titre);
    var p=document.getElementById('saison-photo');if(p){p.src=d.photo;p.alt=d.leg.replace(/\.$/,'');txt('saison-legende',d.leg)}
    var ul=document.getElementById('saison-taches');
    if(ul){ul.innerHTML='';d.taches.forEach(function(t){var li=document.createElement('li'),b=document.createElement('b'),sp=document.createElement('span');b.textContent=t[0];sp.textContent=t[1];li.appendChild(b);li.appendChild(sp);ul.appendChild(li)})}
    document.querySelectorAll('[data-voir-saison]').forEach(function(b){b.setAttribute('aria-pressed',String(b.getAttribute('data-voir-saison')===s))});
  }
  var m=new Date().getMonth(), sm=saisonDuMois(m);
  appliquerSaison(sm,MOIS[m]);montrerConseil(m);

  /* Menu : toujours ouvert sur grand écran, replié sur téléphone */
  var menu=document.querySelector('.menu'),large=window.matchMedia('(min-width:1181px)');
  function ajusterMenu(){if(menu)menu.open=large.matches}
  ajusterMenu();if(large.addEventListener)large.addEventListener('change',ajusterMenu);

  /* Version de test : changer de thème et de saison pour la démonstration */
  var lienTheme=document.getElementById('theme');
  function choisirTheme(t){
    if(!lienTheme)return;lienTheme.href='assets/css/theme-'+t+'.css';
    document.querySelectorAll('[data-theme]').forEach(function(b){b.setAttribute('aria-pressed',String(b.getAttribute('data-theme')===t))});
    try{localStorage.setItem('theme-test',t)}catch(e){}
  }
  var demo=document.getElementById('demo-test');
  if(demo){
    demo.hidden=false;
    var t='saisons';try{t=localStorage.getItem('theme-test')||'saisons'}catch(e){}
    choisirTheme(t);
    demo.addEventListener('click',function(e){
      var b=e.target.closest('button');if(!b)return;
      if(b.hasAttribute('data-theme'))choisirTheme(b.getAttribute('data-theme'));
      if(b.hasAttribute('data-voir-saison')){var s=b.getAttribute('data-voir-saison');appliquerSaison(s,s===sm?MOIS[m]:'Exemple');montrerConseil(s===sm?m:MOIS_EXEMPLE[s])}
    });
  }

  /* Accueil : voir les autres saisons (rien n'est gardé : les autres pages et un rechargement reviennent à la vraie saison) */
  var autres=document.getElementById('autres-saisons');
  if(autres){
    autres.querySelectorAll('[data-voir-saison]').forEach(function(b){b.setAttribute('aria-pressed',String(b.getAttribute('data-voir-saison')===sm))});
    autres.addEventListener('click',function(e){
      var b=e.target.closest('button');if(!b)return;var s=b.getAttribute('data-voir-saison');
      appliquerSaison(s,s===sm?MOIS[m]:'Exemple');montrerConseil(s===sm?m:MOIS_EXEMPLE[s]);
    });
  }

  /* Calculette du crédit d'impôt */
  var ct=document.getElementById('calc-type'),cp=document.getElementById('calc-prix'),cr=document.getElementById('calc-resultat');
  if(cp&&cr){
    var PLAFOND={jardin:5000,brico:500},NOM={jardin:'petit jardinage',brico:'petit bricolage'};
    var eur=function(n){return Math.round(n).toLocaleString('fr-FR')+' €'};
    var calc=function(){
      var prix=Math.max(0,parseFloat(String(cp.value).replace(',','.'))||0),t=ct?ct.value:'jardin',base=Math.min(prix,PLAFOND[t]),credit=base/2;
      var html='Pour <b>'+eur(prix)+'</b> de '+NOM[t]+', l\'État vous rembourse <b>'+eur(credit)+'</b>. Il vous reste <b>'+eur(prix-credit)+'</b> à payer.';
      if(prix>PLAFOND[t])html+='<br><small>Au-delà de '+eur(PLAFOND[t])+' de dépenses, le crédit d\'impôt ne s\'applique plus.</small>';
      cr.innerHTML=html;
    };
    if(ct)ct.addEventListener('change',calc);cp.addEventListener('input',calc);calc();
  }

  /* Visionneuse : la photo s'ouvre en grand par-dessus la page (sans JavaScript, elle s'ouvre seule) */
  var dlg=document.createElement('dialog');
  if(dlg.showModal){
    dlg.className='visionneuse';dlg.setAttribute('aria-label','Photo en grand');
    dlg.innerHTML='<figure><img alt=""><figcaption></figcaption></figure><button type="button" class="fermer" aria-label="Fermer">✕</button><button type="button" class="prec" aria-label="Photo précédente">‹</button><button type="button" class="suiv" aria-label="Photo suivante">›</button>';
    document.body.appendChild(dlg);
    var vImg=dlg.querySelector('img'),vLeg=dlg.querySelector('figcaption'),liste=[],pos=0;
    var montrer=function(i){pos=(i+liste.length)%liste.length;var a=liste[pos],im=a.querySelector('img');vImg.src=a.href;vImg.alt=im?im.alt:'';vLeg.textContent=im?im.alt:'';
      var plusieurs=liste.length>1;dlg.querySelector('.prec').hidden=!plusieurs;dlg.querySelector('.suiv').hidden=!plusieurs};
    document.addEventListener('click',function(e){
      var a=e.target.closest('.galerie a');if(!a)return;e.preventDefault();
      liste=[].slice.call(a.closest('.galerie').querySelectorAll('a'));montrer(liste.indexOf(a));dlg.showModal();
    });
    dlg.querySelector('.fermer').addEventListener('click',function(){dlg.close()});
    dlg.querySelector('.prec').addEventListener('click',function(){montrer(pos-1)});
    dlg.querySelector('.suiv').addEventListener('click',function(){montrer(pos+1)});
    dlg.addEventListener('click',function(e){if(e.target===dlg||e.target.tagName==='FIGURE')dlg.close()});
    var x0=null;dlg.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});
    dlg.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;x0=null;if(Math.abs(dx)>50&&liste.length>1)montrer(pos+(dx<0?1:-1))});
    dlg.addEventListener('keydown',function(e){if(e.key==='ArrowLeft')montrer(pos-1);if(e.key==='ArrowRight')montrer(pos+1)});
  }

  /* Avant / après : curseur à faire glisser */
  document.querySelectorAll('[data-avap]').forEach(function(bloc){
    bloc.classList.add('curseur');
    var poignee=document.createElement('div');poignee.className='poignee';
    var r=document.createElement('input');r.type='range';r.min=0;r.max=100;r.value=50;r.setAttribute('aria-label','Comparer avant et après');
    bloc.appendChild(poignee);bloc.appendChild(r);
    var apres=bloc.querySelectorAll('figure')[1];
    r.addEventListener('input',function(){apres.style.clipPath='inset(0 0 0 '+r.value+'%)';poignee.style.left=r.value+'%'});
  });
})();
