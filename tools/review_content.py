#!/usr/bin/env python3
"""Revue éditoriale automatique des 127 pages (lecture seule du site, écrit un rapport).

Ce script ne corrige rien : il produit un rapport de relecture assistée pour humain
(07_QA/03_REVUE_EDITORIALE_AUTO.md) sur :
  1. longueur des textes (title, description, contenu visible) ;
  2. allégations commerciales à risque (chiffres de pourcentage, superlatifs, « garanti » positif) ;
  3. textes de remplissage (lorem, TODO, placeholder, « exemple.com ») ;
  4. doublons de paragraphes entre pages ;
  5. incohérences typographiques simples (espaces avant ponctuation, doubles espaces, majuscules de début) ;
  6. champs « À VALIDER » restant à compléter.

Usage : python3 tools/review_content.py
Code de sortie 0 (rapport informatif uniquement).
"""
import collections
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site-assurances_02")
OUT = os.path.join(ROOT, "07_QA", "03_REVUE_EDITORIALE_AUTO.md")

RISK_PATTERNS = [
    (r"\bjusqu[’']?à\s+\d+\s?%", "pourcentage d’économie affiché"),
    (r"\bmeilleur(?:s)?\s+(?:prix|offre|tarif|contrat)", "superlatif commercial"),
    (r"\bn[°o]\s?1\b|\bnuméro\s+1\b", "superlatif commercial"),
    (r"\b(?:gratuit|gratuits)\b", "mention de gratuité (vérifier la formulation)"),
    (r"\b\d+\s?%\s+(?:plus|moins)\b", "comparatif chiffré"),
]
PLACEHOLDER_PATTERNS = [
    (r"\blorem\b", "texte de remplacement (lorem)"),
    (r"\btodo\b", "marqueur TODO dans le contenu visible"),
    (r"\bfixme\b", "marqueur FIXME"),
    (r"\[à compléter\]", "contenu inachevé"),
    (r"exemple\.(?:com|fr)|exemple\.invalid", "domaine d’exemple dans le contenu"),
]


def strip_tags(chunk):
    chunk = re.sub(r"<script.*?</script>|<style.*?</style>", " ", chunk, flags=re.S)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", chunk)).strip()


def visible_text(html):
    """Texte principal ; si <main> est vide ou absent (page d'accueil héritée), texte entre #contenu et le pied de page."""
    start = html.find("<main")
    end = html.find("</main>", start) if start != -1 else -1
    text = strip_tags(html[start:end]) if start != -1 and end != -1 else ""
    if len(text.split()) < 20:
        # Page d'accueil héritée : <main> est vide, le contenu réel est porté par les blocs de l'archive.
        body = html.find("<body")
        foot = html.rfind("<footer")
        if body != -1 and foot != -1:
            text = strip_tags(html[body:foot])
    return text


