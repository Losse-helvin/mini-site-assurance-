# AUDIT — PHASES 0 (Préparation) ET 1 (Audit fonctionnel)

Projet : mini-site Comparateur Pro (`site-assurances_02/`)
Date : 14 décembre 2026
Branche : `arena/60720710-mini-site-assurance` (base `36b72d9`)
Statut : audit livré — développement complet en attente des validations listées au § 9.

---

## 1. Réalisé

### Phase 0 — Préparation
- Lecture intégrale des deux sources de référence :
  - `Cahier_des_charges_Agent_IA_Comparateur_Pro.docx` (19 sections, 35 560 caractères extraits) ;
  - `rapport-benchmark.docx` (113 265 caractères extraits, analyse Alan / Matmut Pro / Indépendant.io / Allianz sur TNS, IARD, PSC) ;
  - `Arborescence mini site assurance.xlsx` : 4 feuilles lues sans dépendance externe (Feuille 1 : 111 lignes + en-tête ; Benchmark et recommandations : 18 recommandations + en-tête ; Parcours par besoin : 15 entrées + en-tête ; Pilotage des leads : 81 lignes de parcours/offre + en-tête, colonnes de performance vides).
- Inspection complète du dépôt et du site existant : 43 pages HTML, 4 feuilles de style, 2 scripts JS, 1 sitemap, 16 images + 1 police.
- Sauvegarde de l’existant avant toute modification : `00_BACKUP/site-assurances_02_origine_2026-12-14.tar.gz` (SHA-256 `e3c2d8bcac51df6ab02fcacec13cfc6dd7cd2b261ab1711c0e42b5018cb0179f`, consigné dans `00_BACKUP/sha256.txt`).
- Outils d’audit reproductibles créés dans `tools/` (`build_audit_matrix.py`, `export_sources_csv.py`) ; extractions sources conservées dans `01_AUDIT/source_classeur_extraction.json` et `01_AUDIT/source_benchmark_extraction.txt`.

### Phase 1 — Audit fonctionnel
- Matrice page par page des 111 lignes : `01_AUDIT/02_MATRICE_111_PAGES.csv` (URL proposée, type, priorité, CTA, URL LP SEA, statut, page existante, confiance du mapping, action, fichier cible proposé, risque, validation requise).
- Pages existantes hors matrice : `01_AUDIT/03_PAGES_EXISTANTES_HORS_MATRICE.csv` (16 pages).
- État des LP SEA : `01_AUDIT/04_ETAT_LP_SEA.csv` (80 lignes concernées par un mapping LP ou un parcours de conversion).
- Extraits exploitables des feuilles source : `01_AUDIT/01_FEUILLE1_EXTRAIT.csv`, `02_ARCHITECTURE/06_PARCOURS_PAR_BESOIN.csv`, `02_ARCHITECTURE/07_RECOMMANDATIONS_CLASSEUR.csv`, `09_PILOTAGE/01_PILOTAGE_LEADS_SOURCE.csv`.
- Statistiques : `01_AUDIT/stats_audit.json`.

---

## 2. Constats — Sources de vérité

### 2.1 Classeur — Feuille 1 (inventaire des pages)
| Indicateur | Valeur constatée |
|---|---|
| Lignes de pages | 111 (ligne 2 à 112) |
| P1 / P2 | 56 / 55 |
| Statut « LP à identifier » | 68 (24 P1, 44 P2) |
| « Hors mapping LP direct » | 31 (23 P1, 8 P2) |
| « LP associée – à valider » | 5 (2 P1, 3 P2) |
| « LP fournie – à valider » | 4 (toutes P1) |
| « Parcours à identifier » | 2 (P1) |
| « Parcours à développer » | 1 (P1) |
| Types de pages | 14 types distincts (Page offre / LP de lead : 24 ; Page secteur : 18 ; Page métier : 16 ; Guide : 10 ; Page catégorie / LP de lead : 9 ; etc.) |
| CTA « Demander des devis » | 77 lignes sur 111 |

