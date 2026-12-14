#!/usr/bin/env python3
"""Vérifie qu'une page HTML contient au moins un bloc JSON-LD valide."""
import json
import re
import sys

RE = re.compile(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', re.S)


def main() -> int:
    if len(sys.argv) < 2:
        print("usage: check_jsonld.py <fichier.html> [nom_page]")
        return 2
    path = sys.argv[1]
    name = sys.argv[2] if len(sys.argv) > 2 else path
    with open(path, encoding="utf-8") as fh:
        html = fh.read()
    blocks = RE.findall(html)
    if not blocks:
        print(f"ECHEC-LD {name} : aucun JSON-LD")
        return 1
    for b in blocks:
        try:
            json.loads(b)
        except Exception as exc:
            print(f"ECHEC-LD {name} : {exc}")
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
