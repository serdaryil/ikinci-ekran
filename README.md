# İkinci Ekran

Telefonu ya da tableti **bilgisayarın canlı paneli** veya **ikinci monitörü** yapan sistem. Tek giriş noktası `ekran.py`;
hangi bilgisayarda hangi parçanın çalışacağını kendisi seçer.

| Parça | Ne yapar | Nerede çalışır |
|---|---|---|
| `bilesenler/panel` | Telefonda tarayıcıdan canlı panel: işlemci, ekran kartı, bellek, disk, ağ, müzik, fotoğraf | Linux, Windows, macOS |
| `bilesenler/monitor-linux` | Tablet = USB ile gerçek ikinci monitör + kalem | Linux |
| `bilesenler/monitor-win-mac` | Telefon/tablet = USB ya da Wi-Fi ile ikinci monitör + dokunmatik + kalem | Windows, macOS |

## Kullanım

```bash
python3 ekran.py durum              # bu bilgisayarda ne çalışır, ne eksik
python3 ekran.py panel              # panel; telefondan http://<bilgisayar-ip>:8770 aç, eşleme kodunu gir
python3 ekran.py panel --demo       # sahte veriyle dene
python3 ekran.py kur monitor        # ikinci monitörün derleme komutu (--calistir ile derler)
python3 ekran.py monitor            # ikinci monitörü başlat
python3 -m pytest testler           # testler
```

Panel portu **8770**. Telefondan açılmıyorsa bilgisayarın güvenlik duvarında bu porta ev ağından izin verilmelidir
(Linux/ufw: `sudo ufw allow from 192.168.1.0/24 to any port 8770 proto tcp`).

Lisans: MIT, bkz. `LICENSE` ve `NOTICE.md`.
