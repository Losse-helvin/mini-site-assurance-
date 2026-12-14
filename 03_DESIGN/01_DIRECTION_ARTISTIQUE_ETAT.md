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
