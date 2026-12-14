#!/usr/bin/env python3
"""Fabrique les pages du site de test d'AUB'Brico Multiservices.

En-tête, menu et pied de page sont écrits UNE fois ici, puis recopiés dans
chaque page. Usage : python3 construire.py <dossier-du-site>
Les photos et les fichiers de style sont déjà dans <dossier>/assets/.
"""
import os, re, sys
from PIL import Image

SITE = sys.argv[1]
# Mise en ligne : MISE_EN_LIGNE=1 python3 _outils/construire.py . -> sans bandeau de test, ouvert aux moteurs, robots.txt + CNAME
MISE_EN_LIGNE = os.environ.get("MISE_EN_LIGNE") == "1"
DOMAINE = "www.aub-brico-multiservices.fr"
WEB3FORMS_CLE = "70844344-6dcf-42e6-bd7b-6f38d8d087bf" if MISE_EN_LIGNE else ""  # clé publique (05/12) ; seule la version finale envoie de vrais mails
BANDEAU = ""  # bandeau de test retiré le 05/12 (les boutons de saison sont sur l'accueil)
FORM_DEBUT = (f'<form action="https://api.web3forms.com/submit" method="post"><input type="hidden" name="access_key" value="{WEB3FORMS_CLE}">'
              f'<input type="hidden" name="subject" value="Demande de devis depuis le site"><input type="hidden" name="from_name" value="Site AUB\'Brico Multiservices">'
              f'<input type="hidden" name="redirect" value="https://{DOMAINE}/merci.html">') if WEB3FORMS_CLE else '<form action="merci.html" method="get">'
POT_NOM = "botcheck" if WEB3FORMS_CLE else "site_web"
COMPTEUR = '<script data-goatcounter="https://aub-brico.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>\n' if MISE_EN_LIGNE else ""  # compteur de visites sans cookie (compte de Philippe)
ROBOTS_META = "" if MISE_EN_LIGNE else '<!-- VERSION DE TEST : à retirer le jour de la mise en ligne -->\n<meta name="robots" content="noindex, nofollow">\n'
TEL, TEL_LIEN = "06 73 84 60 69", "tel:+33673846069"
# Une seule phrase à changer pour les disponibilités (affichée sur l'accueil et sur Contact)
FACEBOOK = 'https://www.facebook.com/share/19KHFTnawe/'
ICONE_FB = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M13.5 22v-8h2.7l.4-3.2h-3.1V8.8c0-.9.3-1.5 1.6-1.5h1.7V4.4c-.3 0-1.3-.1-2.4-.1-2.4 0-4 1.5-4 4.1v2.4H7.7V14h2.7v8z"/></svg>'
DISPO = ''  # retiré le 03/12 (Philippe juge lui-même au téléphone)
WHATSAPP = "https://wa.me/33673846069?text=" + "Bonjour%20Monsieur%20Noble%2C%20voici%20une%20photo%20pour%20un%20devis%20%3A%20"
SMS = "sms:+33673846069?&body=Bonjour%20Monsieur%20Noble%2C%20voici%20une%20photo%20pour%20un%20devis%20%3A%20"
# Philippe ne cherche pas d'avis Google (01/12) : les liens mènent aux avis de ses clients sur l'accueil
AVIS = "index.html#avis"
AVIS_GOOGLE = "https://g.page/r/CeiAS1CyqzwJEBM/review"
EMAIL_ADR = "philippenoble68@gmail.com"  # seule adresse affichée sur le site (Philippe, 01/12)
EMAIL = f'<a href="mailto:{EMAIL_ADR}">{EMAIL_ADR}</a>'
LOGOS = '<span class="logos-pro"><img src="{r}assets/img/logos/services-a-la-personne.png" alt="Services à la personne" height="72"><img src="{r}assets/img/logos/artisan.png" alt="Artisan" height="72"></span>'
ICONE_TEL = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>'
ICONE_DEVIS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M14 3H6a1 1 0 0 0-1 1v16a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8z"/><path d="M14 3v5h5M8 13h8M8 17h5"/></svg>'

MENU = [("index.html", "Accueil"), ("exterieurs.html", "Jardin"), ("interieurs.html", "Bricolage"),
        ("realisations.html", "Réalisations"), ("qui-suis-je.html", "Qui suis-je"), ("contact.html", "Contact")]

def bouton_appeler(cls="bouton appeler"):
    return f'<a class="{cls}" href="{TEL_LIEN}">{ICONE_TEL}<span>Appeler<span class="tel-texte"> le {TEL}</span></span></a>'

def bouton_devis(cls="bouton"):
    return f'<a class="{cls}" href="contact.html#devis">{ICONE_DEVIS}<span class="devis-texte">Demander un devis</span><span class="devis-court">Devis</span></a>'

ICONE_PHOTO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/></svg>'

def photo_liens():
    return f'<a href="{WHATSAPP}">par WhatsApp</a> ou <a href="{SMS}">par SMS</a>'

def dispo():
    if not DISPO: return ''
    return f'<p class="dispo"><span class="pastille" aria-hidden="true"></span><span>{DISPO}</span></p>'

def appel(titre="Un devis gratuit ou un conseil ?", texte="Appelez-moi, ou décrivez votre besoin en quelques mots : je vous réponds rapidement."):
    return f'''<section class="wrap"><div class="appel">
  <div><h2>{titre}</h2><p>{texte}</p></div>
  <div class="actions"><a class="bouton" href="{TEL_LIEN}">{ICONE_TEL}Appeler le {TEL}</a><a class="bouton secondaire" href="contact.html#devis">{ICONE_DEVIS}Demander un devis</a></div>
  <p class="photo-ligne">{ICONE_PHOTO}<span>Le plus rapide : envoyez-moi une photo de votre haie, de votre jardin ou de ce qu'il faut réparer, {photo_liens()}.</span></p>
</div></section>'''

CREDIT = '''<div class="credit" id="credit-impot">
  <div class="chiffre" aria-hidden="true">50 %</div>
  <div>
    <h2>50 % de crédit d'impôt sur l'entretien de votre jardin</h2>
    <p>Pour le jardin, je travaille en Services à la personne avec la coopérative PASAP. Vous récupérez la moitié de ce que vous payez, dans la limite des plafonds fixés par l'État. Et avec l'<b>avance immédiate</b>, vous ne payez que 50 % tout de suite.</p>
    <p>Le devis, fait avant chaque intervention, vous dit si la prestation est concernée. <a href="credit-impot.html">Tout savoir sur le crédit d'impôt →</a></p>
  </div>
</div>'''

CALCULETTE = '''<div class="calculette" id="calculette">
  <h3>Combien vous coûtera vraiment l'entretien de votre jardin ?</h3>
  <form class="calc" onsubmit="return false">
    <div class="calc-champs">
      <div><label for="calc-prix">Prix payé dans l'année (€)</label><input id="calc-prix" type="number" inputmode="decimal" min="0" step="10" value="300"></div>
    </div>
    <p class="calc-resultat" aria-live="polite" id="calc-resultat">Exemple : pour <b>300 €</b> d'entretien du jardin, l'État vous rembourse <b>150 €</b>. Il vous reste <b>150 €</b> à payer.</p>
  </form>
  <p class="calc-note">Plafond par foyer et par an : 5 000 € de dépenses pour le petit jardinage. Calcul indicatif : seule votre déclaration d'impôts fait foi.</p>
</div>'''

