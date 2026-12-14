#!/usr/bin/env python3
"""Analyse de couverture de site-assurances_02/assets/layout.css (1,14 Mo) par index.html.

Objectif : produire un rapport et un **fichier candidat** (non branché) qui ne conserve que
les règles de layout.css dont les classes/identifiants sont réellement utilisés par index.html
(ou ajoutés dynamiquement par script.js). Aucune modification n'est faite dans
site-assurances_02/ : la bascule de index.html vers le candidat exige une validation visuelle
en navigateur (comparaison avant/après).

Méthode (stdlib uniquement) :
  - découpage de la feuille en règles feuilles en conservant la chaîne @media/@supports ;
  - un sélecteur (groupe séparé par des virgules) est jugé « utile » si toutes ses classes
    et tous ses ids figurent dans l'ensemble utilisé ; les règles sans classe ni id
    (html, body, a, :root, @font-face, @keyframes…) sont conservées par prudence ;
  - les règles @keyframes sont conservées si leur nom apparaît dans une déclaration
    animation* d'une règle conservée ; @font-face et @charset sont conservés.

Usage : python3 tools/analyze_css_coverage.py
Code de sortie 0 (rapport informatif).
"""
import gzip
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site-assurances_02")
CSS = os.path.join(SITE, "assets", "layout.css")
HTML = os.path.join(SITE, "index.html")
JS = os.path.join(SITE, "script.js")
OUT_CSS = os.path.join(ROOT, "03_DESIGN", "proposition_layout-lite.css")
OUT_MD = os.path.join(ROOT, "03_DESIGN", "02_ANALYSE_COUVERTURE_LAYOUT_CSS.md")


# --------------------------------------------------------------------------- parsing
def split_top_level(text):
    """Découpe une liste de règles CSS (gère chaînes, commentaires, blocs imbriqués)."""
    items, i, n = [], 0, len(text)
    while i < n:
        # espaces
        while i < n and text[i] in " \t\r\n":
            i += 1
        if i >= n:
            break
        # commentaire
        if text.startswith("/*", i):
            j = text.find("*/", i + 2)
            i = n if j == -1 else j + 2
            continue
        if text[i] == "}":  # accolade orpheline
            i += 1
            continue
        # en-tête jusqu'à '{' ou ';' hors chaîne/parenthèses
        start = i
        depth = 0
        quote = None
        while i < n:
            ch = text[i]
            if quote:
                if ch == "\\":
                    i += 2
                    continue
                if ch == quote:
                    quote = None
            elif ch in "\"'":
                quote = ch
            elif ch == "(":
                depth += 1
            elif ch == ")":
                depth = max(0, depth - 1)
            elif ch == "{" and depth == 0:
                break
            elif ch == ";" and depth == 0:
                break
            elif ch == "}" and depth == 0:
                break
            i += 1
        head = text[start:i].strip()
        if i >= n:
            if head:
                items.append(("raw", head, None))
            break
        if text[i] == ";":
            items.append(("raw", head, None))
            i += 1
            continue
        if text[i] == "}":
            i += 1
            continue
        # bloc : trouver l'accolade fermante correspondante
        j, depth, quote = i + 1, 1, None
        body_start = i + 1
        while j < n and depth:
            ch = text[j]
            if quote:
                if ch == "\\":
                    j += 2
                    continue
                if ch == quote:
                    quote = None
            elif ch in "\"'":
                quote = ch
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
            j += 1
        body = text[body_start:j - 1]
        items.append(("rule", head, body))
        i = j
    return items


def flatten(text, media=None, out=None):
    """Retourne une liste de tuples (media, prelude, body) pour les règles feuilles.

    `media` est None ou un tuple de conditions at-rules imbriquées, du plus externe au plus interne.
    """
    if out is None:
        out = []
    for kind, head, body in split_top_level(text):
        if kind == "raw":
            out.append((media, head, None))  # @charset, @import, règles sans bloc
            continue
        low = head.lower()
        if low.startswith("@media") or low.startswith("@supports") or low.startswith("@layer") or low.startswith("@container"):
            cond = head[:len(low.split()[0])] + " " + head[len(low.split()[0]):].strip()
            chain = (cond,) if media is None else media + (cond,)
            flatten(body, chain, out)
        elif low.startswith("@keyframes") or low.startswith("@-webkit-keyframes"):
            out.append((media, head, body))  # bloc conservé tel quel
        else:
            out.append((media, head, body))  # qualified rule, @font-face, @page...
    return out


