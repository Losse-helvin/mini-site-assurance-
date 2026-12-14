# CHANGELOG

## 2026-12-14 — Phases 0 et 1 : audit et analyse (aucune modification du site existant)

### Ajouté
- `00_BACKUP/site-assurances_02_origine_2026-12-14.tar.gz` + `00_BACKUP/sha256.txt` : sauvegarde horodatée du site existant avant toute intervention.
- `01_AUDIT/00_AUDIT_PHASE_0_1.md` : compte rendu d’audit Phases 0 et 1 (constats, risques, bloquants, décisions à valider, tests).
- `01_AUDIT/02_MATRICE_111_PAGES.csv` : matrice des 111 pages du classeur avec correspondance vers les pages existantes, action recommandée, risque et validation requise.
- `01_AUDIT/03_PAGES_EXISTANTES_HORS_MATRICE.csv` : 16 pages existantes sans ligne dans la Feuille 1.
- `01_AUDIT/04_ETAT_LP_SEA.csv` : état des 80 lignes concernées par un mapping LP SEA ou un parcours de conversion.
- `01_AUDIT/01_FEUILLE1_EXTRAIT.csv`, `01_AUDIT/source_classeur_extraction.json`, `01_AUDIT/source_benchmark_extraction.txt`, `01_AUDIT/stats_audit.json`.
- `02_ARCHITECTURE/02_MAPPING_URL.csv`, `02_ARCHITECTURE/04_SITEMAP_CIBLE.csv`, `02_ARCHITECTURE/06_PARCOURS_PAR_BESOIN.csv`, `02_ARCHITECTURE/07_RECOMMANDATIONS_CLASSEUR.csv`.
- `09_PILOTAGE/01_PILOTAGE_LEADS_SOURCE.csv`, `09_PILOTAGE/02_PILOTAGE_FORMULES_ET_ETAT.md` : structure de la feuille 4 exportée sans invention de valeurs + formules documentées.
- `02_ARCHITECTURE/01_ARCHITECTURE_CIBLE.md`, `02_ARCHITECTURE/03_PARCOURS_CONVERSION.md`, `02_ARCHITECTURE/05_NAVIGATION_MENU.md`.
- `03_DESIGN/01_DIRECTION_ARTISTIQUE_ETAT.md`, `04_CONTENT/01_MATRICE_CONTENU.csv` (111 lignes : modèle de page, statut contenu, points à valider).
- `06_TRACKING_CRM/01_PLAN_MARQUAGE.md`, `07_QA/01_PLAN_TESTS.md`, `08_DEPLOYMENT/01_GUIDE_DEPLOIEMENT_ROLLBACK.md`.
- `tools/build_audit_matrix.py`, `tools/export_sources_csv.py`, `tools/build_content_matrix.py`, `tools/check_site.py` : génération reproductible des livrables et contrôle statique du site (Python stdlib uniquement).
- `PROJECT_STATUS.md`, `CHANGELOG.md`.

### Modifié
- Aucun fichier de `site-assurances_02/` modifié à ce stade.

### Constats saillants
- 111 lignes : 56 P1 / 55 P2 ; 68 « LP à identifier », 31 « Hors mapping LP direct », 5 « LP associée – à valider », 4 « LP fournie – à valider », 2 « Parcours à identifier », 1 « Parcours à développer ».
- 43 pages existantes saines (0 lien cassé, 0 H1 manquant, 0 doublon de title/description), 27 lignes réutilisables, 84 pages à créer, 16 pages hors matrice.
- 4 LP SEA fournies non référencées dans le site ; réseau sortant indisponible pour les vérifier.
- Points sensibles : retrait des paramètres de campagne des liens internes avant consentement, CRM `nocors` sans confirmation, absence totale de pages légales.

## 2026-12-14 — Développement complet (84 pages créées, 43 pages harmonisées, 15 pages enrichies)

