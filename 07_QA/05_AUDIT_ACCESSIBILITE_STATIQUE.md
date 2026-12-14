# Audit statique d'accessibilité et de qualité HTML — 127 pages

Rapport généré par `python3 tools/audit_accessibilite.py` (lecture seule).
**Ne remplace pas un audit RGAA ni le test navigateur T10** : il couvre uniquement ce qui est vérifiable sans navigateur.

## 1. Synthèse
- Pages analysées : 127
- Liens d'évitement : 127 (1 par page)
- Images : 394 dont 40 décoratives (`alt=""`)
- Liens : 19548 | boutons : 769 | tableaux : 14

## 2. Résultat par contrôle
Les contrôles `title_longueur` et `description_longueur` sont **indicatifs** (repère SEO) et ne constituent pas une non-conformité d'accessibilité.

| Code | Contrôle | Occurrences |
|---|---|---|
| lang | Attribut `lang="fr"` absent | 0 |
| viewport | Meta viewport sans `width=device-width` | 0 |
| title | Balise `<title>` absente ou vide | 0 |
| title_longueur | `<title>` hors de 15–65 caractères (indicatif) | 63 |
| title_duplique | `<title>` dupliqué | 0 |
| meta_description | Meta description absente ou vide | 0 |
| description_longueur | Meta description hors de 50–180 caractères (indicatif) | 0 |
| description_dupliquee | Meta description dupliquée | 0 |
| skip_link | Lien d'évitement absent ou multiple | 0 |
| cible_contenu | Cible `id="contenu"` absente | 0 |
| landmark_header | Point de repère `<header>` absent | 0 |
| landmark_nav | Point de repère `<nav>` absent | 0 |
| landmark_main | Point de repère `<main>` absent | 0 |
| landmark_footer | Point de repère `<footer>` absent | 0 |
| nav_sans_nom | `<nav>` sans nom accessible (aria-label/aria-labelledby) | 0 |
| h1 | Nombre de `<h1>` différent de 1 | 0 |
| saut_niveau_titre | Saut de niveau de titre | 0 |
| img_sans_alt | Image sans attribut `alt` | 0 |
| img_sans_dimensions | Image sans `width`/`height` | 0 |
| img_introuvable | Image introuvable | 0 |
| lien_sans_nom | Lien sans nom accessible | 0 |
| bouton_sans_type | Bouton sans attribut `type` | 0 |
| bouton_sans_nom | Bouton sans nom accessible | 0 |
| id_duplique | Id dupliqué dans la page | 0 |
| aria_reference_externe | `aria-controls` pointant hors de la page (élément injecté par script) | 0 |
| aria_reference_absente | Référence ARIA vers un id inexistant | 0 |
| tableau_sans_th | Tableau sans en-tête `<th>` | 0 |
| aria_hidden_focusable | Élément focusable avec `aria-hidden="true"` | 0 |

## 3. Détail des occurrences
### title_longueur — `<title>` hors de 15–65 caractères (indicatif) (63)
- agence-communication.html (68 car.)
- assurance-apres-resiliation.html (73 car.)
- assurance-multi-etablissements.html (72 car.)
- assurances-obligatoires.html (82 car.)
- assurances.html (78 car.)
- attestations-contrats.html (70 car.)
- besoins.html (86 car.)
- boulangerie.html (76 car.)
- btp.html (77 car.)
- bureaux.html (71 car.)
- changer-assurance-professionnelle.html (84 car.)
- coiffure-esthetique.html (75 car.)
- commerce-alimentaire.html (79 car.)
- commerces.html (80 car.)
- confidentialite.html (69 car.)
- construction.html (79 car.)
- consultant.html (77 car.)
- contact.html (71 car.)
- creation-entreprise.html (76 car.)
- decennale.html (78 car.)
- diagnostic-assurances.html (68 car.)
- dommages-ouvrage.html (73 car.)
- e-commerce.html (73 car.)
- electricien.html (79 car.)
- entrepot.html (71 car.)
- eti-grandes-entreprises.html (77 car.)
- faq.html (69 car.)
- flotte-automobile.html (73 car.)
- fonctionnement.html (68 car.)
- formation.html (86 car.)
- freelance-informatique.html (74 car.)
- garages-automobile.html (67 car.)
- gestion-patrimoine-dirigeants.html (80 car.)
- hotel.html (69 car.)
- hotellerie-restauration.html (81 car.)
- industrie.html (82 car.)
- local-commercial.html (76 car.)
- macon.html (74 car.)
- marchandises-transportees.html (71 car.)
- materiel-marchandises.html (73 car.)
- … et 23 autre(s)

## 4. Points hors portée statique (à tester en navigateur — T10)
- Contraste des couleurs, visibilité du focus, ordre de tabulation réel.
- Annonces des lecteurs d'écran et pertinence des alternatives textuelles.
- Mouvement réduit (`prefers-reduced-motion`) : règle CSS présente dans `style.css`/`pages.css`, à confirmer au rendu.
- Comportement des menus (mega-menu, mobile) et du dialogue de cookies (injecté par `script.js`).
- Formulaires injectés par `script.js` (aucun `<form>` dans le HTML statique) : libellés et messages d'erreur à vérifier dans le navigateur.

