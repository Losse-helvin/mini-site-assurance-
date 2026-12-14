#!/usr/bin/env python3
"""Construit la matrice des 111 pages du classeur + correspondance avec les pages existantes.

Source de vérité : « Arborescence mini site assurance.xlsx » (4 feuilles), lue sans dépendance externe.
Sorties :
  01_AUDIT/02_MATRICE_111_PAGES.csv
  01_AUDIT/03_PAGES_EXISTANTES_HORS_MATRICE.csv
  02_ARCHITECTURE/02_MAPPING_URL.csv
  02_ARCHITECTURE/04_SITEMAP_CIBLE.csv
"""
import csv, html, json, os, re, zipfile
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XLSX = os.path.join(ROOT, "Arborescence mini site assurance.xlsx")
SITE = os.path.join(ROOT, "site-assurances_02")

# --- Lecture du classeur (stdlib uniquement) ---------------------------------
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}

def colname(ref):
    return re.match(r"([A-Z]+)", ref).group(1)

def read_xlsx(path):
    z = zipfile.ZipFile(path)
    ss = []
    s = z.read("xl/sharedStrings.xml").decode("utf8")
    for si in re.findall(r"<si>(.*?)</si>", s, re.S):
        ss.append(html.unescape("".join(re.findall(r"<t[^>]*>(.*?)</t>", si, re.S))))
    names = re.findall(r'<sheet [^>]*name="([^"]+)"[^>]*r:id="rId(\d+)"', z.read("xl/workbook.xml").decode("utf8"))
    out = {}
    for i, (name, rid) in enumerate(names, 1):
        root = ET.fromstring(z.read(f"xl/worksheets/sheet{i}.xml"))
        rows = []
        for r in root.findall(".//m:sheetData/m:row", NS):
            cells = {}
            for c in r.findall("m:c", NS):
                ref, t, v = c.get("r"), c.get("t"), c.find("m:v", NS)
                val = ""
                if v is not None:
                    val = ss[int(v.text)] if t == "s" else v.text
                elif c.find("m:is", NS) is not None:
                    val = "".join(x.text or "" for x in c.findall(".//m:t", NS))
                if val != "":
                    cells[colname(ref)] = val
            rows.append({"row": int(r.get("r")), "cells": cells})
        out[name] = rows
    return out

# --- Correspondance pages existantes (jugement documenté, à valider) ---------
# url proposée -> (fichier existant, confiance, note)
EXISTING = {
    "/": ("index.html", "haute", "Page d’accueil existante, à faire évoluer vers la navigation cible."),
    "/assurances/activite-professionnelle": ("protection-activite.html", "haute", "Hub existant « Protection de l’activité » : réutiliser l’URL et le contenu."),
    "/assurances/rc-pro": ("responsabilite-civile-professionnelle.html", "haute", "Page catégorie existante."),
    "/assurances/multirisque-pro": ("assurance-multirisque-professionnelle.html", "haute", "Page catégorie existante."),
    "/assurances/multirisque-pro/locaux-professionnels": ("locaux-biens-professionnels.html", "haute", "Page existante, à repositionner comme catégorie locaux."),
    "/assurances/vehicules-pro": ("vehicules-professionnels-flotte.html", "haute", "Page catégorie existante."),
    "/assurances/cyber": ("cyber-risques-professionnels.html", "haute", "Page catégorie existante."),
    "/assurances/sante-prevoyance": ("protection-sociale-tns.html", "moyenne", "Page TNS existante la plus proche ; le hub « assurance-dirigeant.html » existant reste à arbitrer."),
    "/assurances/sante-prevoyance/loi-madelin": ("loi-madelin.html", "haute", "Guide existant ; LP fournie assurance-tns-pro-v2-adw à valider avant raccordement."),
    "/assurances/sante-prevoyance/sante-independants": ("complementaire-sante-dirigeant.html", "haute", "Page mutuelle TNS existante."),
    "/assurances/sante-prevoyance/prevoyance-independants": ("maintien-revenus-independant.html", "haute", "Page maintien de revenus existante."),
    "/assurances/sante-prevoyance/prevoyance-dirigeant": ("prevoyance-dirigeant.html", "haute", "Page prévoyance TNS existante."),
    "/assurances/sante-prevoyance/protection-sociale-collective": ("assurance-salaries.html", "moyenne", "Hub collectif existant ; LP fournie protection-sociale-collective à valider."),
    "/assurances/sante-prevoyance/mutuelle-collective": ("complementaire-sante-collective.html", "haute", "Page mutuelle collective existante."),
    "/assurances/sante-prevoyance/prevoyance-collective": ("prevoyance-collective.html", "haute", "Page prévoyance collective existante."),
    "/assurances/epargne-retraite/retraite-dirigeant": ("retraite-dirigeant.html", "haute", "Guide retraite du dirigeant existant."),
    "/assurances/epargne-retraite/epargne-salariale": ("epargne-salariale.html", "haute", "Page épargne salariale existante."),
    "/assurances/epargne-retraite/retraite-collective": ("retraite-collective.html", "haute", "Page retraite collective existante."),
    "/metiers": ("assurance-professionnels.html", "moyenne", "Hub métiers existant à repositionner comme rubrique « Votre métier »."),
    "/metiers/sante-professions-liberales": ("assurance-profession-liberale.html", "moyenne", "Page professions libérales existante, à faire évoluer en page secteur."),
    "/metiers/sante-professions-liberales/professionnels-sante": ("assurance-infirmier-liberal.html", "faible", "Page métier existante (infirmier libéral) : ne couvre qu’un métier, pas tout le secteur santé."),
    "/metiers/sante-professions-liberales/droit-chiffre": ("assurance-notaire-liberal.html", "faible", "Page métier existante (notaire) : ne couvre qu’un métier du droit et du chiffre."),
    "/metiers/artisanat": ("assurance-artisan-independant.html", "faible", "Page artisan indépendant existante, périmètre proche mais pas identique à la page secteur artisanat."),
    "/metiers/associations": ("assurance-associations.html", "haute", "Page secteur existante."),
    "/metiers/franchises": ("assurance-franchises.html", "haute", "Page secteur existante."),
    "/entreprises": ("assurance-entreprise.html", "moyenne", "Hub entreprises existant à repositionner comme rubrique « Votre entreprise »."),
    "/conseils": ("comparatifs.html", "faible", "Guide existant « préparer une demande » : ne couvre pas la rubrique Conseils au sens du classeur."),
}