# Le conseil du mois : un par mois (mois 0 = janvier). Pas de photo pour l'instant :
# on choisira dans les photos de Philippe. Pour en ajouter une : 6e valeur = chemin de l'image.
CONSEILS = [
  (0, "Janvier", "hiver", "Une chasse d'eau qui coule ? Faites le test",
   "Versez quelques gouttes de colorant alimentaire dans le réservoir et attendez une demi-heure sans tirer la chasse. Si la couleur arrive dans la cuvette, il y a une fuite : souvent un joint ou un mécanisme à changer. C'est une petite réparation rapide, et l'eau perdue finit sur la facture."),
  (1, "Février", "hiver", "Préparez la tondeuse avant le printemps",
   "Profitez de l'hiver pour faire affûter la lame, changer l'huile et nettoyer le filtre à air. Au premier beau jour, tout le monde ressort sa tondeuse en même temps : mieux vaut être prêt avant."),
  (2, "Mars", "printemps", "Débarrassez la pelouse de la mousse",
   "Quand le sol n'est plus détrempé, passez un râteau énergique ou un scarificateur pour retirer la mousse et l'herbe morte. La pelouse respire mieux et repart plus vite. Les zones dégarnies se regarnissent ensuite."),
  (3, "Avril", "printemps", "Première tonte : ne coupez pas trop court",
   "Pour la première tonte, réglez la tondeuse haut (6 à 8 cm). Une pelouse coupée trop ras au sortir de l'hiver s'affaiblit et laisse la place à la mousse et aux mauvaises herbes."),
  (4, "Mai", "printemps", "Attendez les Saints de glace pour planter",
   "Les plantes frileuses (géraniums, tomates, plants de légumes) craignent les gelées tardives. La tradition conseille d'attendre le milieu du mois de mai, après les Saints de glace, pour les mettre en pleine terre."),
  (5, "Juin", "ete", "Avant de tailler la haie, regardez s'il y a des nids",
   "Du printemps au milieu de l'été, beaucoup d'oiseaux nichent dans les haies. Il est recommandé d'éviter les grosses tailles pendant cette période et de se limiter à une taille légère. Jetez toujours un œil avant de commencer."),
  (6, "Juillet", "ete", "Arrosez le soir, tondez plus haut",
   "Arrosez tôt le matin ou le soir, quand l'eau ne s'évapore pas tout de suite. Tondez moins court (au moins 6 cm) : l'herbe garde l'ombre et l'humidité. Pensez à vérifier les restrictions d'eau en vigueur dans l'Aube."),
  (7, "Août", "ete", "Partir en vacances sans retrouver un jardin grillé",
   "Avant de partir, paillez le pied des massifs et des arbustes (feuilles, tontes sèches, copeaux) pour garder l'humidité. Regroupez les pots à l'ombre. Et si personne ne peut arroser, je peux passer pendant votre absence."),
  (8, "Septembre", "automne", "Le bon moment pour regarnir la pelouse",
   "Le sol est encore chaud et les pluies reviennent : c'est la meilleure période pour semer du gazon sur les zones abîmées par l'été. Griffez légèrement la terre, semez, tassez, et gardez humide les premières semaines."),
  (9, "Octobre", "automne", "Videz les gouttières après la chute des feuilles",
   "Des gouttières bouchées par les feuilles débordent à la première grosse pluie, et l'eau peut couler le long des murs. Un nettoyage une fois les arbres dénudés évite bien des soucis. Si l'échelle vous fait peur, appelez-moi."),
  (10, "Novembre", "automne", "Ne brûlez pas les feuilles mortes",
   "Le brûlage des déchets verts est interdit pour les particuliers. Les feuilles font un très bon paillis au pied des haies et des massifs, ou vont au compost. Le reste part en déchetterie, ou avec moi."),
  (11, "Décembre", "hiver", "Protégez vos robinets extérieurs du gel",
   "Fermez la vanne d'arrêt du robinet extérieur, puis ouvrez le robinet pour vider l'eau qui reste dans le tuyau. Rentrez le tuyau d'arrosage. Un tuyau gelé peut éclater et fuir au dégel."),
]
# Photos prises dans les chantiers de Philippe, quand une colle au conseil (mois -> image)
CONSEIL_PHOTO = {2: "assets/img/galerie/045-exterieurs.webp", 3: "assets/img/real/tracteur1.webp",
                 4: "assets/img/galerie/018-exterieurs.webp", 5: "assets/img/real/lauriers4.webp",
                 6: "assets/img/galerie/033-exterieurs.webp", 7: "assets/img/galerie/021-exterieurs.webp",
                 8: "assets/img/galerie/034-exterieurs.webp"}
# Texte de chaque photo pour Google et les lecteurs d'écran
CONSEIL_ALT = {2: "Grande pelouse tondue", 3: "Tonte d'un grand terrain au tracteur-tondeuse", 4: "Massif replanté",
               5: "Haie de lauriers taillée", 6: "Parc entretenu", 7: "Massif fleuri", 8: "Pelouse et allée d'un grand jardin, tuyau d'arrosage"}
def conseil_img(m, cls=""):
    return f'<img src="{CONSEIL_PHOTO[m]}" alt="{CONSEIL_ALT[m]}">' if m in CONSEIL_PHOTO else ""
SAISON_NOM = {"hiver": "Hiver", "printemps": "Printemps", "ete": "Été", "automne": "Automne"}

def conseils_accueil():
    # Sans JavaScript, on montre le conseil de décembre ; avec, celui du mois en cours.
    blocs = "".join(f'''<article class="conseil s-{s}{" actif" if m == 11 else ""}{" avec-photo" if m in CONSEIL_PHOTO else ""}" data-mois="{m}">
    {conseil_img(m)}<div><p class="conseil-sur">Le conseil du mois · {mois}</p><h2>{titre}</h2><p>{texte}</p><a class="lien-fort" href="conseils.html">Les conseils des 12 mois →</a></div>
  </article>''' for m, mois, s, titre, texte in CONSEILS)
    return f'<div class="conseils-accueil">{blocs}</div>'

def conseils_page():
    out = ""
    for s in ["hiver", "printemps", "ete", "automne"]:
        cartes = "".join(f'<article class="conseil-carte s-{s2}" id="mois-{m+1}">{conseil_img(m)}<div><p class="conseil-sur">{mois}</p><h3>{titre}</h3><p>{texte}</p></div></article>'
                         for m, mois, s2, titre, texte in sorted(CONSEILS, key=lambda x: (x[0] + 1) % 12) if s2 == s)
        out += f'<div class="saison-conseils s-{s}"><h2 class="conseil-saison">{SAISON_NOM[s]}</h2><div class="liste-conseils">{cartes}</div></div>'
    return out

PAS_DANS_GOOGLE = ("merci.html", "404.html")  # pages qu'on ne montre pas dans les résultats de Google

def page(fichier, titre, description, corps, actif=None, racine="", extra_tete=""):
    actif = actif or fichier
    r = racine  # préfixe des liens ("" partout, "/" pour la page 404)
    menu = "".join(f'<li><a href="{r}{h}"{" aria-current=\"page\"" if h == actif else ""}>{t}</a></li>' for h, t in MENU)
    # Pages pratiques : visibles dans le menu replié (tablette, téléphone), pas dans la barre de l'ordinateur
    menu += "".join(f'<li class="menu-plus{" premier" if i == 0 else ""}"><a href="{r}{h}"{" aria-current=\"page\"" if h == actif else ""}>{t}</a></li>'
                    for i, (h, t) in enumerate([("credit-impot.html", "Crédit d'impôt"), ("zone-intervention.html", "Zone d'intervention"),
                                                ("questions-frequentes.html", "Questions fréquentes"), ("conseils.html", "Conseils de saison"), ("professionnels.html", "Professionnels")]))
    html = f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{description}">
{ROBOTS_META if not (MISE_EN_LIGNE and fichier in PAS_DANS_GOOGLE) else '<meta name="robots" content="noindex">\n'}{"" if fichier in PAS_DANS_GOOGLE else f'<link rel="canonical" href="https://{DOMAINE}/{fichier if fichier != "index.html" else ""}">\n'}{COMPTEUR}<link rel="icon" href="{r}assets/img/embleme-64.png">
<link rel="apple-touch-icon" href="{r}assets/img/icone-180.png">
<!-- Aperçu quand on partage le lien (SMS, Facebook, WhatsApp) -->
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="AUB'Brico Multiservices">
<meta property="og:title" content="{titre}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="https://www.aub-brico-multiservices.fr/assets/img/partage.jpg">
<meta property="og:url" content="https://www.aub-brico-multiservices.fr/{fichier if fichier != 'index.html' else ''}">
<link rel="stylesheet" href="{r}assets/css/base.css">
<!-- LE STYLE DU SITE : changer seulement ce fichier pour changer d'apparence -->
<link rel="stylesheet" id="theme" href="{r}assets/css/theme-saisons.css">
{extra_tete}</head>
<body data-saison="hiver">
<a class="aller-contenu" href="#contenu">Aller au contenu</a>
{BANDEAU}
<header class="entete">
  <div class="wrap">
    <a class="marque" href="{r}index.html"><img src="{r}assets/img/embleme-96.png" alt="" width="44" height="44"><span><b>AUB'Brico Multiservices</b><small>Philippe Noble · Jardin et travaux intérieurs</small></span></a>
    <details class="menu"><summary>Menu</summary><nav aria-label="Menu principal"><ul>{menu}</ul></nav></details>
    <div class="actions entete-actions">{bouton_appeler("bouton petit appeler")}{bouton_devis("bouton petit")}<a class="lien-fb" href="{FACEBOOK}" target="_blank" rel="noopener" aria-label="Ma page Facebook" title="Ma page Facebook">{ICONE_FB}</a></div>
  </div>
  <nav class="barre-pratique" aria-label="Infos pratiques"><div class="wrap">
    <span>Infos pratiques :</span>
    <a href="{r}credit-impot.html"{" aria-current=\"page\"" if actif == "credit-impot.html" else ""}>Crédit d'impôt 50 %</a>
    <a href="{r}zone-intervention.html"{" aria-current=\"page\"" if actif == "zone-intervention.html" else ""}>Zone d'intervention</a>
    <a href="{r}questions-frequentes.html"{" aria-current=\"page\"" if actif == "questions-frequentes.html" else ""}>Questions fréquentes</a>
    <a href="{r}conseils.html"{" aria-current=\"page\"" if actif == "conseils.html" else ""}>Conseils de saison</a>
    <a href="{r}professionnels.html"{" aria-current=\"page\"" if actif == "professionnels.html" else ""}>Professionnels</a>
    <a href="{r}{AVIS}">Avis clients ★</a>
  </div></nav>
