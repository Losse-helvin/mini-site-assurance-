# Vérification des 4 LP SEA fournies (point D7)

**Date du relevé :** 14 décembre 2026 — **Mode :** lecture seule des pages publiques (aucune modification, aucune redirection, aucun raccordement au mini-site — arbitrage D2).
**Sources :** `https://www.comparateurpro.fr/assurance-tns-pro-v2-adw`, `https://www.comparateurpro.fr/protection-sociale-collective/`, `https://www.comparateurpro.fr/assurance-consultant-societe-conseil-v2/`, `https://www.comparateurpro.fr/assurance/agriculteur`.
**Détail structuré :** `01_AUDIT/05_FICHES_LP_SEA_VERIFIEES.csv` (données `tools/gen_lp_data.py`).

## Synthèse

| Ligne | LP | Statut | Formulaire | Consentement | Vérif. SMS | Page cible du mini-site |
|---|---|---|---|---|---|---|
| 30 | `assurance-tns-pro-v2-adw` | Accessible, complète | Multi-étapes (9 écrans) | Case « J’accepte / Je n’accepte pas », bloquante | Oui — code 6 chiffres, 10 min, usage unique | `loi-madelin.html` (complémentaire, pas équivalente) |
| 34 | `protection-sociale-collective/` | Accessible, complète | Multi-étapes | Case « J’accepte / Je n’accepte pas », bloquante | Oui | `protection-sociale-collective.html` (page d’information sans formulaire) |
| 60 | `assurance-consultant-societe-conseil-v2/` | Accessible, complète | 7 étapes | Case bloquante | Oui | `consultant.html` |
| 71 | `assurance/agriculteur` | Accessible, complète | Multi-étapes | Case bloquante | Oui | `agriculture.html` |

Les quatre LP sont **en ligne, fonctionnelles côté public** (formulaires multi-étapes, vérification par code SMS à 6 chiffres, écran de succès « Votre demande a bien été reçue ! »). Elles affichent des logos d’assureurs (Allianz, AXA, Generali, Groupama, Hiscox, MACIF, MMA, Mercer, Garance) et des allégations commerciales (« économisez jusqu’à 35 % », « +40 compagnies partenaires », « 48h délai moyen », « 0 € »).

## Constats

1. **URLs et paramètres de campagne** : aucune URL n’a été modifiée ou redirigée. Les paramètres `ltm_source`, `ltm_category`, `ltm_typ` sont consommés tels quels par les liens internes des LP (ex. `hellolead.pro/contact/?ltm_source=ADW_tns`, `ADW_protection_sociale_collective`, `ADW_agriculteur`). Les liens de campagne doivent rester intacts (D2/D10).
2. **Formulaires** : tous collectent des données personnelles (identité, e-mail, société, code postal, mobile) et exigent une case de consentement explicite avant envoi ; un code SMS est requis pour valider le mobile. Le **backend réel (endpoint, routage CRM, identifiant de formulaire)** n’est pas visible depuis la page publique : **À VALIDER** avec l’éditeur.
3. **Contenu** : les LP portent des articles éditoriaux et des promesses marketing (« jusqu’à 35 % »). Le mini-site ne reprend ni ces promesses ni les logos/chiffres non confirmés.
4. **Écarts de périmètre avec les pages cibles** :
   - LP 30 → `loi-madelin.html` : la LP cible toute la protection sociale individuelle TNS (santé, prévoyance, épargne-retraite) ; la page du mini-site est centrée loi Madelin.
   - LP 34 → `protection-sociale-collective.html` : la LP collecte des demandes ; la page du mini-site est une page d’information sans formulaire (par conception).
   - LP 60 → `consultant.html` : la LP couvre aussi la protection sociale individuelle et collective.
   - LP 71 → `agriculture.html` : la LP invoque une « conformité réglementaire sur la responsabilité civile obligatoire » — formulation à faire valider juridiquement.
5. **Tracking** : impossibles à auditer côté public (GTM/consentement de la LP) — **À VALIDER**. Aucun événement ni endpoint n’a été simulé.

## Décisions appliquées

- **D2** respecté : aucune LP n’est raccordée au mini-site, aucun formulaire du mini-site ne pointe vers une LP.
- **D3/D4** respectés : les URLs SEA existantes restent intactes.
- Aucune donnée n’a été inventée : les faits proviennent des pages publiques ; le backend et le routage CRM restent marqués « À VALIDER ».

## À valider (D5, D6, D7, D9)

- **D5** : règle d’indexation des 4 LP (`noindex` si dédiées aux campagnes, indexable sinon). Recommandation provisoire : `noindex, follow` tant que le backend et le consentement analytics ne sont pas audités.
- **D6** : documenter pour chaque LP l’endpoint réel, le routage CRM et l’identifiant de formulaire (à recouper avec `06_TRACKING_CRM/01_PLAN_MARQUAGE.md`).
- **D7** : validation des allégations (« jusqu’à 35 % », « +40 compagnies », logos partenaires) et de la mention réglementaire de la LP agriculteur.
- **D9** : liste nominative des partenaires à confirmer avant publication sur `partenaires-transparence.html`.
- Option à étudier : faire pointer les boutons de demande de devis des pages `loi-madelin.html`, `consultant.html`, `agriculture.html` et `protection-sociale-collective.html` vers la LP correspondante (ou vers `devis.html` du mini-site une fois le CRM raccordé), sans jamais modifier l’URL de campagne.

## Tests

- Récupération des 4 pages publiques : HTTP OK, contenu complet lu (2 chunks chacune).
- `python3 tools/check_site.py` : 127 pages, 0 erreur, 0 avertissement (inchangé, aucune LP intégrée).
- Aucun test de soumission de formulaire effectué (aucune donnée réelle envoyée).

## Prochaine étape

1. Faire valider par l’éditeur le backend/routage des 4 LP (D6/D7) et la règle d’indexation (D5).
2. Décider de la stratégie d’aiguillage des pages « demande de devis » du mini-site (LP existante vs `devis.html`).
3. Poursuivre la QA et la préparation de la mise en production (`08_DEPLOYMENT/01_GUIDE_DEPLOIEMENT_ROLLBACK.md`).
