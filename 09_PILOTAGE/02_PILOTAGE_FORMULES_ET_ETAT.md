# PILOTAGE DES LEADS — état de la feuille et formules documentées

## 1. État constaté de la feuille « Pilotage des leads »
- 22 colonnes : `Parcours / offre`, `Priorité`, `URL proposée`, `URL LP SEA existante`, `Période`, `Volume recherche (mensuel)`, `Partenaires actifs`, `Clics SEA`, `Dépense média (€)`, `Leads collectés`, `Leads acceptés`, `Leads facturés`, `Prix net / lead (€)`, `Autres coûts variables (€)`, `CPC (€)`, `Tx conversion`, `CPL collecté (€)`, `Tx acceptation`, `CPL accepté (€)`, `CA leads (€)`, `Marge contributive (€)`, `Taux de marge`.
- 80 lignes de parcours/offre (lignes 2 à 82).
- Seules les colonnes `Parcours / offre`, `Priorité` et `URL proposée` sont renseignées, plus 4 URL LP SEA existantes en colonne D.
- **Toutes les colonnes de performance sont vides.** Aucun volume, budget, partenaire, clic ou lead n’est disponible. Aucune valeur n’a été inventée ni estimée.
- Export fidèle : `09_PILOTAGE/01_PILOTAGE_LEADS_SOURCE.csv` (structure conservée, colonnes de performance vides).

## 2. Formules documentées (à appliquer uniquement avec des données réelles comparables)
| Indicateur | Formule | Conditions |
|---|---|---|
| CPC (€) | Dépense média / Clics SEA | Clics > 0 |
| Tx conversion | Leads collectés / Clics SEA | Clics > 0 |
| CPL collecté (€) | Dépense média / Leads collectés | Leads collectés > 0 |
| Tx acceptation | Leads acceptés / Leads collectés | Leads collectés > 0 |
| CPL accepté (€) | Dépense média / Leads acceptés | Leads acceptés > 0 |
| CA leads (€) | Leads facturés × Prix net / lead | Prix renseigné |
| Marge contributive (€) | CA leads − Dépense média − Autres coûts variables | Toutes données présentes |
| Taux de marge | Marge contributive / CA leads | CA leads > 0 |

## 3. Règles de pilotage
- Renseigner une période unique et comparable par ligne ; signaler les périodes incomplètes.
- Relier chaque ligne à une URL ou à un identifiant de parcours stable (colonne stable = `Parcours / offre` + `URL proposée`).
- Mesurer les leads **acceptés et facturés**, pas seulement les formulaires.
- Ne créer un tableau de bord qu’à partir de données réelles, accessibles et autorisées.
- Les priorités P1/P2 de la feuille sont indicatives et ne remplacent pas la validation business/partenaire/SEA.

## 4. Données manquantes à demander
- Exports SEA (clics, dépenses, conversions) par campagne/URL.
- Partenaires actifs par offre et critères d’acceptation.
- Volumes de recherche mensuels (source à confirmer).
- Leads collectés/acceptés/facturés et prix net par lead par période.
- Table de correspondance entre les URL proposées et les URL réelles des campagnes.
