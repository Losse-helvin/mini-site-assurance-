#!/usr/bin/env python3
"""Génère les 84 pages cibles (41 P1 + 43 P2) dans site-assurances_02/.

Usage :
    python3 tools/generate_pages.py            # génère et vérifie
    python3 tools/generate_pages.py --check    # vérifie sans écrire

Le script :
  1. importe les spécifications de contenu (gen_p1_data.py, gen_p2_data.py) ;
  2. construit chaque page avec site_common.build_page ;
  3. vérifie que chaque lien interne pointe vers une page existante ou générée ;
  4. signale les pages incomplètes (contrôles de structure minimale).
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import site_common
from gen_p1_data import P1
from gen_p2_data import P2
from gen_legal_data import LEGAL

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site-assurances_02")

REQUIRED = ["file", "title", "desc", "crumbs", "eyebrow", "h1", "lead", "hero_img"]


def all_specs():
    specs = {}
    p1 = dict(P1)
    p1.update(LEGAL)  # contenus légaux vérifiés (pages officielles ComparateurPro)
    for source in (p1, P2):
        for key, spec in source.items():
            assert key == spec["file"], f"clé/ficnier incohérents : {key}"
            specs[key] = spec
    return specs


def main():
    check_only = "--check" in sys.argv
    specs = all_specs()
    existing = {f for f in os.listdir(SITE) if f.endswith(".html")}
    targets = existing | set(specs)

    errors = []
    warnings = []
    generated = {}
    for file, spec in specs.items():
        for field in REQUIRED:
            if not spec.get(field):
                errors.append(f"{file}: champ obligatoire manquant : {field}")
        if len(spec["desc"]) > 180:
            warnings.append(f"{file}: description de {len(spec['desc'])} caractères (> 180)")
        html = site_common.build_page(spec)
        generated[file] = html

    # Vérification des liens internes (toutes pages générées)
    href_re = re.compile(r'href="([^"]+)"')
    for file, html in generated.items():
        for href in href_re.findall(html):
            if href.startswith(("http://", "https://", "mailto:", "tel:", "#")):
                continue
            target = href.split("#")[0].split("?")[0]
            if not target or target.endswith((".css", ".woff2", ".woff", ".ttf", ".png", ".jpg", ".webp", ".svg", ".ico")):
                continue
            if target not in targets:
                errors.append(f"{file}: lien interne cassé → {href}")
            if "#" in href and target in targets:
                anchor = href.split("#", 1)[1]
                if anchor and target in generated and f'id="{anchor}"' not in generated[target]:
                    warnings.append(f"{file}: ancre absente #{anchor} dans {target}")
        if 'id="contenu"' not in html:
            errors.append(f"{file}: ancre #contenu manquante")
        if 'name="robots"' in html and spec.get("no_form"):
            pass
        if html.count("<h1") != 1:
            errors.append(f"{file}: nombre de <h1> = {html.count('<h1')}")

    if errors:
        print(f"ERREURS ({len(errors)}) :")
        for err in errors[:80]:
            print("  -", err)
        return 1

    if not check_only:
        # Les pages déjà générées portent l'en-tête/pied de page courants : on les régénère,
        # et les 43 pages existantes reçoivent le même en-tête/pied de page unifié.
        for file, html in generated.items():
            path = os.path.join(SITE, file)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(html)
        print(f"{len(generated)} pages écrites dans site-assurances_02/")

    print(f"Pages générées : {len(generated)} | existantes conservées : {len(existing - set(generated))}")
    if warnings:
        print(f"Avertissements ({len(warnings)}) :")
        for w in warnings:
            print("  -", w)
    return 0


if __name__ == "__main__":
    sys.exit(main())
