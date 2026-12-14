# DIRECTION ARTISTIQUE ET DESIGN SYSTEM — état constaté et proposition (Phase 3, préparatoire)

## 1. Identité existante constatée
### Couleurs (tokens observés dans `compare.css`, `style.css`, `pages.css`)
| Token | Valeur | Usage |
|---|---|---|
| `--cp-ink` | `#152b45` | Texte foncé / en-têtes |
| `--cp-blue` | `#1474b8` | Accent principal, survols, focus |
| `--cp-blue-dark` | `#0e568c` | Liens |
| `--cp-yellow` | `#ffd735` (et `#ffda25` dans `style.css`) | CTA, soulignements |
| `--cp-line` | `#dfe5eb` | Bordures |
| `--cp-muted` | `#526174` | Texte secondaire |
| `--cp-bg` | `#f3f7fa` | Fond clair |
| `--primary-color` | `#242424` | Texte par défaut |
| `#f7f7f4` | — | Fonds de sections / cartes |

Incohérence mineure à harmoniser : deux jaunes (`#ffda25` et `#ffd735`), deux bleus de focus (`#b99900` et `#1474b8`).

### Typographie
- Police **Manrope** (variable, `assets/fonts/Manrope.ttf`, licence OFL fournie), chargée par `@font-face` dans `style.css` avec `font-display: swap` ; fallback Arial / sans-serif.
- Poids utilisés : 400 à 850 ; titres en 750, letter-spacing négatif (-0,02 à -0,04 em).
- Tailles : H1 `clamp(36px, 4.5vw, 56px)` sur pages thématiques, `clamp(38px, 5vw, 64px)` sur l’accueil ; H2 `clamp(28px, 3vw, 38px)` ; corps ~15 à 17 px, interlignage 1,7–1,8.

### Composants existants
- En-tête collant avec logo texte/image, barre d’audience, bouton CTA jaune, bouton menu mobile, méga-menu à panneaux.
- Fil d’Ariane, héros avec image de fond + dégradé sombre + titre/blanc + CTA, cartes de teaser (`c-teaser`), grilles `jump-grid`, sections `detail-section`, FAQ `<details>`, tableaux `topic-table`, blocs de renvoi `topic-related`, disclaimer, pied de page sombre `brand-footer`, bannière cookies injectée, CTA collant mobile.
- Formulaire : carte blanche sur deux étapes, barre de progression, champs avec labels, bloc consentement, widget SMS.
- 5 images d’illustration (expertise, confiance, innovation) en 600×600 ; photos en 1200×800 ou 1600×800.

### Points de vigilance design
- `index.html` charge `assets/layout.css` (1,14 Mo, CSS d’archive avec commentaire Wayback) + 3 feuilles ; les 42 autres pages ne chargent que les 3 feuilles légères. Poids d’accueil élevé.
- Aucune dimension d’image déclarée (`width`/`height`) → CLS.
- Bouton CTA jaune `#ffda25` sur texte `#171717` : contraste très élevé (OK) ; `#526174` sur `#f3f7fa` : à vérifier (ratio proche de 4,5:1).
- 44 styles en ligne sur `index.html` (héritage de l’archive) — à nettoyer progressivement sans casser.
- Pas de page légale ni de pied de page unifié avec ces liens.

## 2. Proposition (à valider en Phase 3)
- Conserver l’identité bleu marine / jaune / Manrope (déjà cohérente avec ComparateurPro) et unifier les tokens dans un fichier `tokens.css` (une seule valeur de jaune, un seul bleu de focus).
- Définir explicitement : échelle d’espacement (4/8 px), rayons (4–10 px), ombres (2 niveaux), et états focus visibles.
- Documenter les 8 composants du cahier des charges : header, méga-menu, breadcrumbs, hero, cartes produits, cartes métiers, blocs de réassurance, FAQ, CTA, formulaire, footer — en s’appuyant sur les classes existantes.
- Wireframes et maquettes haute fidélité à produire après validation de l’architecture (Phase 3) ; captures desktop/mobile après intégration (Phase 5/9).
- Accessibilité : contraste ≥ 4,5:1, focus visible, lien d’évitement sur toutes les pages, labels explicites.
- Performance : extraire de `layout.css` les règles réellement utilisées par `index.html` (analyse de couverture à faire en navigateur) avant toute suppression — décision réversible à valider.

