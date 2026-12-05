import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import ekran  # noqa: E402


def test_isletime_gore_ikinci_monitor():
    assert ekran.monitor_bileseni("linux") == "monitor-linux"
    assert ekran.monitor_bileseni("windows") == "monitor-win-mac"
    assert ekran.monitor_bileseni("macos") == "monitor-win-mac"


def test_durum_uc_bileseni_ve_eksikleri_soyler():
    d = ekran.durum("linux")
    assert set(d["bilesenler"]) == {"monitor-linux", "panel", "monitor-win-mac"}
    assert d["bilesenler"]["panel"]["bu_bilgisayarda"] and d["bilesenler"]["monitor-linux"]["bu_bilgisayarda"]
    assert not d["bilesenler"]["monitor-win-mac"]["bu_bilgisayarda"]
    assert isinstance(d["eksik"], list) and d["panel_port"] != 8765


def test_panel_portu_jarvis_ile_cakismaz_ve_kullanici_ezebilir():
    cmd, env = ekran.panel_komutu(["--demo"])
    assert cmd[1:3] == ["-m", "sparescreen"] and "--port" in cmd and "8770" in cmd
    assert str(ekran.BIL / "panel") in env["PYTHONPATH"]
    cmd, _ = ekran.panel_komutu(["--port", "9000"])
    assert cmd.count("--port") == 1 and "9000" in cmd


def test_kur_komutlari():
    assert ekran.kur_komutlari("linux")[0][:2] == ["make", "-C"]
    assert "Cargo.toml" in ekran.kur_komutlari("windows")[0][-1]
    assert ekran.kur_komutlari("macos")[0][0] == "swift"


def test_kaynaklar_kaydi_lisans_ve_yazar_tasir():
    k = json.loads((ekran.KOK / "kaynaklar.json").read_text(encoding="utf-8"))["bilesenler"]
    assert all(v["lisans"] == "MIT" and v["yazar"] and v["commit"] for v in k.values())
    assert all((ekran.BIL / ad / "LICENSE").is_file() for ad in k) or not ekran.BIL.is_dir()


def test_panel_secenekleri_panele_gecer(monkeypatch):
    gelen = {}
    monkeypatch.setattr(ekran.subprocess, "call", lambda cmd, env=None: gelen.setdefault("cmd", cmd) and 0)
    monkeypatch.setattr(ekran, "BIL", ekran.KOK)  # var olan bir klasor
    assert ekran.main(["panel", "--demo", "--host", "127.0.0.1"]) == 0
    assert gelen["cmd"][-3:] == ["--demo", "--host", "127.0.0.1"]


def test_esleme_kodu_dosyaya_yazilir(tmp_path, monkeypatch):
    sys.path.insert(0, str(ekran.BIL / "panel"))
    from sparescreen.pairing import Pairing
    f = tmp_path / "kod.txt"
    monkeypatch.setenv("IKINCI_EKRAN_KOD_DOSYASI", str(f))
    p = Pairing(tmp_path / "devices.json", single=False)
    p.write_code_file()
    assert p.code in f.read_text(encoding="utf-8")
    eski = p.code
    p._rotate()
    assert p.code in f.read_text(encoding="utf-8") and (p.code != eski or len(p.code) == 6)


def test_usb_cihaz_isigi_uygulanir_ve_karartmada_dokunulmaz():
    sys.path.insert(0, str(ekran.BIL / "panel"))
    from sparescreen.config import clean
    from sparescreen.usb import UsbBridge
    assert clean({"usb_brightness": 70}) == {"usb_brightness": 70}
    assert clean({"usb_brightness": None}) == {"usb_brightness": None}
    assert clean({"usb_brightness": 500}) == {} and clean({"usb_brightness": True}) == {}
    seviye = {"v": 70}
    b = UsbBridge("adb", 8770, brightness=lambda: seviye["v"])
    komutlar = []
    b._run = lambda *a: komutlar.append(a) or ""
    b._try_light("S1")
    assert ("-s", "S1", "shell", "settings", "put", "system", "screen_brightness", "178") in komutlar
    komutlar.clear()
    b._try_light("S1")
    assert komutlar == []                                   # ayni deger tekrar gonderilmez
    seviye["v"] = None
    b._try_light("S1")
    assert komutlar == []                                   # "Dokunma": cihaza hic dokunulmaz
