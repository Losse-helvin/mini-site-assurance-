#!/usr/bin/env python3
"""Contrôle statique du site existant (lecture seule, aucune modification).

Vérifie sur site-assurances_02/ :
  - title et meta description uniques et non vides
  - un seul H1 par page
  - canonical présent et cohérent avec le fichier
  - liens internes (fichiers) non cassés
  - images avec alt et sans source manquante
  - doublons d'id
  - cohérence sitemap.xml / fichiers HTML
Code de sortie 0 si aucun écart bloquant, 1 sinon.
"""
import collections, glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site-assurances_02")


def main():
    files = sorted(glob.glob(os.path.join(SITE, "*.html")))
    names = {os.path.basename(f) for f in files}
    titles, descs = collections.defaultdict(list), collections.defaultdict(list)
    errors, warnings = [], []
    for f in files:
        n = os.path.basename(f)
        s = open(f, encoding="utf8").read()
        t = re.search(r"<title>(.*?)</title>", s, re.S)
        t = re.sub(r"\s+", " ", t.group(1)).strip() if t else ""
        if not t:
            errors.append(f"{n}: title manquant")
        titles[t].append(n)
        m = re.search(r'<meta[^>]*name="description"[^>]*>', s) or re.search(r'<meta[^>]*content="[^"]*"[^>]*name="description"[^>]*>', s)
        d = ""
        if m:
            mm = re.search(r'content="([^"]*)"', m.group(0))
            d = mm.group(1) if mm else ""
        if not d:
            errors.append(f"{n}: meta description manquante")
        descs[d].append(n)
        h1 = re.findall(r"<h1[^>]*>", s)
        if len(h1) != 1:
            errors.append(f"{n}: {len(h1)} balise(s) H1")
        canon = re.search(r'<link[^>]*rel="canonical"[^>]*href="([^"]+)"', s)
        if not canon:
            errors.append(f"{n}: canonical manquant")
        elif not canon.group(1).endswith("/" + n):
            errors.append(f"{n}: canonical incohérent ({canon.group(1)})")
        # JSON-LD valide
        for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            try:
                data = json.loads(block)
                graph = data.get("@graph", [])
                types = {node.get("@type") for node in graph if isinstance(node, dict)}
                if "WebPage" not in types:
                    errors.append(f"{n}: JSON-LD sans WebPage")
                for node in graph:
                    if isinstance(node, dict) and node.get("@type") == "FAQPage":
                        for q in node.get("mainEntity", []):
                            if not q.get("name") or not q.get("acceptedAnswer", {}).get("text"):
                                errors.append(f"{n}: question FAQ incomplète dans le JSON-LD")
            except Exception as exc:
                errors.append(f"{n}: JSON-LD invalide ({exc})")
        # métadonnées sociales et accessibilité
        for prop in ('og:title', 'og:description', 'og:url', 'og:image'):
            if f'property="{prop}"' not in s:
                errors.append(f"{n}: {prop} manquant")
        skip_count = s.count('class="skip-link"')
        if skip_count != 1:
            errors.append(f"{n}: {skip_count} lien(s) d'évitement (1 attendu)")
        if 'id="contenu"' not in s:
            errors.append(f"{n}: ancre #contenu manquante")
        ids = re.findall(r'\sid="([^"]+)"', s)
        for k, v in collections.Counter(ids).items():
            if v > 1:
                errors.append(f"{n}: id dupliqué '{k}'")
        for href in re.findall(r'href="([^"#][^"]*)"', s):
            target = href.split("?")[0].split("#")[0]
            if not target or target.startswith(("http", "mailto:", "tel:", "javascript:")):
                continue
            if not os.path.exists(os.path.join(SITE, target)):
                errors.append(f"{n}: lien interne cassé -> {href}")
        for img in re.findall(r"<img[^>]*>", s):
            if "alt=" not in img:
                errors.append(f"{n}: image sans alt")
            src = re.search(r'src="([^"]+)"', img)
            if src and not os.path.exists(os.path.join(SITE, src.group(1))):
                errors.append(f"{n}: image manquante -> {src.group(1)}")
            if "width=" not in img:
                warnings.append(f"{n}: image sans width/height ({src.group(1) if src else '?'})")
    for t, v in titles.items():
        if len(v) > 1:
            errors.append(f"title dupliqué: {t} -> {v}")
    for d, v in descs.items():
        if d and len(v) > 1:
            errors.append(f"description dupliquée: {d[:50]} -> {v}")
    # sitemap
    sm = os.path.join(SITE, "sitemap.xml")
    if os.path.exists(sm):
        locs = set(re.findall(r"<loc>([^<]+)</loc>", open(sm, encoding="utf8").read()))
        in_sm = {l.rsplit("/", 1)[-1] for l in locs}
        noindex = set()
        for f in files:
            s_html = open(f, encoding="utf8").read()
            if re.search(r'<meta[^>]+name="robots"[^>]+content="[^"]*noindex', s_html):
                noindex.add(os.path.basename(f))
        for n in sorted(names - in_sm - noindex):
            warnings.append(f"sitemap: {n} absent")
        for n in sorted(in_sm - names):
            errors.append(f"sitemap: {n} n'existe pas")
    else:
        warnings.append("sitemap.xml absent")
    if not os.path.exists(os.path.join(SITE, "robots.txt")):
        warnings.append("robots.txt absent")
    print(f"Pages analysées : {len(files)}")
    print(f"Erreurs : {len(errors)} | Avertissements : {len(warnings)}")
    for e in errors:
        print("  ERREUR  ", e)
    for w in warnings:
        print("  AVERT.  ", w)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
