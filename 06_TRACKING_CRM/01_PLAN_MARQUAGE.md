# PLAN DE MARQUAGE — TRACKING ET CRM (proposition, Phase 2/7)

## 1. Inventaire de l’existant
### Paramètres conservés dans les liens internes et la session
`source`, `categorie`, `user`, `utm_source`, `utm_medium`, `utm_campaign`, `utm_content`, `utm_term`, `utm_id`, `utm_category`, `utm_user`, `ltm_source`, `ltm_category`, `ltm_typ`, `ltm_user`, `gclid`, `gbraid`, `wbraid`, `fbclid`, `msclkid`, `ttclid`.
- Clés « marketing » (soumises au consentement marketing) : `gclid`, `gbraid`, `wbraid`, `fbclid`, `msclkid`, `ttclid`.
- Clés « analytics » (soumises au consentement analytics) : les autres.
- Stockage : sessionStorage `comparateurpro_attribution_v1` (filtré selon consentement) ; consentement : localStorage `comparateurpro_cookie_choice_v1`.
- **Écart résorbé (D1 — arbitré le 14/12/2026)** : les paramètres de campagne sont désormais conservés dans les liens internes et la session avec ou sans consentement (aucune suppression, aucune valeur existante écrasée). La transmission au CRM/Sheets et les événements analytics restent filtrés par le consentement au moment de l’envoi.

### Analytics
- `dataLayer`/`gtag` initialisés dans `script.js` ; consentement par défaut `denied` ; GTM `GTM-53SH7D7F` chargé dynamiquement après consentement (`ensureGtmLoaded`).
- Aucun GTM/GA4 dans le HTML statique → pas de double chargement constaté.
- Bannière de cookies injectée en JS (3 choix : tout refuser, enregistrer, tout accepter ; cases mesure d’audience et publicité).

### Événements actuellement émis (uniquement si consentement analytics = true)
| Nom actuel | Déclencheur | Données | Équivalent cahier des charges |
|---|---|---|---|
| `referral_form_view` | Formulaire visible à 25 % | `referral_category` | — (ajout) |
| `referral_form_start` | Premier `input` dans le formulaire | `referral_category` | `form_start` |
| `referral_form_submit_attempt` | Soumission | `referral_category` | `form_submit_attempt` |
| `referral_cta_click` | Clic sur un lien `#demande` | `cta_location` | `click_cta` |
| `formulaire_lead` | Succès confirmé | `form_id`, `form_name`, `lead_type`, `telephone_verifie`, `categorie`, `submission_duration_ms` | `form_submit_success` / `lead_confirmation` |
| `sms_verification_success` | Numéro vérifié | `verification_duration_ms` | — (ajout) |
| `form_step` | Passage d’étape (1→2) | `form_id`, `step_number`, `step_name` | `form_step` (ajouté) |
| `form_error` | Erreur de validation d’un champ | `form_id`, `field_name`, `error_type` | `form_error` (ajouté) |
| `form_submit_failure` | Échec réseau / réponse non confirmée | `form_id`, `failure_reason` | `form_submit_failure` (ajouté) |

### Endpoints
| Usage | URL | Mode | Confirmation |
|---|---|---|---|
| CRM | `https://mc.hellolead.pro/mon_compte/api/webflow/get_information.php` | `nocors` (sendBeacon/fetch keepalive) | **Non confirmable** → le code rejette la livraison comme « non confirmée » |
| Google Sheets | `https://script.google.com/macros/s/AKfycbwrCb9-…/exec` | CORS, `application/x-www-form-urlencoded` | Oui si `{status:"ok"}` |
| SMS | `https://mc.hellolead.pro/mon_compte/api/smspartner/envoi_code_verification.php` | CORS, `URLSearchParams` (`action=envoyer_code|verifier_code`) | Oui (JSON lu même en 4xx/5xx) |

Identifiant de formulaire : `crmFormIdBase = a90175559945824` + suffixe (`a` défaut, `b` protection-activité, `c` dirigeant, `d` salariés, `e` crédit, `f` outre-mer). Téléphone vérifié transmis via `telephone_verifie` (alimenté par `sms-verification.js`).

### Champs transmis au CRM (`data`)
`tracking` (filtré selon consentement) + champs du formulaire + `nom`, `prenom` (vide), `nom_complet`, `societe`, `mail`, `telephone_verifie`, `categorie`, `source`, `categorie_page`, `page_url`, `date_demande`, `consentement: 'oui'`. Enveloppe : `{ payload: { formId, id, data } }`.

### Champs transmis à Google Sheets
`form_id`, `id_lead`, `categorie_page`, `civilite` (vide), `nom`, `prenom`, `nom_complet`, `societe`, `mail`, `telephone`, `telephone_verifie`, `besoin`, `solution`, `source`, `page_url`, `date_demande`, `consentement`, + paramètres de tracking non vides.

## 2. Convention d’événements cible (proposition — à valider D11)
Conserver les noms existants pendant la transition (ne pas casser les tableaux de bord GTM existants) et ajouter les événements manquants :