### Ajouté — 84 pages nouvelles (41 P1 + 43 P2)
- `site-assurances_02/` : 84 pages HTML générées par gabarits différenciés (rubriques, offres, métiers, secteurs, profils, besoins, guides, conversion, information).
- Outils : `tools/site_common.py` (navigation cible à 5 rubriques, en-tête/pied de page uniques, `<head>` avec canonical/OG/twitter/JSON-LD, gabarits de sections), `tools/gen_p1_data.py` (41 pages P1), `tools/gen_p2_data.py` (43 pages P2), `tools/generate_pages.py` (génération + contrôle des liens internes, ancres, H1), `tools/enrich_thin_pages.py` (enrichissement des pages fines, idempotent).
- 14 pages d’information/légales/service sans formulaire de lead (`data-lead-form="off"`), 3 pages de conversion en `noindex, follow` (devis, rappel, diagnostic-assurances) exclues du sitemap.
- `site-assurances_02/robots.txt` créé (règles + déclaration du sitemap).

### Modifié
- `site-assurances_02/script.js` : D1 — conservation de tous les paramètres de campagne dans les liens internes et la session, avec ou sans consentement (sans écrasement de valeur existante) ; `privacyUrl` par défaut → `confidentialite.html` ; pages sans formulaire : aucun formulaire de lead injecté, CTA d’en-tête redirigé vers `devis.html`, CTA sticky/mid/end et observation du formulaire neutralisés ; nouveaux événements `form_step`, `form_error`, `form_submit_failure` (toujours soumis au consentement analytics).
- `site-assurances_02/pages.css` : styles de la navigation à 5 rubriques (mega-menu, colonnes), encart `.alert-validate`, sommaire `.toc`, grilles contact/info, lien d’évitement.
- 43 pages existantes : en-tête et pied de page remplacés par la navigation cible unifiée (toutes les pages restent accessibles, aucune URL modifiée/redirigée) ; métadonnées Open Graph/Twitter et dimensions d’image ajoutées ; ancre `#contenu` et lien d’évitement sur toutes les pages.
- 15 pages fines enrichies (9 P1 + 6 P2) : cartes de solutions, sections détaillées, checklist et FAQ ajoutées avant la section « Pour aller plus loin » (contenu original conservé).
- `site-assurances_02/sitemap.xml` : 124 URL (127 pages moins les 3 pages `noindex`).
- `tools/check_site.py` : les pages `noindex` ne sont plus signalées absentes du sitemap.

### Constats
- 127 pages HTML au total ; 0 lien interne cassé, 0 ancre manquante, 0 page orpheline, 0 H1 multiple, 0 titre/description dupliqué.
- `python3 tools/check_site.py` : 127 pages analysées, 0 erreur, 0 avertissement.
- `node --check` OK sur `script.js` et `sms-verification.js`.
- Aucune offre, aucun tarif, aucun partenaire, aucune garantie spécifique inventé ; les champs manquants restent marqués « À VALIDER ».
- Les 4 LP SEA fournies ne sont pas raccordées (arbitrage D2) ; aucune URL existante modifiée ni redirigée.

### À valider avant mise en production
- Relecture juridique des pages légales (mentions, confidentialité, cookies, réclamations, accessibilité) et des encarts « À VALIDER ».
- Indexation des pages de conversion (D5), contrat API CRM / CORS (D6), vérification des 4 LP (D7), partenaires/offres (D9), domaine (D10), plan de marquage (D11).

## 2026-12-14 — Pages légales : reprise des informations officielles ComparateurPro

### Source
- Relevé des pages officielles le 14/12/2026 : `https://www.comparateurpro.fr/mentions-legales/` et `https://www.comparateurpro.fr/politique-de-confidentialite-donnees-personnelles/`.

