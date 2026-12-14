# PARCOURS DE CONVERSION — État et spécification

## 1. Parcours existants (tels qu’implémentés dans `script.js`)
- Formulaire injecté dans `#demande` sur les 43 pages : **2 étapes** — 1) Votre besoin (2 questions issue de `#topic-form-data` pour 36 pages ou de la config de page pour 7 pages) ; 2) Vos coordonnées (nom, entreprise, e-mail, téléphone, consentement).
- Vérification du téléphone par SMS obligatoire par défaut (widget `sms-verification.js`, code à 6 chiffres, renvoi après 120 s).
- Envoi vers CRM (`crmEndpoint`, mode `nocors`) **et/ou** Google Sheets (`sheetsEndpoint`), confirmation affichée uniquement si une des destinations répond avec un succès vérifiable.
- Messages d’état : « Envoi en cours… », succès « Votre demande a été transmise au service configuré… », échec « Nous n’avons pas pu confirmer la transmission… ».
- CTA : bouton du héros (`#demande`), bouton d’en-tête (`#demande`), bloc CTA milieu et fin injectés par script (`conversion-cta`), CTA collant mobile (`sticky-compare-cta`).

## 2. Écarts avec le cahier des charges (§ 4 et § 8)
| Exigence | État | Action proposée |
|---|---|---|
| Étapes nommées et événements `form_step` | Non émis | Ajouter `form_step` (étape 1/2) et `form_start` |
| Événements `form_submit_failure`, `form_error` | Absents | Ajouter sur échec réseau/validation |
| Événement de succès après confirmation réelle uniquement | Conforme | Conserver |
| Conservation des `ltm_*`/`gclid`/`msclkid` pendant tout le parcours | **Non conforme avant consentement** | Arbitrage D1 |
| Préremplissage (métier, type de local, besoin) | Absent | Prévoir via paramètres d’URL et champs cachés (phase 5) |
| Diagnostic en 4 étapes | Non développé (« Parcours à développer ») | Spécifier après validation D2/D6 |
| Formulaire intégré au hub si le parcours le justifie | Intégré sur toutes les pages | Arbitrer par type de page (D2) |
| Consentement distinct du marketing | Un seul consentement de traitement de la demande | Ajouter un consentement marketing séparé si nécessaire (D11, validation juridique) |
| Gestion des doubles soumissions | `dataset.submitting` bloque pendant l’envoi | Compléter par un idempotent `leadId` (déjà généré) et un retour visuel |
| Reprise après échec | Bouton réactivé | Conserver |

## 3. Spécification du diagnostic « à développer » (feuille 3, lignes 14–15)
- Étape 1 : activité (secteur, métier, statut).
- Étape 2 : taille et statut (effectif, ancienneté, TNS/assimilé).
- Étape 3 : locaux, besoins (types de locaux, besoins prioritaires ; besoins complémentaires proposés sans présélection).
- Étape 4 : coordonnées et transmission (consentement explicite, vérification SMS, envoi).
- Étape 5 : confirmation réelle (message de succès uniquement après réponse serveur).
Aucune transmission réelle ne sera branchée sans contrat d’API validé (D6).

## 4. Destinations de conversion
| Page | Destination actuelle | LP SEA connue | Décision attendue |
|---|---|---|---|
| Toutes pages (formulaire intégré) | CRM + Sheets | — | D2 / D6 |
| Loi Madelin / TNS | Formulaire intégré | `assurance-tns-pro-v2-adw` | Faut-il rediriger ou conserver le formulaire ? (D2/D7) |
| Protection sociale collective | Formulaire intégré | `protection-sociale-collective` | Idem |
| Consultant / société de conseil | Page à créer | `assurance-consultant-societe-conseil-v2` | Idem |
| Agriculture | Page à créer | `assurance/agriculteur` | Idem |
