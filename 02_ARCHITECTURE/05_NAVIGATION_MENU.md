# NAVIGATION ET MENU — Proposition à valider

## 1. Menu cible (recommandation de la feuille « Benchmark et recommandations »)
`Assurances à comparer | Votre métier | Votre entreprise | Votre besoin | Conseils` + accès direct aux LP via méga-menu et raccourcis ; CTA « Demander des devis ».

## 2. État existant
- En-tête existant : menu à 3 panneaux (« Protection de l’activité », « Assurance du dirigeant », « Assurance des salariés ») + 2 liens directs (« Assurance-crédit », « Outre-mer ») + bouton « Préparer ma demande ».
- Le panneau « Protection de l’activité » liste 6 liens sur 11 (multirisque, locaux, véhicules, RC pro, environnementale, cyber). Le panneau « Assurance du dirigeant » liste 10 liens (protection sociale TNS, complémentaire santé, prévoyance, retraite/PER, responsabilité du dirigeant, loi Madelin, maintien des revenus, professions libérales). Le panneau « Assurance des salariés » liste 6 liens (santé collective, prévoyance collective, retraite collective, épargne salariale, protection des personnes).
- En-tête identique sur 36 pages ; variantes mineures sur 7 pages (dont `index.html`, `comparatifs.html`, et les 5 pages à formulaire dédié).

## 3. Écarts entre l’existant et la cible
| Élément cible | État existant | Action proposée (non bloquante tant que D3/D4 ne sont pas tranchées) |
|---|---|---|
| « Assurances à comparer » avec 3 univers | Pas de rubrique « Assurances à comparer » ; univers Protection sociale et Épargne/retraite absents | Créer les rubriques/univers (fichiers plats) et rassembler les liens |
| « Votre métier » | Pas de rubrique ; pages métiers éparses | Créer la rubrique ; y rattacher les pages métiers existantes et futures |
| « Votre entreprise » | Pas de rubrique ; `assurance-entreprise.html` existe | Repositionner `assurance-entreprise.html` en rubrique + 4 profils |
| « Votre besoin » | Absent | Créer la rubrique + 4 pages intention |
| « Conseils » | Partiellement couvert par `comparatifs.html` + guides existants | Créer la rubrique et les 6 guides prévus |
| Accès direct aux offres via méga-menu | Partiel | Compléter les panneaux sans supprimer les liens actuels |
| Assurance-crédit / Outre-mer | Présents dans le menu mais absents de la Feuille 1 | Conserver dans le menu ; arbitrage D4 |
| Pages légales / à propos | Absentes du menu et du site | Ajouter un bloc pied de page + rubrique Informations |

## 4. Proposition de transition (sans casse)
1. **Étape transitoire (réversible)** : conserver les 3 panneaux existants et ajouter, sans rien retirer, un panneau « Nos rubriques » ou une barre secondaire vers les futures rubriques.
2. **Étape cible (après validation D3/D4)** : basculer vers le menu cible en 5 entrées, en conservant tous les liens actuels dans les panneaux.
3. Ne pas modifier les intitulés des liens qui pointent vers une LP SEA ou une page en production sans validation.

## 5. Accessibilité / mobile (exigences)
- Bouton menu mobile avec `aria-expanded`, fermeture par Échap, focus visible (déjà implémentés dans `script.js`).
- Lien d’évitement « Aller au contenu » à ajouter sur les 42 pages qui en sont dépourvues (seule `index.html` en dispose actuellement, sous forme de conteneur vide `#skip-link-component` — à vérifier).
- Cibles tactiles ≥ 44 px, méga-menu scrollable sur petit écran (limite `max-height:50vh` déjà présente dans `pages.css`).