### Modifié
- `tools/gen_legal_data.py` (nouveau) : contenus légaux vérifiés pour 8 pages (`mentions-legales`, `confidentialite`, `cookies`, `reclamations`, `nous-contacter`, `informations`, `qui-sommes-nous`, `partenaires-transparence`), chargés en surcharge de `gen_p1_data.py` par `tools/generate_pages.py`.
- Données officielles intégrées : éditeur Hellodevis (SAS, capital 30 000 €, 5 avenue de la République, 75011 Paris, RCS Paris B 798 043 634) ; marques ComparateurPro et HelloLead ; hébergement des données OVH (Gravelines) ; contacts contact@comparateurpro.fr, dpo@comparateurpro.fr, 07 56 98 60 82 ; responsable des traitements Pierre Bénateau ; politique du 18 novembre 2026 (finalités et bases légales, décision automatique de routage, audiences publicitaires avec données hachées et pseudonymisées, vérification du formulaire par code SMS, conservation 6 mois puis anonymisation puis 3 ans, droits RGPD, prospection téléphonique B2C/B2B).
- Champs restant « À VALIDER » car absents des pages officielles : numéro de TVA intracommunautaire, directeur de la publication, assurance RC pro de l’éditeur, médiateur de la consommation du site, liste nominative des partenaires, conditions financières de la mise en relation.
- `tools/site_common.py` : note de bas de hero adaptée aux pages sans formulaire (plus de mention « aucune proposition n’est garantie » sur les pages légales), `body_html()` pour autoriser `strong` et liens `mailto:`/`tel:` dans les sections, `FAQPage` ajouté au JSON-LD des pages générées.
- `cookies.html` : durée réelle du stockage du choix (`comparateurpro_cookie_choice_v1` sans expiration automatique, session pour `comparateurpro_attribution_v1`), vérifiée dans `script.js`.

### Tests
- `python3 tools/generate_pages.py --check` : 84 pages, 0 erreur ; `python3 tools/check_site.py` : 127 pages, 0 erreur, 0 avertissement ; `node --check` OK.

## 2026-12-14 — Vérification des 4 LP SEA fournies (point D7)

### Ajouté
- `tools/gen_lp_data.py` : fiches sourcées des 4 LP fournies (URL, paramètres, formulaire, consentement, vérification SMS, visuels, écarts, points à valider).
- `01_AUDIT/05_FICHES_LP_SEA_VERIFIEES.csv` : synthèse structurée des 4 fiches.
- `01_AUDIT/06_RAPPORT_VERIFICATION_LP_SEA.md` : rapport de vérification (constats, écarts de périmètre, décisions, à valider, tests).
- `07_QA/01_PLAN_TESTS.md` § 7 : contrôles ajoutés (structure HTML, liens/ancres, pages orphelines, classes CSS, JSON-LD, noindex, LP SEA).

### Constats
- Les 4 LP (`assurance-tns-pro-v2-adw`, `protection-sociale-collective/`, `assurance-consultant-societe-conseil-v2/`, `assurance/agriculteur`) sont en ligne et fonctionnelles côté public : formulaires multi-étapes, case de consentement bloquante, code SMS à 6 chiffres (10 min, usage unique), écran de succès.
- Backend, endpoint réel, routage CRM et identifiant de formulaire non visibles côté public : **À VALIDER** ; aucune modification, redirection ou copie des LP dans `site-assurances_02/` (D2).
- `PROJECT_STATUS.md` mis à jour (phase 6, décisions).

### Tests
- Parsing HTML des 127 pages : 0 anomalie de structure.
- `python3 tools/check_site.py` : 127 pages, 0 erreur, 0 avertissement ; `node --check` OK.

## 2026-12-14 — État de mise en œuvre, manifeste de déploiement et durcissement des contrôles QA