## 3. Corrections appliquées au 14/12/2026 (site isolé, non publié)

| Point | Avant | Après | Reste à faire |
|---|---|---|---|
| Dimensions d'image (CLS) | 0/394 images avec `width`/`height` | 394/394 images avec dimensions déclarées (déduites des fichiers réels : 1600×800, 1200×800, 1200×579, 1200×658, 1600×801, 600×600, logo 632×158) | — |
| Attributs HTML invalides sur `index.html` | 14 balises `<img …/> width=…>` mal formées (attributs hors balise) | 14 balises corrigées en `<img … width=… height=…>` valides | — |
| Chargement différé | 13 images `loading="lazy"` sur 394 | 13 images conservées ; les autres images sont soit le logo (en-tête/pied), soit l'image de hero (`fetchpriority="high"`), soit l'accueil (teasers gérés par `layout.css`/archive) | Aucun autre gain sans refonte de l'accueil |
| `assets/layout.css` | 1,14 Mo, 10 943 lignes (archive CSS + commentaire Wayback en fin de fichier) | Tentative d'allègement testée puis **annulée** : le fichier contient du CSS imbriqué (syntaxe moderne) et des calculs `calc()` sensibles aux espaces ; un reformatage risquait de casser l'accueil. Fichier laissé strictement inchangé | Extraction des règles utiles à faire en navigateur avec mesure de couverture CSS (outil type Coverage DevTools), ou remplacement de l'accueil par un gabarit léger |
| Images JPG non référencées | 5 JPG (895 Ko : business, commercant, droit, hero, sante) | **Conservés** (référencés dans l'archive de sauvegarde ; aucune page ne les charge, donc aucun impact performance) | À supprimer uniquement après validation humaine (règle « ne rien supprimer sans validation ») |
| Doublons de paragraphes | 11 paragraphes présents sur plus de 2 pages | Constat : ce sont des mentions transverses intentionnelles (note de hero, disclaimer, invitation à préparer son dossier) | Aucune action requise ; elles ne créent pas de duplication de contenu principal |
| Termes à risque (« garanti », « 100 % ») | Recherche automatique sur les 127 pages | Une seule occurrence « 100 % » dans `complementaire-sante-dirigeant.html` (page existante) et le mot « garanti » provient des formulations prudentes « aucune proposition n'est garantie ». Aucune promesse de tarif ou de garantie | Relire l'occurrence « 100 % » dans `complementaire-sante-dirigeant.html` |

## 4. Recommandations de performance (non bloquantes, à décider)
- `assets/layout.css` : **analyse de couverture faite le 14/12/2026** (`tools/analyze_css_coverage.py` → rapport `03_DESIGN/02_ANALYSE_COUVERTURE_LAYOUT_CSS.md`, candidat `03_DESIGN/proposition_layout-lite.css` : 118 837 octets, gzip 17,4 Ko, 589 règles sur 9 402, 8 `@keyframes` conservés). **Bascule non faite** : elle exige une comparaison visuelle en navigateur (desktop/tablette/mobile) avant remplacement de `layout.css` dans `index.html`.
- Police locale Manrope : **fait le 14/12/2026** — `Manrope.woff2` 53 840 octets (32,7 % du TTF), `@font-face` avec WOFF2 prioritaire + repli TTF, `<link rel="preload">` sur les 127 pages ; TTF conservé en repli.
- Les 5 JPG non référencés peuvent être retirés du dossier servi après validation (ou déplacés dans `00_BACKUP/`).
- Les 43 styles en ligne de `index.html` (héritage d'archive) : à migrer progressivement vers `pages.css`, sans changer le rendu.
