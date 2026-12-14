#!/usr/bin/env python3
"""Exporte les feuilles 2, 3 et 4 du classeur en CSV exploitables (sans modifier le classeur)."""
import csv, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = json.load(open(os.path.join(ROOT, "01_AUDIT", "source_classeur_extraction.json"), encoding="utf8"))
os.makedirs(os.path.join(ROOT, "09_PILOTAGE"), exist_ok=True)

# Feuille 2 — Benchmark et recommandations
with open(os.path.join(ROOT, "02_ARCHITECTURE", "07_RECOMMANDATIONS_CLASSEUR.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["ligne", "Recommandation", "Source / URL", "Détail"])
    for r in data["Benchmark et recommandations"][1:]:
        c = r["cells"]; w.writerow([r["row"], c.get("A", ""), c.get("B", ""), c.get("C", "")])

# Feuille 3 — Parcours par besoin
with open(os.path.join(ROOT, "02_ARCHITECTURE", "06_PARCOURS_PAR_BESOIN.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["ligne", "Entrée / raccourci", "Destination proposée", "LP SEA existante (si connue)", "Priorité", "Qualification / CTA"])
    for r in data["Parcours par besoin"][1:]:
        c = r["cells"]; w.writerow([r["row"], c.get("A", ""), c.get("B", ""), c.get("C", ""), c.get("D", ""), c.get("E", "")])

# Feuille 4 — Pilotage des leads (structure préservée, aucune valeur inventée)
hdr = data["Pilotage des leads"][0]["cells"]
order = [chr(ord("A") + i) for i in range(22)]
with open(os.path.join(ROOT, "09_PILOTAGE", "01_PILOTAGE_LEADS_SOURCE.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow([hdr.get(k, "") for k in order])
    for r in data["Pilotage des leads"][1:]:
        c = r["cells"]
        if not c.get("A"):
            continue
        w.writerow([c.get(k, "") for k in order])
print("exports OK")
