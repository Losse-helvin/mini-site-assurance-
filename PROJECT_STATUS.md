# PROJECT_STATUS — Mini-site Comparateur Pro

Dernière mise à jour : 14 décembre 2026
Branche : `arena/60720710-mini-site-assurance` (base `36b72d9`)
Phase courante : **Phases 0 et 1 terminées — Phase 2 (architecture cible) documentée — développement P1 en attente des validations bloquantes**

## Avancement global
| Phase | Statut | Livrables |
|---|---|---|
| 0 — Préparation | ✅ Terminée | `01_AUDIT/00_AUDIT_PHASE_0_1.md`, sauvegarde `00_BACKUP/`, outils `tools/` |
| 1 — Audit fonctionnel | ✅ Terminée | Matrice 111 pages, état LP, pages hors matrice, constats site existant |
| 2 — Architecture cible | 🟡 Proposée, à valider | `02_ARCHITECTURE/` (sitemap, mapping URL, parcours, règles d’indexation, navigation) |
| 3 — Stratégie UX/UI | ⏸️ En attente de validation architecture | Audit UX existant fourni dans `01_AUDIT/00_AUDIT_PHASE_0_1.md` § 3.3 |
| 4 — Contenus | ⏸️ En attente | Matrice de contenu à produire ; 26 pages fines à enrichir |
| 5 — Développement P1 | ⏸️ Non démarré (consigne : pas de développement complet avant validation architecture / LP / risques SEA-CRM) | 56 pages P1 dont 15 réutilisables et 41 à créer |
| 6 — Intégration LP | ⏸️ Bloquée (LP non vérifiables, CRM non documenté) | 4 LP fournies à valider, 68 LP à identifier |
| 7 — Tracking & CRM | 🟡 Plan de marquage proposé | `06_TRACKING_CRM/01_PLAN_MARQUAGE.md` |
| 8 — Développement P2 | ⏸️ Non démarré | 55 pages P2 |
| 9 — QA complète | ⏸️ Non démarré | Plan de tests à produire au fil du développement |
| 10–12 — Préprod / Prod / Suivi | ⏸️ Non démarré | Nécessite validation humaine explicite |

## Pages
- Classeur : 111 lignes (56 P1 / 55 P2) — matrice complète dans `01_AUDIT/02_MATRICE_111_PAGES.csv`.
- Site existant : 43 pages HTML (43 dans le sitemap, 0 page orpheline, 0 lien cassé).
- Correspondance : 27 lignes du classeur réutilisent une page existante (15 P1) ; 84 pages à créer (41 P1, 43 P2) ; 16 pages existantes hors matrice.
- Pages terminées (au sens « existante et saine ») : 43 pages existantes conservées telles quelles en l’état (aucune modification à ce stade).
- Pages en attente : 84 pages du classeur + décisions de rattachement pour 16 pages existantes.

## Anomalies / points de vigilance
1. Paramètres de campagne supprimés des liens internes tant que l’utilisateur n’a pas consenti (`script.js`) — arbitrage D1.
2. Endpoint CRM en `nocors` sans confirmation serveur — arbitrage D6.
3. Absence de pages légales / RGPD / accessibilité / réclamations dans le mini-site.
4. 26 pages au contenu mince et proche du gabarit ; 3 paires > 0,5 de similarité.
5. `assets/layout.css` 1,14 Mo (inclut commentaire Wayback) chargé uniquement par `index.html`.
6. Pas de `robots.txt`, pas d’Open Graph, pas de dimensions d’images.
7. Aucune donnée de pilotage (feuille 4 vide côté performance).

## Décisions bloquantes (voir audit § 9)
D1 paramètres de tracking avant consentement • D2 mode de collecte • D3 mapping existant ↔ classeur • D4 pages hors matrice • D5 indexation LP • D6 CRM/API • D7 vérification 4 LP • D8 contenus juridiques • D9 partenaires/offres • D10 URLs/domaine • D11 plan de marquage.

## Prochaines tâches immédiatement réalisables (non bloquées)
- Validation de l’architecture cible (`02_ARCHITECTURE/`).
- Rédaction de la matrice de contenu et des textes P1 (sans affirmations d’offres non validées).
- Préparation du plan de tests QA et du guide de déploiement/rollback (`07_QA/`, `08_DEPLOYMENT/`).
- Durcissement SEO/accessibilité transverse (robots.txt, OG, dimensions d’images, lien d’évitement sur 42 pages) — réversible et sans impact sur les URL SEA.