</header>
<main id="contenu">
{corps}
</main>
<footer class="pied">
  <div class="wrap">
    <div>
      <p><b><span class="symbole" aria-hidden="true"></span>AUB'Brico Multiservices</b><br>Philippe Noble<br>3, chemin d'Herbigny, 10800 Saint-Léger-près-Troyes</p>
      <p><a href="{TEL_LIEN}">{TEL}</a><br>{EMAIL}</p>
    </div>
    <ul aria-label="Pages">{"".join(f'<li><a href="{r}{h}">{t}</a></li>' for h, t in MENU)}</ul>
    <ul aria-label="Informations">
      <li>Jardin : Services à la personne avec la coopérative PASAP</li>
      <li><a href="{r}credit-impot.html">Le crédit d'impôt</a></li>
      <li><a href="{r}zone-intervention.html">Zone d'intervention</a></li>
      <li><a href="{r}questions-frequentes.html">Questions fréquentes</a></li>
      <li><a href="{r}conseils.html">Les conseils de saison</a></li>
      <li><a href="{r}professionnels.html">Vous êtes un professionnel ?</a></li>
      <li><a href="{r}{AVIS}">Avis clients</a></li>
      <li><a href="{FACEBOOK}" target="_blank" rel="noopener">{ICONE_FB} Ma page Facebook</a></li>
      <li><a href="{r}mentions-legales.html">Mentions légales et données personnelles</a></li>
    </ul>
    <div class="pied-logos">{LOGOS.replace("{r}", r)}</div>
    <p class="bas">Les photos présentent des chantiers réalisés ; elles ne constituent pas un document contractuel.</p>
  </div>
</footer>
<script src="{r}assets/js/site.js"></script>
</body>
</html>
'''
    # Ajoute largeur, hauteur et chargement différé aux photos (affichage plus rapide, la page ne « saute » pas)
    premiere = [True]
    def dims(m):
        tag, src = m.group(0), m.group(1)
        chemin = os.path.join(SITE, src.lstrip("/"))
        if "width=" not in tag and os.path.exists(chemin):
            w, h = Image.open(chemin).size
            tag = tag.replace("<img ", f'<img width="{w}" height="{h}" ', 1)
        if "loading=" not in tag and "logo.png" not in src:
            tag = tag.replace("<img ", '<img loading="lazy" ' if not premiere[0] else '<img fetchpriority="high" ', 1)
            premiere[0] = False
        return tag
    html = re.sub(r'<img [^>]*src="([^"]+)"[^>]*>', dims, html)
    with open(os.path.join(SITE, fichier), "w", encoding="utf-8") as f:
        f.write(html)

def galerie(photos, dossier):
    return '<div class="galerie">' + "".join(
        f'<figure><a href="assets/img/{dossier}/{f}"><img src="assets/img/{dossier}/{f}" alt="{alt}"></a>{f"<figcaption>{alt}</figcaption>" if leg else ""}</figure>'
        for f, alt, leg in photos) + "</div>"

# ---------------------------------------------------------------- 1. Accueil
# Communes desservies (page Zone d'intervention et carte d'identité Google)
COMMUNES = ["Saint-Léger-près-Troyes", "Troyes", "Saint-André-les-Vergers", "Rosières-près-Troyes", "Bréviandes",
            "Saint-Julien-les-Villas", "Buchères", "Saint-Germain", "Isle-Aumont", "Moussey", "Villemereuil",
            "Saint-Thibault", "Laines-aux-Bois", "Verrières", "Clérey", "La Rivière-de-Corps", "Sainte-Savine", "Torvilliers"]
JSONLD = f'''<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"HomeAndConstructionBusiness","name":"AUB'Brico Multiservices",
"founder":"Philippe Noble","telephone":"+33673846069","url":"https://www.aub-brico-multiservices.fr/","sameAs":["https://www.facebook.com/share/19KHFTnawe/","https://g.page/r/CeiAS1CyqzwJEBM"],
"address":{{"@type":"PostalAddress","streetAddress":"3, chemin d'Herbigny","postalCode":"10800","addressLocality":"Saint-Léger-près-Troyes","addressCountry":"FR"}},
"areaServed":[{", ".join('{"@type":"City","name":"' + c + '"}' for c in COMMUNES)}],"email":"philippenoble68@gmail.com",
"logo":"https://www.aub-brico-multiservices.fr/assets/img/logo-512.png","image":"https://www.aub-brico-multiservices.fr/assets/img/partage.jpg",
"openingHoursSpecification":[{{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],"opens":"08:00","closes":"19:00"}}],"description":"Entretien de jardin et petit bricolage à domicile, services à la personne."}}
</script>
'''
page("index.html", "Jardin et petit bricolage à Troyes – AUB'Brico Multiservices",
"Philippe Noble entretient votre jardin et fait vos petits travaux à domicile autour de Troyes. Services à la personne : 50 % de crédit d'impôt sur le jardin.",
f'''<div class="wrap une">
  <div>
    <p class="date" id="saison-date">Décembre</p>
    <p class="saison-mot" aria-hidden="true"><span id="saison-mot-texte">Hiver</span><span class="symbole"></span></p>
    <h1>Un seul numéro pour <em>votre maison et votre jardin</em></h1>
    <p class="chapeau">Je suis Philippe Noble. Haie qui déborde, meuble à monter, fuite, gouttière bouchée : vous m'appelez, je trouve la solution. Je fais moi-même, ou je vous envoie un professionnel de confiance. <a href="zone-intervention.html">À Troyes et à 50 km autour</a>.</p>
    {dispo()}
  </div>
  <figure><img id="saison-photo" src="assets/img/haie-cypres.webp" alt="Taille d'une haie de cyprès et de thuyas"><figcaption id="saison-legende">Taille d'une haie de cyprès et de thuyas.</figcaption></figure>
</div>

<div class="wrap"><div class="moment">
  <h2><span class="symbole" aria-hidden="true"></span><span id="saison-titre-texte">En hiver, je m'occupe de…</span></h2>
  <ul id="saison-taches">
    <li><b>Taille des haies et arbustes</b><span>Hors période de gel.</span></li>
    <li><b>Ramassage des dernières feuilles</b><span>Pelouse et allées dégagées.</span></li>
    <li><b>Petits travaux à l'intérieur</b><span>Meubles à monter, étagères, luminaires.</span></li>
    <li><b>Petites réparations</b><span>Une chasse d'eau qui fuit, un joint à changer.</span></li>
  </ul>
  <div class="autres-saisons" id="autres-saisons">
    <span>Et le reste de l'année ?</span>
    <button type="button" data-voir-saison="hiver"><i class="ico-hiver" aria-hidden="true"></i>Hiver</button><button type="button" data-voir-saison="printemps"><i class="ico-printemps" aria-hidden="true"></i>Printemps</button><button type="button" data-voir-saison="ete"><i class="ico-ete" aria-hidden="true"></i>Été</button><button type="button" data-voir-saison="automne"><i class="ico-automne" aria-hidden="true"></i>Automne</button>
  </div>
</div></div>

