# Analyse de couverture de `assets/layout.css` par `index.html`

Rapport généré par `python3 tools/analyze_css_coverage.py` (stdlib uniquement).
**Aucune modification n'est appliquée à `site-assurances_02/`** : le fichier produit
`03_DESIGN/proposition_layout-lite.css` est un **candidat à valider visuellement en navigateur**
avant toute bascule de `index.html`.

## 1. Méthode
- Découpage de `layout.css` en règles feuilles, chaîne `@media` conservée (1456 blocs `@media` dans l'original).
- Un sélecteur est retenu si **toutes ses classes et tous ses ids** figurent dans l'ensemble utilisé par `index.html` (attributs `class`/`id`) ou ajouté dynamiquement par `script.js` (`classList.add/toggle`, gabarits `class="…"`).
- Les règles sans classe ni id (`html`, `body`, `a`, `:root`, `@font-face`, `@keyframes`) sont conservées par prudence.
- Tous les blocs `@keyframes` du fichier d'origine sont conservés par prudence (un état `:hover` ou une classe ajoutée par une autre feuille peut les référencer).
- Limite : l'analyse ne simule pas le rendu CSS (héritage, spécificité, états `:hover`/`:focus`), d'où l'obligation d'une comparaison visuelle avant bascule.

## 2. Chiffres
- Classes utilisées par `index.html` + `script.js` : **342**
- Classes distinctes présentes dans `layout.css` : **3955** (approximation par balayage des sélecteurs de premier niveau)
- Règles feuilles dans `layout.css` : **9402** (dont 1 directives sans bloc)
- Règles feuilles retenues dans le candidat : **589** (6.3%)
- Taille `layout.css` : **1,142,689 octets** (gzip 137,322)
- Taille du candidat : **118,837 octets** (gzip 17,433)
- Gain potentiel : **89.6%**

## 3. Conditions de bascule (à faire par un humain)
1. Ouvrir `index.html` avec `layout.css` et prendre des captures de référence (desktop 1440 px, tablette 768 px, mobile 375 px).
2. Copier `03_DESIGN/proposition_layout-lite.css` en `site-assurances_02/assets/layout-lite.css` et basculer le `<link>` de `index.html`.
3. Comparer les captures ; toute différence (mise en page du carrousel d'accueil, blocs `aem-Grid`, `c-stage`, `c-carousel`, `c-teaser`) doit être corrigée avant de retirer `layout.css`.
4. Vérifier en console qu'aucune règle des 3 feuilles `style.css`/`pages.css`/`compare.css` n'entre en conflit d'ordre (le candidat doit rester chargé avant elles).
5. Mesurer le gain réel avec l'onglet « Performance » du navigateur. En cas de doute, conserver `layout.css` (aucune régression visible).

## 4. Règles non retenues — échantillon (les plus volumineuses)

| Poids (car.) | Contexte @media | Sélecteur (extrait) |
|---|---|---|
| 528 | — | `.c-button,.c-button.c-button--force-hover,.c-button.c-button--force-pressed` |
| 500 | — | `.c-header--new__adaptation .c-header-metabar__find-agent.c-header-metabar__find-agent--wit` |
| 467 | — | `.c-in-page-navigation__list-items .swiper-container:before` |
| 466 | — | `.c-in-page-navigation__list-items .swiper-container:after` |
| 401 | — | `.c-header--new__adaptation .c-header-metabar__user.c-header-metabar__user--with-primary-bu` |
| 401 | — | `.c-header--new__adaptation .c-header-metabar__find-agent.c-header-metabar__find-agent--wit` |
| 352 | — | `.c-filter-dropdown__menu` |
| 349 | — | `.c-tagfilter-dropdown__menu` |
| 336 | — | `.c-tooltip__item` |
| 322 | — | `.c-header-dropdown__menu` |
| 317 | — | `.swiper-lazy-preloader` |
| 313 | — | `.swiper-button-next,.swiper-button-prev` |
| 313 | — | `.c-select__label` |
| 300 | — | `.c-popup__dialog` |
| 296 | — | `.c-taglist__item` |
| 288 | ('@media(min-width:704px) ',) | `.c-navigation--three-level .c-navigation__menu-item .c-navigation__submenus-wrapper` |
| 276 | — | `.c-multiselect-dropdown__menu` |
| 275 | — | `.c-progress-bar.c-progress-bar--substeps .c-progress-bar__item:before` |
| 272 | ('@media(max-width:703px) ',) | `.c-searchbar__link--mobile` |
| 269 | — | `.c-sticky-sidebar__infobox` |
| 265 | — | `.c-video__disclaimer-modal` |
| 262 | ('@media(min-width:704px) ',) | `.c-sticky-sidebar__item:after,.c-sticky-sidebar__item:before` |
| 262 | — | `.azcom-sticky-sidebar__item:after,.azcom-sticky-sidebar__item:before` |
| 253 | — | `button.c-header-dropdown__toggle` |
| 252 | — | `.azcom-sticky-sidebar__button` |

## 5. Points de vigilance
- Ce candidat est **conservateur sur les classes** : il ne supprime aucune déclaration retenue et garde l'ordre d'origine à l'intérieur de chaque bloc `@media`. Les `@keyframes` sont tous conservés.
- Le tri porte sur le **nouveau** `layout.css` (1,14 Mo). Toute bascule sans validation visuelle reste déconseillée : une règle non retenue peut décrire un état rare (menu, modale, carrousel).
- Les sélecteurs d'attributs (`[hidden]`, `[aria-expanded="true"]`…) sont conservés dès lors que la classe du sélecteur est utilisée ; les sélecteurs ne portant que sur un attribut sans classe sont conservés par la règle « sans classe ni id ».
- `style.css`, `pages.css` et `compare.css` ne sont pas concernés par cette analyse et restent inchangés.
- Tant que la bascule n'est pas validée, `layout.css` reste le seul fichier servi par `index.html`.
