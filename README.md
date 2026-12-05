# ikinci-ekran

Telefonu ya da tableti **ikinci ekran** veya **canlı PC paneli** yapan üç açık kaynak projeyi tek yerde toplayan deneme yapısı.
Tek giriş noktası `ekran.py`; hangi bilgisayarda hangi bileşenin çalışacağını kendisi seçer.

| Ne istiyorsun | Linux | Windows | macOS | Bileşen |
|---|---|---|---|---|
| Telefonda canlı panel (CPU/GPU/RAM, müzik, foto, yapay zekâ kullanımı) | ✓ | ✓ | ✓ | SpareScreen |
| Tablet = gerçek ikinci monitör + kalem (USB) | ✓ | | | UScreen |
| Telefon/tablet = ikinci monitör + dokunmatik + kalem (USB / Wi-Fi) | | ✓ | ✓ | Use That Screen |

## Kullanım

```bash
python3 araclar/birlestir.py        # bileşenleri bilesenler/ altına getirir (kaynaklar.json'daki sürümler)
python3 ekran.py durum              # bu bilgisayarda ne çalışır, ne eksik (adb, Rust, EVDI...)
python3 ekran.py panel --demo       # paneli sahte veriyle dene; telefondan http://<bilgisayar-ip>:8770 aç
python3 ekran.py panel              # gerçek veriyle panel
python3 ekran.py kur monitor        # ikinci monitörün derleme komutu (--calistir ile derler)
python3 ekran.py monitor            # ikinci monitörü başlat
python3 -m pytest testler           # bu deponun testleri
```

Panel portu **8770** (SpareScreen'in varsayılanı 8765, YETER/Jarvis ile çakışıyor). `--port` ile değişir.
Telefon tarafı: SpareScreen için tarayıcı yeterli; ikinci monitör için ilgili projenin Android uygulaması kurulur
(`bilesenler/uscreen/android`, `bilesenler/usethatscreen/android`).

## Güncelleme

`python3 araclar/birlestir.py --guncel` üç projenin en yeni halini alır ve `kaynaklar.json`'u günceller.

## Lisans

Bu deponun kendi dosyaları MIT. Bileşenler kendi MIT lisanslarıyla ve kendi sahiplerine ait; bkz. `NOTICE.md`.
