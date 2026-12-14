# SPÉCIFICATION GTM / GA4 — à implémenter dans le conteneur `GTM-53SH7D7F` (point D11)

Document de travail rédigé le 14/12/2026 à partir du code réellement présent dans
`site-assurances_02/script.js` et `site-assurances_02/sms-verification.js`, et de
`06_TRACKING_CRM/01_PLAN_MARQUAGE.md`. **Rien n'est créé dans GTM par ce dépôt** :
la création des balises, déclencheurs et variables se fait dans l'interface GTM par un humain,
avec des droits sur le conteneur.

## 1. Prérequis techniques constatés dans le code

| Élément | Valeur dans le code | Conséquence GTM |
|---|---|---|
| Conteneur chargé | `gtmId: 'GTM-53SH7D7F'`, `ensureGtmLoaded()` | Le conteneur n'est injecté **qu'après consentement** analytics **ou** marketing (`gtm.js` poussé dans `dataLayer`, script `googletagmanager.com/gtm.js` ajouté). |
| Consentement par défaut | `gtag('consent','default', …)` avec `analytics_storage: denied`, `ad_storage: denied`… | Utiliser dans GTM les déclencheurs basés sur le consentement (Consent Mode v2) ou le déclencheur « Custom Event » déjà conditionné par le code. |
| Mise à jour du consentement | `gtag('consent','update', { analytics_storage, ad_storage, ad_user_data, ad_personalization })` | Les balises GA4/Ads doivent respecter le Consent Mode. |
| Événements `dataLayer` | `window.dataLayer.push({ event: <nom>, page_path, … })` uniquement si `COMPARATEURPRO_ANALYTICS_CONSENT === true` | Aucun événement n'arrive dans GTM sans consentement analytics : comportement voulu (D1). |
| GTM dans le HTML statique | aucun | Pas de double chargement : ne pas ajouter de snippet GTM dans les pages. |
| Stockage du choix | `localStorage['comparateurpro_cookie_choice_v1']` | Variable GTM « Consent Mode » lue par le tag GA4, ou déclencheur personnalisé si besoin. |
| Stockage de l'attribution | `sessionStorage['comparateurpro_attribution_v1']` | Ne **pas** transmettre les identifiants publicitaires (gclid, fbclid…) aux événements analytics : interdits dans les événements (règle § 2 du plan de marquage). |

## 2. Événements réellement émis par le code (état au 14/12/2026)

| `event` (dataLayer) | Émis depuis | Déclencheur métier | Paramètres poussés |
|---|---|---|---|
| `referral_form_view` | `script.js` | Formulaire visible à 25 % | `referral_category` |
| `referral_form_start` | `script.js` | Premier `input` dans le formulaire | `referral_category` |
| `referral_form_submit_attempt` | `script.js` | Clic sur le bouton d'envoi | `referral_category` |
| `form_step` | `script.js` | Passage d'étape 1 → 2 | `form_id`, `step_number`, `step_name` |
| `form_error` | `script.js` | Erreur de validation d'un champ | `form_id`, `field_name`, `error_type` |
| `form_submit_failure` | `script.js` | Échec réseau ou réponse non confirmée | `form_id`, `failure_reason` |
| `referral_cta_click` | `script.js` | Clic sur un lien `#demande` | `cta_location` |
| `formulaire_lead` | `script.js` | **Succès confirmé** (au moins une livraison confirmée : Sheets `{status:"ok"}` ou CRM) | `form_id`, `form_name`, `lead_type`, `telephone_verifie`, `categorie`, `submission_duration_ms` |
| `sms_verification_success` | `script.js` | Numéro vérifié après code SMS | `verification_duration_ms` |

Note : `page_path` est ajouté automatiquement à chaque événement poussé (~ ligne 482 de `script.js`).
Aucun événement `page_view` explicite n'est poussé : la vue de page est celle de GA4 configuré dans le conteneur.

## 3. Correspondance avec la convention cible (D11)

Les noms existants sont **conservés** pour ne pas casser les éventuels tableaux de bord.
Les alias cibles ne sont **pas émis en double** par le site : le mapping nom cible ← nom émis se fait dans GTM.

| Événement cible (cahier des charges) | Événement émis (site) | Traitement GTM proposé |
|---|---|---|
| `page_view` | (page vue GA4) | Balise GA4 « Configuration », sans événement personnalisé |
| `click_cta` | `referral_cta_click` | Balise GA4 événement nommé `click_cta` déclenchée sur `referral_cta_click` (ou nom conservé si un rapport existe) |
| `form_start` | `referral_form_start` | Balise GA4 événement `form_start` sur `referral_form_start` |
| `form_step` | `form_step` | Balise GA4 événement `form_step` (nom identique) |
| `form_error` | `form_error` | Balise GA4 événement `form_error` (nom identique) |
| `form_submit_attempt` | `referral_form_submit_attempt` | Balise GA4 événement `form_submit_attempt` sur `referral_form_submit_attempt` |
| `form_submit_success` | `formulaire_lead` | Balise GA4 événement `form_submit_success` + conversion GA4 (une seule émission par soumission, déjà garantie par le code) |
| `form_submit_failure` | `form_submit_failure` | Balise GA4 événement `form_submit_failure` (nom identique) |
| `lead_confirmation` | (affichage de la confirmation dans la page) | Optionnel : déclencheur « Custom Element » sur le bloc de succès, ou fusionner avec `formulaire_lead` |

