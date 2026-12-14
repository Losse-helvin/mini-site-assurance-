# SCRIPTS DE RECETTE — PRÉPRODUCTION (T9/T10 du plan de tests)

Document opérationnel à exécuter dans un environnement **non productif**, avec des **données fictives** uniquement.
Aucune soumission réelle vers un CRM, aucun envoi de SMS réel, aucune donnée personnelle.

Prérequis :
- préproduction accessible (URL à renseigner, D10) ;
- endpoints de test (ou `window.COMPARATEURPRO_CONFIG` avec `requireSmsVerification: false`, `smsEndpoint`/`crmEndpoint`/`sheetsEndpoint` vides ou de test) ;
- navigateur récent + console développeur ; GTM activé seulement pour les tests de consentement.

## Jeu de données de test

| Champ | Valeur fictive |
|---|---|
| Prénom / nom | Test Recette / QA |
| E-mail | recette-qa@example.invalid |
| Société | Société Exemple QA |
| Téléphone | 06 00 00 00 00 (ne jamais lancer de vrai SMS vers un numéro réel) |
| Activité | Services, conseil et numérique |
| Besoin | Plusieurs protections à comparer |

URL de test type :
`https://<preprod>/site-assurances/plombier.html?ltm_source=ADW_TEST&ltm_category=462&ltm_typ=typ-categories&utm_source=qa&utm_medium=test`

---

## Bloc A — Structure, navigation et accessibilité (T10)

| # | Action | Attendu | OK/KO |
|---|---|---|---|
| A1 | Ouvrir `index.html` | Page chargée, logo et menu visibles, 0 erreur dans la console | |
| A2 | Cliquer sur les 5 rubriques du menu (desktop, souris et clavier Tab + Entrée) | Chaque mega-menu s'ouvre ; le bouton passe `aria-expanded="true"` ; Échap ferme et rend le focus | |
| A3 | Menu mobile (≤ 650 px) | Bouton ☰ ouvre la navigation verticale, ☰ devient × ; clic sur un lien la referme | |
| A4 | Se déplacer dans le menu avec Tab | Lien d'évitement « Aller au contenu principal » visible au premier Tab, mène à `#contenu` | |
| A5 | Vérifier qu'une page a un seul `<h1>` et un fil d'Ariane cohérent | Oui, sur 3 pages au choix (une rubrique, une offre, une légale) | |
| A6 | Vérifier la page `mentions-legales.html` | Textes Hellodevis/OVH présents, encarts « À VALIDER » visibles uniquement pour TVA, directeur de publication, RC pro | |
| A7 | Contrôler le responsive sur 3 largeurs : 1440, 768, 375 px | Pas de débordement horizontal, textes lisibles, images non déformées | |

## Bloc B — Pages avec formulaire (T6/T9)

Pages d'échantillon : `devis.html`, `plombier.html`, `assurances.html`, `changement`… (`changer-assurance-professionnelle.html`), `rappel.html`.

| # | Action | Attendu | OK/KO |
|---|---|---|---|
| B1 | Ouvrir `plombier.html` | Le formulaire s'affiche dans le hero à droite ; l'URL contient `#demande` si on clique sur le CTA | |
| B2 | Vérifier le texte de note du hero | « ComparateurPro facilite la mise en relation… Aucune proposition n'est garantie. » | |
| B3 | Passer à l'étape 2 sans remplir les champs | Messages de validation visibles, pas de passage d'étape | |
| B4 | En dataLayer (consentement analytics accordé), vérifier `form_step` | Émis avec `form_id`, `step_number`, `step_name` | |
| B5 | Remplir les deux champs de l'étape 1 puis étape 2 avec le jeu de données fictif | Passage fluide, focus géré, compteur de progression visible | |
| B6 | Tenter d'envoyer sans cocher la case de consentement | Envoi bloqué, message explicite, aucun événement `formulaire_lead` | |
| B7 | Cocher le consentement, cliquer « Envoyer ma demande » avec un endpoint de test qui répond en succès | Message de succès affiché **uniquement après réponse confirmée** ; événement `formulaire_lead` émis une fois | |
| B8 | Simuler un échec réseau (mode hors ligne ou endpoint qui répond 500) | Message d'échec visible, événement `form_submit_failure` émis, aucun `formulaire_lead` ; bouton réactivé | |
| B9 | Recharger et refaire un envoi | Aucun double envoi, le formulaire reste utilisable | |
| B10 | Vérifier la vérification SMS si activée | Code 6 chiffres demandé, `sms_verification_success` émis après validation, `telephone_verifie` = oui dans les données transmises | |

## Bloc C — Pages sans formulaire (14 pages, `data-lead-form="off"`)

Pages d'échantillon : `mentions-legales.html`, `confidentialite.html`, `assistance.html`, `qui-sommes-nous.html`, `partenaires-transparence.html`.

| # | Action | Attendu | OK/KO |
|---|---|---|---|
| C1 | Ouvrir la page | Aucun formulaire de lead injecté dans le DOM (`#demande form` absent) | |
| C2 | Vérifier le CTA d'en-tête « Préparer ma demande » | Le lien pointe vers `devis.html` (et non `#demande`) | |
| C3 | Vérifier l'absence de CTA sticky en bas et de CTA mid/end | Aucun `.sticky-compare-cta`, aucun `.conversion-cta` injecté | |
| C4 | Vérifier la note du hero | Texte « service de mise en relation… ne vend ni ne gère aucun contrat » (pas la mention de non-garantie) | |
| C5 | Naviguer depuis cette page vers une page avec formulaire | Le formulaire s'affiche normalement | |

