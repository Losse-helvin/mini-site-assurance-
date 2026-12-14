# GUIDE DE DÉPLOIEMENT ET ROLLBACK (préparatoire — aucune production effectuée)

## 1. Nature du site
- Site statique : HTML + CSS + JS + images + police, sans build ni dépendance framework.
- Racine servie : `site-assurances_02/` ; URL de production constatées dans les canonicals : `https://www.comparateurpro.fr/site-assurances/`.
- Dépendances externes au runtime (configurables dans `window.COMPARATEURPRO_CONFIG` avant `script.js`) :
  - `crmEndpoint`, `crmMode`, `crmFormIdBase`, `crmFormIds`, `source`
  - `sheetsEndpoint`
  - `smsEndpoint`, `requireSmsVerification`
  - `gtmId`, `privacyUrl`
- Secrets : **aucun secret dans le dépôt** (les endpoints sont publics). Aucune clé privée, aucun token.

## 2. Environnements
| Environnement | Emplacement proposé | Règle |
|---|---|---|
| Développement | dossier local / branche Git | `requireSmsVerification` et envoi réel désactivables via `window.COMPARATEURPRO_CONFIG` ; données fictives |
| Staging | sous-domaine ou répertoire protégé | Endpoints de test ou envoi désactivé ; `noindex` |
| Production | `/site-assurances/` | Déploiement uniquement après autorisation explicite |

## 3. Procédure de sauvegarde
- Sauvegarde initiale de référence : `00_BACKUP/site-assurances_02_origine_2026-12-14.tar.gz` (SHA-256 dans `00_BACKUP/sha256.txt`).
- Avant chaque déploiement : archiver le répertoire distant (`tar -czf backup-YYYYMMDD.tar.gz /site-assurances/`), conserver la copie hors du serveur.

## 4. Procédure de déploiement (à n’exécuter qu’après validation)
1. Vérifier que la recette est complète (`07_QA/`) et que toutes les décisions bloquantes sont levées.
2. Sauvegarder la production (étape 3).
3. Envoyer les fichiers modifiés/ajoutés uniquement (`rsync -av --checksum --exclude-from=.rsync-exclude`), **sans supprimer les fichiers distants existants**.
4. Vérifier : codes HTTP 200 des URL existantes, absence de redirections involontaires, sitemap, canonicals, formulaire (destination, consentement, SMS), tracking (`ltm_*`, `gclid`, `msclkid`), affichage mobile.
5. Ne publier aucune redirection permanente (301) avant validation des équipes trafic et CRM.

## 5. Procédure de rollback
1. Restaurer l’archive prise avant déploiement (remplacement du répertoire `/site-assurances/`).
2. Vider les caches serveur/CDN.
3. Vérifier 5 URL clés + un parcours de conversion complet.
4. Consigner l’incident et la cause dans `CHANGELOG.md`.
Délai cible de rollback : < 15 minutes (copie statique).

## 6. Configuration de production à confirmer (D10)
- Domaine et chemin exacts (constatés : `/site-assurances/`).
- Règle de conservation des URL existantes `*.html` (recommandée) vs URLs proposées par le classeur.
- Fichier `robots.txt` : à créer (accessible à la racine site ou `/site-assurances/robots.txt` selon l’hébergement).
- En-têtes de cache et compression (hébergeur).

## 7. Maintenance
- Mettre à jour `sitemap.xml` à chaque nouvelle page indexable.
- Relire les sources réglementaires (LOI Madelin, ANI, portabilité…) et afficher une date de mise à jour.
- Surveiller les erreurs de formulaire et les taux de succès par page.
