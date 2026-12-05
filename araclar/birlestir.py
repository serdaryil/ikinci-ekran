#!/usr/bin/env python3
"""Uc ust projeyi kaynaklar.json'daki commit'lerle bilesenler/ altina koyar (.git'siz, tek kopya).

    python3 araclar/birlestir.py            # kayitli commit'ler
    python3 araclar/birlestir.py --guncel   # ust projelerin en yeni hali; kaynaklar.json guncellenir

Her bilesenin kendi LICENSE dosyasi oldugu gibi kalir (MIT: telif ve izin metni korunmali)."""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
KAYIT = KOK / "kaynaklar.json"
HEDEF = KOK / "bilesenler"


def git(*a, cwd=None) -> str:
    return subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def al(ad: str, b: dict, guncel: bool, gecici: Path) -> str:
    yol = gecici / ad
    git("clone", "-q", b["depo"] + ".git", str(yol))
    if not guncel:
        git("checkout", "-q", b["commit"], cwd=yol)
    commit = git("rev-parse", "--short", "HEAD", cwd=yol)
    hedef = HEDEF / ad
    if hedef.exists():
        shutil.rmtree(hedef)
    shutil.copytree(yol, hedef, ignore=shutil.ignore_patterns(".git"))
    return commit


def main(argv: list[str]) -> int:
    guncel = "--guncel" in argv
    kayit = json.loads(KAYIT.read_text(encoding="utf-8"))
    HEDEF.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        for ad, b in kayit["bilesenler"].items():
            c = al(ad, b, guncel, Path(t))
            print(f"{ad}: {b['commit']} -> {c}" if c != b["commit"] else f"{ad}: {c}")
            b["commit"] = c
    if guncel:
        KAYIT.write_text(json.dumps(kayit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
