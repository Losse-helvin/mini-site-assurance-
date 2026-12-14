#!/usr/bin/env python3
"""Construit la matrice de contenu à partir de la matrice d'audit (aucune invention de contenu métier)."""
import csv, os, re, glob, unicodedata
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site-assurances_02")

def words_in(fname):
    s = open(os.path.join(SITE, fname), encoding="utf8").read()
    s = re.sub(r"<(script|style|header|footer|nav)[\s\S]*?</\1>", " ", s)
    s = re.sub(r"<[^>]+>", " ", s)
    return len(s.split())

def model_for(type_page):
    if type_page in ("Accueil", "Page rubrique", "Page univers"):
        return "M1 — Accueil / rubrique / univers"
    if type_page in ("Page catégorie / LP de lead", "Page offre / LP de lead", "Page offre / mise en relation"):
        return "M2 — Catégorie / offre"
    if type_page in ("Page secteur", "Page métier", "Page profil"):
        return "M3 — Métier / secteur / profil"
    if type_page in ("Page intention / LP de lead", "Conversion"):
        return "M4 — Intention / parcours"
    return "M5 — Contenu / service / légal"

rows = list(csv.DictReader(open(os.path.join(ROOT, "01_AUDIT", "02_MATRICE_111_PAGES.csv"), encoding="utf-8-sig")))
for r in rows:
    r["libelle"] = r.get("niveau_4") or r.get("niveau_3") or r.get("niveau_2") or r.get("niveau_1") or ""
out = []
for r in rows:
    ex = r["page_existante"]
    if ex == "aucune":
        statut = "À créer"
        wc = ""
    else:
        wc = words_in(ex)
        statut = "Existante riche (≥ 500 mots)" if wc >= 500 else "Existante à enrichir (< 500 mots)"
    if r["url_lp_sea_existante"]:
        validation = "Contenu, formulaire et consentement de la LP ; validation juridique des mentions fiscales ; ne pas affirmer de disponibilité"
    elif "Madelin" in r["libelle"] or "fiscal" in r.get("integration_recommandee", ""):
        validation = "Validation juridique (Loi Madelin / CGI art. 154 bis) avant publication"
    elif r["type_page"] == "Information":
        validation = "Validation juridique / DPO obligatoire (mentions, confidentialité, cookies, réclamations)"
    elif r["statut_rapprochement"] == "LP à identifier":
        validation = "Offres et partenaires réellement disponibles ; aucune garantie/tarif inventé ; destination de conversion à confirmer"
    else:
        validation = "Relecture éditoriale ; aucune promesse non démontrée"
    out.append({
        "ligne": r["ligne"], "libelle": r["libelle"], "url_proposee": r["url_proposee"],
        "priorite": r["priorite"], "type_page": r["type_page"], "modele": model_for(r["type_page"]),
        "page_existante": ex, "mots_existants": wc, "statut_contenu": statut,
        "intention": r["cta_principal"], "cta_cible": r["cta_cible"],
        "lp_sea": r["url_lp_sea_existante"], "points_a_valider": validation,
    })

os.makedirs(os.path.join(ROOT, "04_CONTENT"), exist_ok=True)
cols = list(out[0].keys())
with open(os.path.join(ROOT, "04_CONTENT", "01_MATRICE_CONTENU.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(out)

from collections import Counter
print("total", len(out))
print(Counter(o["statut_contenu"] for o in out))
print(Counter(o["modele"] for o in out))
print("P1:", Counter(o["statut_contenu"] for o in out if o["priorite"] == "P1"))
