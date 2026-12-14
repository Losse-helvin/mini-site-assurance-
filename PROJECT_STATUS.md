# PROJECT_STATUS — Mini-site Comparateur Pro

Dernière mise à jour : 14 décembre 2026 (lot « non bloqués » : police WOFF2 + enrichissement de 13 pages)
Branche : `arena/60720710-mini-site-assurance` (base `36b72d9`)
Phase courante : **Phases 0 et 1 terminées — Phase 2 (architecture cible) documentée — développement P1 en attente des validations bloquantes**

## Avancement global
| Phase | Statut | Livrables |
|---|---|---|
| 0 — Préparation | ✅ Terminée | `01_AUDIT/00_AUDIT_PHASE_0_1.md`, sauvegarde `00_BACKUP/`, outils `tools/` |
| 1 — Audit fonctionnel | ✅ Terminée | Matrice 111 pages, état LP, pages hors matrice, constats site existant |
| 2 — Architecture cible | ✅ Proposée et appliquée au site isolé (points D5-D11 à valider) | `02_ARCHITECTURE/` (sitemap, mapping URL, parcours, règles d’indexation, navigation) |
| 3 — Stratégie UX/UI | ✅ Appliquée au site isolé | Navigation 5 rubriques, composants différenciés, styles ajoutés dans `pages.css` |
| 4 — Contenus | ✅ Rédigés pour le site isolé | 84 pages rédigées ; 15 pages fines enrichies ; pages légales avec champs « À VALIDER » |
| 5 — Développement P1 | ✅ Réalisé dans `site-assurances_02/` (non publié) | 56 pages P1 : 15 existantes harmonisées/enrichies + 41 créées |
| 6 — Intégration LP | 🟡 4 LP fournies vérifiées (pages publiques) — raccordement non fait (D2), backend/CRM à valider | `01_AUDIT/05_FICHES_LP_SEA_VERIFIEES.csv`, `01_AUDIT/06_RAPPORT_VERIFICATION_LP_SEA.md` |
| 7 — Tracking & CRM | 🟡 Plan de marquage proposé | `06_TRACKING_CRM/01_PLAN_MARQUAGE.md` |
| 8 — Développement P2 | ✅ Réalisé dans `site-assurances_02/` (non publié) | 55 pages P2 : 12 existantes conservées + 43 créées (6 enrichies) |
| 9 — QA complète | 🟡 Contrôles statiques OK | `python3 tools/check_site.py` : 127 pages, 0 erreur, 0 avertissement ; `node --check` OK ; QA visuelle et fonctionnelle à faire |
| 10–12 — Préprod / Prod / Suivi | ⏸️ Non démarré | Nécessite validation humaine explicite |

## Pages
- Classeur : 111 lignes (56 P1 / 55 P2) — matrice complète dans `01_AUDIT/02_MATRICE_111_PAGES.csv`.
- Site existant : 43 pages HTML conservées (URLs inchangées), en-tête/pied de page harmonisés, 15 pages enrichies.
- Site isolé après développement : 127 pages HTML, 124 URL dans le sitemap (3 pages de conversion en `noindex, follow`), `robots.txt` créé, 0 page orpheline, 0 lien cassé.
- Correspondance : 27 lignes du classeur réutilisent une page existante (15 P1) ; 84 pages à créer (41 P1, 43 P2) ; 16 pages existantes hors matrice.
- Pages terminées (au sens « existante et saine ») : 43 pages existantes conservées telles quelles en l’état (aucune modification à ce stade).
- Pages créées : 84 (41 P1 + 43 P2). Pages enrichies : 28 (15 en `data-enrichi="v1"` → 578–1 105 mots ; 13 en `data-enrichi="v2"` le 14/12/2026 → 683–767 mots ; plus aucune page indexable sous 300 mots visibles). Pages en attente : relecture juridique et validation des points D5 à D11.

## Anomalies / points de vigilance
1. Paramètres de campagne supprimés des liens internes tant que l’utilisateur n’a pas consenti (`script.js`) — arbitrage D1.
2. Endpoint CRM en `nocors` sans confirmation serveur — arbitrage D6.
3. Absence de pages légales / RGPD / accessibilité / réclamations dans le mini-site.
4. 26 pages au contenu mince et proche du gabarit ; 3 paires > 0,5 de similarité.
5. `assets/layout.css` 1,14 Mo (inclut commentaire Wayback) chargé uniquement par `index.html`.
6. Pas de `robots.txt`, pas d’Open Graph, pas de dimensions d’images.
7. Aucune donnée de pilotage (feuille 4 vide côté performance).

