# ARCHITECTURE CIBLE — Proposition à valider (Phase 2)

Statut : **proposé — à valider** (voir décisions D3, D4, D5, D10 de `01_AUDIT/00_AUDIT_PHASE_0_1.md` § 9).
Sources : Feuille 1 (111 pages), feuille « Benchmark et recommandations », feuille « Parcours par besoin », `rapport-benchmark.docx` (11/12/2026).

---

## 1. Principes directeurs (issus du benchmark et du cahier des charges)
1. **Hub + conversion sur la même URL** quand une LP ou un formulaire fiable existe (pattern Matmut Protection TNS) ; sinon page d’orientation/contenu sans formulaire inventé.
2. **Segmentation par profil / taille / métier** pour le maillage et le SEO (Matmut TPE-PME-GE, Allianz <150/>150).
3. **Pages « obligations légales »** comme point d’entrée SEO commun TNS / IARD / PSC (ANI, Madelin, décennale, RC pro, portabilité…), avec sources officielles et date de mise à jour.
4. **Preuve réelle uniquement** : aucun partenaire, tarif, garantie, avis ou statistique non validé.
5. **Ne rien casser** : les 43 URL existantes (`/site-assurances/*.html`) restent les URL de production ; les URL du classeur sont des cibles indicatives.
6. **Formulaires internalisés**, courts et progressifs (2 étapes aujourd’hui, diagnostic en 4 étapes à terme), sans rupture vers un outil externe.
7. **Site autonome** : HTML/CSS/JS statiques, aucune dépendance Webflow ou framework.

---

## 2. Hiérarchie cible (4 niveaux, 3 univers dans « Assurances à comparer »)
Conforme à la Feuille 1 et à la recommandation « Hiérarchie à quatre niveaux » :

```
Accueil                                        (/)
├─ Assurances à comparer                       (rubrique)
│  ├─ Assurances de l’activité professionnelle (univers)   → protection-activite.html (existant)
│  │  ├─ RC pro (+ RC exploitation, dirigeants, médicale)
│  │  ├─ Multirisque pro (+ perte d’exploitation, matériel/marchandises)
│  │  ├─ Locaux professionnels (+ local commercial, entrepôt, usine, bureaux, PNO)
│  │  ├─ Construction (+ décennale, tous risques chantier, dommages-ouvrage)
│  │  ├─ Véhicules professionnels (+ auto/utilitaire, flotte, marchandises transportées)
│  │  ├─ Cyberassurance
│  │  └─ Protection juridique professionnelle
│  ├─ Protection sociale                        (univers — à créer)
│  │  ├─ Protection sociale individuelle (TNS) → protection-sociale-tns.html (existant)
│  │  │  ├─ Loi Madelin (guide, LP fournie)    → loi-madelin.html (existant)
│  │  │  ├─ Santé des indépendants              → complementaire-sante-dirigeant.html (existant)
│  │  │  ├─ Prévoyance des indépendants         → maintien-revenus-independant.html (existant)
│  │  │  └─ Prévoyance du dirigeant             → prevoyance-dirigeant.html (existant)
│  │  └─ Protection sociale collective          → assurance-salaries.html (existant, LP fournie)
│  │     ├─ Mutuelle collective                 → complementaire-sante-collective.html (existant)
│  │     └─ Prévoyance collective               → prevoyance-collective.html (existant)
│  └─ Épargne, retraite et patrimoine           (univers — à créer)
│     ├─ Retraite du dirigeant (guide)          → retraite-dirigeant.html (existant)
│     ├─ Retraite individuelle (PERin)          (à créer)
│     ├─ Gestion de patrimoine des dirigeants   (à créer)
│     ├─ Épargne salariale                      → epargne-salariale.html (existant)
│     └─ Retraite collective                    → retraite-collective.html (existant)
├─ Votre métier                                 (rubrique) → assurance-professionnels.html (existant à repositionner)
│  ├─ 22 secteurs / métiers listés en Feuille 1 (lignes 44 à 77)
│  └─ Pages métiers existantes : infirmier libéral, notaire libéral, artisan indépendant (rattachement à arbitrer — D3)
├─ Votre entreprise                             (rubrique) → assurance-entreprise.html (existant à repositionner)
│  ├─ Micro-entrepreneurs et freelances, Créateurs d’entreprise, TPE et PME, ETI et grandes entreprises
├─ Votre besoin                                 (rubrique — à créer)
│  ├─ Changer d’assurance, Renouveler mon assurance, Après résiliation, Multi-établissements
├─ Conseils et ressources                       (rubrique — à créer)
│  ├─ Assurances obligatoires, Prix, RC pro ou multirisque, Prévention, FAQ, Glossaire
│  │  + guides existants : loi-madelin, maintien-revenus, retraite-dirigeant, comparaison / comparatifs.html
├─ Devis et mise en relation                    (rubrique — à créer)
│  ├─ Demander des devis, Être rappelé, Diagnostic des besoins (parcours à développer)
├─ Assistance                                   (rubrique — à créer, P2)
├─ Informations légales et à propos             (rubrique — à créer)
│  ├─ Qui sommes-nous, Fonctionnement, Partenaires et transparence,
│  │  Mentions légales, Confidentialité, Cookies, Réclamations, Accessibilité
└─ Univers transverses existants à arbitrer (D4) : Assurance-crédit (3 pages), Outre-mer (5 pages),
   Responsabilité environnementale, Fraude/cyberfraude, Cautions, Protection des personnes collectives,
   Start-ups, Acteurs du sport, hub Assurance du dirigeant.
```

