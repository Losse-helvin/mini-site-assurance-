#!/usr/bin/env python3
"""Audit statique d'accessibilité et de qualité HTML sur les 127 pages (lecture seule).

Ce script ne remplace pas un audit RGAA complet ni un test en navigateur (T10 du plan de tests).
Il contrôle automatiquement ce qui est vérifiable sans navigateur :
  - lang, viewport, title non vide et non dupliqué, meta description ;
  - lien d'évitement unique et cible #contenu existante ;
  - points de repère (banner/header, nav, main, contentinfo/footer) ;
  - un seul h1, hiérarchie des titres sans saut de niveau ;
  - images : alt présent (alt vide = décoratif, signalé à part), dimensions déclarées ;
  - liens : nom accessible présent (texte, aria-label ou image avec alt) ;
  - boutons : type déclaré, texte ou aria-label présent ;
  - références ARIA utiles : aria-controls / aria-labelledby pointent vers un id existant ;
  - ids dupliqués ;
  - tableaux de données : présence de <th> ;
  - attributs de langue sur les fragments en langue étrangère (non évalué : hors portée statique).

Usage : python3 tools/audit_accessibilite.py
Écrit 07_QA/05_AUDIT_ACCESSIBILITE_STATIQUE.md ; code de sortie 0 (rapport informatif).
"""
import collections
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site-assurances_02")
OUT = os.path.join(ROOT, "07_QA", "05_AUDIT_ACCESSIBILITE_STATIQUE.md")

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
        "param", "source", "track", "wbr"}


def visible_text(chunk):
    chunk = re.sub(r"<script.*?</script>|<style.*?</style>", " ", chunk, flags=re.S)
    return " ".join(re.sub(r"<[^>]+>", " ", chunk).split())


