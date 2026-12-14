# PLAN DE TESTS — QA (préparé en Phase 1/2, exécution en Phase 9)

Environnement : local/staging uniquement, **données fictives obligatoires** (jamais de vraie donnée personnelle). Aucune publication en production.

## 1. Tests fonctionnels
| # | Test | Attendu | Statut |
|---|---|---|---|
| F1 | Chaque URL listée dans le sitemap répond 200 et affiche le bon contenu | 200 + titre/H1 conformes | À automatiser |
| F2 | Menus, méga-menus, bouton mobile, Échap, focus | Ouverture/fermeture clavier et souris OK | À tester |
| F3 | Fils d’Ariane et liens internes | Toutes les cibles existent, pas de boucle | Contrôle statique déjà OK sur 43 pages |
| F4 | CTA et raccourcis « Votre besoin » | Mènent à la bonne destination | À tester après dev |
| F5 | Formulaire : validation par étape, erreurs, double clic, SMS | Messages exacts, pas de double envoi | À tester |
| F6 | Parcours par besoin (feuille 3) | Destination correcte + qualification conservée | À tester |
| F7 | Desktop / tablette / mobile | Pas de débordement, CTA accessibles | À tester |
| F8 | Sans JavaScript | Contenu lisible, lien vers LP/canal de repli | **Écart connu** : formulaire injecté en JS |

## 2. Tests SEO et qualité
| # | Test | Attendu | Statut |
|---|---|---|---|
| S1 | 1 seul H1, title unique, meta description non vide | Conforme | OK sur les 43 pages existantes |
| S2 | Canonical auto-référente, robots, sitemap, redirections | Cohérents | Sitemap OK ; robots.txt absent |
| S3 | Liens internes cassés / images manquantes / placeholders | 0 | OK (0 lien cassé, 0 image manquante) |
| S4 | Pages orphelines, duplications | 0 orpheline ; similarité < 0,5 | 0 orpheline ; 3 paires > 0,5 à enrichir |
| S5 | Performance mobile (poids images, scripts, CLS) | Chargement rapide ; dimensions d’images déclarées | **Écarts** : 0 attribut width/height, `layout.css` 1,14 Mo sur l’accueil |
| S6 | Open Graph / partage social | Balises présentes | Absent (à ajouter en dev) |

## 3. Tests de conversion / tracking
Voir `06_TRACKING_CRM/01_PLAN_MARQUAGE.md` § 4 (6 tests). Tous à exécuter en staging après arbitrage D1/D6/D11.

## 4. Tests de sécurité
| # | Test | Attendu |
|---|---|---|
| SEC1 | Échappement des données injectées (`topic-form-data` échappé via `escapeFieldText`) | Pas d’injection HTML |
| SEC2 | Aucun secret dans le front-end | Seuls des endpoints publics configurables ; pas de token |
| SEC3 | HTTPS et destinations autorisées (`https:` ou même origine) | Conforme dans `script.js` |
| SEC4 | Données personnelles dans logs/stockage | Rien au-delà du nécessaire ; consentement respecté |

## 5. Critères de recette (extraits du cahier des charges § 14.4)
Autonomie sans Webflow • code maintenable • 111 pages inventoriées avec statut • aucune URL SEA ni paramètre cassé • aucune fausse confirmation CRM • responsive testé • mentions/consentements validés juridiquement • documentation installation/configuration/déploiement/rollback/tracking/maintenance.

## 6. Script d’audit statique
`python3 tools/check_site.py` vérifie automatiquement sur `site-assurances_02/` : title/description uniques, H1 unique, canonical, liens internes, images sans alt, doublons d’id, sitemap, profondeur des titres.

## 7. Contrôles ajoutés au fil du développement (14/12/2026)

| Code | Contrôle | Commande / méthode | Résultat |
|---|---|---|---|
| T1 | Structure HTML complète (balises fermées, pas d’imbrication invalide) sur les 127 pages | `tools/check_site.py` + parseur `html.parser` (pile de balises) | 0 anomalie |
| T2 | Liens internes et ancres (127 pages, 0 cassé, 0 ancre manquante) | `python3 tools/generate_pages.py --check` | OK |
| T3 | Aucune page orpheline (127/127 atteignables) | script de contrôle des liens entrants | OK |
| T4 | Classes CSS utilisées toutes présentes dans `style.css`/`pages.css`/`compare.css` | script de contrôle | OK |
| T5 | Syntaxe JavaScript | `node --check script.js sms-verification.js` | OK |
| T6 | Pages sans formulaire : pas de formulaire de lead injecté, pas de CTA sticky/mid/end | relecture `script.js` lignes `noLeadFormPage` / `hasFormOnPage` | OK (à confirmer en navigateur) |
| T7 | JSON-LD valide et FAQPage cohérent avec la FAQ visible | contrôle génération (`json.dumps`) + relecture | OK |
| T8 | Pages de conversion `noindex, follow` hors sitemap | `grep robots` + cohérence `sitemap.xml` | OK (3 pages) |
| T9 | Parcours formulaire de bout en bout (SMS, CRM, consentement) | À réaliser en préproduction avec endpoints réels | **En attente** |
| T10 | QA visuelle desktop/mobile (menus mega-menu, hero avec formulaire, pages légales) | À réaliser dans un navigateur | **En attente** |
| T11 | LP SEA fournies : disponibilité et formulaires | Lecture des pages publiques le 14/12/2026 (`01_AUDIT/06_RAPPORT_VERIFICATION_LP_SEA.md`) | OK côté public ; backend/CRM **à valider** |
| T12 | Soumissions de formulaires : aucun envoi réel effectué | — | Conforme à la consigne |
| T13 | Similarité du contenu principal entre pages (Jaccard 4-grammes, seuil bloquant 0,50) | `python3 tools/check_similarity.py` → `07_QA/04_CONTROLE_SIMILARITE.md` | 0 paire > 0,50 ; max 0,30 (electricien/plombier) |
| T14 | Audit statique d'accessibilité (lang, viewport, repères, titres, alt, noms accessibles, ARIA, tableaux) | `python3 tools/audit_accessibilite.py` → `07_QA/05_AUDIT_ACCESSIBILITE_STATIQUE.md` | 0 non-conformité bloquante ; 63 `<title>` > 65 car. (indicatif SEO) |

## 8. Contacts des scripts de recette

- `07_QA/02_SCRIPTS_RECETTE.md` : scripts pas à pas en préproduction (blocs A à H : structure/navigation, formulaire, pages sans formulaire, paramètres D1, consentement, SEO technique, assets, rollback), jeu de données fictif et conditions go/no-go.
- Statut : **rédigés, prêts à exécuter** dès que l'URL de préproduction (D10) et un endpoint de test (D6) seront disponibles.