## Bloc D — Conservation des paramètres de campagne D1 (T3)

| # | Action | Attendu | OK/KO |
|---|---|---|---|
| D1 | Arriver sur `plombier.html` avec les paramètres du jeu de test **sans consentement** | URL d'arrivée intacte | |
| D2 | Cliquer dans le menu vers `btp.html` | L'URL cible contient `ltm_source`, `ltm_category`, `ltm_typ`, `utm_source`, `utm_medium` (aucun n'est supprimé) | |
| D3 | Cliquer vers une autre page puis revenir | Les paramètres sont toujours présents et la valeur d'origine n'est pas écrasée | |
| D4 | Vérifier `sessionStorage.comparateurpro_attribution_v1` | Contient tous les paramètres de campagne collectés | |
| D5 | Ajouter `gclid=test123` à l'URL d'arrivée, **sans consentement marketing** | Le paramètre reste dans les liens internes ; vérifier qu'il n'est **pas** inclus dans la charge transmise au CRM | |
| D6 | Accorder le consentement marketing via le bandeau | Les identifiants publicitaires sont désormais disponibles pour la transmission et les événements | |
| D7 | Ouvrir un lien interne qui possède déjà un paramètre (ex. `?ltm_source=AUTRE`) | La valeur existante est conservée, pas écrasée par celle de la session | |
| D8 | Créer un lien avec un paramètre non suivi (`?foo=bar`) | Le paramètre est préservé tel quel dans le lien interne | |

## Bloc E — Consentement et traceurs (cookies)

| # | Action | Attendu | OK/KO |
|---|---|---|---|
| E1 | Première visite, aucun choix enregistré | Bandeau de cookies visible ; GTM non chargé tant qu'aucun consentement | |
| E2 | Cliquer « Tout refuser » | Aucun script GTM chargé, aucun événement analytics, le choix est mémorisé (localStorage `comparateurpro_cookie_choice_v1`) | |
| E3 | Recharger la page | Aucun bandeau ; le refus est respecté | |
| E4 | Cliquer sur « Cookies » en bas de page, accepter la mesure d'audience seule | GTM chargé, `gtag('consent', 'update', {analytics_storage:'granted'})`, publicité toujours refusée | |
| E5 | Retirer le consentement | Plus aucun événement émis, identifiants publicitaires non transmis, choix mis à jour | |
| E6 | Vérifier le formulaire avec tous les cookies refusés | Le formulaire reste pleinement fonctionnel | |

## Bloc F — SEO technique

| # | Action | Attendu | OK/KO |
|---|---|---|---|
| F1 | Vérifier `robots.txt` et `sitemap.xml` à l'URL de préproduction | Accessibles, sitemap valide (124 URL), 3 pages de conversion absentes | |
| F2 | Ouvrir `devis.html`, `rappel.html`, `diagnostic-assurances.html` | `<meta name="robots" content="noindex, follow">` présent, canonical auto-référent | |
| F3 | Ouvrir une page de contenu (ex. `plombier.html`) | Canonical `https://www.comparateurpro.fr/site-assurances/plombier.html`, OG `og:title/description/url/image` présents | |
| F4 | Vérifier le JSON-LD d'une page | WebPage + BreadcrumbList (+ FAQPage si la page a une FAQ) valides dans le validateur Schema.org | |
| F5 | Vérifier une page sans FAQ | Pas de FAQPage ; aucun avertissement de données structurées | |

## Bloc G — Performance et assets

| # | Action | Attendu | OK/KO |
|---|---|---|---|
| G1 | Compter les requêtes réseau sur une page de contenu | 3 CSS, 2 JS, 1 image hero, 1 logo, 1 police, pas de ressource manquante (404) | |
| G2 | Vérifier que les 5 JPG non utilisés ne sont pas chargés | Aucune requête vers `business.jpg`, `commercant.jpg`, `droit.jpg`, `hero.jpg`, `sante.jpg` | |
| G3 | Vérifier `index.html` | `layout.css` (1,2 Mo) est bien chargé ; aucune erreur CSS | |

## Bloc H — Workflow et rollback (documentaire)

| # | Action | Attendu | OK/KO |
|---|---|---|---|
| H1 | Tester la procédure de rollback sur la préproduction | Restauration de l'archive < 15 min, 5 URL clés en 200 | |
| H2 | Vérifier qu'aucune redirection 301 n'est créée par le déploiement | Aucun code 301/302 ajouté | |

---

## Grille de résultats (à remplir à l'exécution)

| Bloc | Cas | OK | KO | Commentaire |
|---|---|---|---|---|
| A | A1–A7 | | | |
| B | B1–B10 | | | |
| C | C1–C5 | | | |
| D | D1–D8 | | | |
| E | E1–E6 | | | |
| F | F1–F5 | | | |
| G | G1–G3 | | | |
| H | H1–H2 | | | |

## Conditions de sortie (go/no-go préproduction → production)

- Tous les blocs A, C, D, E, F sans KO.
- Bloc B : B6, B7, B8 obligatoirement OK (aucune fausse confirmation).
- Bloc G : aucune ressource manquante.
- H1 validé (rollback testé).
- Accord écrit de validation humaine (cahier des charges § 15).
