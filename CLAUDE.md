# Matematik Dijital Akademi · Proje Kuralları

Bu dosya, bu depoda çalışan her ajanın (ve insanın) uyacağı kurallardır. Kararların gerekçesi `docs/kararlar.md`'de.

## Site nedir?
İhsan Tahiroğlu'nun (matematik öğretmeni, Bandırma BİLSEM) kişisel eğitim sitesi. İki katman:
1. **Portal** (`index.html` + `portal.yaml` + `motor/portal.js` + `stil/portal.css`): akademik profil tarzında tek sayfa
   (örnek alınan tarz: mehmetsevri.github.io; KOD KOPYALANMAZ, yalnız bölüm düzeni örnek). Bölümler: kahraman (portre + logo),
   bir bakışta sayaçlar, 01 Eğitimler (katalogdan, `grup` alanına göre), 02 gömülü sunum oynatıcısı, 03 nasıl çalışır,
   04 materyaller, 05 hakkımda, 06 iletişim. Metinler yalnız `portal.yaml`'da; koda metin yazılmaz.
2. **Canlı ders motoru** (aşağıdaki her şey): `ders-merkezi.html` (eğitmen oturumu başlatma), `tahta.html`, `egitmen.html`,
   `katilimci.html`, `izle.html` (yönetici, salt okunur).

## Yeni eğitim ekleme (en sık iş)
1. `kurslar/<kurs-id>/kurs.yaml` aç: `id, ad, kisa_ad, grup, aciklama, tema, dersler[] (id, dosya, baslik, modul, sure)`.
   `grup` portalda başlık olur (ör. "MARİFET Projesi", "BİLSEM", "Öğretmen Eğitimleri").
2. Dersleri `kurslar/<kurs-id>/dersler/*.md` olarak yaz (biçim: `docs/ders-bicimi.md`).
3. `kurslar/katalog.yaml`'a satır ekle. Portal, sayaçlar ve oynatıcı kendiliğinden güncellenir.
4. `node scripts/dogrula.mjs` hatasız geçmeli.
- MARİFET sitesindeki başka modülleri almak için: `node scripts/marifet-aktar.mjs <marifet-klasörü> kurslar/<kurs-id> <ders-kimlikleri>`
  (MARİFET ders kimlikleri: g1s1… g5s8, x_…, y_…). Betik ÜZERİNE YAZAR; elle düzeltilmiş dersleri yeniden üretmeden önce sor.
  Sonra `kurs.yaml`'ı `aktarilan-dersler.json`'a göre güncelle.

## Marka
- Logo: `gorsel/logo.png` (şeffaf, daire), `logo-192.png`, `favicon.png`, `logo-neon-kare.jpg`. Portre: `gorsel/ihsan-tahiroglu.jpg`.
- Tema "Aydınlık Akademik" (K-20): açık zemin `#F6F7FB`, beyaz kartlar, yazı `#1E2140`, mor `#6D28D9`, koyu mor `#4C1D95`, mavi `#1E88E5`.
  Siyah/koyu zemin KULLANILMAZ. Dört işlem rengi yalnız vurgu (kart kenarı, sayaç, rozet): + kırmızı `#E5364F`, − sarı `#E0A800`,
  × mavi `#1E88E5`, ÷ pembe `#C026D3`. Kurs teması `kurs.yaml → tema` (ana `#4C1D95`, vurgu `#7C3AED`, ikincil `#F5C518`).
- `stil/marka.css` motor stillerinden SONRA yüklenir ve yalnız renk/logo/süs ekler; yerleşimi motor CSS'i belirler.
- Logo kendi siyah dairesiyle bir rozettir; açık zeminde olduğu gibi kullanılır, değiştirilmez.
- MEB / DÖGM / MARİFET kurum logoları KULLANILMAZ (izin belgesi yok).