### Ajouté
- `tools/build_sitemap_state.py` : génère l’état réel des 127 pages et le manifeste des fichiers.
- `02_ARCHITECTURE/04B_SITEMAP_CIBLE_ETAT_MISE_EN_OEUVRE.csv` : 127 pages (111 du classeur, 16 hors matrice) avec fichier réel, décision d’indexation et présence au sitemap (124 indexables, 3 `noindex, follow`).
- `08_DEPLOYMENT/02_MANIFESTE_FICHIERS.csv` : 157 fichiers du dossier `site-assurances_02/` (rôle, taille en octets).
- `08_DEPLOYMENT/01_GUIDE_DEPLOIEMENT_ROLLBACK.md` § 6 bis : état prêt-à-déployer et liste de contrôle humaine avant envoi.

### Modifié
- `04_CONTENT/01_MATRICE_CONTENU.csv` : colonnes `fichier_cible`, `mots_apres_developpement`, `statut_mise_en_oeuvre` — 111/111 lignes réalisées, 15 pages fines passées de 200–479 mots à 907–1 138 mots.
- `06_TRACKING_CRM/01_PLAN_MARQUAGE.md` : D1 marqué résorbé, événements `form_step`, `form_error`, `form_submit_failure` documentés, § 6 « État de mise en œuvre » (ce qui est en place, points ouverts D6/D11/D9).
- `tools/check_site.py` : nouveaux contrôles bloquants — JSON-LD valide (avec WebPage et questions FAQ complètes), balises Open Graph `og:title/description/url/image`, présence d’un unique lien d’évitement et de l’ancre `#contenu`.

### Tests
- `python3 tools/check_site.py` : 127 pages, 0 erreur, 0 avertissement (avec les nouveaux contrôles).
- `node --check site-assurances_02/script.js site-assurances_02/sms-verification.js` : OK.

## 2026-12-14 — Contrôles qualité complémentaires : similarité, accessibilité statique, calendrier de maintenance

