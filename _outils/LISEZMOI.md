# Site de test AUB'Brico Multiservices — version du 30/11/2026

Statut : **À valider par Philippe** (séance du jeudi 03/12/2026). Rien n'est en ligne.
Les décisions vivent dans la Bible (fiches 7, 8, 9, 12, 14, 15) ; ce dossier est la construction.

## Ouvrir le site
Ouvrir `index.html` dans un navigateur (marche hors ligne). Le bandeau noir en haut permet,
pour la démonstration, de changer de style (Les saisons / Sobre et moderne) et de saison.

## Comment c'est rangé
| Fichier | Rôle |
|---|---|
| `index.html`, `exterieurs.html`, `interieurs.html`, `qui-suis-je.html`, `realisations.html`, `contact.html`, `mentions-legales.html` | Les 7 pages (mêmes adresses que l'ancien site quand c'est possible) |
| `credit-impot.html`, `zone-intervention.html`, `questions-frequentes.html` | Pages ajoutées le 30/11 (reliées depuis le pied de page et les pages, pas dans le menu). Communes : `COMMUNES`, questions : `FAQ` dans `_outils/construire.py` |
| `assets/philippe-noble.vcf` | Carte de contact « Enregistrer mon numéro » (page Contact) |
| `assets/img/partage.jpg` | Image affichée quand on partage le lien du site |
| `conseils.html` | Conseils de saison (4 exemples ; à terme un par mois). Les textes sont dans `CONSEILS` de `_outils/construire.py` |
| `merci.html` | Page affichée après l'envoi du formulaire |
| `404.html` | Page « introuvable » : renvoie toute seule /temoignages.php et les anciens PDF vers la bonne page |
| `mentions-legales-01.html`, `a-propos-de-vos-donnees-personnelles....html` | Anciennes adresses : renvoi automatique, même sans JavaScript |
| `assets/css/base.css` | Structure commune (colonnes, tailles, menu, formulaire). Ne dépend pas du style. |
| `assets/css/theme-saisons.css` | **Tout le style « Les saisons »** (maquette 4) : couleurs, polices, symbole de saison |
| `assets/css/theme-moderne.css` | Ébauche du style « Sobre et moderne » (maquette 2), pour montrer le changement |
| `assets/js/site.js` | Petits plus (saison selon le mois, curseur avant/après, menu). Le site marche sans. |
| `assets/img/saisons/` | Les 4 symboles : flocon, bourgeon, fleur ouverte, feuille morte |
| `assets/polices/` | Polices hébergées avec le site (pas d'appel à Google : rien à déclarer côté cookies) |
| `robots.txt`, `sitemap.xml` | Fermé aux moteurs de recherche tant que c'est un test (voir commentaire dans robots.txt) |
| `_outils/construire.py` | Fabrique les pages : en-tête, menu et pied de page écrits une seule fois |

## Changer de style
Dans chaque page, une seule ligne : `<link rel="stylesheet" id="theme" href="assets/css/theme-saisons.css">`.
Pour un nouveau style (ex. maquette 2 + éléments de la 6), on écrit un nouveau `theme-xxx.css`
et on change cette ligne (dans `_outils/construire.py`, puis on refabrique).

## Ce qu'on change souvent (dans `_outils/construire.py`)
- `DISPO` : la phrase « Je prends de nouveaux chantiers à partir du… » (accueil et Contact).
- `CONSEILS` : le conseil du mois (titre, texte, photo).
- `AVIS_GOOGLE` : le lien « Laisser un avis » de la fiche Google de Philippe.
- `WHATSAPP` / `SMS` : liens « Envoyez-moi une photo ».
- Plafonds de la calculette du crédit d'impôt : dans `assets/js/site.js` (`PLAFOND`) et la phrase sous la calculette.

## Refabriquer les pages après une modification de texte
`python3 _outils/construire.py .` depuis ce dossier (il faut Python et Pillow).

## À faire avant la mise en ligne
- Remplacer tous les passages surlignés en jaune `[…]` (réponses de Philippe).
- Formulaire : brancher le service choisi (T13) dans `contact.html` (attribut `action`) ; la case anti-spam est déjà là.
- Retirer le bandeau de test, la balise `noindex`, ouvrir `robots.txt`.
- 🚨 Photo terrasse marbreline (nom Facebook) et logos CAPEB / CMA : non utilisés tant que le droit n'est pas confirmé.

## Mise à jour du 1er décembre 2026
Réponses de Philippe intégrées : crédit d'impôt pour le jardin seulement (coopérative PASAP, avance immédiate), seul e-mail affiché philippenoble68@gmail.com, logo d'origine (emblème), logos Services à la personne et Artisan, 50 km autour de Troyes, 8 h-19 h, rappel sous 24 h, MMA, TVA, CESU, déchets verts facturés, avis clients sur l'accueil (au lieu du lien avis Google).