<section class="wrap">
  <h2>Toute l'année, deux métiers</h2>
  <div class="cartes">
    <a class="carte" href="exterieurs.html" style="text-decoration:none;color:inherit"><img src="assets/img/pelouse.webp" alt="Pelouse tondue et entretenue"><div><h3>Jardin et extérieurs</h3><p>Tonte, taille de haies, débroussaillage, entretien des massifs, plantations.</p><span class="lien-fort">Voir le jardin →</span></div></a>
    <a class="carte" href="interieurs.html" style="text-decoration:none;color:inherit"><img src="assets/img/cuisine.webp" alt="Plan de travail et crédence de cuisine rénovés"><div><h3>Petit bricolage</h3><p>Montage de meubles, pose d'étagères et de luminaires, petites réparations.</p><span class="lien-fort">Voir le bricolage →</span></div></a>
  </div>
</section>

<section class="wrap pratique-section" style="padding-top:0">
  <h2 class="visuellement-cache">Infos pratiques</h2>
  <ul class="pratique">
    <li><a href="credit-impot.html"><span class="pratique-icone" aria-hidden="true">€</span><b>50 % remboursés</b><span>Le crédit d'impôt pour le jardin</span></a></li>
    <li><a href="zone-intervention.html"><span class="pratique-icone" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/></svg></span><b>Je viens chez vous ?</b><span>Voir les communes</span></a></li>
    <li><a href="questions-frequentes.html"><span class="pratique-icone" aria-hidden="true">?</span><b>Vos questions</b><span>Devis, délais, paiement…</span></a></li>
    <li><a href="#avis"><span class="pratique-icone" aria-hidden="true">★</span><b>Avis clients</b><span>Ce qu'ils disent de mon travail</span></a></li>
  </ul>
</section>

<div class="wrap">{CREDIT.replace("</div>\n</div>", "</div>\n" + CALCULETTE + "\n</div>", 1)}</div>

<section class="wrap">
  <h2>Pourquoi me faire confiance</h2>
  <ul class="atouts">
    <li><b>Un seul interlocuteur</b><span>C'est moi qui viens, du devis au travail fini.</span></li>
    <li><b>Mon propre matériel</b><span>Dont un tracteur-tondeuse pour les grands terrains, et un véhicule pour emporter vos déchets verts.</span></li>
    <li><b>Plus de 12 ans d'expérience</b><span>Devis avant chaque intervention, rappel sous 24 h. Assuré chez MMA.</span></li>
  </ul>
</section>

<section class="wrap">
  <h2>Quelques réalisations</h2>
  <div class="real">
    <div>
      <div class="avap" data-avap>
        <figure><img src="assets/img/real/perron1.webp" alt="Perron en pierre avant nettoyage"><figcaption class="visuellement-cache">Avant</figcaption></figure>
        <figure><img src="assets/img/real/perron2.webp" alt="Le même perron après nettoyage"><figcaption class="visuellement-cache">Après</figcaption></figure>
      </div>
      <p class="legende">Nettoyage d'un perron en pierre, avec protection hydrofuge.</p>
    </div>
    <ul class="liste-real">
      <li><img src="assets/img/real/cypres3.webp" alt="Haie de cyprès et de thuyas taillée"><span>Taille d'une haie de cyprès et de thuyas</span></li>
      <li><img src="assets/img/real/cloture6.webp" alt="Clôture en grillage souple posée"><span>Pose d'une clôture en grillage souple</span></li>
      <li><img src="assets/img/real/lauriers4.webp" alt="Haie de lauriers taillée"><span>Taille d'une haie de lauriers</span></li>
      <li style="grid-template-columns:1fr"><a class="lien-fort" href="realisations.html">Toutes les réalisations →</a></li>
    </ul>
  </div>
</section>

<section class="wrap" id="avis">
  <h2>Ce que disent mes clients</h2>
  <div class="avis"><blockquote>« Très bon travail de M. Noble, délais d'exécution et devis respectés. Je le recommande sans aucune hésitation. »</blockquote>
  <cite>M. ou Mme Laurey, novembre 2022</cite></div>
  <ul class="avis-liste"><li><p class="etoiles" aria-label="5 étoiles sur 5">★★★★★</p><blockquote>« 5 étoiles sans hésiter ! Organisé, sérieux, bien équipé. Que ce soit pour des travaux d'intérieur ou d'extérieur. Un vrai couteau suisse. »</blockquote><cite>Chantal</cite></li><li><p class="etoiles" aria-label="5 étoiles sur 5">★★★★★</p><blockquote>« Monsieur Noble est très professionnel et très agréable. Nous le prenons de façon habituelle pour de multiples tâches et ne sommes jamais déçus. Son travail est toujours bien fait. »</blockquote><cite>Francis</cite></li><li><p class="etoiles" aria-label="5 étoiles sur 5">★★★★★</p><blockquote>« Une entreprise sérieuse à qui je confie depuis deux ans tous mes travaux de jardinage et de petit bricolage. Ponctuel, efficace, et des tarifs raisonnables. »</blockquote><cite>Laurent</cite></li><li><p class="etoiles" aria-label="5 étoiles sur 5">★★★★★</p><blockquote>« Depuis que Monsieur Noble est intervenu chez nous, notre vie a changé. Il sait absolument tout faire, rapidement, avec compétence. Nous lui confierions notre maison sans problème. »</blockquote><cite>Claude</cite></li><li><p class="etoiles" aria-label="5 étoiles sur 5">★★★★★</p><blockquote>« Les travaux ont été réalisés dans les délais convenus, avec un excellent suivi. Le résultat est impeccable, y compris sur des finitions qui semblaient compliquées. »</blockquote><cite>Yann</cite></li><li><p class="etoiles" aria-label="5 étoiles sur 5">★★★★★</p><blockquote>« Enfin un artisan qui répond en temps et en heure à ses rendez-vous. Contact convivial, rapport qualité-prix excellent. À recommander fortement. »</blockquote><cite>Allain</cite></li></ul>
  <p class="avis-google">Vous êtes client et content de mon travail&nbsp;? <a class="bouton secondaire" href="{AVIS_GOOGLE}" target="_blank" rel="noopener">★ Laissez-moi un avis sur Google</a></p>
</section>

<section class="wrap">{conseils_accueil()}</section>

<p class="wrap" style="text-align:center;font-size:20px">Une question, un devis ? Appelez-moi au <a href="{TEL_LIEN}"><b>{TEL}</b></a><br>ou écrivez-moi depuis la page <a href="contact.html">Contact</a>.</p>
''', actif="index.html", extra_tete=JSONLD)

# ---------------------------------------------------------------- 2. Jardin
EXT = [("011-exterieurs.webp", "Massifs et pelouse entretenus devant une maison", 1),
       ("012-exterieurs.webp", "Rosiers et pelouse près d'une terrasse", 1),
       ("021-exterieurs.webp", "Massif fleuri", 1),
       ("003-exterieurs.webp", "Haie taillée", 1),
       ("023-exterieurs.webp", "Allée et plates-bandes le long d'une maison", 1),
       ("045-exterieurs.webp", "Grande pelouse tondue", 1),
       ("018-exterieurs.webp", "Massif replanté", 1),
       ("039-exterieurs.webp", "Arbustes taillés", 1),
       ("033-exterieurs.webp", "Parc entretenu", 1),
       ("002-exterieurs.webp", "Potager en carrés", 1)]
EXT_AUTRES = [("017-exterieurs.webp", "Pose d'une clôture en bois", 1),
              ("043-exterieurs.webp", "Brise-vue en bois le long d'une allée", 1),
              ("009-exterieurs.webp", "Escalier extérieur nettoyé", 1),
              ("010-exterieurs.webp", "Escalier en pierre nettoyé", 1)]
page("exterieurs.html", "Entretien de jardin et taille de haies à Troyes – AUB'Brico",
"Tonte, taille de haies, débroussaillage, désherbage : Philippe Noble entretient votre jardin autour de Troyes, avec 50 % de crédit d'impôt.",
f'''<div class="wrap titre-page">
  <p class="fil"><a href="index.html">Accueil</a> › Jardin et extérieurs</p>
  <h1>Jardin et extérieurs</h1>
  <p class="chapeau">Une pelouse à tondre, une haie qui déborde, un massif à reprendre ? Je m'en occupe, ponctuellement ou tout au long de l'année.</p>