# Pages existantes sans ligne directe dans la Feuille 1 (hors pages déjà mappées ci-dessus)
EXTRAS = [
    ("assurance-credit.html", "Aucune ligne « Assurance-crédit » dans la Feuille 1 ; présente dans la navigation du site existant.", "Conserver l’URL et la page ; arbitrer son rattachement dans l’arborescence cible (univers Assurance-crédit à ajouter ou statu quo)."),
    ("assurance-credit-impayes.html", "Sous-page assurance-crédit, absente de la Feuille 1.", "Conserver ; arbitrage de rattachement."),
    ("assurance-credit-export.html", "Sous-page assurance-crédit, absente de la Feuille 1.", "Conserver ; arbitrage de rattachement."),
    ("cautions-garanties-professionnelles.html", "Absente de la Feuille 1 ; rattachée à protection-activite/entreprise.", "Conserver ; arbitrage de rattachement."),
    ("fraude-cyberfraude-entreprise.html", "Absente de la Feuille 1 ; proche de cyber-risques-professionnels.html.", "Conserver ou rattacher à la future page /assurances/cyber ; pas de redirection sans validation."),
    ("responsabilite-environnementale.html", "Absente de la Feuille 1 ; liée à la protection de l’activité.", "Conserver ; arbitrage de rattachement."),
    ("protection-personnes-collective.html", "Absente de la Feuille 1 ; présente dans la navigation « Assurance des salariés ».", "Conserver ou rattacher à la future page /assurances/sante-prevoyance/protection-sociale-collective."),
    ("assurance-startups.html", "Profil start-up absent de la Feuille 1.", "Conserver ; envisager un rattachement /entreprises/creation-entreprise ou un ajout au classeur."),
    ("assurance-acteurs-sport.html", "Secteur sport absent de la Feuille 1.", "Conserver ; arbitrage de rattachement."),
    ("assurance-dirigeant.html", "Hub « Assurance du dirigeant » existant, sans ligne dédiée dans la Feuille 1 (champ couvert par /assurances/sante-prevoyance).", "Conserver l’URL (trafic existant) et arbitrer : hub conservé, ou 301 vers la page TNS après validation SEA."),
    ("assurance-outre-mer-territoires.html", "Univers Outre-mer (5 pages) absent de la Feuille 1.", "Conserver l’univers Outre-mer ; l’ajouter au classeur ou acter un statu quo documenté."),
    ("outre-mer.html", "Hub Outre-mer absent de la Feuille 1.", "Conserver ; arbitrage d’intégration à l’arborescence cible."),
    ("protection-activite-outre-mer.html", "Sous-page Outre-mer absente de la Feuille 1.", "Conserver ; arbitrage."),
    ("risques-climatiques-outre-mer.html", "Sous-page Outre-mer absente de la Feuille 1.", "Conserver ; arbitrage."),
    ("sante-prevoyance-outre-mer.html", "Sous-page Outre-mer absente de la Feuille 1.", "Conserver ; arbitrage."),
]

