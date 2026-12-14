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