</div>
<section class="wrap" style="padding-top:24px">
  <div class="colonnes">
    <div class="bloc">
      <span class="etiquette">Services à la personne · 50 % de crédit d'impôt</span>
      <h2 style="font-size:clamp(24px,2.6vw,30px)">Entretien du jardin</h2>
      <ul class="services">
        <li>Tonte de pelouse, y compris les grands terrains au tracteur-tondeuse</li>
        <li>Taille de haies et d'arbustes (thuyas, cyprès, lauriers…)</li>
        <li>Débroussaillage et désherbage</li>
        <li>Entretien des massifs</li>
        <li>Préparation du terrain, aide à la plantation, semis, rempotage</li>
        <li>Désherbage manuel ou thermique, sans produits chimiques</li>
        <li>Arrosage, ramassage des feuilles, évacuation des déchets verts</li>
      </ul>
    </div>
    <div class="bloc">
      <span class="etiquette">Sur devis</span>
      <h2 style="font-size:clamp(24px,2.6vw,30px)">Aménagements extérieurs</h2>
      <ul class="services">
        <li>Nettoyage adapté (terrasses, allées, perrons)</li>
        <li>Curage des gouttières</li>
        <li>Montage d'abris de jardin (bois, métal ou composite)</li>
        <li>Pose de terrasses bois ou composite</li>
        <li>Pose de clôtures, brise-vues, balançoires</li>
      </ul>
    </div>
  </div>
</section>
<section class="wrap" id="entretien-annuel" style="padding-top:0">
  <div class="annee-bloc">
    <span class="etiquette">Entretien régulier</span>
    <h2>Votre jardin entretenu toute l'année</h2>
    <p class="chapeau">Vous ne voulez plus y penser ? Je passe régulièrement, aux bons moments, et votre jardin reste propre en toute saison. On fixe ensemble le rythme des passages ; le devis est gratuit.</p>
    <ol class="annee">
      <li class="s-hiver"><b>Hiver</b><span>Taille des haies hors gel, ramassage des dernières feuilles.</span></li>
      <li class="s-printemps"><b>Printemps</b><span>Reprise de la pelouse, désherbage, préparation des massifs.</span></li>
      <li class="s-ete"><b>Été</b><span>Tonte régulière, arrosage pendant vos absences.</span></li>
      <li class="s-automne"><b>Automne</b><span>Feuilles, dernière taille, plantations.</span></li>
    </ol>
    <p class="note">L'entretien régulier du jardin ouvre droit au crédit d'impôt, avec une facture par mois.</p>
  </div>
</section>
<div class="wrap">{CREDIT}<p class="legende" style="margin-top:8px"><a href="credit-impot.html#calculette">Calculer ce qu'il vous reste à payer →</a></p></div>
<section class="wrap">
  <h2>En photos</h2>
  <p class="legende"> Touchez une photo pour l'agrandir.</p>
  {galerie(EXT, "galerie")}
  <h3 style="margin-top:28px">Clôtures et nettoyages</h3>
  {galerie(EXT_AUTRES, "galerie")}
</section>
{appel()}
''', actif="exterieurs.html")

# ---------------------------------------------------------------- 3. Bricolage
INT = [("007-interieurs.webp", "Cuisine après travaux", 1), ("014-interieurs.webp", "Coin cuisine avec crédence en carreaux", 1),
       ("015-interieurs.webp", "Chambre rafraîchie", 1), ("002-interieurs.webp", "Pièce de vie après rénovation", 1),
       ("006-interieurs.webp", "Sol posé dans un grand séjour", 1), ("001-interieurs.webp", "Douche carrelée", 1)]
page("interieurs.html", "Petits travaux et bricolage à domicile à Troyes – AUB'Brico",
"Montage de meubles, pose d'étagères et de luminaires, petites réparations : Philippe Noble fait vos petits travaux à domicile autour de Troyes.",
f'''<div class="wrap titre-page">
  <p class="fil"><a href="index.html">Accueil</a> › Petit bricolage</p>
  <h1>Petit bricolage à la maison</h1>
  <p class="chapeau">Ces petits travaux qu'on repousse toujours : un meuble à monter, une étagère à fixer, une chasse d'eau qui fuit. Je viens chez vous et je m'en charge.</p>
</div>
<section class="wrap" style="padding-top:24px">
  <div class="colonnes">
    <div class="bloc">
      <h2 style="font-size:clamp(24px,2.6vw,30px)">Petit bricolage</h2>
      <ul class="services">
        <li>Montage de meubles en kit</li>
        <li>Pose d'étagères, de tringles, de cadres et de tableaux</li>
        <li>Pose et branchement de lustres et de luminaires</li>
        <li>Petite plomberie : chasse d'eau, remplacement de joints</li>
      </ul>
    </div>
    <div class="bloc">
      <h2 style="font-size:clamp(24px,2.6vw,30px)">Travaux plus importants</h2>
      <ul class="services">
        <li>Peinture, enduit, papier peint, toile de verre</li>
        <li>Pose de carrelage, de parquet flottant, de sol stratifié</li>
      </ul>
      <p class="note">Devis avant chaque intervention.</p>
    </div>
  </div>
</section>
<section class="wrap" style="padding-top:0">
  <h2>En photos</h2>
  <p class="legende"> Touchez une photo pour l'agrandir.</p>
  {galerie(INT, "galerie")}
</section>
{appel()}
''', actif="interieurs.html")

# ---------------------------------------------------------------- 4. Qui suis-je
page("qui-suis-je.html", "Philippe Noble, artisan près de Troyes – AUB'Brico",
"Philippe Noble, artisan à Saint-Léger-près-Troyes : mon parcours, ma façon de travailler et ce que vous pouvez attendre de moi, au jardin comme à la maison.",
f'''<div class="wrap titre-page">
  <p class="fil"><a href="index.html">Accueil</a> › Qui suis-je</p>
  <h1>Qui suis-je ?</h1>