def slug(url):
    u = url.strip("/")
    if not u:
        return "index.html"
    return re.sub(r"[^a-z0-9-]+", "-", u.split("/")[-1].lower()).strip("-") + ".html"

def main():
    wb = read_xlsx(XLSX)
    sheet1 = wb["Feuille 1"][1:]
    existing_files = sorted(f for f in os.listdir(SITE) if f.endswith(".html"))
    used_files = {}
    rows = []
    for r in sheet1:
        c = r["cells"]
        url = c.get("E", "")
        ex = EXISTING.get(url)
        existing_file = ex[0] if ex else ""
        confidence = ex[1] if ex else ""
        note = ex[2] if ex else ""
        if existing_file:
            action = "Réutiliser / faire évoluer la page existante"
            target_file = existing_file
        else:
            slug_file = slug(url)
            if slug_file in existing_files:
                slug_file = "n-" + slug_file
            target_file = slug_file
            if c.get("J"):
                action = "Page à créer + raccorder la LP SEA après validation"
            elif c.get("L") in ("Parcours à identifier", "Parcours à développer"):
                action = "Parcours de conversion à concevoir (formulaire/devis ou diagnostic)"
            else:
                action = "Page à créer" if c.get("L") != "Hors mapping LP direct" else "Page d’orientation/contenu à créer"
        cta = c.get("I", "")
        if cta == "Demander des devis":
            cta_cible = "Demander des devis (formulaire de mise en relation ou LP existante)"
        else:
            cta_cible = cta
        risk = []
        if c.get("J"):
            risk.append("LP SEA existante : ne pas modifier l’URL ni les paramètres ltm_*")
        if c.get("L") == "LP à identifier":
            risk.append("Aucune LP connue : formulaire ou destination à ne pas inventer")
        if c.get("L") in ("Parcours à identifier", "Parcours à développer"):
            risk.append("Parcours de conversion non défini (endpoint/CRM à confirmer)")
        if c.get("G") == "P1":
            risk.append("Page prioritaire de lancement")
        rows.append({
            "ligne": r["row"],
            "niveau_1": c.get("A", ""),
            "niveau_2": c.get("B", ""),
            "niveau_3": c.get("C", ""),
            "niveau_4": c.get("D", ""),
            "libelle": c.get("D") or c.get("C") or c.get("B") or c.get("A") or "",
            "url_proposee": url,
            "type_page": c.get("F", ""),
            "priorite": c.get("G", ""),
            "cta_principal": c.get("I", ""),
            "cta_cible": cta_cible,
            "url_lp_sea_existante": c.get("J", ""),
            "statut_rapprochement": c.get("L", ""),
            "integration_recommandee": c.get("K", ""),
            "point_controle_sea_seo": c.get("M", ""),
            "page_existante": existing_file or "aucune",
            "confiance_mapping": confidence or "n/a",
            "note_mapping": note,
            "action_recommandee": action,
            "fichier_cible_propose": target_file,
            "risque": " ; ".join(risk),
            "validation_requise": "Oui" if (c.get("J") or c.get("L") in ("LP à identifier", "Parcours à identifier", "Parcours à développer", "LP associée – à valider", "LP fournie – à valider") or existing_file) else "Non (documentaire)",
        })

    os.makedirs(os.path.join(ROOT, "01_AUDIT"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "02_ARCHITECTURE"), exist_ok=True)
    audit_cols = ["ligne", "niveau_1", "niveau_2", "niveau_3", "niveau_4", "url_proposee", "type_page", "priorite", "cta_principal", "cta_cible", "url_lp_sea_existante", "statut_rapprochement", "page_existante", "confiance_mapping", "note_mapping", "action_recommandee", "fichier_cible_propose", "risque", "validation_requise", "integration_recommandee", "point_controle_sea_seo"]
    with open(os.path.join(ROOT, "01_AUDIT", "02_MATRICE_111_PAGES.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=audit_cols)
        w.writeheader()
        for row in rows:
            w.writerow({k: row.get(k, "") for k in audit_cols})

    with open(os.path.join(ROOT, "02_ARCHITECTURE", "02_MAPPING_URL.csv"), "w", newline="", encoding="utf-8-sig") as f:
        cols = ["ligne", "libelle", "url_proposee", "fichier_existant", "confiance_mapping", "fichier_cible_propose", "url_cible_proposee", "priorite", "url_lp_sea_existante", "statut_rapprochement", "action", "validation_requise"]
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for row in rows:
            target_url = row["fichier_cible_propose"]
            w.writerow({
                "ligne": row["ligne"], "libelle": row["libelle"], "url_proposee": row["url_proposee"],
                "fichier_existant": row["page_existante"], "confiance_mapping": row["confiance_mapping"],
                "fichier_cible_propose": row["fichier_cible_propose"],
                "url_cible_proposee": "/site-assurances/" + row["fichier_cible_propose"],
                "priorite": row["priorite"], "url_lp_sea_existante": row["url_lp_sea_existante"],
                "statut_rapprochement": row["statut_rapprochement"], "action": row["action_recommandee"],
                "validation_requise": row["validation_requise"],
            })

    with open(os.path.join(ROOT, "02_ARCHITECTURE", "04_SITEMAP_CIBLE.csv"), "w", newline="", encoding="utf-8-sig") as f:
        cols = ["ligne", "niveau_1", "niveau_2", "niveau_3", "niveau_4", "url_proposee", "fichier_cible_propose", "type_page", "priorite", "indexation_proposee", "statut"]
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for row in rows:
            # règle d'indexation par défaut proposée : indexable sauf LP SEA / conversion / pages de faible valeur
            if row["url_lp_sea_existante"] or row["type_page"] in ("Conversion",):
                index = "à arbitrer (LP SEA / conversion)"
            elif row["statut_rapprochement"] == "LP à identifier":
                index = "indexable après validation contenu"
            else:
                index = "indexable"
            w.writerow({
                "ligne": row["ligne"], "niveau_1": row["niveau_1"], "niveau_2": row["niveau_2"],
                "niveau_3": row["niveau_3"], "niveau_4": row["niveau_4"], "url_proposee": row["url_proposee"],
                "fichier_cible_propose": row["fichier_cible_propose"], "type_page": row["type_page"],
                "priorite": row["priorite"], "indexation_proposee": index, "statut": "proposé — à valider",
            })

    extras_rows = []
    mapped_files = {EXISTING[u][0] for u in EXISTING}
    for fname in existing_files:
        if fname in mapped_files:
            continue
        s = open(os.path.join(SITE, fname), encoding="utf8").read()
        title = re.search(r"<title>(.*?)</title>", s, re.S)
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
        meta = next((e for e in EXTRAS if e[0] == fname), None)
        extras_rows.append({
            "fichier": fname,
            "title": html.unescape(re.sub(r"<[^>]+>", "", title.group(1)).strip()) if title else "",
            "h1": html.unescape(re.sub(r"<[^>]+>", "", h1.group(1)).strip()) if h1 else "",
            "constat": meta[1] if meta else "Page existante non mappée dans la Feuille 1.",
            "recommandation": meta[2] if meta else "Conserver et arbitrer le rattachement.",
            "validation_requise": "Oui — décision de rattachement/conservation",
        })
    with open(os.path.join(ROOT, "01_AUDIT", "03_PAGES_EXISTANTES_HORS_MATRICE.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["fichier", "title", "h1", "constat", "recommandation", "validation_requise"])
        w.writeheader()
        w.writerows(extras_rows)

    # --- Synthèse ---
    from collections import Counter
    p1 = [r for r in rows if r["priorite"] == "P1"]
    p2 = [r for r in rows if r["priorite"] == "P2"]
    reused = [r for r in rows if r["page_existante"] != "aucune"]
    creations = [r for r in rows if r["page_existante"] == "aucune"]
    stats = {
        "total_lignes": len(rows),
        "p1": len(p1), "p2": len(p2),
        "reutilisees": len(reused), "reutilisees_p1": len([r for r in reused if r["priorite"] == "P1"]),
        "a_creer": len(creations), "a_creer_p1": len([r for r in creations if r["priorite"] == "P1"]),
        "a_creer_p2": len([r for r in creations if r["priorite"] == "P2"]),
        "statuts": dict(Counter(r["statut_rapprochement"] for r in rows)),
        "types": dict(Counter(r["type_page"] for r in rows)),
        "lp_fournies": [{"ligne": r["ligne"], "url_proposee": r["url_proposee"], "url_lp": r["url_lp_sea_existante"], "page_existante": r["page_existante"]} for r in rows if "LP fournie" in r["statut_rapprochement"]],
        "pages_existantes_total": len(existing_files),
        "pages_existantes_mappees": len(mapped_files),
        "pages_existantes_hors_matrice": len(extras_rows),
        "collisions_fichiers": [r["fichier_cible_propose"] for r in creations if r["fichier_cible_propose"].startswith("n-")],
    }
    with open(os.path.join(ROOT, "01_AUDIT", "stats_audit.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)
    print(json.dumps(stats, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
