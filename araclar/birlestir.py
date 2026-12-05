#!/usr/bin/env python3
"""Ust projelerdeki yenilikleri GORMEK icin: bilesenlere dokunmaz, yalniz farki listeler.

    python3 araclar/birlestir.py --karsilastir

bilesenler/ bu depoda gelistirilir; ust projeden bir duzeltme alinacaksa fark okunup elle uygulanir.
Kayitli commit kaynaklar.json'dadir (MIT: her bilesenin LICENSE dosyasi yerinde kalmalidir)."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent


def git(*a, cwd=None) -> str:
    return subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def main(argv: list[str]) -> int:
    if "--karsilastir" not in argv:
        print(__doc__)
        return 2
    kayit = json.loads((KOK / "kaynaklar.json").read_text(encoding="utf-8"))["bilesenler"]
    with tempfile.TemporaryDirectory() as t:
        for ad, b in kayit.items():
            yol = Path(t) / ad
            git("clone", "-q", b["depo"] + ".git", str(yol))
            son = git("rev-parse", "--short", "HEAD", cwd=yol)
            if son == b["commit"]:
                print(f"{ad}: yeni bir sey yok ({son})")
                continue
            print(f"== {ad}: {b['commit']} -> {son}")
            print(git("log", "--oneline", f"{b['commit']}..HEAD", cwd=yol))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
