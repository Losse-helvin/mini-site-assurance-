#!/usr/bin/env bash
# Smoke tests préproduction — lecture seule, aucune soumission de formulaire.
set -u

if [ -z "${BASE:-}" ]; then
  echo "ERREUR : définir BASE (ex. BASE=https://preprod.exemple/ site-assurances) avant de lancer." >&2
  exit 2
fi
BASE="${BASE%/}"
REPORT="$(dirname "$0")/smoke-report.txt"
: > "$REPORT"
FAIL=0; WARN=0

log() { printf '%s\n' "$*" | tee -a "$REPORT"; }
fail() { FAIL=$((FAIL+1)); log "ÉCHEC   $*"; }
warn() { WARN=$((WARN+1)); log "AVERT.  $*"; }
ok()   { log "OK      $*"; }

http_code() { curl -s -o /dev/null -w '%{http_code}' -L --max-time 20 "$1"; }
fetch()     { curl -s -L --max-time 20 "$1"; }

log "== Smoke tests préproduction — $BASE — $(date -u +%Y-%m-%dT%H:%M:%SZ)"

# 1. sitemap.xml
sm_code="$(http_code "$BASE/sitemap.xml")"
[ "$sm_code" = "200" ] && ok "sitemap.xml 200" || fail "sitemap.xml statut $sm_code"
sm_body="$(fetch "$BASE/sitemap.xml")"
loc_count="$(printf '%s' "$sm_body" | grep -o '<loc>' | wc -l | tr -d ' ')"
[ "$loc_count" = "124" ] && ok "sitemap.xml : 124 <loc>" || fail "sitemap.xml : $loc_count <loc> (attendu 124)"
printf '%s\n' "$sm_body" | grep -o '<loc>[^<]*</loc>' | sed 's#</\?loc>##g' | while read -r u; do
  c="$(http_code "$u")"; [ "$c" = "200" ] || echo "URL sitemap en échec ($c) : $u"
done >> "$REPORT"

# 2. robots.txt
rb_code="$(http_code "$BASE/robots.txt")"
[ "$rb_code" = "200" ] && ok "robots.txt 200" || fail "robots.txt statut $rb_code"
rb="$(fetch "$BASE/robots.txt")"
printf '%s\n' "$rb" | grep -qi 'Sitemap:' && ok "robots.txt référence un sitemap" || warn "robots.txt sans ligne Sitemap:"
if printf '%s\n' "$rb" | grep -qiE 'Disallow:.*(devis|rappel|diagnostic-assurances)'; then
  fail "robots.txt contient un Disallow sur une page de conversion"
else
  ok "robots.txt : aucun Disallow sur les pages de conversion"
fi

# 3. Pages clés
PAGES="index.html comparatifs.html protection-sociale-tns.html assurance-entreprise.html
devis.html rappel.html diagnostic-assurances.html mentions-legales.html confidentialite.html
accessibilite.html qui-sommes-nous.html contact.html"
for p in $PAGES; do
  url="$BASE/$p"
  body="$(fetch "$url")"
  code="$(http_code "$url")"
  [ "$code" = "200" ] || { fail "$p statut $code"; continue; }
  printf '%s' "$body" | grep -qi '<!DOCTYPE html>' || fail "$p : pas de <!DOCTYPE html>"
  printf '%s' "$body" | grep -qi '<title>' || fail "$p : pas de <title>"
  h1="$(printf '%s' "$body" | grep -o '<h1' | wc -l | tr -d ' ')"
  [ "$h1" = "1" ] || fail "$p : $h1 <h1> (attendu 1)"
  printf '%s' "$body" | grep -qi 'rel="canonical"' || fail "$p : pas de canonical"
  printf '%s' "$body" | grep -qi 'property="og:title"' || fail "$p : pas de og:title"
  printf '%s' "$body" | grep -qi 'class="[^"]*skip-link' || fail "$p : pas de skip-link"
  printf '%s' "$body" | grep -qi 'id="contenu"' || fail "$p : pas de #contenu"
  # JSON-LD valide (si python3 disponible) — HTML passé par fichier temporaire (stdin déjà pris par le heredoc)
  if command -v python3 >/dev/null 2>&1; then
    tmp="$(mktemp)"
    printf '%s' "$body" > "$tmp"
    python3 "$(dirname "$0")/check_jsonld.py" "$tmp" "$p" >> "$REPORT" 2>&1 || fail "$p : JSON-LD absent ou invalide"
    rm -f "$tmp"
  fi
  ok "$p 200, head/structure conformes"
done

# 4. pages noindex,follow
for p in devis.html rappel.html diagnostic-assurances.html; do
  body="$(fetch "$BASE/$p")"
  if printf '%s' "$body" | grep -qiE 'name="robots"[^>]*content="[^"]*noindex'; then
    ok "$p : méta robots noindex présente"
  else
    fail "$p : méta robots noindex absente"
  fi
done

# 5. en-têtes et compression
hdr="$(curl -s -I -L --max-time 20 "$BASE/index.html")"
printf '%s\n' "$hdr" | grep -qi 'content-type:.*text/html' && ok "Content-Type HTML présent" || warn "Content-Type HTML non détecté"
if printf '%s\n' "$hdr" | grep -qi '^server:.*[0-9]\.[0-9]'; then
  warn "l'en-tête Server expose une version logicielle"
else
  ok "en-tête Server sans version apparente"
fi
if printf '%s\n' "$hdr" | grep -qiE 'content-encoding:\s*(gzip|br)'; then
  ok "compression active sur index.html"
else
  warn "pas de compression détectée sur index.html (configuration hébergeur)"
fi
printf '%s\n' "$hdr" | grep -qiE 'x-content-type-options|content-security-policy|x-frame-options' \
  && ok "au moins un en-tête de sécurité présent" \
  || warn "aucun en-tête X-Content-Type-Options / CSP / X-Frame-Options"

# 6. assets critiques
for a in assets/layout.css assets/logo-comparateurpro.png assets/hero.webp style.css pages.css compare.css script.js sms-verification.js; do
  c="$(http_code "$BASE/$a")"
  [ "$c" = "200" ] && ok "$a 200" || fail "$a statut $c"
done

# 7. secrets / motifs interdits
for p in index.html script.js sms-verification.js; do
  body="$(fetch "$BASE/$p")"
  if printf '%s' "$body" | grep -qE 'AKIA|sk_live_|AIza|BEGIN PRIVATE KEY'; then
    fail "$p : motif de secret détecté"
  else
    ok "$p : aucun motif de secret"
  fi
  if printf '%s' "$body" | grep -qE 'localhost|127\.0\.0\.1|exemple\.invalid|example\.com'; then
    fail "$p : endpoint local ou domaine d'exemple détecté"
  else
    ok "$p : aucun endpoint local ni domaine d'exemple"
  fi
done

# 8. liens http:// dans src/href/canonical des pages clés
for p in index.html devis.html mentions-legales.html; do
  body="$(fetch "$BASE/$p")"
  if printf '%s' "$body" | grep -oE '(src|href|rel="canonical"[^>]*)="http://[^"]*"|href="http://[^"]*"' | grep -v 'schema.org' | head -3 | grep -q .; then
    warn "$p : lien http:// non sécurisé détecté (voir rapport)"
    printf '%s' "$body" | grep -oE 'href="http://[^"]*"' | sort -u | head -5 >> "$REPORT"
  else
    ok "$p : aucun lien http:// dans src/href"
  fi
done

log "== Résultat : $FAIL échec(s) bloquant(s), $WARN avertissement(s). Rapport : $REPORT"
[ "$FAIL" -eq 0 ]