| Événement cible | Déclencheur | Paramètres (aucune donnée personnelle) |
|---|---|---|
| `page_view` | Chargement de page (GA4) | `page_path`, `page_type` |
| `click_cta` | Clic sur un CTA (`#demande`, LP, téléphone) | `cta_id`, `cta_location`, `page_type` |
| `form_start` | Premier champ modifié (mappé depuis `referral_form_start`) | `form_id`, `category` |
| `form_step` | Passage d’étape | `form_id`, `step_number`, `step_name` |
| `form_error` | Erreur de validation d’un champ | `form_id`, `field_name`, `error_type` |
| `form_submit_attempt` | Clic sur Envoyer (mappé depuis `referral_form_submit_attempt`) | `form_id`, `category` |
| `form_submit_success` | Réponse serveur positive confirmée | `form_id`, `category`, `submission_duration_ms`, `telephone_verifie` — émis une seule fois |
| `form_submit_failure` | Échec réseau, timeout, réponse non confirmée | `form_id`, `failure_reason` |
| `lead_confirmation` | Affichage de la confirmation réelle | `form_id` |

Règles : jamais de nom, e-mail, téléphone, entreprise dans les événements analytics ; succès déclenché une seule fois après confirmation serveur ; aucun événement de succès sur erreur.

## 3. Mapping URL / paramètres / événements / champs CRM
| Source | Paramètres conservés | Transmis au CRM / Sheets |
|---|---|---|
| Arrivée SEA | `ltm_source`, `ltm_category`, `ltm_typ`, `gclid`, `msclkid`, `utm_*` | Oui, tels quels, dans `data` et dans Sheets |
| Navigation interne | Tous les paramètres de la session | Oui (sous réserve D1) |
| Formulaire | `besoin`, `solution`, coordonnées, `consentement` | Oui |
| Vérification SMS | `telephone_verifie` (`oui`/`non`) | Oui |

## 4. Plan de test tracking (à exécuter en environnement non productif avec données fictives)
| Test | Résultat attendu | État |
|---|---|---|
| Accès direct sans paramètre | Page fonctionnelle, valeurs non renseignées propres | À tester |
| Accès avec `ltm_source`/`ltm_category`/`ltm_typ` | Paramètres conservés pendant le parcours et envoyés au formulaire | Code réalisé (D1 tranché) — À tester en navigateur |
| Accès avec `gclid`/`msclkid` | Identifiants préservés, transmis au CRM uniquement avec consentement marketing | Code réalisé (D1 tranché) — À tester en navigateur |
| Navigation interne | Paramètres non perdus avant conversion | Code réalisé (D1 tranché) — À tester en navigateur |
| Soumission réussie (endpoint réel) | Événement de succès unique après réponse positive | À tester — D6 (endpoint réel non vérifiable) |
| Erreur de validation / réseau | Aucun événement de succès ; `form_error`/`form_submit_failure` émis si consentement analytics ; erreur visible | Code réalisé — À tester |

## 5. Blocages et limites
- Aucun endpoint réel n’a été appelé depuis cet environnement (pas de test réel, aucune donnée personnelle réelle utilisée).
- Le contrat d’API CRM (schéma attendu, règles de routage, codes de réponse) n’est pas documenté dans le dépôt → à obtenir (D6).
- La conformité RGPD des mentions, du consentement et des durées de conservation doit être validée juridiquement (D8).
- Le DPO `dpo@hellolead.pro` cité dans le cahier des charges doit être confirmé avant publication.

## 6. État de mise en œuvre au 14/12/2026

### Ce qui est en place dans `site-assurances_02/script.js`
- Conservation de tous les paramètres de campagne dans les liens internes et la session (`comparateurpro_attribution_v1`), avec ou sans consentement, sans écrasement d’une valeur existante (D1).
- Consentement `denied` par défaut ; GTM `GTM-53SH7D7F` chargé uniquement après consentement analytics ; `gtag('consent','update')` pour analytics et marketing.
- Événements émis uniquement si consentement analytics : `referral_form_view`, `referral_form_start`, `referral_form_submit_attempt`, `form_step`, `form_error`, `form_submit_failure`, `referral_cta_click`, `formulaire_lead`, `sms_verification_success`.
- Pages sans formulaire (`data-lead-form="off"`, 14 pages) : aucun événement de formulaire, aucun CTA sticky.
- Transmission : CRM (`nocors` — succès non confirmable) et Google Sheets (CORS, `{status:"ok"}`) en `Promise.any`, donc le succès exige au moins une réponse confirmée ; aucun événement `formulaire_lead` sans confirmation.
- Aucun nom, e-mail, téléphone ou entreprise dans les événements analytics (vérifié dans le code).

### Spécification opérationnelle GTM / GA4
- `06_TRACKING_CRM/02_SPECIFICATION_GTM_GA4.md` (14/12/2026) : variables, déclencheurs, balises GA4, mapping vers la convention cible (D11), dimensions personnalisées et recette GTM G1–G11. Rien n'est créé dans GTM par le dépôt : la configuration se fait dans `GTM-53SH7D7F` par un humain, l'identifiant GA4 (`G-…`) reste à fournir.

### Points ouverts
- **D6** : contrat d’API CRM (schéma, codes de réponse, mode CORS) — le mode `nocors` ne permet pas de confirmer la livraison ; à documenter.
- **D11** : validation de la convention d’événements cible (les noms existants sont conservés ; les alias `form_start`/`form_submit_attempt`/`form_submit_success`/`click_cta` ne sont pas émis en double pour ne pas casser les tableaux de bord GTM).
- **D9** : catégories réellement disponibles chez les partenaires.
- Test de bout en bout avec endpoints réels : à faire en préproduction.