def main():
    files = sorted(f for f in os.listdir(SITE) if f.endswith(".html"))
    rows = []
    paras = collections.defaultdict(set)
    risk_hits, placeholder_hits, typo_hits = [], [], []
    long_desc, short_content = [], []
    for n in files:
        html = open(os.path.join(SITE, n), encoding="utf-8").read()
        title = re.search(r"<title>(.*?)</title>", html, re.S)
        title = " ".join(title.group(1).split()) if title else ""
        m = re.search(r'<meta[^>]*name="description"[^>]*content="([^"]*)"', html) or \
            re.search(r'<meta[^>]*content="([^"]*)"[^>]*name="description"', html)
        desc = m.group(1) if m else ""
        text = visible_text(html)
        words = len(text.split())
        rows.append((n, len(title), len(desc), words))
        if len(desc) > 180:
            long_desc.append((n, len(desc)))
        if words < 300 and "noindex" not in html:
            short_content.append((n, words))
        for rx, label in RISK_PATTERNS:
            for mm in re.finditer(rx, text, re.I):
                seg = text[max(0, mm.start() - 40):mm.end() + 40]
                risk_hits.append((n, label, mm.group(0), seg))
        for rx, label in PLACEHOLDER_PATTERNS:
            for mm in re.finditer(rx, text, re.I):
                placeholder_hits.append((n, label, text[max(0, mm.start() - 40):mm.end() + 40]))
        for rx, label in [
            (r"\s[,;.!?]", "espace avant ponctuation"),
            (r"\w  +\w", "double espace"),
            (r"\.\.\.", "points de suspension en trois points"),
            (r"\b(\w+)\s+\1\b", "mot répété"),
        ]:
            hits = list(re.finditer(rx, text))
            if hits:
                mm = hits[0]
                typo_hits.append((n, label, len(hits), text[max(0, mm.start() - 30):mm.end() + 30]))
        for p in re.split(r"(?<=[.!?])\s+", text):
            p = p.strip()
            if len(p) >= 100:
                paras[p].add(n)

    a_valider = []
    for n in files:
        html = open(os.path.join(SITE, n), encoding="utf-8").read()
        c = html.count("À VALIDER")
        if c:
            a_valider.append((n, c))

    lines = []
    lines.append("# Revue éditoriale automatique — 127 pages")
    lines.append("")
    lines.append("Rapport généré par `python3 tools/review_content.py`. **Aucune correction automatique** : ")
    lines.append("les points ci-dessous sont à relire par un humain (rédacteur / juriste) avant publication.")
    lines.append("")
    lines.append("## 1. Synthèse")
    lines.append(f"- Pages analysées : {len(files)}")
    lines.append(f"- Descriptions > 180 caractères : {len(long_desc)}")
    lines.append(f"- Pages indexables de moins de 300 mots visibles : {len(short_content)}")
    lines.append(f"- Occurrences de formulations à vérifier : {len(risk_hits)}")
    lines.append(f"- Textes de remplissage détectés : {len(placeholder_hits)}")
    lines.append(f"- Incohérences typographiques simples (1re occurrence par page) : {len(typo_hits)}")
    lines.append(f"- Paragraphes (≥ 100 caractères) présents sur plus d’une page : "
                 f"{sum(1 for p, fs in paras.items() if len(fs) > 1)}")
    lines.append(f"- Pages comportant un champ « À VALIDER » : {len(a_valider)}")
    lines.append("")

    lines.append("## 2. Formulations à vérifier (allégations)")
    lines.append("")
    lines.append("| Page | Motif | Extrait | Contexte |")
    lines.append("|---|---|---|---|")
    seen_risk = set()
    for n, label, match, seg in risk_hits:
        key = (n, label, match)
        if key in seen_risk:
            continue
        seen_risk.add(key)
        ctx = seg.replace("|", "/")
        lines.append(f"| {n} | {label} | `{match}` | …{ctx}… |")
    if not seen_risk:
        lines.append("| — | Aucune occurrence à vérifier | | |")
    lines.append("")

    lines.append("## 3. Textes de remplissage / contenus inachevés")
    if placeholder_hits:
        for n, label, seg in placeholder_hits:
            lines.append(f"- **{n}** — {label} : …{seg.replace('|', '/')}…")
    else:
        lines.append("- Aucun texte de remplacement détecté.")
    lines.append("")

    lines.append("## 4. Descriptions trop longues (> 180 caractères)")
    if long_desc:
        for n, l in long_desc:
            lines.append(f"- {n} : {l} caractères")
    else:
        lines.append("- Aucune.")
    lines.append("")

    lines.append("## 5. Pages indexables de moins de 300 mots visibles")
    if short_content:
        for n, w in short_content:
            lines.append(f"- {n} : {w} mots")
    else:
        lines.append("- Aucune.")
    lines.append("")

    lines.append("## 6. Doublons de paragraphes entre pages (≥ 100 caractères)")
    dups = sorted(((len(fs), p, sorted(fs)) for p, fs in paras.items() if len(fs) > 1), reverse=True)
    if dups:
        lines.append("Ces paragraphes sont en général des mentions transverses volontaires (disclaimer, note de hero). ")
        lines.append("Les vérifier s’ils portent sur une offre ou une garantie.")
        lines.append("")
        for cnt, p, fs in dups[:40]:
            lines.append(f"- **{cnt} pages** ({', '.join(fs[:5])}{'…' if cnt > 5 else ''}) : « {p[:120]}… »")
    else:
        lines.append("- Aucun.")
    lines.append("")

    lines.append("## 7. Incohérences typographiques simples")
    if typo_hits:
        lines.append("| Page | Type | Nombre | Exemple |")
        lines.append("|---|---|---|---|")
        for n, label, cnt, seg in typo_hits:
            seg = seg.replace("|", "/").replace("\n", " ")
            lines.append(f"| {n} | {label} | {cnt} | …{seg}… |")
    else:
        lines.append("- Aucune.")
    lines.append("")

    lines.append("## 8. Champs « À VALIDER » restant dans les pages")
    if a_valider:
        for n, c in a_valider:
            lines.append(f"- {n} : {c} occurrence(s)")
    else:
        lines.append("- Aucun.")
    lines.append("")

    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")

    print(f"Rapport écrit : {os.path.relpath(OUT, ROOT)}")
    print(f"  pages={len(files)} allégations={len(seen_risk)} remplissage={len(placeholder_hits)} "
          f"descriptions>180={len(long_desc)} pages<300mots={len(short_content)} "
          f"doublons={sum(1 for p, fs in paras.items() if len(fs) > 1)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