Les 4 LP renseignées (colonne J) :
| Ligne | Page | LP SEA existante | Statut |
|---|---|---|---|
| 30 | Loi Madelin – protection sociale des TNS | `https://www.comparateurpro.fr/assurance-tns-pro-v2-adw?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories` | LP fournie – à valider |
| 34 | Protection sociale collective | `https://www.comparateurpro.fr/protection-sociale-collective/?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories` | LP fournie – à valider |
| 60 | Consultant (services, conseil) | `https://www.comparateurpro.fr/assurance-consultant-societe-conseil-v2/?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories` | LP fournie – à valider |
| 71 | Agriculture | `https://www.comparateurpro.fr/assurance/agriculteur?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories` | LP fournie – à valider |

Aucune de ces 4 URL n’est référencée dans le site existant (`site-assurances_02/`). Les paramètres `ltm_source`, `ltm_category`, `ltm_typ` sont présents dans ces URL et doivent être conservés tels quels.

### 2.2 Classeur — feuille « Benchmark et recommandations »
18 recommandations, dont : menu cible (Assurances à comparer | Votre métier | Votre entreprise | Votre besoin | Conseils), P1/P2, URL canonique par produit, conservation des URL et paramètres des LP SEA, arbitrage d’indexation au cas par cas, recette SEA, références Loi Madelin (article 154 bis du CGI, LégiFrance), retraite Madelin / PER (impots.gouv.fr), positionnement « génération de leads, pas assureur », transparence (economie.gouv.fr), hiérarchie à 4 niveaux avec 3 univers, segmentation des locaux (4 sous-pages), optimisation de la génération de leads, pilotage économique, source Google Ads.

### 2.3 Classeur — feuille « Parcours par besoin »
15 entrées + 1 règle UX. Toutes les entrées P1 (12) et P2 (2) ont une destination proposée ; 2 entrées portent une LP SEA connue (Protéger mes salariés → LP protection-sociale-collective ; Me protéger en tant que dirigeant → LP assurance-tns-pro-v2-adw). Une entrée (Diagnostic des besoins) est marquée « Parcours à développer » (5 étapes : activité ; taille/statut ; locaux/besoins ; coordonnées et transmission ; confirmation) et une étape optionnelle « Besoin complémentaire » non présélectionnée.

### 2.4 Classeur — feuille « Pilotage des leads »
81 lignes de parcours/offre (lignes 2 à 82), 22 colonnes de pilotage. Seules les colonnes A (Parcours/offre), B (Priorité) et C (URL proposée) sont renseignées, plus 4 cellules en D (URL LP SEA existante). Toutes les colonnes de performance sont vides : **aucune donnée SEA, lead, partenaire ou marge n’est disponible**. Le tableau de bord ne pourra être alimenté que par des données réelles fournies ultérieurement.

### 2.5 Incohérences de périmètre entre sources
- 16 pages existantes n’ont pas de ligne dédiée dans la Feuille 1 (assurance-crédit et ses sous-pages, cautions, fraude/cyberfraude, responsabilité environnementale, protection des personnes collectives, start-ups, acteurs du sport, hub dirigeant, univers Outre-mer) → décision de rattachement requise (voir § 9).
- À l’inverse, 84 lignes du classeur n’ont pas de page existante correspondante (dont 41 P1 et 43 P2).
- La colonne « URL proposée » utilise une arborescence propre (`/assurances/...`, `/metiers/...`) alors que le site existant est plat (`*.html` dans `/site-assurances/`). La mise en correspondance est un arbitrage à valider : aucune URL existante ne doit être cassée sans tableau de redirections validé.

---

## 3. Constats — Site existant (`site-assurances_02/`)

### 3.1 Inventaire technique
| Élément | Constat |
|---|---|
| Pages HTML | 43 (`index.html` + 42 pages ; 36 pages « topic » pilotées par `#topic-form-data`, 7 pages dotées d’une config dédiée dans `script.js`) |
| Feuilles de style | `style.css` (25 lignes), `pages.css` (13 lignes), `compare.css` (259 lignes), `assets/layout.css` (1,14 Mo, 10 943 lignes — archive CSS d’origine incluant un commentaire Wayback Machine en fin de fichier) |
| Scripts | `script.js` (53 Ko), `sms-verification.js` (15 Ko) — syntaxe validée (`node --check` OK) |
| Sitemap | `sitemap.xml` : 43 URL (toutes les pages existantes, y compris `index.html`) |
| robots.txt | absent |
| Images | 15 WebP + 5 JPG + 1 PNG logo + 1 police TTF (164 Ko). Les JPG ne sont référencés par aucune page ; les WebP sont utilisés. Aucune image n’a d’attributs `width`/`height`. |
| Balises analytics | Aucun GTM/GA4 chargé dans le HTML ; GTM `GTM-53SH7D7F` chargé dynamiquement par `script.js` après consentement. `dataLayer`/`gtag` initialisés dans `script.js`. |
| Formulaires | Aucun `<form>` statique dans le HTML : le formulaire de mise en relation est injecté dans `#demande` par `script.js` sur toutes les pages. |