</div>
<section class="wrap" style="padding-top:20px">
  <div class="portrait">
    <figure style="margin:0"><img src="assets/img/real/portrait-philippe.webp" alt="Philippe Noble, d'AUB'Brico Multiservices" width="720" height="600"><figcaption class="legende">Philippe Noble</figcaption></figure>
    <div>
      <p class="chapeau">Je m'appelle Philippe Noble. Jeune, j'ai appris le métier de mes mains avec deux CAP, peintre-tapissier et plâtrier-carreleur.</p>
      <p>La vie m'a ensuite mené dans la logistique : 30 ans comme chef d'équipe, à organiser, encadrer et tenir les délais. Mais le goût du travail bien fait chez les gens ne m'a jamais quitté. Alors j'y suis revenu, et j'ai appris l'entretien des jardins sur le terrain, au contact de mes clients, en continuant à me former.</p>
      <p>Aujourd'hui, beaucoup d'entre eux me confient leurs clés : c'est ma plus belle récompense. Un seul numéro pour votre maison et votre jardin, c'est ce que je vous propose.</p>
      <p>Avec AUB'Brico Multiservices, installé à Saint-Léger-près-Troyes, j'aide les particuliers dans leur jardin et pour leurs travaux intérieurs, à Troyes et dans un rayon de 50 km.</p>
      <h2 style="font-size:clamp(24px,2.6vw,30px);margin-top:1.2em">Ma façon de travailler</h2>
      <ul class="services">
        <li>Je viens voir avant de faire un devis, gratuitement.</li>
        <li>Je respecte ce qui est prévu : le prix et la date.</li>
        <li>Je laisse les lieux propres.</li>
        <li>Ce que j'aime dans ce métier : la diversité des chantiers, et le contact avec mes clients.</li>
      </ul>
      <h2 style="font-size:clamp(24px,2.6vw,30px);margin-top:1.2em">En pratique</h2>
      <ul class="services">
        <li>Jardin : Services à la personne avec la coopérative PASAP (50 % de crédit d'impôt, avance immédiate possible)</li>
        <li>Assurance responsabilité civile professionnelle : MMA</li>
        <li>CESU acceptés (frais CESU facturés)</li>
        <li>Déchets verts emportés (facturés à part)</li>
      </ul>
      <p style="margin-top:20px">{LOGOS.replace("{r}", "")}</p>
    </div>
  </div>
</section>
{appel("Faisons connaissance", "Le plus simple est de m'appeler : je viens voir votre projet et je vous fais un devis gratuit.")}
''', actif="qui-suis-je.html")

# ---------------------------------------------------------------- 5. Réalisations
def chantier(titre, photos, note="", composee=False):
    g = galerie([(f, f"{titre}, photo {i+1}", 0) for i, f in enumerate(photos)], "real")
    if composee:  # 1re photo en haut sur toute la largeur, puis deux colonnes
        g = g.replace('<div class="galerie">', '<div class="galerie composee">', 1)
    return f'<div class="chantier"><h3>{titre}</h3>{note}' + g + "</div>"
page("realisations.html", "Réalisations avant / après à Troyes – AUB'Brico",
"Haies, clôtures, nettoyages, intérieurs : quelques chantiers réalisés par Philippe Noble autour de Troyes, en photos.",
f'''<div class="wrap titre-page">
  <p class="fil"><a href="index.html">Accueil</a> › Réalisations</p>
  <h1>Mes réalisations</h1>
  <p class="chapeau">Quelques chantiers récents, en photos. Touchez une photo pour l'agrandir.</p>
</div>
<section class="wrap" style="padding-top:20px">
  <h2>Jardin et extérieurs</h2>
  <div class="chantier"><h3>Nettoyage d'un perron en pierre, avec protection hydrofuge</h3>
    <div class="avap" style="max-width:820px"><figure><img src="assets/img/real/perron1.webp" alt="Perron avant nettoyage"><figcaption class="visuellement-cache">Avant</figcaption></figure><figure><img src="assets/img/real/perron2.webp" alt="Perron après nettoyage"><figcaption class="visuellement-cache">Après</figcaption></figure></div></div>
  {chantier("Taille d'une haie de cyprès et de thuyas", ["cypres1.webp", "cypres2.webp", "cypres3.webp"])}
  {chantier("Taille d'une haie de lauriers", ["lauriers1.webp", "lauriers2.webp", "lauriers3.webp", "lauriers4.webp"])}
  {chantier("Pose d'une clôture en grillage souple", [f"cloture{i}.webp" for i in range(1, 7)])}
  {chantier("Tonte de grands terrains au tracteur-tondeuse", ["tracteur1.webp", "tracteur2.webp"])}
</section>
<section class="wrap" style="padding-top:0">
  <h2>Intérieur</h2>
  {chantier("Nettoyage et remise en état d'un appartement", ["appart3.webp", "appart1.webp", "appart4.webp", "appart2.webp", "appart5.webp"], composee=True)}
  {chantier("Rafraîchissement d'une chambre", ["chambre1.webp", "chambre2.webp", "chambre3.webp"])}
  {chantier("Rénovation d'un plan de travail et d'une crédence en grès cérame", ["plan-travail1.webp", "plan-travail2.webp"])}
  {chantier("Nettoyage d'une terrasse en marbreline", ["marbreline1.webp", "marbreline2.webp"])}
</section>
<p class="wrap legende">Les photos présentent des chantiers réalisés ; elles ne constituent pas un document contractuel.</p>
{appel()}
''', actif="realisations.html")

# ---------------------------------------------------------------- 6. Contact
page("contact.html", "Contact et devis gratuit à Troyes – AUB'Brico",
"Appelez Philippe Noble au 06 73 84 60 69 ou envoyez votre demande en ligne : devis gratuit, rappel sous 24 h, à Troyes et 50 km autour.",
f'''<div class="wrap titre-page">
  <p class="fil"><a href="index.html">Accueil</a> › Contact</p>
  <h1>Me contacter</h1>
  <p class="chapeau">Le plus simple est de m'appeler. Si je suis sur un chantier, laissez un message : je vous rappelle sous 24 heures.</p>
</div>
<section class="wrap" style="padding-top:20px">
  <div class="contact">
    <div>
      {dispo()}
      <a class="bouton" href="{TEL_LIEN}" style="width:100%;font-size:20px;min-height:60px">{ICONE_TEL}Appeler le {TEL}</a>
      <div class="photo-bloc">
        <h2>{ICONE_PHOTO}Envoyez-moi une photo</h2>
        <p>Une photo de la haie, du jardin ou de ce qu'il faut réparer, avec votre adresse : je vous rappelle avec un premier prix.</p>
        <div class="actions"><a class="bouton secondaire" href="{WHATSAPP}">Par WhatsApp</a><a class="bouton secondaire" href="{SMS}">Par SMS</a></div>
        <p class="aide"></p>
      </div>
      <p style="margin-top:12px"><a class="bouton secondaire" href="assets/philippe-noble.vcf" download style="width:100%;white-space:normal;text-align:center">Enregistrer mon numéro dans votre téléphone</a></p>
      <p class="aide">Une question avant d'appeler ? Voir les <a href="questions-frequentes.html">questions fréquentes</a>.</p>
      <ul class="coordonnees" style="margin-top:20px">
        <li><b>Téléphone</b><a class="gros-tel" href="{TEL_LIEN}">{TEL}</a></li>
        <li><b>E-mail</b>{EMAIL}</li>
        <li><b>Adresse</b>3, chemin d'Herbigny, 10800 Saint-Léger-près-Troyes<br><a href="https://www.openstreetmap.org/search?query=3%20chemin%20d%27Herbigny%2010800%20Saint-L%C3%A9ger-pr%C3%A8s-Troyes">Voir sur la carte</a></li>
        <li><b>Horaires</b>Du lundi au samedi, de 8 h à 19 h</li>
        <li><b>Je me déplace</b>À Troyes et dans un rayon de 50 km : <a href="zone-intervention.html">voir les communes</a></li>
      </ul>
    </div>
    <div class="bloc" id="devis">
      <h2 style="font-size:clamp(24px,2.6vw,30px)">Demander un devis</h2>
      <p>Décrivez votre besoin en quelques mots, je vous rappelle pour en parler. Le devis est gratuit.</p>
      <!-- VERSION DE TEST : ce formulaire n'envoie rien.
           À la mise en ligne, « action » pointera vers le service de formulaire choisi (tâche T13 : Web3Forms, Formspree…),
           qui transmet le message par e-mail à Philippe. La case « pot-de-miel » ci-dessous piège les robots. -->
      {FORM_DEBUT}
        <div class="champ"><label for="nom">Votre nom <span class="aide">(obligatoire)</span></label><input id="nom" name="nom" autocomplete="name" required></div>
        <div class="champ"><label for="tel">Votre téléphone <span class="aide">(obligatoire)</span></label><input id="tel" name="telephone" type="tel" autocomplete="tel" inputmode="tel" required></div>
        <div class="champ"><label for="email">Votre e-mail <span class="aide">(si vous préférez une réponse écrite)</span></label><input id="email" name="email" type="email" autocomplete="email"></div>
        <div class="champ"><label for="message">Votre message</label><textarea id="message" name="message" placeholder="Par exemple : une haie de 20 m à tailler à Rosières"></textarea></div>
        <div class="pot-de-miel" aria-hidden="true"><label for="site_web">Ne pas remplir cette case</label><input id="site_web" name="{POT_NOM}" tabindex="-1" autocomplete="off"></div>
        <button class="bouton" type="submit" style="width:100%">Envoyer ma demande</button>
        <p class="mention-rgpd">Vos coordonnées servent uniquement à vous répondre. Elles ne sont ni revendues ni utilisées pour de la publicité. En savoir plus : <a href="mentions-legales.html#donnees">mentions légales et données personnelles</a>.</p>
      </form>
    </div>
  </div>
</section>
''', actif="contact.html")

page("merci.html", "Message envoyé – AUB'Brico Multiservices", "Votre demande a bien été envoyée.",
f'''<div class="wrap titre-page"><h1>Merci, votre demande est envoyée</h1>
<p class="chapeau">Je vous rappelle dès que possible. Pour une demande urgente, appelez-moi au <a href="{TEL_LIEN}">{TEL}</a>.</p>
{"" if WEB3FORMS_CLE else '<p class="note"><span class="a-completer">[Version de test : en réalité, rien n\'a été envoyé.]</span></p>'}
<p><a class="bouton secondaire" href="index.html">Revenir à l'accueil</a></p></div>''')

