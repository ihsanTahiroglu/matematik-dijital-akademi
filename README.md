# Matematik Dijital Akademi

İhsan Tahiroğlu'nun eğitim sitesi: akademik profil tarzında bir portal ve içine gömülü **canlı ders motoru**.
Her ders tek bir Markdown dosyasından üç ekran üretir: **tahta** (1600×900), **eğitmen telefonu** (amaç + söyle/yap/sor kartı) ve **katılımcı telefonu** (istem kopyalama, dosya indirme, oylama/pano). Yönetici için ayrıca salt okunur **izleme ekranı** vardır. Derlemesiz, statik; GitHub Pages'te çalışır.

Resmî bir kurum yayını değildir.

## Sayfalar
| Sayfa | Ne için |
|---|---|
| `index.html` | Portal: profil, eğitimler, gömülü sunum, materyaller, iletişim (metinler `portal.yaml`) |
| `ders-merkezi.html` | Eğitmen: dersi telefondan başlat |
| `tahta.html` | Sınıf bilgisayarı (eşleme kodu ya da bağlantı); `?onizleme=kurs/ders` ile önizleme |
| `egitmen.html` | Eğitmen telefonu (oturum anahtarı yalnız o cihazda) |
| `katilimci.html` | Kursiyerler (QR) |
| `izle.html` | Yönetici: canlı slayt + ders durumu, salt okunur (bağlantı eğitmen menüsünde) |

## Eğitimler
- **MARİFET Projesi · Yapay Zekâ Eğitici Eğitimi M1–M6** (20 ders): `kurslar/marifet-yz/`
- **MARİFET Projesi · Yetişkin Eğitimi Modül 15**: `kurslar/marifet-m15/`

Yeni eğitim eklemek: `CLAUDE.md → Yeni eğitim ekleme`.

## Yerelde deneme
```bash
python3 -m http.server 8000
```
`http://localhost:8000` (portal) → *Ders Merkezi* → "Ağ kullanma" kutusunu işaretleyip bir dersi başlatın → Menü → *Tahtayı bu cihazda aç*, *İzleme ekranını aç*.

## Denetim
```bash
node scripts/dogrula.mjs        # ders içerikleri
node scripts/satir-denetimi.mjs # kod dosyası ≤ 400 satır
npm install && node testler/uc-gorunum.mjs   # 1 eğitmen + 1 tahta + 6 katılımcı uçtan uca
```

## Yayımlama (GitHub Pages)
Depo ayarları → Pages → dal: `main`, klasör: `/ (root)`. Ücretsiz GitHub hesabında Pages yalnız açık (public) depoda çalışır; depo özelken site yayımlanmaz.

## Güvenlik ve gizlilik özeti
- Eğitmen komutları imzalıdır (ECDSA P-256); özel anahtar yalnız eğitmen cihazında.
- Mesajlar şifrelidir (AES-GCM); oda sırrı bağlantının `#` kısmında, sunucuya gitmez.
- Katılımcıdan ad alınmaz. Ders kilidi bir kullanım kolaylığıdır: ders dosyaları statik sitede herkese açıktır.
- Ayrıntı: [`docs/kararlar.md`](docs/kararlar.md)

## Lisanslar
`motor/ucuncu-taraf/qrcode.js`: QR Code Generator, Kazuhiko Arase, MIT.