**Décision à valider (D11)** : conserver un seul jeu de noms dans GA4 (recommandé : les noms cibles de la colonne 1, plus lisibles pour les rapports) en s'appuyant sur le mapping ci-dessus, sans jamais émettre deux fois le même événement.

## 4. Variables à créer dans GTM

| Type de variable | Nom GTM | Source | Usage |
|---|---|---|---|
| Variable de couche de données | `DL - referral_category` | `referral_category` | Tous les événements formulaire |
| Variable de couche de données | `DL - form_id` | `form_id` | Événements formulaire |
| Variable de couche de données | `DL - step_number` | `step_number` | `form_step` |
| Variable de couche de données | `DL - step_name` | `step_name` | `form_step` |
| Variable de couche de données | `DL - field_name` | `field_name` | `form_error` |
| Variable de couche de données | `DL - error_type` | `error_type` | `form_error` |
| Variable de couche de données | `DL - failure_reason` | `failure_reason` | `form_submit_failure` |
| Variable de couche de données | `DL - lead_type` | `lead_type` | `formulaire_lead` |
| Variable de couche de données | `DL - telephone_verifie` | `telephone_verifie` | `formulaire_lead` |
| Variable de couche de données | `DL - categorie` | `categorie` | `formulaire_lead` |
| Variable de couche de données | `DL - submission_duration_ms` | `submission_duration_ms` | `formulaire_lead` |
| Variable de couche de données | `DL - cta_location` | `cta_location` | `referral_cta_click` |
| Variable de couche de données | `DL - verification_duration_ms` | `verification_duration_ms` | `sms_verification_success` |
| Variable de couche de données | `DL - page_path` | `page_path` | Tous |
| Variable JavaScript | `JS - type de page` | `document.body.dataset.pageType` ou classe du `<main>` (À VALIDER : aucun attribut dédié n'existe dans les pages ; utiliser `window.location.pathname` découpé) | Dimension « type de page » |
| Variable Constante | `Const - mesure GA4` | (identifiant GA4 fourni par l'exploitation) | **À VALIDER — aucun identifiant GA4 n'est présent dans le dépôt** |
| Variable RegEx (table) | `RegEx - type de page` | table chemin → type (`accueil`, `hub`, `offre`, `metier`, `intention`, `guide`, `conversion`, `legal`) | Dimension « type de page » |

### Règle de non-collecte de données personnelles
Aucune variable ne doit exposer `nom`, `prenom`, `mail`, `telephone`, `societe`, `nom_complet`, ni les identifiants publicitaires (`gclid`, `fbclid`, `msclkid`, `ttclid`, `gbraid`, `wbraid`). Le code ne les pousse déjà pas dans les événements : ne rien ajouter en GTM.

## 5. Déclencheurs à créer

| Déclencheur GTM | Type | Condition | Événement(s) |
|---|---|---|---|
| `T - referral_form_view` | Événement personnalisé | `event` égal à `referral_form_view` | `referral_form_view` |
| `T - referral_form_start` | Événement personnalisé | `event` égal à `referral_form_start` | `referral_form_start` |
| `T - referral_form_submit_attempt` | Événement personnalisé | `event` égal à `referral_form_submit_attempt` | `referral_form_submit_attempt` |
| `T - form_step` | Événement personnalisé | `event` égal à `form_step` | `form_step` |
| `T - form_error` | Événement personnalisé | `event` égal à `form_error` | `form_error` |
| `T - form_submit_failure` | Événement personnalisé | `event` égal à `form_submit_failure` | `form_submit_failure` |
| `T - referral_cta_click` | Événement personnalisé | `event` égal à `referral_cta_click` | `referral_cta_click` |
| `T - formulaire_lead` | Événement personnalisé | `event` égal à `formulaire_lead` | `formulaire_lead` |
| `T - sms_verification_success` | Événement personnalisé | `event` égal à `sms_verification_success` | `sms_verification_success` |
| `T - toutes les pages (consenti)` | Vue de page | Toutes les vues de page | Balise GA4 de configuration (Consent Mode gère le blocage) |

Les déclencheurs « événement personnalisé » n'ont pas besoin de condition de consentement supplémentaire :
le code ne pousse les événements que si `COMPARATEURPRO_ANALYTICS_CONSENT === true`. Ajouter malgré tout
un contrôle de consentement dans la balise GA4 (Consent Mode v2) par défense en profondeur.

## 6. Balises à créer (GA4 uniquement dans ce lot)

| Balise | Type | Mesure | Déclencheur | Paramètres d'événement |
|---|---|---|---|---|
| `GA4 - Configuration` | Balise GA4 | Const - mesure GA4 (**À VALIDER**) | Toutes les pages | — |
| `GA4 - referral_form_view` | Événement GA4 | idem | `T - referral_form_view` | `category` ← `DL - referral_category` |
| `GA4 - form_start` | Événement GA4 | idem | `T - referral_form_start` | `category` ← `DL - referral_category` |
| `GA4 - form_submit_attempt` | Événement GA4 | idem | `T - referral_form_submit_attempt` | `category` ← `DL - referral_category` |
| `GA4 - form_step` | Événement GA4 | idem | `T - form_step` | `form_id`, `step_number`, `step_name` |
| `GA4 - form_error` | Événement GA4 | idem | `T - form_error` | `form_id`, `field_name`, `error_type` |
| `GA4 - form_submit_failure` | Événement GA4 | idem | `T - form_submit_failure` | `form_id`, `failure_reason` |
| `GA4 - click_cta` | Événement GA4 | idem | `T - referral_cta_click` | `cta_location` |
| `GA4 - lead_confirmation` (ou `form_submit_success`) | Événement GA4 | idem | `T - formulaire_lead` | `form_id`, `form_name`, `lead_type`, `telephone_verifie`, `categorie`, `submission_duration_ms` |
| `GA4 - sms_verification_success` | Événement GA4 | idem | `T - sms_verification_success` | `verification_duration_ms` |

**Conversions GA4 à marquer** : `form_submit_success` (ou `formulaire_lead` si le nom conservé est retenu).
Aucune autre conversion n'est proposée : ne pas marquer `form_start`, `form_step` ou `form_error` comme conversion.

**Balises Google Ads / Meta / autres** : hors périmètre de ce document. Si un pixel publicitaire est ajouté,
il devra respecter le consentement marketing (`COMPARATEURPRO_MARKETING_CONSENT`) et ne jamais recevoir de
données personnelles saisies dans le formulaire (règle du plan de marquage).

## 7. Dimensions personnalisées GA4 (administrer → dimensions personnalisées)

| Nom affiché | Portée | Paramètre d'événement | Auteur |
|---|---|---|---|
| Catégorie de page | Événement | `categorie` / `referral_category` | Événement |
| Type de page | Événement | `page_type` (variable JS/RegEx ci-dessus) | À créer côté balises ou via paramètre partagé |
| Étape de formulaire | Événement | `step_name` | Événement |
| Champ en erreur | Événement | `field_name` | Événement |
| Raison d'échec | Événement | `failure_reason` | Événement |
| Position du CTA | Événement | `cta_location` | Événement |

## 8. Recette GTM (à faire dans l'aperçu GTM, en préproduction, avec données fictives)

| # | Scénario | Attendu |
|---|---|---|
| G1 | Visite sans consentement | `gtm.js` non chargé, aucun événement poussé dans `dataLayer` (vérifier `window.dataLayer` dans la console) |
| G2 | Refus total | Idem G1 ; le choix est mémorisé dans `localStorage['comparateurpro_cookie_choice_v1']` |
| G3 | Acceptation « mesure d'audience » | `gtm.js` chargé, `gtag('consent','update')` avec `analytics_storage: granted` ; les balises GA4 reçoivent les événements |
| G4 | Acceptation « publicité » seule | GTM chargé ; GA4 respecte Consent Mode (`analytics_storage: denied`) |
| G5 | Parcours formulaire complet (données fictives) | Séquence : `referral_form_view` → `referral_form_start` → `referral_form_submit_attempt` → `formulaire_lead` (une seule fois, après succès confirmé) |
| G6 | Validation refusée (champ vide, consentement non coché) | `form_error` émis, aucun `formulaire_lead` |
| G7 | Panne réseau simulée (mode hors ligne ou endpoint bloqué) | `form_submit_failure` émis, aucun `formulaire_lead` |
| G8 | Vérification SMS | `sms_verification_success` émis après validation du code, jamais avant |
| G9 | Clic sur un CTA `#demande` | `referral_cta_click` avec `cta_location` renseigné |
| G10 | Retour sur le site après acceptation | Consentement mémorisé, pas de nouvelle bannière, événements émis normalement |
| G11 | Contrôle des paramètres | Aucun tableau de bord GA4 ne contient d'e-mail, téléphone, nom ou gclid dans les paramètres d'événement |

## 9. Ce qui reste à valider par un humain (D11)
- Identifiant de mesure GA4 (`G-XXXXXXXXXX`) — absent du dépôt.
- Choix définitif des noms d'événements dans GA4 : noms cibles de la colonne 1 ou noms émis aujourd'hui.
- Création effective des balises, déclencheurs et variables dans `GTM-53SH7D7F` (interface GTM, hors dépôt).
- Publication du conteneur (action irréversible côté GTM : validation explicite requise).
- Politique de conservation des données GA4 et lien avec la politique de confidentialité (D8).