### 3.2 SEO existant
- 43/43 pages : `<title>` unique (33 à 59 caractères), meta description unique (133 à 158 caractères), canonical auto-référencée sur `https://www.comparateurpro.fr/site-assurances/<fichier>.html`, 1 seul `<h1>`, JSON-LD `WebPage` + `BreadcrumbList` (index : `WebSite`).
- Aucun `og:*` ni `twitter:*` sur aucune page.
- `robots` meta absent partout.
- Aucune page orpheline : toutes les pages reçoivent au moins 2 liens internes.
- Aucune image sans `alt`, aucun lien interne cassé, aucun doublon d’`id`, aucun saut de niveau de titres.
- Liens vers `#demande` : présents avant création du formulaire (injecté en JS) — dépendance à JavaScript pour la conversion.
- 43 URL dont le chemin diffère des URL proposées par le classeur ; aucune redirection en place.

### 3.3 Accessibilité / UX
- Lien d’évitement présent uniquement sur `index.html` (`#skip-link-component`) — absent des 42 autres pages.
- En-tête et pied de page quasi identiques sur 36 pages ; 7 pages ont un en-tête ou pied de page légèrement différent (dont `index.html`).
- 36 liens `target="_blank"` tous accompagnés de `rel="noopener noreferrer"`.
- 142 images, aucune dimension intrinsèque déclarée (risque de CLS).
- Formulaire : deux étapes (« Votre besoin » puis « Vos coordonnées »), validation `checkValidity`, consentement explicite non précoché, vérification SMS obligatoire par défaut (`requireSmsVerification: true`).

### 3.4 Contenu
- 26 pages « fines » (187 à ~370 mots dont en-tête/pied de page/disclaimer) construites sur le même gabarit (`topic-detail` + 3 puces « Points à préparer » identiques sur 27 pages + bloc « Autres protections de cette catégorie »). Plusieurs paires dépassent 0,5 de similarité (Jaccard sur shingles 5 mots) : `prevoyance-collective`/`retraite-collective` 0,51 ; `epargne-salariale`/`retraite-collective` 0,51 ; `RC pro`/`responsabilité environnementale` 0,50.
- 14 pages riches (549 à 1 784 mots) avec tableaux comparatifs, FAQ, sources officielles externes (URSSAF, ameli, impots.gouv.fr, service-public.gouv.fr, info-retraite.fr, BOFiP) et liens `rel="noopener noreferrer"`.
- **Aucune mention légale, politique de confidentialité, gestion des cookies, réclamations/médiation, accessibilité ni page « qui sommes-nous / fonctionnement / partenaires »** n’existe dans le site, alors que le classeur en liste 9 (dont 7 P1) et que le script de formulaire pointe vers `https://www.comparateurpro.fr/politique-de-confidentialite-donnees-personnelles/` (page externe au mini-site).
- Aucune page « Votre entreprise », « Votre besoin », « Conseils », « Contact », « Assistance » au sens du classeur.

