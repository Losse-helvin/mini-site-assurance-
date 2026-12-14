#!/usr/bin/env python3
"""Contrôle de similarité du contenu principal entre les pages (lecture seule).

Compare les textes visibles de la zone <main> (ou du corps hors pied de page pour l'accueil)
par Jaccard sur les 4-grammes de mots. Sert de garde-fou anti-duplication (critère T4/S4 du
plan de tests : aucune paire > 0,5). Écrit un rapport court dans 07_QA/04_CONTROLE_SIMILARITE.md.

Usage : python3 tools/check_similarity.py [seuil=0.20]
Code de sortie 0 si aucune paire ne dépasse 0,5 (seuil bloquant), 1 sinon.
"""
import itertools
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site-assurances_02")
OUT = os.path.join(ROOT, "07_QA", "04_CONTROLE_SIMILARITE.md")


def main_text(html):
    start = html.find("<main")
    end = html.find("</main>", start) if start != -1 else -1
    if start == -1 or end == -1 or len(re.sub(r"<[^>]+>", " ", html[start:end]).split()) < 20:
        start = html.find("<body")
        end = html.rfind("<footer")
    body = html[start:end] if start != -1 and end != -1 else html
    body = re.sub(r"<script.*?</script>|<style.*?</style>", " ", body, flags=re.S)
    return " ".join(re.sub(r"<[^>]+>", " ", body).split())


def grams(text):
    words = text.split()
    return set(zip(*(words[i:] for i in range(4)))) if len(words) >= 4 else set()


def main():
    threshold = float(sys.argv[1]) if len(sys.argv) > 1 else 0.20
    files = sorted(f for f in os.listdir(SITE) if f.endswith(".html"))
    data = {}
    for f in files:
        data[f] = grams(main_text(open(os.path.join(SITE, f), encoding="utf-8").read()))
    pairs = []
    for a, b in itertools.combinations(files, 2):
        sa, sb = data[a], data[b]
        if not sa or not sb:
            continue
        j = len(sa & sb) / len(sa | sb)
        if j >= threshold:
            pairs.append((j, a, b))
    pairs.sort(reverse=True)
    blocking = [p for p in pairs if p[0] > 0.5]

    lines = [
        "# Contrôle de similarité du contenu principal",
        "",
        "Généré par `python3 tools/check_similarity.py` (lecture seule). Indice : Jaccard sur les",
        "4-grammes de mots du contenu `<main>` (accueil : corps hors pied de page).",
        "Seuil d'alerte : 0,20 — seuil bloquant : 0,50 (plan de tests § 2, S4).",
        "",
        f"- Pages analysées : {len(files)}",
        f"- Paires ≥ {threshold:.2f} : {len(pairs)}",
        f"- Paires > 0,50 (bloquantes) : {len(blocking)}",
        "",
    ]
    if pairs:
        lines += ["| Indice | Page A | Page B |", "|---|---|---|"]
        lines += [f"| {j:.2f} | {a} | {b} |" for j, a, b in pairs[:50]]
    else:
        lines.append("- Aucune paire au-dessus du seuil d'alerte.")
    lines += [
        "",
        "Note : les pages d'un même métier partagent un socle de mentions transverses",
        "(disclaimer, note de hero) ; l'indice mesure l'ensemble du texte principal, pas la",
        "structure. Une paire proche du seuil mérite une relecture éditoriale, pas forcément une réécriture.",
    ]
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"Paires >= {threshold:.2f} : {len(pairs)} | bloquantes (>0,50) : {len(blocking)} | rapport : {os.path.relpath(OUT, ROOT)}")
    for j, a, b in pairs[:5]:
        print(f"  {j:.2f}  {a}  {b}")
    return 1 if blocking else 0


if __name__ == "__main__":
    raise SystemExit(main())
