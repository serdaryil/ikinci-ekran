import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import ekran  # noqa: E402


def test_isletime_gore_ikinci_monitor():
    assert ekran.monitor_bileseni("linux") == "uscreen"
    assert ekran.monitor_bileseni("windows") == "usethatscreen"
    assert ekran.monitor_bileseni("macos") == "usethatscreen"


def test_durum_uc_bileseni_ve_eksikleri_soyler():
    d = ekran.durum("linux")
    assert set(d["bilesenler"]) == {"uscreen", "sparescreen", "usethatscreen"}
    assert d["bilesenler"]["sparescreen"]["bu_bilgisayarda"] and d["bilesenler"]["uscreen"]["bu_bilgisayarda"]
    assert not d["bilesenler"]["usethatscreen"]["bu_bilgisayarda"]
    assert isinstance(d["eksik"], list) and d["panel_port"] != 8765


def test_panel_portu_jarvis_ile_cakismaz_ve_kullanici_ezebilir():
    cmd, env = ekran.panel_komutu(["--demo"])
    assert cmd[1:3] == ["-m", "sparescreen"] and "--port" in cmd and "8770" in cmd
    assert str(ekran.BIL / "sparescreen") in env["PYTHONPATH"]
    cmd, _ = ekran.panel_komutu(["--port", "9000"])
    assert cmd.count("--port") == 1 and "9000" in cmd


def test_kur_komutlari():
    assert ekran.kur_komutlari("linux")[0][:2] == ["make", "-C"]
    assert "Cargo.toml" in ekran.kur_komutlari("windows")[0][-1]
    assert ekran.kur_komutlari("macos")[0][0] == "swift"


def test_kaynaklar_kaydi_lisans_ve_yazar_tasir():
    k = json.loads((ekran.KOK / "kaynaklar.json").read_text(encoding="utf-8"))["bilesenler"]
    assert all(v["lisans"] == "MIT" and v["yazar"] and v["commit"] for v in k.values())


def test_panel_secenekleri_sparescreene_gecer(monkeypatch):
    gelen = {}
    monkeypatch.setattr(ekran.subprocess, "call", lambda cmd, env=None: gelen.setdefault("cmd", cmd) and 0)
    monkeypatch.setattr(ekran, "BIL", ekran.KOK)  # var olan bir klasor
    assert ekran.main(["panel", "--demo", "--host", "127.0.0.1"]) == 0
    assert gelen["cmd"][-3:] == ["--demo", "--host", "127.0.0.1"]