# ---------------------------------------------------------------- 7. Mentions légales
page("mentions-legales.html", "Mentions légales et données personnelles – AUB'Brico",
"Mentions légales du site AUB'Brico Multiservices : éditeur, hébergeur, protection de vos données personnelles et cookies.",
f'''<div class="wrap titre-page"><p class="fil"><a href="index.html">Accueil</a> › Mentions légales</p><h1>Mentions légales et données personnelles</h1></div>
<div class="wrap texte-long">
<h2>Éditeur du site</h2>
<p>AUB'Brico Multiservices, SARL unipersonnelle au capital de 2 000 €<br>3, chemin d'Herbigny, 10800 Saint-Léger-près-Troyes<br>
RCS Troyes 903 068 401 · SIRET 903 068 401 00012 · Code APE 8130Z<br>
N° TVA intracommunautaire : FR65903068401<br>
Prestations de jardinage en Services à la personne réalisées avec la coopérative PASAP (pasap.fr · 03 26 66 76 76 · contact@pasap.fr)<br>
Assurance responsabilité civile professionnelle : MMA<br>
Téléphone : {TEL} · E-mail : {EMAIL}<br>Directeur de la publication : Philippe Noble</p>
<h2>Hébergeur</h2>
<p>GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis · github.com</p>
<h2>Propriété du contenu</h2>
<p>Les textes et photos de ce site appartiennent à AUB'Brico Multiservices, sauf mention contraire. Toute reproduction sans accord est interdite.</p>
<h2 id="donnees">Données personnelles</h2>
<p>Le formulaire de contact recueille votre nom, votre téléphone, votre e-mail et votre message. Ils servent uniquement à répondre à votre demande et à établir un devis. Ils sont conservés 3 ans après notre dernier échange, puis supprimés.</p>
<p>Ils ne sont ni vendus ni transmis à des tiers, sauf au service technique qui achemine le formulaire.</p>
<p>Vous pouvez demander à consulter, corriger ou supprimer vos données en écrivant à {EMAIL} ou par courrier à l'adresse ci-dessus. Vous pouvez aussi saisir la CNIL (<a href="https://www.cnil.fr">cnil.fr</a>).</p>
<h2>Cookies</h2>
<p>Ce site ne dépose aucun cookie : ni publicité, ni mesure d'audience qui vous suit. Les polices de caractères sont hébergées avec le site, sans appel à un service extérieur.</p>
<p>Pour savoir combien de personnes consultent le site et quelles pages, j'utilise GoatCounter, un compteur de visites sans cookie, qui ne garde ni votre adresse IP ni rien qui permette de vous reconnaître.</p>
<p class="legende">Mise à jour : décembre 2026</p>
</div>''')