### 3.5 Tracking et conversion existants (code de `script.js`)
- Paramètres suivis : `source`, `categorie`, `user`, `utm_*`, `ltm_source`, `ltm_category`, `ltm_typ`, `ltm_user`, `gclid`, `gbraid`, `wbraid`, `fbclid`, `msclkid`, `ttclid`.
- **Constat critique** : `refreshTrackingConsent()` filtre les paramètres selon le consentement et `decorateInternalLinks()` **supprime les paramètres non consentis** des liens internes. Par défaut le consentement est refusé (`analytics_storage: denied`, `ad_storage: denied`, bannière de cookies au chargement). Conséquence : tant que l’utilisateur n’a pas accepté, les paramètres `ltm_*` / `gclid` / `msclkid` sont retirés des liens internes — risque de rupture d’attribution pendant le parcours avant conversion. À arbitrer (le cahier des charges impose de conserver ces paramètres pendant tout le parcours).
- Endpoints configurés par défaut (dans le code front) :
  - CRM : `https://mc.hellolead.pro/mon_compte/api/webflow/get_information.php` — mode `nocors` (aucune confirmation serveur possible ; le code rejette alors la livraison comme « non confirmée ») ;
  - Google Sheets : `https://script.google.com/macros/s/AKfycbwr…/exec` (envoi `application/x-www-form-urlencoded`, attend `{status:"ok"}`) ;
  - SMS : `https://mc.hellolead.pro/mon_compte/api/smspartner/envoi_code_verification.php` (CORS, `action=envoyer_code|verifier_code`).
  - `crmFormIdBase` : `a90175559945824`, suffixe par page (`a` par défaut, `b` protection-activité, `c` dirigeant, `d` salariés, `e` crédit, `f` outre-mer).
- `integrationReady` exige : un endpoint Sheets OU un CRM CORS confirmable, l’endpoint SMS (si vérification requise) et un lien de politique de confidentialité valide. Le succès n’est affiché que si `Promise.any(deliveries)` résout (réponse `{status:"ok"}` Sheets ou `{success:true}` CRM en mode CORS). Comportement conforme à la règle « ne jamais simuler un succès ».
- Événements poussés dans `dataLayer` (uniquement si consentement analytics) : `referral_form_view`, `referral_form_start`, `referral_form_submit_attempt`, `referral_cta_click`, `formulaire_lead`, `sms_verification_success`. Pas d’événement d’échec dédié (`form_submit_failure` / `form_error` absents).
- Risques constatés dans le code :
  - endpoint CRM en `nocors` sans confirmation → l’envoi peut partir (sendBeacon/fetch) tout en étant présenté comme non confirmé (message d’échec alors que la requête a peut-être été reçue) : double soumission possible si l’utilisateur réessaie ;
  - les endpoints réels et le routing CRM ne sont documentés nulle part dans le dépôt (pas de contrat de champs serveur) ;
  - le consentement marketing conditionne la présence des identifiants publicitaires dans les liens internes, ce qui peut casser l’attribution des campagnes.

---

## 4. Constats — Benchmark (rapport du 11/12/2026)
- Pattern gagnant : hub produit avec devis intégré sur la même URL (Matmut Protection TNS) ; segmentation par profil/taille (Matmut TPE/PME/GE, Allianz <150/>150) ; pages « obligations légales » comme point d’entrée SEO commun ; preuve réelle (labels, avis, réseau, transparence) ; contenu sans produit = visibilité sans monétisation.
- Recommandations par marché : TNS → hub unique + simulateur Madelin + pages par statut/garantie ; IARD → matrice produit × métier × secteur + pages obligations par profession ; PSC → segmentation par taille + page pilier « obligations employeur » + couverture santé/prévoyance/retraite.
- À éviter : arborescences profondes, pages trop denses, ruptures vers des outils externes, formulaires dans une application externe.
- Opportunités transverses : datation/mise à jour affichée, FAQ intégrée à chaque landing, tableaux comparatifs.

---

## 5. Synthèse du mapping entre les 111 lignes et les 43 pages existantes
| Indicateur | Valeur |
|---|---|
| Lignes du classeur avec page existante réutilisable | 27 (dont 15 P1) — confiance haute 21, moyenne 5, faible 3 |
| Lignes à créer | 84 (dont 41 P1 et 43 P2) |
| Pages existantes hors matrice | 16 |
| LP SEA fournies non intégrées | 4 |
| Collisions de fichiers cibles | 0 |

Détail complet : `01_AUDIT/02_MATRICE_111_PAGES.csv` ; correspondance URL : `02_ARCHITECTURE/02_MAPPING_URL.csv`.

---