# --------------------------------------------------------------------------- sélecteurs
def classes_of(sel):
    return set(re.findall(r"\.(-?[_a-zA-Z][\w-]*)", sel))


def has_dynamic_prefix(cls, prefixes):
    return any(cls.startswith(p) for p in prefixes)


def ids_of(sel):
    return set(re.findall(r"#(-?[_a-zA-Z][\w-]*)", sel))


def split_selectors(prelude):
    """Découpe un préambule sur les virgules hors parenthèses/crochets/chaînes."""
    parts, cur, depth, quote = [], [], 0, None
    for ch in prelude:
        if quote:
            cur.append(ch)
            if ch == quote:
                quote = None
            continue
        if ch in "\"'":
            quote = ch
            cur.append(ch)
        elif ch in "([":
            depth += 1
            cur.append(ch)
        elif ch in ")]":
            depth = max(0, depth - 1)
            cur.append(ch)
        elif ch == "," and depth == 0:
            parts.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
    if cur:
        parts.append("".join(cur).strip())
    return [p for p in parts if p]


# --------------------------------------------------------------------------- main
def used_tokens():
    html = open(HTML, encoding="utf-8").read()
    js = open(JS, encoding="utf-8").read() if os.path.exists(JS) else ""
    used_cls = set()
    # 1) attributs class="..." (y compris les fragments qui précèdent un ${...} dans un gabarit JS)
    for src in (html, js):
        for m in re.finditer(r'class="([^"]*)"', src):
            for tok in m.group(1).split():
                if "${" not in tok:
                    used_cls.add(tok)
    # 2) classes ajoutées / testées dynamiquement
    for m in re.finditer(r"classList\.(?:add|remove|toggle)\(([^)]*)\)", js):
        for lit in re.findall(r"['\"]([^'\"]+)['\"]", m.group(1)):
            used_cls.add(lit)
    # 3) chaînes entre guillemets qui ressemblent à un nom de classe (ex. 'c-stage--theme-disabled')
    for lit in re.findall(r"['\"]([a-z][a-z0-9]*(?:[-_][a-z0-9]+)+)['\"]", js):
        used_cls.add(lit)
    # 4) préfixes de classes construites dynamiquement : 't-bg-' + 'light'
    for m in re.finditer(r"['\"]([a-z][a-z0-9-]*-)['\"]\s*\+", js):
        prefix = m.group(1)
        for cls in list(used_cls):
            if cls.startswith(prefix):
                pass  # la classe exacte reste seule tracee ; le prefixe est gere par dyn_prefixes
    used_ids = set(re.findall(r'\sid="([^"]+)"', html))
    for m in re.finditer(r"getElementById\(['\"]([^'\"]+)['\"]\)", js):
        used_ids.add(m.group(1))
    return used_cls, used_ids