Détail ligne par ligne : `02_ARCHITECTURE/04_SITEMAP_CIBLE.csv` et `02_ARCHITECTURE/02_MAPPING_URL.csv`.

---

## 3. Typologie de pages et modèles
Le cahier des charges interdit « 111 pages copiées sur un même gabarit ». Cinq modèles différenciés, déclinés par type :

| Modèle | Types de pages du classeur concernés | Structure attendue |
|---|---|---|
| M1 — Accueil / rubrique / univers | Accueil, Page rubrique (8), Page univers (3) | Promesse, accès par univers/métier/besoin, cartes de produits, preuves réelles, CTA, orientation rapide |
| M2 — Catégorie / offre | Page catégorie / LP de lead (9), Page offre / LP de lead (24), Page offre / mise en relation (1) | Problème couvert, pour qui, garanties/critères à comparer, exclusions/points de vigilance, FAQ, CTA vers LP/parcours |
| M3 — Métier / secteur / profil | Page secteur (18), Page métier (16), Page profil (4) | Risques spécifiques au métier, besoins prioritaires, assurances pertinentes, liens vers produits, CTA préqualifié |
| M4 — Intention / parcours | Page intention / LP de lead (4), Conversion (3) | Parcours guidé, questions minimales, destination pertinente, préremplissage, confirmation |
| M5 — Contenu / service / légal | Guide (10), Service (2), Information (8) | Réponse approfondie, sources fiables, date de mise à jour, maillage vers produits ; pages légales conformes |

État existant : 14 pages riches (gabarit `page-hero` + `detail-section` + FAQ + tableaux + sources), 26 pages fines (gabarit `topic-detail` de ~200 mots, 3 puces identiques) à enrichir en phase 4 selon leur modèle.

---

## 4. Convention de nommage des fichiers cibles
- Les URL du classeur (`/assurances/...`, `/metiers/...`) sont traduites en fichiers plats `.html` dans `/site-assurances/`, cohérents avec l’existant et l’hébergement statique actuel : `/assurances/rc-pro` → `responsabilite-civile-professionnelle.html` (existant), `/assurances/construction` → `construction.html`, `/metiers/btp` → `btp.html`, etc.
- Correspondance complète proposée : `02_ARCHITECTURE/02_MAPPING_URL.csv` (colonnes `fichier_cible_propose`, `url_cible_proposee`).
- **Aucun renommage ni redirection** n’est appliqué sans validation (D3/D4/D10) : table de redirections 301 à établir seulement si un changement d’URL est décidé.

---

## 5. Règles d’indexation proposées (à valider — D5)
| Type | Règle proposée |
|---|---|
| Hubs, rubriques, univers, guides, pages métiers/secteurs/profils, informations légales | `index, follow`, canonical auto-référente, dans le sitemap |
| Pages catégories/offres sans LP connue (« LP à identifier ») | `index, follow` après validation du contenu et du CTA (formulaire générique ou LP fournie) |
| LP SEA existantes (`assurance-tns-pro-v2-adw`, `protection-sociale-collective`, `assurance-consultant-societe-conseil-v2`, `assurance/agriculteur`) | Décision au cas par cas : `noindex` si dédiées aux campagnes ; canonical vers la page de contenu correspondante sinon |
| Pages de conversion (`/contact/devis`, `/contact/rappel`, `/contact/diagnostic-assurances`) | `noindex, follow` (pages de parcours, pas de valeur SEO autonome) |
| Pages légales | `index, follow` (confiance) |
| Doublons potentiels (ex. `fraude-cyberfraude` vs future page cyber) | Canonical croisée ou fusion après arbitrage D4 |

