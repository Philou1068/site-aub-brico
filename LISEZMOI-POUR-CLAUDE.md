# À lire avant de modifier le site

Ce site appartient à Philippe Noble (AUB'Brico Multiservices). Les règles complètes de son Claude sont dans son projet Claude ; voici l'essentiel pour toucher aux fichiers.

## Comment le site est rangé
- Une page = un fichier `.html` à la racine (`index.html` = accueil, `exterieurs.html` = Jardin, `interieurs.html` = Bricolage, `realisations.html`, `qui-suis-je.html`, `contact.html`, `professionnels.html`, `conseils.html`, `credit-impot.html`, `zone-intervention.html`, `questions-frequentes.html`, `mentions-legales.html`, `merci.html`, `404.html`).
- Photos : `assets/img/` (format .webp, 1200 px de large au plus).
- Style : `assets/css/base.css` (structure) et `assets/css/theme-saisons.css` (couleurs). Ne pas les changer sans l'accord de Philippe.
- La saison et le conseil du mois s'affichent tout seuls selon la date (`assets/js/site.js`) : rien à faire chaque mois.

## Règle n° 1 : une info commune, c'est TOUTES les pages
Le menu, l'en-tête (téléphone, boutons) et le pied de page sont recopiés dans chaque page.
Si on change le téléphone, les horaires, l'e-mail, le menu ou le pied de page :
1. changer **chaque** fichier `.html` (y compris `merci.html` et `404.html`) ;
2. vérifier aussi `assets/philippe-noble.vcf` et la « carte d'identité Google » (bloc `application/ld+json` en haut de `index.html`) ;
3. chercher l'ancienne valeur dans tous les fichiers : il ne doit plus en rester une seule avant de dire « c'est fait » ;
4. rappeler à Philippe de changer la même info sur sa fiche Google et sur PagesJaunes.

## Ne jamais toucher
`CNAME`, `.nojekyll`, `robots.txt`, le formulaire (clé Web3Forms dans `contact.html`), le compteur GoatCounter, les mentions légales, les réglages du dépôt.

## Après chaque changement
Ajouter une ligne en haut de `CARNET-DES-CHANGEMENTS.md` (date, ce qui a changé, pourquoi). Pour annuler un changement : GitHub garde chaque version (historique des commits).