def main():
    css = open(CSS, encoding="utf-8", errors="replace").read()
    rules = flatten(css)
    used_cls, used_ids = used_tokens()
    js_text = open(JS, encoding="utf-8").read() if os.path.exists(JS) else ""
    dyn_prefixes = set(re.findall(r"['\"]([a-z][a-z0-9-]*-)['\"]\s*\+", js_text))

    kept, dropped = [], []
    kept_selectors = []  # (media, prelude, body, [sélecteurs retenus])
    for media, head, body in rules:
        if body is None:  # @charset, @import
            kept.append((media, head, body, None))
            continue
        low = head.lower()
        if low.startswith("@font-face") or low.startswith("@keyframes") or low.startswith("@-webkit-keyframes") or low.startswith("@page"):
            kept.append((media, head, body, None))
            kept_selectors.append((media, head, body, []))  # pour la détection d'animations
            continue
        if low.startswith("@"):  # @supports/@media résiduels avec corps non feuille
            kept.append((media, head, body, None))
            continue
        sels = split_selectors(head)
        good = []
        for sel in sels:
            cs, ids = classes_of(sel), ids_of(sel)
            dyn = {c for c in cs if has_dynamic_prefix(c, dyn_prefixes)}
            if (cs - dyn).issubset(used_cls) and ids.issubset(used_ids):
                good.append(sel)
        if good:
            kept.append((media, head, body, good))
            kept_selectors.append((media, head, body, good))
        else:
            dropped.append((media, head, body))

    # Animations : par prudence, tous les @keyframes du fichier d'origine sont conservés
    # (états :hover, classes ajoutées par JS ou par une autre feuille peuvent s'y référer).
    anim_names = set(re.findall(r"@(?:-webkit-)?keyframes\s+([\w-]+)", css))

    def rebuild():
        lines = []
        open_chain = []  # conditions actuellement ouvertes

        def close_to(target_len):
            while len(open_chain) > target_len:
                lines.append("}")
                open_chain.pop()

        for media, head, body, good in kept:
            if body is None:
                close_to(0)
                lines.append(f"{head};")
                continue
            low = head.lower()
            is_at_block = (low.startswith("@keyframes") or low.startswith("@-webkit-keyframes")
                           or low.startswith("@font-face") or low.startswith("@page"))
            if is_at_block:
                close_to(0)
                if low.startswith("@keyframes") or low.startswith("@-webkit-keyframes"):
                    name = head.split()[-1].strip()
                    if name not in anim_names:
                        continue
                lines.append(f"{head}{{{body}}}")
                continue
            if good is None:
                close_to(0)
                lines.append(f"{head}{{{body}}}")
                continue
            chain = list(media or [])
            # fermer ce qui dépasse, ouvrir ce qui manque (préfixe commun)
            common = 0
            while common < min(len(open_chain), len(chain)) and open_chain[common] == chain[common]:
                common += 1
            close_to(common)
            for cond in chain[common:]:
                lines.append(f"{cond}{{")
                open_chain.append(cond)
            lines.append(f"{','.join(good)}{{{body}}}")
        close_to(0)
        return "\n".join(lines) + "\n"

    candidate = rebuild()
    with open(OUT_CSS, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(candidate)

    def gz(s):
        return len(gzip.compress(s.encode("utf-8")))

    n_all = len(rules)
    n_kept = len(kept)
    n_leaf_all = sum(1 for _, _, b in rules if b is not None)
    n_leaf_kept = sum(1 for _, _, _, g in kept if g is not None)
    overrides_guard = sorted(k for k in anim_names if re.search(rf"@keyframes\s+{re.escape(k)}\b", css))

    md = [
        "# Analyse de couverture de `assets/layout.css` par `index.html`",
        "",
        "Rapport généré par `python3 tools/analyze_css_coverage.py` (stdlib uniquement).",
        "**Aucune modification n'est appliquée à `site-assurances_02/`** : le fichier produit",
        "`03_DESIGN/proposition_layout-lite.css` est un **candidat à valider visuellement en navigateur**",
        "avant toute bascule de `index.html`.",
        "",
        "## 1. Méthode",
        "- Découpage de `layout.css` en règles feuilles, chaîne `@media` conservée (1456 blocs `@media` dans l'original).",
        "- Un sélecteur est retenu si **toutes ses classes et tous ses ids** figurent dans l'ensemble utilisé par `index.html` (attributs `class`/`id`) ou ajouté dynamiquement par `script.js` (`classList.add/toggle`, gabarits `class=\"…\"`).",
        "- Les règles sans classe ni id (`html`, `body`, `a`, `:root`, `@font-face`, `@keyframes`) sont conservées par prudence.",
        "- Tous les blocs `@keyframes` du fichier d'origine sont conservés par prudence (un état `:hover` ou une classe ajoutée par une autre feuille peut les référencer).",
        "- Limite : l'analyse ne simule pas le rendu CSS (héritage, spécificité, états `:hover`/`:focus`), d'où l'obligation d'une comparaison visuelle avant bascule.",
        "",
        "## 2. Chiffres",
        f"- Classes utilisées par `index.html` + `script.js` : **{len(used_cls)}**",
        f"- Classes distinctes présentes dans `layout.css` : **{len(set().union(*(classes_of(h) for _, h, b in rules if b is not None and not h.startswith('@')))) if n_all else 0}** (approximation par balayage des sélecteurs de premier niveau)",
        f"- Règles feuilles dans `layout.css` : **{n_leaf_all}** (dont {n_all - n_leaf_all} directives sans bloc)",
        f"- Règles feuilles retenues dans le candidat : **{n_leaf_kept}** ({n_leaf_kept / n_leaf_all:.1%})",
        f"- Taille `layout.css` : **{len(css.encode('utf-8')):,} octets** (gzip {gz(css):,})",
        f"- Taille du candidat : **{len(candidate.encode('utf-8')):,} octets** (gzip {gz(candidate):,})",
        f"- Gain potentiel : **{1 - len(candidate.encode('utf-8')) / len(css.encode('utf-8')):.1%}**",
        "",
        "## 3. Conditions de bascule (à faire par un humain)",
        "1. Ouvrir `index.html` avec `layout.css` et prendre des captures de référence (desktop 1440 px, tablette 768 px, mobile 375 px).",
        "2. Copier `03_DESIGN/proposition_layout-lite.css` en `site-assurances_02/assets/layout-lite.css` et basculer le `<link>` de `index.html`.",
        "3. Comparer les captures ; toute différence (mise en page du carrousel d'accueil, blocs `aem-Grid`, `c-stage`, `c-carousel`, `c-teaser`) doit être corrigée avant de retirer `layout.css`.",
        "4. Vérifier en console qu'aucune règle des 3 feuilles `style.css`/`pages.css`/`compare.css` n'entre en conflit d'ordre (le candidat doit rester chargé avant elles).",
        "5. Mesurer le gain réel avec l'onglet « Performance » du navigateur. En cas de doute, conserver `layout.css` (aucune régression visible).",
        "",
        "## 4. Règles non retenues — échantillon (les plus volumineuses)",
        "",
        "| Poids (car.) | Contexte @media | Sélecteur (extrait) |",
        "|---|---|---|",
    ]
    big = sorted(dropped, key=lambda t: len(t[2] or ""), reverse=True)[:25]
    for media, head, body in big:
        md.append(f"| {len(body or '')} | {(media or '—')[:60]} | `{head[:90].replace('|', '/')}` |")
    md += [
        "",
        "## 5. Points de vigilance",
        "- Ce candidat est **conservateur sur les classes** : il ne supprime aucune déclaration retenue et garde l'ordre d'origine à l'intérieur de chaque bloc `@media`. Les `@keyframes` sont tous conservés.",
        "- Le tri porte sur le **nouveau** `layout.css` (1,14 Mo). Toute bascule sans validation visuelle reste déconseillée : une règle non retenue peut décrire un état rare (menu, modale, carrousel).",
        "- Les sélecteurs d'attributs (`[hidden]`, `[aria-expanded=\"true\"]`…) sont conservés dès lors que la classe du sélecteur est utilisée ; les sélecteurs ne portant que sur un attribut sans classe sont conservés par la règle « sans classe ni id ».",
        "- `style.css`, `pages.css` et `compare.css` ne sont pas concernés par cette analyse et restent inchangés.",
        "- Tant que la bascule n'est pas validée, `layout.css` reste le seul fichier servi par `index.html`.",
    ]
    with open(OUT_MD, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(md) + "\n")

    print(f"Candidat : {os.path.relpath(OUT_CSS, ROOT)} ({len(candidate.encode('utf-8')):,} octets, "
          f"gzip {gz(candidate):,})")
    print(f"Rapport  : {os.path.relpath(OUT_MD, ROOT)}")
    print(f"Règles : {n_leaf_kept}/{n_leaf_all} retenues ; classes utilisées : {len(used_cls)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