## 6. Décisions prises (réversibles, documentées)
1. Aucune modification du site existant à ce stade : audit seul, sauvegarde horodatée effectuée.
2. Lecture du classeur et du benchmark via scripts Python stdlib (sans dépendance ni altération des fichiers source).
3. Le mapping existant ↔ classeur est proposé avec un niveau de confiance (haute/moyenne/faible) et jamais présenté comme validé.
4. Les URLs existantes (`*.html`) sont conservées par défaut ; les URLs du classeur restent des cibles indicatives à arbitrer.
5. Aucune donnée de performance, aucun partenaire, aucun tarif, aucune garantie n’est inventé : la feuille « Pilotage des leads » est laissée vide pour les colonnes de performance.
6. Le dossier de travail est isolé : livrables dans les dossiers numérotés `01_AUDIT` à `09_PILOTAGE`, outils dans `tools/`, sauvegarde dans `00_BACKUP/`.

---

## 7. Risques identifiés
| # | Risque | Impact | Mitigation proposée |
|---|---|---|---|
| R1 | Les paramètres `ltm_*` / `gclid` / `msclkid` sont retirés des liens internes tant que l’utilisateur n’a pas consenti (code actuel) | Perte d’attribution SEA, leads non tracés | Faire valider la règle : conservation des paramètres de campagne pendant le parcours (stockage de session) vs consentement ; ne jamais remplacer une valeur existante par du vide |
| R2 | Endpoint CRM en `nocors` sans confirmation serveur ; succès non vérifiable | Fausses erreurs, doubles envois, leads non traçables | Obtenir le contrat d’API CRM, passer en CORS confirmé ou arbitrer le comportement d’affichage |
| R3 | 4 LP SEA fournies mais non vérifiées (URL, formulaire, champs, consentement) | Rupture de parcours ou non-conformité | Vérification en environnement de test avant raccordement ; aucune redirection publiée sans validation |
| R4 | 68 lignes « LP à identifier » | Développement de pages sans destination de conversion | Pages d’orientation/contenu sans formulaire dédié inventé ; CTA vers le formulaire générique existant ou LP à fournir |
| R5 | 16 pages existantes hors matrice | Perte de trafic si démantelées | Statu quo + arbitrage de rattachement (ajout au classeur ou conservation documentée) |
| R6 | Aucune page légale/RGPD dans le mini-site ; lien de confidentialité externe | Non-conformité RGPD/LCEN | Rédiger des pages sur la base des mentions officielles validées (DPO `dpo@hellolead.pro` à confirmer) ; validation juridique obligatoire |
| R7 | Contenu mince et quasi dupliqué sur 26 pages | SEO (cannibalisation, faible valeur) | Enrichir par intention réelle lors des phases contenus, sans dupliquer |
| R8 | `assets/layout.css` = 1,14 Mo dont commentaire Wayback | Performance mobile | Arbitrage : conserver (page d’accueil uniquement) ou extraire les règles utiles dans un CSS léger après validation visuelle |
| R9 | Aucun `robots.txt`, pas d’Open Graph, pas de `width/height` sur images | SEO/perf/partage | Ajouter en phase développement (réversible) |
| R10 | Dépendance totale à `script.js` pour le formulaire et pour `#demande` | Conversion et accessibilité si JS indisponible | Prévoir un contenu de repli / lien vers la LP existante |
| R11 | Absence totale de données de pilotage (coûts, leads, partenaires) | Pas de tableau de bord réel | Laisser vide ; documenter les formules ; demander les exports |

---

## 8. Bloquants
1. **Aucun accès réseau sortant vers `comparateurpro.fr`** depuis l’environnement (test `curl` → code 000) : les 4 LP SEA et le site de production n’ont pas pu être inspectés en direct. Leur contenu, formulaires et endpoints restent « à vérifier ».
2. **Contrat d’API CRM non documenté** (endpoints, authentification, schéma, règles de routage, réponses) : l’intégration réelle ne peut pas être testée ; aucun envoi réel ne sera effectué sans validation.
3. **Identité légale et mentions officielles** (éditeur, hébergeur, DPO, politique de confidentialité, cookies) absentes du dépôt et non fournies : pages légales bloquées.
4. **Validation des correspondances LP et des destinations de formulaires** non obtenue (les 4 LP sont « à valider », 5 « LP associée – à valider », 68 « à identifier »).
5. **Partenaires actifs et offres réellement disponibles par marché** non confirmés : les contenus produits ne peuvent pas affirmer de disponibilité.
6. **Décision sur le sort des 16 pages existantes hors matrice** (rattachement ou statu quo) non prise.

