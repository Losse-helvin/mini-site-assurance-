#!/usr/bin/env python3
"""Produit l'état réel du site après développement :

  - 02_ARCHITECTURE/04B_SITEMAP_CIBLE_ETAT_MISE_EN_OEUVRE.csv : 127 pages (111 du classeur + 16 hors matrice)
    avec le fichier réel, la décision d'indexation et le statut de mise en œuvre.
  - 08_DEPLOYMENT/02_MANIFESTE_FICHIERS.csv : manifeste des fichiers du site (tailles, rôles).
"""
import csv
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site-assurances_02")


def read_html(name):
    return open(os.path.join(SITE, name), encoding="utf-8").read()


def main():
    sitemap_rows = list(csv.DictReader(open(os.path.join(ROOT, "02_ARCHITECTURE", "04_SITEMAP_CIBLE.csv"), encoding="utf-8-sig")))
    hors = {r["fichier"]: r for r in csv.DictReader(open(os.path.join(ROOT, "01_AUDIT", "03_PAGES_EXISTANTES_HORS_MATRICE.csv"), encoding="utf-8-sig"))}
    files = sorted(f for f in os.listdir(SITE) if f.endswith(".html"))

    by_file = {r["fichier_cible_propose"]: r for r in sitemap_rows if r.get("fichier_cible_propose")}
    out = []
    for f in files:
        html = read_html(f)
        noindex = bool(re.search(r'<meta[^>]+name="robots"[^>]+content="[^"]*noindex', html))
        row = by_file.get(f)
        if row:
            label = " · ".join(v for k, v in row.items() if k.startswith("niveau_") and v)
            ligne, libelle, prio, type_page = row["ligne"], label, row["priorite"], row["type_page"]
            origine = "classeur"
            decision = "noindex, follow (page de conversion)" if noindex else "indexable"
            if row["indexation_proposee"] != "indexable" and not noindex:
                decision = "indexable — proposition initiale : " + row["indexation_proposee"]
        else:
            h = hors.get(f, {})
            ligne, libelle, prio, type_page = "", h.get("h1", ""), "hors matrice", "Page existante hors matrice"
            origine = "hors matrice"
            decision = "noindex, follow (page de conversion)" if noindex else "indexable"
        in_sitemap = False
        sm = open(os.path.join(SITE, "sitemap.xml"), encoding="utf-8").read()
        in_sitemap = f"/{f}</loc>" in sm
        out.append({
            "fichier": f, "origine": origine, "ligne_matrice": ligne, "libelle": libelle,
            "priorite": prio, "type_page": type_page, "decision_indexation": decision,
            "dans_sitemap": "oui" if in_sitemap else "non",
            "statut": "en ligne dans site-assurances_02/ (non publié)",
        })

    out_csv = os.path.join(ROOT, "02_ARCHITECTURE", "04B_SITEMAP_CIBLE_ETAT_MISE_EN_OEUVRE.csv")
    with open(out_csv, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(out)

    # Manifeste des fichiers
    manifest = []
    for dirpath, dirnames, filenames in os.walk(SITE):
        dirnames.sort()
        for fn in sorted(filenames):
            p = os.path.join(dirpath, fn)
            rel = os.path.relpath(p, SITE).replace(os.sep, "/")
            ext = os.path.splitext(fn)[1].lower()
            role = {
                ".html": "page HTML", ".css": "feuille de style", ".js": "script",
                ".webp": "image WebP", ".jpg": "image JPG", ".png": "image PNG",
                ".xml": "sitemap", ".txt": "texte", ".woff2": "police WOFF2",
            }.get(ext, "autre")
            if fn == "robots.txt":
                role = "robots.txt"
            manifest.append({"chemin": rel, "role": role, "octets": os.path.getsize(p)})
    man_csv = os.path.join(ROOT, "08_DEPLOYMENT", "02_MANIFESTE_FICHIERS.csv")
    with open(man_csv, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["chemin", "role", "octets"])
        w.writeheader()
        w.writerows(manifest)

    print(f"{len(out)} pages dans {os.path.relpath(out_csv, ROOT)}")
    print(f"{len(manifest)} fichiers dans {os.path.relpath(man_csv, ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
