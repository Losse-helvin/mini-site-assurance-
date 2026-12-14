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