# ---------------------------------------------------------------- Anciennes adresses
# Pages de renvoi pour les anciennes adresses en .html (fonctionnent sans JavaScript)
for ancien, cible in [("mentions-legales-01.html", "mentions-legales.html"),
                      ("a-propos-de-vos-donnees-personnelles....html", "mentions-legales.html#donnees")]:
    with open(os.path.join(SITE, ancien), "w", encoding="utf-8") as f:
        f.write(f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Page déplacée</title>
<meta name="robots" content="noindex"><link rel="canonical" href="https://www.aub-brico-multiservices.fr/{cible.split('#')[0]}">
<meta http-equiv="refresh" content="0; url={cible}"></head>
<body><p>Cette page a déménagé : <a href="{cible}">continuer vers la nouvelle page</a>.</p></body></html>
''')

# Page 404 : GitHub Pages l'affiche pour toute adresse inconnue (ex. /temoignages.php, anciens PDF).
# Elle renvoie automatiquement les anciennes adresses vers la bonne page.
page("404.html", "Page introuvable – AUB'Brico Multiservices", "Cette page n'existe pas ou a déménagé.",
f'''<div class="wrap titre-page"><h1>Cette page n'existe pas ou a déménagé</h1>
<p class="chapeau" id="renvoi-message">Le site a été refait : certaines anciennes adresses ont changé.</p>
<ul class="services" style="max-width:30em">
  <li><a href="/index.html">Accueil</a></li><li><a href="/exterieurs.html">Jardin et extérieurs</a></li>
  <li><a href="/interieurs.html">Petit bricolage</a></li><li><a href="/realisations.html">Réalisations</a></li>
  <li><a href="/index.html#avis">Avis des clients</a></li><li><a href="/contact.html">Contact</a></li>
</ul>
<p>Ou appelez-moi au <a href="{TEL_LIEN}">{TEL}</a>.</p></div>
<script>
(function(){{
  var RENVOIS={{"/temoignages.php":"/index.html#avis","/temoignages.html":"/index.html#avis",
    "/mentions-legales-01.html":"/mentions-legales.html","/a-propos-de-vos-donnees-personnelles....html":"/mentions-legales.html#donnees",
    "/files/brochure_generique_10032015.pdf":"/credit-impot.html","/files/service-a-la-personne-01.pdf":"/credit-impot.html"}};
  var chemin=decodeURIComponent(location.pathname).toLowerCase(), cible=RENVOIS[chemin];
  if(cible){{document.getElementById('renvoi-message').textContent='Cette page a déménagé, je vous emmène vers la nouvelle…';location.replace(cible)}}
}})();
</script>''', racine="/")

page("conseils.html", "Conseils de saison pour jardin et maison – AUB'Brico",
"Les conseils de Philippe Noble, artisan autour de Troyes : quoi faire au jardin et à la maison selon la saison.",
f'''<div class="wrap titre-page">
  <p class="fil"><a href="index.html">Accueil</a> › Conseils</p>
  <h1>Les conseils de saison</h1>
  <p class="chapeau">Chaque mois, un geste simple pour votre jardin ou votre maison. Si vous préférez que je m'en occupe, appelez-moi.</p>
  <p class="fil">Aller à : <a href="#mois-12">Hiver</a> · <a href="#mois-3">Printemps</a> · <a href="#mois-6">Été</a> · <a href="#mois-9">Automne</a></p>
</div>
<section class="wrap" style="padding-top:20px">
  {conseils_page()}
  <p class="note"></p>
</section>
{appel()}
''')


# ---------------------------------------------------------------- Crédit d'impôt (page détaillée) — jardin seulement (Philippe, 01/12)
page("credit-impot.html", "Crédit d'impôt 50 % jardin à Troyes – AUB'Brico",
"Entretien de jardin à domicile : 50 % de crédit d'impôt et avance immédiate avec la coopérative PASAP. Qui y a droit, plafonds, démarches expliqués simplement.",
f"""<div class="wrap titre-page">
  <p class="fil"><a href="index.html">Accueil</a> › Crédit d'impôt</p>
  <h1>50 % de crédit d'impôt sur l'entretien de votre jardin</h1>
  <p class="chapeau">Pour le jardin, je travaille en Services à la personne avec la coopérative PASAP. L'État vous rembourse la moitié de ce que vous payez. Avec l'avance immédiate, vous ne payez même que la moitié tout de suite.</p>
  <p>{LOGOS.replace("{r}", "")}</p>
</div>
<section class="wrap texte-long" style="padding-top:20px">
  <h2>Qui y a droit ?</h2>
  <p>Tous les foyers, <b>que vous payiez des impôts ou non</b>. C'est un crédit d'impôt : si vous n'êtes pas imposable, la somme vous est versée.</p>
  <p>Le travail doit être fait dans le jardin de votre domicile (résidence principale ou secondaire).</p>

  <h2>Pour quels travaux ?</h2>
  <p>L'entretien courant de votre jardin : tonte, taille des haies et des arbustes, débroussaillage, désherbage, entretien des massifs, ramassage des feuilles.</p>
  <p class="note">Le devis, fait avant chaque intervention, vous indique toujours si la prestation y ouvre droit.</p>

  <h2>Jusqu'à combien ?</h2>
  <p>Chaque année et pour chaque foyer, les dépenses de petit jardinage prises en compte sont plafonnées à <b>5 000 €</b>, soit jusqu'à <b>2 500 € remboursés</b>.</p>
</section>
<section class="wrap" style="padding-top:0">
  <div class="credit">{CALCULETTE}</div>
</section>
<section class="wrap texte-long" style="padding-top:0">
  <h2>Le plus simple : l'avance immédiate</h2>
  <p>Vous ne payez que <b>50 %</b> de la facture, l'URSSAF règle le reste. Plus besoin d'attendre le remboursement des impôts l'année suivante.</p>
  <ol class="etapes">
    <li><b>Je vous fais un devis.</b> Il porte en haut un code d'accès personnel.</li>
    <li><b>Vous vous inscrivez une seule fois</b> sur <a href="https://www.pasap.fr">pasap.fr</a> (« Profiter de l'avance immédiate ») avec ce code, votre état civil et votre RIB. Je peux vous aider.</li>
    <li><b>L'URSSAF vous envoie un e-mail</b> : cliquez sur le lien pour activer votre compte (pensez à regarder dans les indésirables).</li>
    <li><b>Après chaque facture</b> (une par mois), l'URSSAF vous prévient par e-mail, puis prélève seulement la moitié sur votre compte.</li>
  </ol>
  <p class="note">Exemple : pour une facture de 300 €, vous payez 150 €. Vous avez déjà un compte avance immédiate ? Il suffit d'y ajouter la coopérative, de la même façon.</p>

  <h2>Sans l'avance immédiate</h2>
  <p>Vous réglez toute la facture à la coopérative (CESU acceptés, frais CESU facturés). Vous recevez une attestation fiscale, envoyée par la coopérative, et vous déclarez la somme avec vos revenus : l'État vous rembourse la moitié l'année suivante.</p>
  <p class="legende" style="margin-top:20px">Pour aller plus loin : <a href="https://www.pasap.fr">pasap.fr</a>, <a href="https://www.impots.gouv.fr">impots.gouv.fr</a> et <a href="https://www.servicesalapersonne.gouv.fr">servicesalapersonne.gouv.fr</a>. Ces informations sont données à titre indicatif ; seule l'administration fiscale fait foi.</p>
</section>
{appel()}
""")

# ---------------------------------------------------------------- Zone d'intervention
# (liste déplacée plus haut, avant la carte d'identité Google)
page("zone-intervention.html", "Communes desservies autour de Troyes – AUB'Brico",
"Philippe Noble intervient à Troyes et dans un rayon de 50 km pour l'entretien de jardin et les travaux intérieurs.",
f"""<div class="wrap titre-page">
  <p class="fil"><a href="index.html">Accueil</a> › Zone d'intervention</p>
  <h1>Où est-ce que j'interviens ?</h1>
  <p class="chapeau">Je suis installé à Saint-Léger-près-Troyes. Je me déplace à Troyes et dans toutes les communes <b>dans un rayon de 50 km</b>.</p>
</div>
<section class="wrap" style="padding-top:20px">
  <div class="colonnes">
    <div class="bloc">
      <h2 style="font-size:clamp(24px,2.6vw,30px)">Par exemple, près de chez moi</h2>
      <ul class="communes">{"".join(f"<li>{v}</li>" for v in COMMUNES)}</ul>
      <p class="note">Et toutes les autres communes à moins de 50 km de Troyes.</p>
    </div>
    <div>
      <p>Vous n'êtes pas sûr d'être dans la zone ? <b>Appelez-moi</b>, on regarde ensemble.</p>
      <p><a href="https://www.openstreetmap.org/search?query=Saint-L%C3%A9ger-pr%C3%A8s-Troyes">Voir Saint-Léger-près-Troyes sur la carte</a></p>
      <p class="legende">Le déplacement est indiqué dans le devis.</p>
    </div>
  </div>
</section>
{appel()}
""")

# ---------------------------------------------------------------- Professionnels (validée par Philippe le 03/12/2026)
page("professionnels.html", "Petits travaux pour professionnels à Troyes – AUB'Brico",
"SCI, bailleurs, hôtels, restaurants, commerces : petits travaux intérieurs et entretien des extérieurs autour de Troyes. Un seul interlocuteur, devis gratuit.",
f"""<div class="wrap titre-page">
  <p class="fil"><a href="index.html">Accueil</a> › Professionnels</p>
  <h1>Vous êtes un professionnel ?</h1>
  <p class="chapeau">SCI, propriétaires bailleurs, agences, hôtels, restaurants, commerces : vous cherchez quelqu'un de fiable pour les petits travaux et l'entretien ? Un seul numéro, je m'en occupe.</p>
</div>
<section class="wrap" style="padding-top:20px">
  <div class="colonnes">
    <div class="bloc">
      <h2 style="font-size:clamp(24px,2.6vw,30px)">Ce que je fais pour vous</h2>
      <ul class="services">
        <li>Remise en état entre deux locations : petites réparations, peinture, joints, sols.</li>
        <li>Petits travaux intérieurs : montage, pose d'étagères et de luminaires, petites réparations.</li>
        <li>Entretien des extérieurs : pelouses, haies, allées, abords.</li>
        <li>Interventions ponctuelles, en urgence ou en passages réguliers.</li>
      </ul>
    </div>
    <div class="bloc">
      <h2 style="font-size:clamp(24px,2.6vw,30px)">Pourquoi travailler avec moi</h2>
      <ul class="services">
        <li>Un seul interlocuteur, qui rappelle sous 24 h.</li>
        <li>Devis gratuit, facture avec TVA.</li>
        <li>Assurance responsabilité civile professionnelle.</li>
        <li>Ce qui n'est pas mon métier, je le confie à des professionnels de confiance.</li>
      </ul>
    </div>
  </div>
  <p class="note"><b>Bon à savoir :</b> les travaux pour les professionnels ne relèvent pas des services à la personne, il n'y a donc pas de crédit d'impôt.</p>
</section>
{appel()}
""")

# ---------------------------------------------------------------- Questions fréquentes
FAQ = [
  ("Le devis est-il gratuit ?", "Oui. Je viens voir sur place, gratuitement et sans engagement, puis je vous remets un devis écrit."),
  ("Dans combien de temps pouvez-vous venir ?", "Je vous rappelle sous 24 heures. Ensuite, je juge l'urgence avec vous : si une personne ne peut plus tondre, par exemple, je lui trouve un créneau rapidement, puis je l'intègre à mes passages réguliers."),
  ("Ai-je droit au crédit d'impôt ?", 'Oui pour l\'entretien de votre jardin, que je fais en Services à la personne avec la coopérative PASAP : 50 % de ce que vous payez vous est remboursé, même si vous n\'êtes pas imposable. Avec l\'avance immédiate, vous ne payez que la moitié tout de suite. <a href="credit-impot.html">Tout est expliqué ici</a>.'),
  ("Que faites-vous des déchets verts ?", "Je les emporte avec mon véhicule. L'évacuation est facturée à part, et indiquée sur le devis."),
  ("Dois-je être présent pendant l'intervention ?", "Pas forcément, ni pour le jardin ni pour l'intérieur : on se met d'accord ensemble. Beaucoup de mes clients me confient leurs clés ou leur bip de portail, et j'interviens pendant leur absence, même pendant leurs vacances. La confiance se construit avec le temps : au début, on fait comme vous préférez."),
  ("Apportez-vous le matériel ?", "Oui, je viens avec mon propre matériel, y compris un tracteur-tondeuse pour les grands terrains."),
  ("Comment puis-je payer ?", 'Pour le jardin, vous recevez une facture par mois de la coopérative PASAP, à qui vous réglez. Les CESU sont acceptés (frais CESU facturés). Avec l\'avance immédiate, vous ne payez que 50 %. Pour les travaux intérieurs : chèque, espèces ou virement (pas de carte bancaire).'),
  ("Êtes-vous assuré ?", "Oui, j'ai une assurance responsabilité civile professionnelle chez MMA."),
  ("Intervenez-vous dans ma commune ?", 'Je me déplace à Troyes et dans un rayon de 50 km. <a href="zone-intervention.html">Voir la zone</a>.'),
  ("Faites-vous aussi de plus gros travaux ?", "Oui, sur devis : pose de clôture, d'abri ou de terrasse, peinture, sols."),
  ("Faites-vous les installations électriques ou de plomberie ?", "Je fais les petites réparations et le branchement d'un luminaire, mais pas d'installation neuve d'électricité ou de plomberie : pour ça, je vous mets en relation avec un professionnel de confiance."),
  ("Utilisez-vous des produits chimiques au jardin ?", "Non. Le désherbage se fait à la main ou de façon thermique, sans produits."),
]
import json as _json, re as _re
FAQ_JSON = _json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": _re.sub(r"<[^>]+>", "", a)}}
    for q, a in FAQ if "a-completer" not in a]}, ensure_ascii=False)
page("questions-frequentes.html", "Questions fréquentes : devis, crédit d'impôt – AUB'Brico",
"Devis gratuit, délais, déchets verts, paiement, crédit d'impôt : les réponses de Philippe Noble aux questions qu'on lui pose le plus souvent.",
f"""<div class="wrap titre-page">
  <p class="fil"><a href="index.html">Accueil</a> › Questions fréquentes</p>
  <h1>Questions fréquentes</h1>
  <p class="chapeau">Les questions qu'on me pose le plus souvent. Touchez une question pour lire la réponse.</p>
</div>
<section class="wrap texte-long" style="padding-top:20px">
  <div class="faq">{"".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)}</div>
  <p style="margin-top:24px">Vous ne trouvez pas votre réponse ? Appelez-moi au <a href="{TEL_LIEN}">{TEL}</a>.</p>
</section>
""", extra_tete=f'<script type="application/ld+json">{FAQ_JSON}</script>\n')

if MISE_EN_LIGNE:
    open(os.path.join(SITE, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: https://{DOMAINE}/sitemap.xml\n")
    open(os.path.join(SITE, "CNAME"), "w").write(DOMAINE + "\n")
    if not WEB3FORMS_CLE: print("ATTENTION : WEB3FORMS_CLE est vide, le formulaire n'envoie rien.")
print("Pages fabriquées dans", SITE, "(mise en ligne)" if MISE_EN_LIGNE else "(version de test)")