### Ajouté
- `tools/check_similarity.py` + `07_QA/04_CONTROLE_SIMILARITE.md` : indice de similarité (Jaccard 4-grammes) du contenu principal entre les 127 pages ; 0 paire > 0,50 (seuil bloquant T4/S4), maximum 0,30 (electricien/plombier), 228 paires ≥ 0,20 (socle de mentions transverses).
- `tools/audit_accessibilite.py` + `07_QA/05_AUDIT_ACCESSIBILITE_STATIQUE.md` : audit statique en 28 contrôles (lang, viewport, points de repère, h1/hiérarchie, alt, dimensions d'image, noms accessibles des liens et boutons, type de bouton, ids, références ARIA, en-têtes de tableaux) + liste des points hors portée statique à tester en navigateur (T10).
- `08_DEPLOYMENT/01_GUIDE_DEPLOIEMENT_ROLLBACK.md` § 7 bis : calendrier de contrôles récurrents (avant chaque mise en ligne, après modification de contenu, trimestriel, semestriel, continu).

### Modifié
- `07_QA/01_PLAN_TESTS.md` § 7 : ajout des contrôles T13 (similarité) et T14 (accessibilité statique).
- `08_DEPLOYMENT/01_GUIDE_DEPLOIEMENT_ROLLBACK.md` § 6 bis : manifeste 158 fichiers (ajout `Manrope.woff2`).
- `PROJECT_STATUS.md`.

### Constats
- Aucun `<form>`, `<input>` ou `<select>` dans le HTML statique (formulaire injecté par `script.js`) : les contrôles de libellés de formulaire restent à faire en navigateur.
- 0 image sans alt ou sans dimensions ; 0 lien sans nom accessible ; 0 saut de niveau de titre ; 0 id dupliqué ; 0 référence ARIA vers un id inexistant.
- 266 ancres `#demande` pointent vers un élément injecté par `script.js` : comportement normal (vérifié en T6/T10).
- 63 balises `<title>` dépassent 65 caractères (recommandation SEO indicative, non bloquante).

### Tests
- `python3 tools/check_similarity.py` : 0 paire > 0,50.
- `python3 tools/audit_accessibilite.py` : 0 non-conformité bloquante.
- `python3 tools/check_site.py` : 127 pages, 0 erreur, 0 avertissement (aucune modification de `site-assurances_02/`).

## 2026-12-14 — Analyse de couverture CSS et spécification GTM/GA4

### Ajouté
- `tools/analyze_css_coverage.py` : analyse de `assets/layout.css` (1,14 Mo) par rapport aux classes/ids utilisés par `index.html` et `script.js` ; produit un rapport et un candidat CSS non branché.
- `03_DESIGN/02_ANALYSE_COUVERTURE_LAYOUT_CSS.md` : rapport (9 402 règles feuilles, 589 retenues, 342 classes utilisées ; 1 142 689 → 118 837 octets, gain potentiel 89,6 % ; 8 `@keyframes` conservés) et conditions de bascule (comparaison visuelle obligatoire).
- `03_DESIGN/proposition_layout-lite.css` : candidat non servi, à valider en navigateur avant toute bascule. **`layout.css` et `index.html` restent inchangés.**
- `06_TRACKING_CRM/02_SPECIFICATION_GTM_GA4.md` : spécification opérationnelle du conteneur `GTM-53SH7D7F` (variables, déclencheurs, balises GA4, mapping vers la convention D11, dimensions personnalisées, recette G1–G11, liste des validations humaines dont l'identifiant GA4).

### Modifié
- `06_TRACKING_CRM/01_PLAN_MARQUAGE.md` § 6 (renvoi à la spécification GTM), `03_DESIGN/01_DIRECTION_ARTISTIQUE_ETAT.md` (recommandation `layout.css` mise à jour), `PROJECT_STATUS.md`.

### Tests
- `python3 tools/analyze_css_coverage.py` : candidat généré ; accolades équilibrées (745/745), 0 erreur de parse, 8 `@keyframes` présents.
- `python3 tools/check_site.py` : 127 pages, 0 erreur, 0 avertissement (aucune modification de `site-assurances_02/`).

## 2026-12-14 — Lot non bloquant : police WOFF2, 13 pages enrichies, revue éditoriale automatique

### Ajouté
- `tools/build_font_woff2.py` + `site-assurances_02/assets/fonts/Manrope.woff2` (53 840 octets, 32,7 % du TTF source, même famille et mêmes glyphes ; TTF conservé en repli).
- `tools/review_content.py` + rapport `07_QA/03_REVUE_EDITORIALE_AUTO.md` : revue éditoriale automatique des 127 pages (allégations, textes de remplissage, longueurs, doublons de paragraphes, typographie, champs « À VALIDER »). Aucune correction automatique de contenu.
- `tools/enrich_p2_pages.py` : enrichissement idempotent (`data-enrichi="v2"`) de 13 pages existantes fines (189–224 mots) — contenu général, sans garantie, tarif ni partenaire affirmé.

### Modifié
- `site-assurances_02/style.css` : `@font-face` avec `Manrope.woff2` prioritaire et repli `Manrope.ttf`.
- 127 pages HTML : `<link rel="preload" href="assets/fonts/Manrope.woff2" as="font" type="font/woff2" crossorigin>` ajouté avant la feuille de style (dont `index.html`).
- `tools/site_common.py` (preload dans `head()`), `tools/generate_pages.py` (contrôle des liens internes : fichiers d'assets ignorés comme `.css`), `tools/build_sitemap_state.py` (rôle `police WOFF2`).
- 13 pages enrichies : assurance-credit-export, assurance-credit-impayes, cautions-garanties-professionnelles, fraude-cyberfraude-entreprise, sante-prevoyance-outre-mer, assurance-outre-mer-territoires, protection-activite-outre-mer, protection-personnes-collective, responsabilite-dirigeant, risques-climatiques-outre-mer, responsabilite-environnementale, assurance-acteurs-sport, assurance-startups → 683 à 767 mots visibles.
- `08_DEPLOYMENT/02_MANIFESTE_FICHIERS.csv` régénéré (158 fichiers), `PROJECT_STATUS.md`, `03_DESIGN/01_DIRECTION_ARTISTIQUE_ETAT.md`.

### Constats de la revue éditoriale automatique
- 0 page indexable de moins de 300 mots visibles (14 avant enrichissement).
- 0 description > 180 caractères ; 3 occurrences de « gratuit » à relire (devis.html, faq.html, rappel.html) ; 21 paragraphes transverses partagés (mentions légales de service, disclaimers) ; champs « À VALIDER » : mentions-legales.html (5), partenaires-transparence.html (3), reclamations.html (1).
- « à compléter » et « null » relevés au premier passage étaient des faux positifs (formulation « couverture sociale à compléter », terme juridique « nullité »).

### Tests
- `python3 tools/check_site.py` : 127 pages, 0 erreur, 0 avertissement.
- `python3 tools/generate_pages.py --check` : 84 pages générées, 43 conservées, 0 erreur.
- `python3 tools/review_content.py` : rapport généré (0 page < 300 mots).
- `node --check site-assurances_02/script.js` et `sms-verification.js` : OK.
- `Manrope.woff2` relu par fontTools après écriture (flavor woff2, familles/glyphes identiques au TTF source).

## 2026-12-14 — Non bloqués : scripts de recette, corrections HTML/accessibilité, revue éditoriale automatique

### Ajouté
- `07_QA/02_SCRIPTS_RECETTE.md` : scripts de recette préproduction (blocs A–H, jeu de données fictif, grille de résultats, conditions go/no-go).
- `03_DESIGN/01_DIRECTION_ARTISTIQUE_ETAT.md` § 3–4 : tableau des corrections appliquées et recommandations de performance.

### Modifié
- `site-assurances_02/index.html` : 14 balises `<img …/> width=… height=…>` mal formées (attributs hors balise) corrigées en balises valides, sans changement de rendu.
- `03_DESIGN/01_DIRECTION_ARTISTIQUE_ETAT.md` mis à jour (dimensions d'image 394/394, constat `layout.css`, JPG non référencés conservés, revue des termes à risque).
- `07_QA/01_PLAN_TESTS.md` § 8 : renvoi aux scripts de recette.

### Constats de la revue éditoriale automatique
- Aucune allégation commerciale interdite détectée (pas de « jusqu'à 35 % », « meilleur prix ») ; le mot « garanti » n'apparaît que dans les mentions négatives « aucune proposition n'est garantie ».
- Une seule occurrence « 100 % » dans `complementaire-sante-dirigeant.html` (page existante antérieure) — à relire.
- 11 paragraphes répétés sur plusieurs pages : uniquement des mentions transverses intentionnelles (note de hero, disclaimer, invitation à préparer son dossier).

### Testé puis annulé (prudence)
- Allègement/reformatage de `assets/layout.css` (1,14 Mo) : abandonné, le fichier utilise du CSS imbriqué et des `calc()` sensibles aux espaces ; fichier laissé strictement inchangé (`git checkout`).

- `99_ANNEXES/SMOKE_TEST_PREPROD/smoke.sh`, `check_jsonld.py`, `README.md` : smoke tests préproduction en lecture seule (sitemap 124 URL, robots, 12 pages clés, noindex, en-têtes, assets, absence de secrets, absence de endpoints locaux). Testés en local sur serveur HTTP temporaire : 0 échec bloquant, 3 avertissements attendus (en-têtes serveur de développement).
- `tools/build_sitemap_state.py` : rôle des `.txt` corrigé (`OFL.txt` n'est plus classé « robots.txt »).

### Tests
- `python3 tools/check_site.py` : 127 pages, 0 erreur, 0 avertissement.
- `node --check site-assurances_02/script.js site-assurances_02/sms-verification.js` : OK.
- `bash -n 99_ANNEXES/SMOKE_TEST_PREPROD/smoke.sh` : OK ; exécution locale (serveur HTTP statique temporaire) : 0 échec bloquant.
