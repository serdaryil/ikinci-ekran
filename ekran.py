#!/usr/bin/env python3
"""ikinci-ekran -- telefonu/tableti ikinci ekran ya da canli panel yapan uc acik kaynak projenin tek giris noktasi.

    python3 ekran.py durum              # bu bilgisayarda hangi bilesen calisir, ne eksik
    python3 ekran.py panel [--demo]     # SpareScreen: telefonda tarayicidan canli PC paneli (her isletim sistemi)
    python3 ekran.py monitor            # ikinci monitor: Linux -> UScreen, Windows/macOS -> Use That Screen
    python3 ekran.py kur monitor        # ikinci monitor bileseninin derleme komutlari (once goster, --calistir ile yap)

Bilesenler bilesenler/ altinda (araclar/birlestir.py ile gelir). Sadece standart kutuphane kullanir."""
from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent
BIL = KOK / "bilesenler"
PANEL_PORT = 8770          # SpareScreen varsayilani 8765; YETER/Jarvis ayni portu kullaniyor, cakismasin


def isletim() -> str:
    s = platform.system().lower()
    return {"darwin": "macos", "windows": "windows"}.get(s, "linux" if s == "linux" else s)


def monitor_bileseni(os_: str | None = None) -> str | None:
    return {"linux": "uscreen", "windows": "usethatscreen", "macos": "usethatscreen"}.get(os_ or isletim())


def _var(komut: str) -> bool:
    return shutil.which(komut) is not None


def _evdi() -> bool:
    return Path("/sys/devices/evdi").exists() or Path("/sys/module/evdi").exists()


def durum(os_: str | None = None) -> dict:
    os_ = os_ or isletim()
    kayit = json.loads((KOK / "kaynaklar.json").read_text(encoding="utf-8"))["bilesenler"]
    mon = monitor_bileseni(os_)
    araclar = {"python3": True, "adb": _var("adb"), "cargo": _var("cargo"), "git": _var("git")}
    if os_ == "linux":
        araclar["evdi (cekirdek modulu)"] = _evdi()
    b = {}
    for ad, k in kayit.items():
        b[ad] = {"var": (BIL / ad).is_dir(), "commit": k["commit"], "ne": k["ne"],
                 "bu_bilgisayarda": ad == "sparescreen" or ad == mon}
    eksik = []
    if not araclar["adb"]:
        eksik.append("adb yok: telefon/tablet USB ile baglanamaz (Wi-Fi ile panel yine calisir)")
    if mon and not araclar["cargo"]:
        eksik.append(f"cargo (Rust) yok: ikinci monitor ({mon}) derlenemez")
    if os_ == "linux" and not araclar.get("evdi (cekirdek modulu)"):
        eksik.append("EVDI cekirdek modulu yok: UScreen sanal monitor acamaz (paket: evdi-dkms)")
    return {"isletim": os_, "ikinci_monitor": mon, "panel": "sparescreen", "panel_port": PANEL_PORT,
            "araclar": araclar, "bilesenler": b, "eksik": eksik}


def panel_komutu(ek: list[str]) -> tuple[list[str], dict]:
    env = dict(os.environ, PYTHONPATH=str(BIL / "sparescreen") + os.pathsep + os.environ.get("PYTHONPATH", ""))
    if not any(a.startswith("--port") for a in ek):
        ek = ["--port", str(PANEL_PORT), *ek]
    return [sys.executable, "-m", "sparescreen", *ek], env


def kur_komutlari(os_: str | None = None) -> list[list[str]]:
    mon = monitor_bileseni(os_)
    if mon == "uscreen":
        return [["make", "-C", str(BIL / "uscreen"), "build"]]
    if mon == "usethatscreen":
        if (os_ or isletim()) == "windows":
            return [["cargo", "build", "--release", "--manifest-path", str(BIL / "usethatscreen" / "windows" / "Cargo.toml")]]
        return [["swift", "build", "-c", "release", "--package-path", str(BIL / "usethatscreen" / "macos")]]
    return []


def monitor_komutu(os_: str | None = None) -> list[str] | None:
    mon = monitor_bileseni(os_)
    if mon == "uscreen":
        ikili = BIL / "uscreen" / "target" / "release" / "uscreen"
        return [str(ikili), "start"] if ikili.exists() else None
    if mon == "usethatscreen" and (os_ or isletim()) == "windows":
        for ad in ("usethatscreen.exe", "use-that-screen.exe", "host.exe"):
            ikili = BIL / "usethatscreen" / "windows" / "target" / "release" / ad
            if ikili.exists():
                return [str(ikili)]
    return None


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="ekran", description=__doc__.splitlines()[0])
    alt = ap.add_subparsers(dest="komut", required=True)
    alt.add_parser("durum")
    p = alt.add_parser("panel")
    p.add_argument("ek", nargs=argparse.REMAINDER, help="SpareScreen secenekleri (ornek: --demo --no-usb)")
    alt.add_parser("monitor")
    k = alt.add_parser("kur")
    k.add_argument("ne", choices=["monitor"])
    k.add_argument("--calistir", action="store_true")
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ["panel"]:                     # secenekler oldugu gibi SpareScreen'e gider (--demo, --host ...)
        a = argparse.Namespace(komut="panel", ek=argv[1:])
    else:
        a = ap.parse_args(argv)

    if a.komut == "durum":
        print(json.dumps(durum(), ensure_ascii=False, indent=2))
        return 0
    if not BIL.is_dir():
        print("bilesenler/ yok: once 'python3 araclar/birlestir.py' calistir.", file=sys.stderr)
        return 2
    if a.komut == "panel":
        cmd, env = panel_komutu(a.ek)
        print("Panel:", " ".join(cmd))
        return subprocess.call(cmd, env=env)
    if a.komut == "monitor":
        cmd = monitor_komutu()
        if not cmd:
            print(f"Ikinci monitor ({monitor_bileseni()}) derlenmemis: 'python3 ekran.py kur monitor'", file=sys.stderr)
            return 2
        return subprocess.call(cmd)
    if a.komut == "kur":
        for c in kur_komutlari():
            print(("Calistiriliyor: " if a.calistir else "Komut: ") + " ".join(c))
            if a.calistir and subprocess.call(c) != 0:
                return 1
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
