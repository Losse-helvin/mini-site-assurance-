#!/usr/bin/env python3
"""Convertit la police locale Manrope.ttf en WOFF2 (même famille, mêmes glyphes).

Le fichier source reste en place (repli pour les navigateurs sans WOFF2).
Dépendances : fonttools + brotli (pip install fonttools brotli).
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "site-assurances_02", "assets", "fonts", "Manrope.ttf")
DST = os.path.join(ROOT, "site-assurances_02", "assets", "fonts", "Manrope.woff2")


def main() -> int:
    try:
        from fontTools.ttLib import TTFont
    except ImportError:
        print("fonttools indisponible : pip install fonttools brotli", file=sys.stderr)
        return 2
    if not os.path.exists(SRC):
        print(f"source introuvable : {SRC}", file=sys.stderr)
        return 2
    font = TTFont(SRC)
    font.flavor = "woff2"
    font.save(DST)
    src_size = os.path.getsize(SRC)
    dst_size = os.path.getsize(DST)
    print(f"Manrope.woff2 : {dst_size} octets (source TTF {src_size} octets, ratio {dst_size/src_size:.2%})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