## Yol haritası (sıradaki işler)
- [ ] Portal için İngilizce sürüm (`?lang=en`, `portal.yaml` içinde `en:` alanları).
- [ ] MARİFET M7–M12 (etik, proje yönetimi, eğiticilik) aktarımı; BİLSEM dersleri (Destek, BYF1, BYF2) ayrı `grup`.
- [ ] Kod bloğu türü: şu an komutlar ```` ```istem ```` bloğunda; katılımcıda "İstemi kopyala" yazıyor. `kod` türü eklenebilir.
- [ ] Aktarılan derslerde konuşma metni sırayla dağıtıldı (MARİFET'in kelime eşlemesi yerine); ders ders gözden geçir.
- [ ] Çevrimdışı tek HTML paketi (erişim engelli okul tahtaları için).

## Amaç (motor)
Türkçe hizmet içi eğitimler için tek ders dosyasından üç görünüm üreten, derlemesiz, statik bir motor:
- **Tahta** (`tahta.html`): 1600×900 tuval, otomatik yazı sığdırma, canlı etkinlik sonuçları.
- **Eğitmen telefonu** (`egitmen.html`): slayt geçişi, ders kilidi, AMAÇ + SÖYLEYİN/YAPIN/SORUN kartı, etkinlik denetimi.
- **Katılımcı telefonu** (`katilimci.html`): kendi gezinir, "eğitmenin slaytına git", istem kopyalama, dosya indirme, yanıt verme.
- **İzleme** (`izle.html`, `motor/gorunum-izle.js`): yönetici için salt okunur canlı slayt + ders durumu. Kanal özel anahtarsız açılır;
  bu görünüm HİÇBİR ŞEY yayımlamaz (durum, yanıt, yanıt kopyası). Bağlantı eğitmen menüsünden alınır.

## Mimari
- Derleme yok. Saf HTML + CSS + ES modülleri. GitHub Pages'te olduğu gibi çalışır (`.nojekyll` var).
- `motor/`: motor kodu. İçerik YAZILMAZ. Her dosya tek iş yapar.
- `kurslar/<kurs>/`: içerik. `kurs.yaml` + `dersler/*.md` + `dosyalar/`. Motor koduna ders içeriği girmez.
- `kurslar/katalog.yaml`: sitede listelenen kurslar.
- Veri akışı: `ders.md` → `ders-okuyucu.js` → `deste.js` (slayt dizisi) → `slayt-cizici.js` / `egitmen-kart.js` / `katilimci-kart.js`.
- `yaml.js`, `markdown.js`, `ders-okuyucu.js`, `deste.js`, `yanit-deposu.js` DOM kullanmaz; Node betikleri de bunları içe aktarır. Bu ayrımı koru.
- Canlı bağlantı: `canli.js` (şifreli + imzalı kanal) → `tasiyici-yerel.js` (BroadcastChannel) + `tasiyici-mqtt.js` (WebSocket MQTT).
- `motor/ucuncu-taraf/`: dış kitaplıklar (yalnız `qrcode.js`, MIT). Elle düzenlenmez.

## Ders biçimi (özet; ayrıntı `docs/ders-bicimi.md`)
- YAML ön bilgi: `id, baslik, sure, akis[] (sure, ad, amac), kazanimlar[], dosyalar[], kapanis[], otomatik_kilavuz`.
- `# Aşama adı` = `akis[]`'teki aşama, AYNI sırada ve AYNI adla. `## Başlık` = slayt.
- **Etkinlik slaytında en fazla 3 kılavuz kalemi** (SÖYLE/YAP/SOR); doğrulama betiği aşanı hata sayar.
- Kılavuz satırları: `AMAÇ:`, `SÖYLE:`, `YAP:`, `SOR:` + hemen ardından `CEVAP:`, `NOT:`. Ayrıca `ETİKET:`, `KAYNAK:`, `ARAÇ:`, `GÖRSEL: yol | alt yazı`.
- Etkinlik: ```` ```etkinlik ```` bloğu (YAML): `tur: oylama | yoklama | kelime | pano | olcek`.
- İstem: ```` ```istem ```` bloğu; `[köşeli parantez]` uyarlanacak yerdir.

## Komutlar
- İçerik değişikliğinden sonra: `node scripts/dogrula.mjs` (hata = çıkış kodu 1).
- Kod değişikliğinden sonra: `node scripts/satir-denetimi.mjs` ve `npm install && node testler/uc-gorunum.mjs`.
- Testler `testler/cikti/` altına ekran görüntüsü ve `rapor.md` yazar. Görsel değişiklikte görüntülere BAKILIR; otomatik ölçüm tek başına yeterli sayılmaz.
- Yerelde açmak: `python3 -m http.server 8000` → `http://localhost:8000`. `file://` ile çalışmaz (fetch ve Web Crypto).

## Kod kuralları
- Kod dosyası (js, mjs, css, html) **400 satırı geçmez** (`kurslar/` altındaki ders materyalleri hariç). Yaklaşınca dosyayı sorumluluğa göre böl.
- Türkçe, anlamlı adlar (`dersOku`, `sonucHtml`, `katilimciKimligi`). Tek harfli küresel değişken yok.
- Kullanıcı ya da içerik metni HTML'e her zaman `kacis()` / `satirIci()` üzerinden girer. `innerHTML`'e ham metin yazılmaz.
- Bağlantılar `guvenliBaglanti()` süzgecinden geçer (`javascript:` vb. reddedilir).
- Yeni bir bağımlılık eklemeden önce sor. Testlerin bağımlılıkları (`aedes`, `ws`) sitenin çalışması için gerekmez.

## Pedagojik ilkeler (değiştirmeden önce sor)
- Uygulamalar **bireysel**; paylaşım gönüllü. Kursiyerden ad istenmez.
- Görüş/tahmin etkinliklerinde sıra: soru → oy → **sonuç** → açıklama. Oylama/yoklama sonuçları eğitmen açana kadar gizli.
- Ezber tipi bilgi testi yok; yoklama soruları vaka/uygulama sorusudur.
- Her derste en az bir doğrulama/sınır testi (yanlış öncül, halüsinasyon, istem enjeksiyonu).
- Eğitmene yönelik yönergeler (AMAÇ, SÖYLE, YAP, SOR, CEVAP, NOT) **tahtada ve katılımcı ekranında görünmez**.
- Her slaytın bir AMAÇ'ı vardır (yazılmazsa türüne göre varsayılan).

## Doğruluk
- Sayı, tarih, mevzuat, araç özelliği: kaynak yazılır; doğrulanamayan iddia `[DOĞRULA]` ile işaretlenir ve tahtaya konmaz (yalnız `NOT:`).
- Resmî program metni elde yoksa kazanımlar "taslak" sayılır; ön bilgide `[DOĞRULA]` yorumu kalır.
- Kişisel/öğrenci verisi hiçbir ders dosyasında yok. Eğitmen adları ve şube bilgisi ders dosyalarına girmez (portal sahibinin kendi bilgileri `portal.yaml`'dadır).

## Güvenlik modeli (bozmadan önce `docs/kararlar.md` K-05..K-08'i oku)
- Eğitmen komutları ECDSA P-256 ile imzalanır; **özel anahtar yalnız eğitmen cihazının localStorage'ında**. Bağlantılara, QR'a, aracıya özel anahtar KONMAZ.
- Tüm mesajlar oda sırrından türetilen AES-GCM ile şifrelenir. Oda sırrı yalnız bağlantının `#` kısmında.
- Ders kilidi bir **kullanım kolaylığıdır, gizlilik değildir**: ders dosyaları statik sitede herkese açıktır. Gizli içerik depoya konmaz.
- Katılımcı yanıtları imzasızdır (oda bağlantısı olan herkes yanıt yazabilir); eğitmen gizleyebilir ve sıfırlayabilir.

## Git
- `main` korumalı varsayılır; iş ayrı dalda, PR ile. PR açıklamasına test raporu ve ekran görüntüleri eklenir.
- Commit mesajları Türkçe, madde madde.
- Her önemli karar `docs/kararlar.md`'ye tarih + gerekçe + alternatif ile yazılır.

## Yasaklar
- İstemci koduna şifre, özet ya da sır koymak.
- Bağlantıya ya da QR'a eğitmen özel anahtarını koymak.
- Kurum logosunu izin belgesi olmadan eklemek; logoları değiştirmek (kendi "Matematik Digital Technology" logosu serbest).
- Başka bir sitenin kodunu kopyalamak (referans site yalnız işlev ve mimari için incelendi).