def main():
    files = sorted(f for f in os.listdir(SITE) if f.endswith(".html"))
    issues = collections.defaultdict(list)   # code -> [détails]
    stats = collections.Counter()
    titles = collections.defaultdict(list)
    descs = collections.defaultdict(list)
    for n in files:
        html = open(os.path.join(SITE, n), encoding="utf-8").read()
        stats["pages"] += 1

        if not re.search(r'<html[^>]*\blang="fr"', html):
            issues["lang"].append(n)

        vp = re.search(r'<meta[^>]*name="viewport"[^>]*>', html)
        if not vp or "width=device-width" not in vp.group(0).replace("content=", " ").replace('"', " "):
            issues["viewport"].append(n)

        t = re.search(r"<title>(.*?)</title>", html, re.S)
        title = visible_text(t.group(1)) if t else ""
        titles[title].append(n)
        if not title:
            issues["title"].append(n)
        if title and not (15 <= len(title) <= 65):
            issues["title_longueur"].append(f"{n} ({len(title)} car.)")

        m = re.search(r'<meta[^>]*name="description"[^>]*content="([^"]*)"', html) or \
            re.search(r'<meta[^>]*content="([^"]*)"[^>]*name="description"', html)
        desc = m.group(1) if m else ""
        descs[desc].append(n)
        if not desc:
            issues["meta_description"].append(n)
        if desc and not (50 <= len(desc) <= 180):
            issues["description_longueur"].append(f"{n} ({len(desc)} car.)")

        # lien d'évitement et cible
        skips = re.findall(r'<a[^>]*class="skip-link"[^>]*>', html)
        stats["skip_link"] += len(skips)
        if len(skips) != 1:
            issues["skip_link"].append(f"{n} ({len(skips)})")
        if 'id="contenu"' not in html:
            issues["cible_contenu"].append(n)

        # points de repère
        if not re.search(r"<header\b", html):
            issues["landmark_header"].append(n)
        if not re.search(r"<nav\b", html):
            issues["landmark_nav"].append(n)
        if not re.search(r"<main\b", html):
            issues["landmark_main"].append(n)
        if not re.search(r"<footer\b", html):
            issues["landmark_footer"].append(n)
        navs = re.findall(r"<nav\b[^>]*>", html)
        for nav in navs:
            if "aria-label" not in nav and "aria-labelledby" not in nav:
                issues["nav_sans_nom"].append(n)

        # titres
        main_start = html.find("<main")
        main_end = html.find("</main>", main_start) if main_start != -1 else -1
        main_html = html[main_start:main_end] if main_start != -1 and main_end != -1 else html
        heads = [int(x) for x in re.findall(r"<h([1-6])\b", main_html)]
        stats["h1"] += heads.count(1)
        if heads.count(1) != 1 and n != "index.html":
            issues["h1"].append(f"{n} ({heads.count(1)})")
        prev = None
        for lv in heads:
            if prev is not None and lv > prev + 1:
                issues["saut_niveau_titre"].append(f"{n} (h{prev} → h{lv})")
                break
            prev = lv
        if n == "index.html":
            # page d'accueil héritée : <main> vide, titres dans le corps
            heads_all = [int(x) for x in re.findall(r"<h([1-6])\b", html[:html.rfind("<footer")])]
            stats["h1"] += heads_all.count(1) - heads.count(1)
            if heads_all.count(1) < 1:
                issues["h1"].append(f"{n} (0 dans le corps)")

        # images
        for img in re.findall(r"<img\b[^>]*>", html):
            stats["img"] += 1
            if "alt=" not in img:
                issues["img_sans_alt"].append(n)
                continue
            alt = re.search(r'alt="([^"]*)"', img)
            if alt and alt.group(1).strip() == "":
                stats["img_decorative"] += 1
            if "width=" not in img or "height=" not in img:
                issues["img_sans_dimensions"].append(n)
            src = re.search(r'src="([^"]+)"', img)
            if src and not os.path.exists(os.path.join(SITE, src.group(1))):
                issues["img_introuvable"].append(f"{n} → {src.group(1)}")

        # liens : nom accessible
        for a in re.findall(r"<a\b[^>]*>(.*?)</a>", html, re.S):
            stats["liens"] += 1
        for m in re.finditer(r"<a\b([^>]*)>(.*?)</a>", html, re.S):
            attrs, inner = m.group(1), m.group(2)
            txt = visible_text(inner)
            has_label = "aria-label=" in attrs or "aria-labelledby=" in attrs or "title=" in attrs
            has_img_alt = bool(re.search(r'<img\b[^>]*alt="[^"]+"', inner))
            has_svg_title = "<title" in inner
            if not txt and not has_label and not has_img_alt and not has_svg_title:
                issues["lien_sans_nom"].append(n)

        # boutons
        for m in re.finditer(r"<button\b([^>]*)>(.*?)</button>", html, re.S):
            stats["boutons"] += 1
            attrs, inner = m.group(1), m.group(2)
            if "type=" not in attrs:
                issues["bouton_sans_type"].append(n)
            txt = visible_text(inner)
            if not txt and "aria-label=" not in attrs and "<img" not in inner and "<svg" not in inner:
                issues["bouton_sans_nom"].append(n)

        # ids et références ARIA
        ids = re.findall(r'\sid="([^"]+)"', html)
        for k, v in collections.Counter(ids).items():
            if v > 1:
                issues["id_duplique"].append(f"{n} : {k}")
        idset = set(ids)
        for attr in ("aria-controls", "aria-labelledby", "aria-describedby"):
            for m in re.finditer(attr + r'="([^"]+)"', html):
                for ref in m.group(1).split():
                    if ref and ref not in idset:
                        issues["aria_reference" + ("_externe" if attr == "aria-controls" else "_absente")].append(
                            f"{n} : {attr}=\"{ref}\"")

        # tableaux
        for tbl in re.findall(r"<table\b.*?</table>", html, re.S):
            stats["tableaux"] += 1
            if "<th" not in tbl:
                issues["tableau_sans_th"].append(n)

        # aria-hidden sur un élément focusable (heuristique simple)
        for m in re.finditer(r'<a\b[^>]*aria-hidden="true"[^>]*>', html):
            if 'tabindex="-1"' not in m.group(0):
                issues["aria_hidden_focusable"].append(n)

    for t, v in titles.items():
        if t and len(v) > 1:
            issues["title_duplique"].append(f"{t[:60]} → {v}")
    for d, v in descs.items():
        if d and len(v) > 1:
            issues["description_dupliquee"].append(f"{d[:60]} → {v}")

    labels = {
        "lang": "Attribut `lang=\"fr\"` absent",
        "viewport": "Meta viewport sans `width=device-width`",
        "title": "Balise `<title>` absente ou vide",
        "title_longueur": "`<title>` hors de 15–65 caractères (indicatif)",
        "title_duplique": "`<title>` dupliqué",
        "meta_description": "Meta description absente ou vide",
        "description_longueur": "Meta description hors de 50–180 caractères (indicatif)",
        "description_dupliquee": "Meta description dupliquée",
        "skip_link": "Lien d'évitement absent ou multiple",
        "cible_contenu": "Cible `id=\"contenu\"` absente",
        "landmark_header": "Point de repère `<header>` absent",
        "landmark_nav": "Point de repère `<nav>` absent",
        "landmark_main": "Point de repère `<main>` absent",
        "landmark_footer": "Point de repère `<footer>` absent",
        "nav_sans_nom": "`<nav>` sans nom accessible (aria-label/aria-labelledby)",
        "h1": "Nombre de `<h1>` différent de 1",
        "saut_niveau_titre": "Saut de niveau de titre",
        "img_sans_alt": "Image sans attribut `alt`",
        "img_sans_dimensions": "Image sans `width`/`height`",
        "img_introuvable": "Image introuvable",
        "lien_sans_nom": "Lien sans nom accessible",
        "bouton_sans_type": "Bouton sans attribut `type`",
        "bouton_sans_nom": "Bouton sans nom accessible",
        "id_duplique": "Id dupliqué dans la page",
        "aria_reference_externe": "`aria-controls` pointant hors de la page (élément injecté par script)",
        "aria_reference_absente": "Référence ARIA vers un id inexistant",
        "tableau_sans_th": "Tableau sans en-tête `<th>`",
        "aria_hidden_focusable": "Élément focusable avec `aria-hidden=\"true\"`",
    }

    lines = [
        "# Audit statique d'accessibilité et de qualité HTML — 127 pages",
        "",
        "Rapport généré par `python3 tools/audit_accessibilite.py` (lecture seule).",
        "**Ne remplace pas un audit RGAA ni le test navigateur T10** : il couvre uniquement ce qui est vérifiable sans navigateur.",
        "",
        "## 1. Synthèse",
        f"- Pages analysées : {stats['pages']}",
        f"- Liens d'évitement : {stats['skip_link']} (1 par page)",
        f"- Images : {stats['img']} dont {stats['img_decorative']} décoratives (`alt=\"\"`)",
        f"- Liens : {stats['liens']} | boutons : {stats['boutons']} | tableaux : {stats['tableaux']}",
        "",
        "## 2. Résultat par contrôle",
        "Les contrôles `title_longueur` et `description_longueur` sont **indicatifs** (repère SEO) et ne constituent pas une non-conformité d'accessibilité.",
        "",
        "| Code | Contrôle | Occurrences |",
        "|---|---|---|",
    ]
    for code, label in labels.items():
        occ = len(issues.get(code, []))
        lines.append(f"| {code} | {label} | {occ} |")
    lines.append("")
    lines.append("## 3. Détail des occurrences")
    for code, label in labels.items():
        occ = issues.get(code, [])
        if not occ:
            continue
        lines.append(f"### {code} — {label} ({len(occ)})")
        seen = collections.Counter(occ)
        for item, cnt in seen.most_common(40):
            suffix = f" ×{cnt}" if cnt > 1 else ""
            lines.append(f"- {item}{suffix}")
        if len(seen) > 40:
            lines.append(f"- … et {len(seen) - 40} autre(s)")
        lines.append("")
    lines += [
        "## 4. Points hors portée statique (à tester en navigateur — T10)",
        "- Contraste des couleurs, visibilité du focus, ordre de tabulation réel.",
        "- Annonces des lecteurs d'écran et pertinence des alternatives textuelles.",
        "- Mouvement réduit (`prefers-reduced-motion`) : règle CSS présente dans `style.css`/`pages.css`, à confirmer au rendu.",
        "- Comportement des menus (mega-menu, mobile) et du dialogue de cookies (injecté par `script.js`).",
        "- Formulaires injectés par `script.js` (aucun `<form>` dans le HTML statique) : libellés et messages d'erreur à vérifier dans le navigateur.",
        "",
    ]
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")

    total = sum(len(v) for k, v in issues.items())
    print(f"Rapport : {os.path.relpath(OUT, ROOT)}")
    print(f"Occurrences : {total} | contrôles en échec : {sum(1 for v in issues.values() if v)}/{len(labels)}")
    for code in labels:
        if issues.get(code):
            print(f"  {code}: {len(issues[code])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
