# İkinci Ekran

Telefonu ya da tableti **bilgisayarın canlı paneli** veya **ikinci monitörü** yapan sistem. Tek giriş noktası `ekran.py`;
hangi bilgisayarda hangi parçanın çalışacağını kendisi seçer.

| Parça | Ne yapar | Nerede çalışır |
|---|---|---|
| `bilesenler/panel` | Telefonda tarayıcıdan canlı panel: işlemci, ekran kartı, bellek, disk, ağ, müzik, fotoğraf | Linux, Windows, macOS |
| `bilesenler/monitor-linux` | Tablet = USB ile gerçek ikinci monitör + kalem | Linux |
| `bilesenler/monitor-win-mac` | Telefon/tablet = USB ya da Wi-Fi ile ikinci monitör + dokunmatik + kalem | Windows, macOS |

## Öne çıkanlar

- **QR ile eşleme:** bilgisayardaki İkinci Ekran penceresinde eşleme kodu ve QR görünür; cihazın kamerasıyla okutunca kod yazmadan bağlanır. Telefon ve tablet birlikte eşli kalabilir.
- **Ekran ışığı:** panel ayarlarında her cihaza özel sayfa parlaklığı (%60–%200) ve kabloyla bağlı cihazın gerçek ekran parlaklığı.
- **Ekran kartı bekçisi:** NVIDIA kart sistemden koparsa (ör. "GPU has fallen off the bus") panel kırmızı uyarı ve ses verir; kopmadan önceki son ölçümler `~/.sparescreen/gpu-kopmalari/` altına kaydedilir.
- **Eski işlemciler:** "Package" sensörü olmayan eski Intel Xeon'larda sıcaklık çekirdeklerden okunur.
- **Türkçe arayüz.**

## Kullanım

```bash
python3 ekran.py durum              # bu bilgisayarda ne çalışır, ne eksik
python3 ekran.py panel              # panel; telefondan http://<bilgisayar-ip>:8770 aç, eşleme kodunu gir
python3 ekran.py panel --demo       # sahte veriyle dene
python3 ekran.py kur monitor        # ikinci monitörün derleme komutu (--calistir ile derler)
python3 ekran.py monitor            # ikinci monitörü başlat
python3 ekran.py pencere            # bilgisayarda kod + QR penceresi
python3 -m pytest testler           # testler
```

Panel portu **8770**. Telefondan açılmıyorsa bilgisayarın güvenlik duvarında bu porta ev ağından izin verilmelidir
(Linux/ufw: `sudo ufw allow from 192.168.1.0/24 to any port 8770 proto tcp`).

Lisans: MIT, bkz. `LICENSE` ve `NOTICE.md`.