---

## 9. À valider (décisions humaines)
| # | Décision | Options proposées | Conséquence si non tranchée |
|---|---|---|---|
| D1 | Conservation des paramètres de campagne pendant le parcours avant consentement | (a) conserver dans les liens internes et la session, les identifiants publicitaires restant soumis au consentement ; (b) maintenir le comportement actuel | Attribution SEA potentiellement dégradée |
| D2 | Mode de collecte du formulaire | (a) continuer le formulaire intégré actuel ; (b) orienter vers les LP SEA existantes ; (c) combiner (hub + LP) | Développement des pages de conversion figé |
| D3 | Mapping des 27 pages existantes ↔ lignes du classeur (notamment les 3 mappings « faible » et 5 « moyen ») | Valider / corriger ligne par ligne | Risque de mauvaise réutilisation |
| D4 | Rattachement des 16 pages hors matrice (dont assurance-crédit, Outre-mer, hub dirigeant) | Conserver avec rattachement documenté / 301 / retrait | Risque de perte de trafic et de maillage |
| D5 | Règle d’indexation des LP SEA et pages de conversion | Indexables / `noindex` au cas par cas | Risque de dilution SEO ou de duplication |
| D6 | Endpoint CRM réel et schéma des champs | Fournir le contrat ; confirmer le mode CORS | Intégration CRM non testable |
| D7 | Vérification des 4 LP fournies (contenu, formulaire, consentement) | Accès ou captures fournies | Raccordement impossible |
| D8 | Contenus juridiques (mentions, confidentialité, cookies, réclamations, accessibilité) et coordonnées DPO | Documents validés par le responsable juridique | Pages légales non publiables |
| D9 | Offres et partenaires réellement disponibles par marché | Liste validée par le business | Contenus produits limités à des généralités prudentes |
| D10 | URLs de production, hébergement, domaine et règle de conservation des URL existantes | Confirmer `/site-assurances/*.html` | Sitemap et canonical définitifs incertains |
| D11 | Plan de marquage (GTM/GA4) et événements manquants (`form_submit_failure`, `form_error`, `form_step`) | Valider la convention d’événements | Suivi des échecs incomplet |

---

## 10. Tests exécutés
| Test | Commande | Résultat |
|---|---|---|
| Syntaxe JS | `node --check site-assurances_02/script.js && node --check site-assurances_02/sms-verification.js` | OK |
| Inventaire HTML (titres, descriptions, H1, canonical, JSON-LD, liens internes cassés, images sans alt) | Script d’audit Python (voir `tools/build_audit_matrix.py` pour la matrice ; audit HTML en session) | 43/43 conformes ; 0 lien cassé ; 0 image sans alt ; 0 doublon d’id ; 0 saut de titre |
| Liens internes et ancres | Vérification des `href` locaux et ancres | Tous les fichiers cibles existent ; seule l’ancre `#demande` dépend du script (injectée en JS) |
| Sitemap vs fichiers | Comparaison `sitemap.xml` / `*.html` | 43/43 identiques |
| Lecture des sources | Extraction DOCX/XLSX (zip + XML, stdlib) | 4 feuilles, 2 DOCX lus intégralement |
| Sauvegarde | `sha256sum 00_BACKUP/…tar.gz` | Empreinte consignée |
| Accès site de production | `curl https://www.comparateurpro.fr/` | Code 000 — réseau sortant indisponible |

---

## 11. Prochaine étape
Travaux non bloqués réalisables immédiatement (Phase 2 et documentation associée) : architecture cible, sitemap, mapping URL, règles d’indexation, parcours utilisateurs, convention d’événements et roadmap P1/P2 — livrés dans `02_ARCHITECTURE/`, `06_TRACKING_CRM/` et `PROJECT_STATUS.md` / `CHANGELOG.md`. Le développement des pages P1 ne démarre qu’après validation de l’architecture, du mapping LP et des risques SEA/CRM (cf. § 9).
