# Smoke tests préproduction (automatisables, lecture seule)

Scripts Bash/curl à exécuter **contre une URL de préproduction** (D10, À VALIDER) une fois le site déposé.
Ils vérifient uniquement ce qui est vérifiable sans navigateur : statuts HTTP, en-têtes, présence de balises,
absence de fuite de secrets. Les tests d'interaction (formulaire, consentement, SMS) restent dans
`07_QA/02_SCRIPTS_RECETTE.md` (exécution manuelle ou Playwright, outil non disponible dans cet environnement).

## Utilisation

```bash
export BASE="https://preprod.example.invalid/site-assurances"   # À VALIDER : URL réelle de préprod (D10)
bash 99_ANNEXES/SMOKE_TEST_PREPROD/smoke.sh
```

Le script échoue (code de sortie ≠ 0) à la première anomalie **bloquante** et écrit un compte rendu dans
`smoke-report.txt` à côté de lui. Aucune donnée réelle n'est envoyée ; aucun formulaire n'est soumis.

## Ce que le script vérifie

1. `sitemap.xml` : statut 200, en-tête XML, 124 `<loc>`, toutes les URL répondent 200.
2. `robots.txt` : statut 200, pas de `Disallow` sur les pages de conversion, référence au sitemap.
3. 12 pages clés : statut 200, `<!DOCTYPE html>`, `<title>`, unique `<h1>`, canonical, og:title, JSON-LD valide,
   skip-link et `#contenu`.
4. 3 pages `noindex, follow` (devis, rappel, diagnostic-assurances) : méta `robots` correcte.
5. En-têtes de sécurité : absence de `Server:` révélant une version en clair, présence de `Content-Type: text/html; charset=utf-8`
   sur une page HTML, compression (`Content-Encoding: gzip` ou `br`) sur `layout.css` et les pages.
6. Assets critiques : `assets/layout.css`, `assets/logo-comparateurpro.png`, `assets/hero.webp`, `style.css`, `pages.css`,
   `compare.css`, `script.js`, `sms-verification.js` répondent 200 et ont le bon type MIME.
7. Absence de secrets : aucun des marqueurs `AKIA`, `sk_live_`, `AIza`, `BEGIN PRIVATE KEY` dans le HTML/JS servi.
8. Absence de `http://` dans les balises `src`, `href`, canonical des pages examinées (hors liens externes attendus).
9. `sms-verification.js` / `script.js` : aucun endpoint pointant vers `localhost`, `127.0.0.1` ou un domaine d'exemple.
10. En-tête `X-Content-Type-Options`, `X-Frame-Options` ou `Content-Security-Policy` : signalé en avertissement
    (configuration serveur, non bloquant pour ce mini-site, à décider par l'exploitation).

## Limites connues
- Le socle de préproduction et l'URL ne sont pas encore connus : `BASE` est un paramètre obligatoire.
- La vérification `gzip` dépend de la configuration de l'hébergeur (peut produire un avertissement non bloquant).
- Les tests visuels, de consentement et de SMS ne sont pas couverts par ce script.