Sitemap cible : la liste complète des URL indexables est générée dans `02_ARCHITECTURE/04_SITEMAP_CIBLE.csv` (colonne `indexation_proposee`). Le `sitemap.xml` existant (43 URL) reste inchangé tant que les nouvelles pages ne sont pas publiées.

---

## 6. Maillage interne
- Navigation principale unifiée (voir `02_ARCHITECTURE/05_NAVIGATION_MENU.md`) : méga-menu « Assurances à comparer » avec 3 univers + accès direct aux offres.
- Fil d’Ariane sur chaque page (déjà présent, JSON-LD `BreadcrumbList` existant).
- Chaînage systématique : hub → catégories → offres ; page métier → 2 à 4 assurances pertinentes ; guide → 1 à 2 produits/parcours ; chaque page métier/secteur renvoie vers les pages « besoins » correspondantes.
- Interdiction des pages orphelines (contrôle automatisable : script d’audit des liens internes).
- Les raccourcis « Votre besoin » pointent vers des pages existantes (pas de page dupliquée par raccourci, cf. feuille 3 règle UX).

---

## 7. Parcours utilisateurs (reprise intégrale de la feuille 3)
Fichier de référence : `02_ARCHITECTURE/06_PARCOURS_PAR_BESOIN.csv` (15 entrées + règle UX).

| Entrée | Destination classeur | Page existante proposée | LP SEA connue | Priorité |
|---|---|---|---|---|
| Assurer mon entreprise | `/assurances/activite-professionnelle` | `protection-activite.html` | — | P1 |
| Assurer mes locaux | `/assurances/multirisque-pro/locaux-professionnels` | `locaux-biens-professionnels.html` | — | P1 |
| Couvrir ma responsabilité | `/assurances/rc-pro` | `responsabilite-civile-professionnelle.html` | — | P1 |
| Protéger mes salariés | `/assurances/sante-prevoyance/protection-sociale-collective` | `assurance-salaries.html` | LP protection-sociale-collective (à valider) | P1 |
| Me protéger en tant que dirigeant | `/assurances/sante-prevoyance` | `protection-sociale-tns.html` (ou hub `assurance-dirigeant.html`) | LP assurance-tns-pro-v2-adw (à valider) | P1 |
| Préparer ma retraite | `/assurances/epargne-retraite/per-individuel` | à créer (`per-individuel.html`) | — | P1 |
| Changer d’assurance | `/besoins/changer-assurance-professionnelle` | à créer | — | P1 |
| Renouveler mon assurance | `/besoins/renouvellement-assurance-professionnelle` | à créer | — | P1 |
| Créer mon entreprise | `/entreprises/creation-entreprise` | à créer | — | P1 |
| Comparer les tarifs | `/conseils/prix-assurance-pro` | à créer | — | P1 |
| Assurance après résiliation | `/besoins/assurance-apres-resiliation` | à créer | — | P2 |
| Assurer plusieurs établissements | `/besoins/assurance-multi-etablissements` | à créer | — | P2 |
| Diagnostic des besoins | `/contact/diagnostic-assurances` | à créer (4 étapes) | — | P1 |
| Besoin complémentaire (optionnel) | `/contact/diagnostic-assurances` | étape optionnelle non présélectionnée | — | P1 |

Règles de conversion : CTA principaux « Demander des devis », « Recevoir vos devis gratuitement » ou « Obtenir mes devis » selon la page ; aucune promesse de tarif instantané, d’économie garantie ou de comparatif exhaustif ; préremplissage des informations connues ; finale de traitement et rôles (Comparateur Pro vs partenaires vs assureurs) explicités ; états visibles de validation/erreur/envoi/confirmation/échec ; consentement explicite non précoché.

---

## 8. Points de contrôle SEA / SEO par page
Repris dans `01_AUDIT/02_MATRICE_111_PAGES.csv` (colonnes `risque`, `point_controle_sea_seo`, `validation_requise`). Règles non négociables :
- Ne jamais modifier une URL SEA existante ni ses paramètres `ltm_source`, `ltm_category`, `ltm_typ`, `gclid`, `msclkid` sans validation.
- Toute redirection éventuelle : tableau ancienne URL → nouvelle URL → type → paramètres conservés → campagnes impactées → validation.
- Tester les redirections avec et sans paramètres de tracking.
- Ne pas retirer une LP ancienne tant que la nouvelle destination, les formulaires, le tracking et les campagnes ne sont pas validés.