## Décisions bloquantes (voir audit § 9)
D1 paramètres de tracking avant consentement (tranché) • D2 mode de collecte (tranché) • D3 mapping existant ↔ classeur (tranché) • D4 pages hors matrice (tranché) • D5 indexation LP • D6 CRM/API • D7 vérification 4 LP (pages publiques vérifiées le 14/12/2026, backend/CRM à confirmer) • D8 contenus juridiques (rédigés, relecture) • D9 partenaires/offres • D10 URLs/domaine • D11 plan de marquage.

## Prochaines tâches immédiatement réalisables (non bloquées)
- Validation de l’architecture cible (`02_ARCHITECTURE/`).
- Rédaction de la matrice de contenu et des textes P1 (sans affirmations d’offres non validées).
- Préparation du plan de tests QA et du guide de déploiement/rollback (`07_QA/`, `08_DEPLOYMENT/`).
- Durcissement SEO/accessibilité transverse (robots.txt, OG, dimensions d’images, lien d’évitement sur 42 pages) — réversible et sans impact sur les URL SEA.

## Optimisations appliquées le 14/12/2026 (site isolé, non publié)
- Police Manrope : `assets/fonts/Manrope.woff2` généré depuis `Manrope.ttf` (53 840 octets contre 164 700, soit 32,7 %), `@font-face` mis à jour avec WOFF2 prioritaire et repli TTF, `<link rel="preload">` ajouté dans les 127 pages. Script reproductible : `tools/build_font_woff2.py`.
- 13 pages existantes fines (189–224 mots) enrichies par `tools/enrich_p2_pages.py` (marqueur `data-enrichi="v2"`, idempotent) : contenu général uniquement, aucune garantie, aucun tarif ni partenaire affirmé.
- Revue éditoriale automatique : `tools/review_content.py` → rapport `07_QA/03_REVUE_EDITORIALE_AUTO.md` (0 page indexable < 300 mots, 0 description > 180 caractères, 3 occurrences de « gratuit » à relire, 21 paragraphes transverses partagés).
- Manifeste de fichiers régénéré : 158 fichiers (ajout `Manrope.woff2`).

## Analyse CSS et spécification GTM (14/12/2026)
- `tools/analyze_css_coverage.py` → `03_DESIGN/02_ANALYSE_COUVERTURE_LAYOUT_CSS.md` + candidat non branché `03_DESIGN/proposition_layout-lite.css` (118,8 Ko contre 1,14 Mo, gzip 17,4 Ko contre 137,3 Ko ; 589 règles conservées sur 9 402 ; gain potentiel 89,6 %). Bascule de `index.html` non faite : comparaison visuelle navigateur requise (aucun navigateur dans cet environnement).
- `06_TRACKING_CRM/02_SPECIFICATION_GTM_GA4.md` : variables, déclencheurs, balises GA4, mapping D11 et recette G1–G11 pour `GTM-53SH7D7F` (création dans GTM par un humain ; identifiant GA4 à fournir).

## Contrôles qualité complémentaires (14/12/2026)
- `tools/check_similarity.py` → `07_QA/04_CONTROLE_SIMILARITE.md` : aucune paire de pages au-dessus du seuil bloquant 0,50 (indice max 0,30 entre electricien.html et plombier.html ; 228 paires ≥ 0,20 sur le socle de mentions transverses).
- `tools/audit_accessibilite.py` → `07_QA/05_AUDIT_ACCESSIBILITE_STATIQUE.md` : 28 contrôles statiques sur 127 pages ; seules occurrences : 63 `<title>` de plus de 65 caractères (indicatif SEO, non bloquant). Points hors portée statique (contrastes, focus réel, lecteurs d'écran) → T10 en navigateur.
- `08_DEPLOYMENT/01_GUIDE_DEPLOIEMENT_ROLLBACK.md` § 7 bis : calendrier de contrôles récurrents (avant mise en ligne, après modification de contenu, trimestriel, semestriel, continu).
