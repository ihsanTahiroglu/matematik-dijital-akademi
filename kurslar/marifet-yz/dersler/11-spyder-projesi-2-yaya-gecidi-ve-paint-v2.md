---
id: 11-spyder-projesi-2-yaya-gecidi-ve-paint-v2
modul: "M4 · Makine Öğrenmesi, Veri Analitiği ve Uygulamaları"
baslik: "Spyder projesi 2: yaya geçidi ve Paint V2"
alt_baslik: "Spyder ile Bilgisayarlı Görü 2: Akıllı Yaya Geçidi ve Virtual Paint V2"
sure: 35
# Kaynak: MARİFET eğitmen sitesi, ders "x_py2". scripts/marifet-aktar.mjs ile üretildi; sonra elle düzenlenebilir.
urun: "Açık avuçla çalışan Akıllı Yaya Geçidi simülasyonu ve Virtual Paint V2 ile çizilip Cizimler klasörüne PNG olarak kaydedilmiş bir çizim."
kazanimlar:
  - "Hazır bir sınıflandırma modelinin çıktısını (etiket ve güven) koşullara bağlayarak el hareketiyle çalışan bir uygulama çalıştırır."
  - "Güven eşiğinin modelin kararını nasıl etkilediğini ekrandaki güven değeriyle açıklar."
  - "Virtual Paint V2’de bekleyerek araç seçer; çizer, siler, fırça kalınlığını değiştirir, geri alır ve çizimini PNG olarak kaydeder."
  - "Kurulum, kamera ve model hatalarını belirtisine göre çözer; seçim süresi ve parmak açısı ayarlarının uygulamaya etkisini yorumlar."
akis:
  - sure: "0–3"
    ad: "Hareketten karara"
    amac: "Tahmin: Eli açık tutan kişi için ışık her karede yeniden 30 saniyeye kurulsaydı ne olurdu? Akış: El yok → kırmızı; Open_Palm → bitis = şimdi + 30; yeşil + geri sayım; süre bitti → kırmızı."
  - sure: "3–13"
    ad: "Akıllı yaya geçidi"
    amac: "Adım 21–22: akilli_trafik.py → Run → açık avuç → GECIS SERBEST ve geri sayım. Alt panelde hareket adı ve güven (ör. %55,4). İlk sürümdeki 0,75 eşiği ışığı neden yaktırmadı? Eşik kaldırıldı."
  - sure: "13–30"
    ad: "Virtual Paint V2"
    amac: "Adım 23–27: sanal_paint.py → renk üzerinde 0,8 sn bekle → tek parmakla çiz, iki parmakla gezdir → SILGI, − / +, GERI, TEMIZLE (1,5 sn), TUVAL, KAYDET → Cizimler klasöründe PNG. Kısayollar: Z, S, C, B, Q."
  - sure: "30–35"
    ad: "Hatalar, ayarlar ve ML"
    amac: "Adım 28 ve sık hatalar tablosu; SECIM_SURESI ve 155° ayarı. Bu projede ML nerede: eğitim verisi, model, sınıflandırma, güven, eşik. Hata için yapay zekâdan yardım; erken bitirene geliştirme istemi."
dosyalar:
  - ad: "Spyder projesi: adım adım kılavuz"
    yol: "dosyalar/spyder-proje/index.html"
    aciklama: "46 adım, 7 uygulama (numaralar slaytlarla aynı; her adımda kopyalanacak komut, doğru sonuç ve olmazsa ne yapılacağı):…"
  - ad: "Spyder projesi kodları (ZIP)"
    yol: "dosyalar/spyder-proje.zip"
    aciklama: "kamera.py (27), el_test.py (62), akilli_trafik.py (103), sanal_paint.py (309), yuz_ifade_analizi.py (138),…"
  - ad: "Örnek ML ders sayfası (GitHub Pages için)"
    yol: "dosyalar/ml-sayfam/index.html"
    aciklama: "Antigravity ile üretilebilecek “Makine Nasıl Öğrenir?” sayfasının örneği: problem türleri, mini test ve Teachable…"
  - ad: "Akıllı Yaya Geçidi: web sürümü (GitHub Pages için)"
    yol: "dosyalar/akilli-yaya-gecidi/index.html"
    aciklama: "Spyder’daki akilli_trafik.py’nin tarayıcıda çalışan sürümü: açık avuç → talep sesi → 5 sn kırmızı → 30 sn yeşil. Model…"
  - ad: "Yazdırılabilir Kartlar ve Kanvaslar"
    yol: "araclar/kartlar.html"
    aciklama: "ML senaryo kartları, ajan senaryo kartları, STEM vaka kartları, etik vaka kartları, ML Problem Kanvası, Ajan Tasarım…"
kapanis:
  - "Bugünkü ürününüz: Açık avuçla çalışan Akıllı Yaya Geçidi simülasyonu ve Virtual Paint V2 ile çizilip Cizimler klasörüne PNG olarak kaydedilmiş bir çizim."
  - "Hazır bir sınıflandırma modelinin çıktısını (etiket ve güven) koşullara bağlayarak el hareketiyle çalışan bir uygulama çalıştırır."
  - "Güven eşiğinin modelin kararını nasıl etkilediğini ekrandaki güven değeriyle açıklar."
otomatik_kilavuz:
  kapak:
    - "SÖYLE: Hazır modelin çıktısı iki uygulamaya dönüşür. Akıllı Yaya Geçidi’nde açık avuç (Open_Palm) görülünce 30 saniyelik yeşil ışık ve geri sayım başlar; ilk sürümde ışığın neden yanmadığı ekrandaki güven değeriyle (güven eşiği) çözülür. Virtual Paint V2’de işaret…"
---
# Hareketten karara

SÖYLE: İlk bölümle başlıyoruz: Hareketten karara.
NOT: 📌 Güven eşiği: Modelin “emin olma” oranıdır (0–1). Eğitimde açık avuç %55 civarında tanındı; ilk koddaki 0,75 eşiği bu yüzden ışığı hiç yakmadı. Eşik yükselince yanlış alarm azalır ama doğru hareket de kaçabilir: Önce güveni ekranda görün, sonra eşiği seçin. · 📌 Sayaç mantığı: hazir değişkeni eli açık tutan kişinin sayacı sürekli yenilemesini engeller; yeni geçiş için el inmelidir. Yeşil süre bitmeden gösterilen yeni avuç süreyi uzatmaz (simdi >= bitis koşulu). · 📌 Çiz mi, gez mi? Paint V2 hareket etiketini kullanmaz; yalnız 21 noktayı kullanır. parmak_acik() üç noktanın (işaret 5–6–8, orta 9–10–12) açısını ölçer; 155°’den büyükse parmak açıktır. Yalnız işaret açık → çiz; işaret + orta → gez. Bu kararı model değil, bizim yazdığımız kural verir. · 📌 Kullanım kolaylığı: İmleç önceki konumla harmanlanır (%35 eski, %65 yeni) ve titremez; 130 pikselden uzun sıçramada çizgi kesilir; el kaybolunca çizim durur; TEMIZLE 1,5 sn bekleme ister; GERI 20 işlemi hatırlar. · 📌 Kaydetme: Yalnız çizim beyaz fon üzerine kaydedilir, kamera görüntüsü kaydedilmez. Klasör: Mac ~/GoruntuIsleme/Cizimler, Windows %USERPROFILE%\GoruntuIsleme\Cizimler. · 📌 Erişilebilirlik fikri: Proje, engelli bireyler için el hareketiyle çalışan bir yaya butonu fikrini sınıfta dener. Gerçek bir sistem için trafik güvenliği standartları ve uzman görüşü gerekir; bu uygulama bir simülasyondur. M4’ün 2. bloğunda (GitHub dersi, Adım 41–46) aynı uygulamanın web sürümü GitHub Pages’te ücretsiz yayımlanır ve telefonda kamerayla açılır. · 📌 Bu projede ML nerede? Eğitim verisi: Google’ın topladığı el görüntüleri · Model: gesture_recognizer.task · Problem türü: sınıflandırma (Hangi hareket?) · Çıktı: etiket + güven · Bizim kodumuz: eşik, sayaç ve parmak açısı kuralları. Modülde sırada: problem türleri ve Teachable Machine’de kendi sınıflandırma modelini eğitmek.

## Eli açık tutan kişi için ışık her karede yeniden 30 saniyeye kurulsaydı ne olurdu?

```etkinlik
tur: yoklama
soru: "Eli açık tutan kişi için ışık her karede yeniden 30 saniyeye kurulsaydı ne olurdu?"
etiket: VAKA
secenekler:
  - "Işık hiç kırmızıya dönmezdi"
  - "Işık hemen kırmızıya dönerdi"
  - "Hiçbir şey değişmezdi"
dogru: 1
```

SÖYLE: İlk Spyder dersinde model elimizi tanıdı. Şimdi bu tanımayı bir karara çeviriyoruz: Açık avuç görülünce ışık yeşile dönecek. Bugün 21’den 28’e kadar sekiz adım var.
SOR: Bir düşünce sorusu: Eli açık tutan kişi için ışık her karede yeniden 30 saniyeye kurulsaydı ne olurdu?
NOT: Bu yüzden kodda hazir değişkeni var: Sayaç bir kez kurulur; yeni geçiş için el inmelidir.

## Akıllı yaya geçidi nasıl karar verir?
ETİKET: YAYA GEÇİDİ
- El yok ya da başka hareket: **kırmızı**, BEKLEYIN.
- `Open_Palm` görülünce `bitis = simdi + 30`.
- 30 saniye **yeşil**, GECIS SERBEST ve geri sayım; süre bitince kırmızı.
- Eli açık tutmak sayacı yenilemez: Yeni geçiş için el iner (`hazir`).
GÖRSEL: gorsel/yaya-gecidi.svg | Trafik lambası ve dört adım
SÖYLE: Işık hiç kırmızıya dönmezdi. Bu yüzden kodda bir “hazır” değişkeni var: Sayaç bir kez kurulur; yeni geçiş için önce elin inmesi gerekir.
SÖYLE: Akış dört adım: El yoksa kırmızı. Açık avuç görülünce bitiş zamanı şimdi artı 30 saniye. 30 saniye yeşil ve geri sayım. Süre bitince yine kırmızı.

# Akıllı yaya geçidi

SÖYLE: 2. bölüme geçiyoruz: Akıllı yaya geçidi.

## Ekranda “Open_Palm · Güven %55,4” yazıyor; kodda “güven 0,75’ten büyükse yeşil yak”…

```etkinlik
tur: yoklama
soru: "Ekranda “Open_Palm · Güven %55,4” yazıyor; kodda “güven 0,75’ten büyükse yeşil yak” koşulu var. Işık yanar mı?"
etiket: VAKA
secenekler:
  - "Evet, hareket doğru tanındı"
  - "Hayır, 0,554 eşiğin altında kalıyor"
  - "Yalnız kamera yeniden açılırsa"
dogru: 2
```

SOR: Bu uygulamada alt panel, hareketin adını ve modelin ne kadar emin olduğunu, yani güveni yazıyor. Bir soru: Güven yüzde 55 ise, 0,75 eşikli bir kodda ışık yanar mı?
SÖYLE: Yanmaz. İlk denemede tam olarak bu oldu: Model açık avucu doğru tanıdı ama yalnızca yüzde 55 emindi; eşik 0,75 olduğu için ışık hiç yanmadı.
NOT: Model hareketi doğru tanısa da koşul güvene bağlı: 0,554 < 0,75. İlk denemede ışık bu yüzden hiç yanmadı.

## Işık neden yanmadı?
ETİKET: GÜVEN EŞİĞİ
- Alt panel: `Hareket: Open_Palm` · `Guven: %55.4`
- İlk sürümdeki koşul: güven **0,75**’ten büyük olmalı → 0,554 < 0,75 → ışık yanmadı.
- Çalışan sürümde eşik kaldırıldı; etiket yeterli.
- Eşik yükselirse yanlış alarm azalır, ama doğru hareket de kaçabilir.
GÖRSEL: gorsel/guven-esigi.svg | Güven eşiği karşılaştırması
SÖYLE: Eşiği kaldırdık ve güveni ekrana yazdırdık. Ders şu: Önce modelin ne kadar emin olduğunu görün, sonra eşiği seçin. Eşik yükselirse yanlış alarm azalır ama doğru hareket de kaçabilir.

## Adım 21: akilli_trafik.py: Akıllı Yaya Geçidi
ETİKET: ADIM 21 · SPYDER · EDİTÖR
1. Önceki uygulamanın penceresi açıksa Q ile kapatın.
2. **Tamamını kopyala** → **File → New file** → yapıştırın → `akilli_trafik.py` adıyla kaydedin → **Run ▶**.
- Dosya: [akilli_trafik.py](dosyalar/spyder-proje/akilli_trafik.py)
> **Doğru sonuç** Kırmızı ışık ve `BEKLEYIN`; alt panelde `Hareket: El algilanmadi`.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: “No such file … gesture_recognizer.task”: Model GoruntuIsleme klasöründe değil; 18. adıma dönün.

## Adım 22: Açık avuçla geçişi başlatın
ETİKET: ADIM 22 · KAMERA PENCERESİ
1. Avucunuzu kameraya açık gösterin; parmaklar ayrık olsun.
2. Işık yeşile dönünce elinizi indirin ve geri sayımı izleyin.
3. Eli açık tutmak süreyi yeniden başlatmaz; yeni geçiş için önce eli indirin.
4. Kapatmak için pencereye tıklayıp Q.
> **Doğru sonuç** `GECIS SERBEST`, yeşil ışık ve 30’dan geri sayım; konsolda `Acik avuc algilandi. Gecis basladi!` Süre bitince yine kırmızı.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: Hep BEKLEYIN: Alt panelde Hareket: Open_Palm yazıyor mu? Yazmıyorsa ışığı artırın, elinizi kameraya biraz yaklaştırın.

# Virtual Paint V2

SÖYLE: 3. bölüme geçiyoruz: Virtual Paint V2.

## Parmak araç çubuğunun üzerinden geçerken her rengi seçmesin diye ne yapılmalı?

```etkinlik
tur: yoklama
soru: "Parmak araç çubuğunun üzerinden geçerken her rengi seçmesin diye ne yapılmalı?"
etiket: VAKA
secenekler:
  - "Seçim için araç üzerinde kısa bir süre beklemek"
  - "Seçimi iki elle yapmak"
  - "Araç çubuğunu ekranın altına taşımak"
dogru: 1
```

SOR: Şimdi havada çizim. Bir tasarım sorusu: Parmak araç çubuğunun üzerinden geçerken her rengi seçmesin diye ne yapmalı?
NOT: V2’de parmak araç üzerinde 0,8 sn kalınca seçilir; TEMIZLE için 1,5 sn beklenir.

## Bekle, seç, çiz
ETİKET: VIRTUAL PAINT V2
- Parmağı bir araç üzerinde **0,8 sn** tutun; yeşil çubuk dolunca seçilir (TEMIZLE: 1,5 sn).
- **Yalnız işaret parmağı** açık: çiz (silgi seçiliyse sil).
- **İşaret + orta parmak** açık: çizmeden gez.
- Alt satır durumu söyler: `CIZILIYOR | MOR | FIRCA: 8`
GÖRSEL: gorsel/paint-v2.svg | Virtual Paint V2 penceresi
SÖYLE: Beklemek. Parmağınızı bir rengin üzerinde 0,8 saniye tutun; yeşil çubuk dolunca seçilir. Temizle için 1,5 saniye gerekiyor ki yanlışlıkla silinmesin.

## 13 araç, 5 kısayol
ETİKET: ARAÇ ÇUBUĞU

| Araç | Ne yapar? |
|---|---|
| KIRMIZI … SIYAH | Altı renk; renk seçince silgi kapanır |
| SILGI | Çizimi siler; arka plan görünür |
| − / + | Fırça 2–50 piksel (4’er adım) |
| GERI | Son işlemi geri alır (20 işlem) |
| TEMIZLE | Hepsini siler (1,5 sn bekleme) |
| KAYDET | Beyaz fonlu PNG → Cizimler klasörü |
| TUVAL | Kamera ↔ beyaz tuval |

> **KISAYOL** Z geri al · S kaydet · C temizle · B tuval · Q / Esc çıkış
SÖYLE: Araç çubuğunda altı renk, silgi, fırçayı küçültme ve büyütme, geri alma, temizleme, kaydetme ve beyaz tuval var. Klavyede Z, S, C ve B tuşları aynı işleri yapar.

## Çiz mi, gez mi?
ETİKET: PARMAK AÇISI
- Model yalnız 21 noktayı verir; çiz/gez kararını **bizim kuralımız** verir.
- `parmak_acik()`: İşaret (5–6–8) ve orta (9–10–12) parmağın açısı 155°’den büyükse parmak açık.
- Yalnız işaret açık → **çiz**; işaret + orta açık → **gez**.
- İlk sürümdeki “parmak sıkıştırma” (pinch) zor olduğu için kaldırıldı.
GÖRSEL: gorsel/parmak-aci.svg | Parmak açısıyla karar
SÖYLE: Peki uygulama çizip çizmediğinizi nereden biliyor? Model yalnızca 21 noktayı veriyor. Kararı bizim kuralımız veriyor: Yalnız işaret parmağı düzse çizer, işaret ve orta parmak açıksa çizmeden gezer. Düzlüğü üç noktanın açısından anlıyor.

## Bu derste kullanacaklarımız
ETİKET: ARAÇLAR VE KAYNAKLAR
- [Spyder 6](https://www.spyder-ide.org/download): Bilimsel Python için kod editörü: solda editör, sağ altta IPython konsolu, değişken gezgini. Windows, macOS…
- [MediaPipe Gesture Recognizer](https://ai.google.dev/edge/mediapipe/solutions/vision/gesture_recognizer/python): Google’ın hazır eğitilmiş el hareketi modeli: elin 21 noktasını bulur, 7 hareketi (Open_Palm, Closed_Fist,…
- [ChatGPT](https://chatgpt.com): OpenAI’nin sohbet botu. Metin, tablo, görsel üretimi, dosya analizi. Ayarlar → Veri kontrolleri’nden…
- [Kaynak kitap: Yapay Zekâ ve Makine Öğrenmesi 11-12 (MEB)](https://meslek.meb.gov.tr/upload/dersmateryali/pdf/YAPAY%20ZEK%C3%82%20VE%20MAK%C4%B0NE%20%C3%96%C4%9ERENMES%C4%B0%2011-12%20(Bili%C5%9Fim%20Teknolojileri).pdf): MEB Mesleki ve Teknik Eğitim Genel Müdürlüğü ders materyali (Bilişim Teknolojileri). 2. Öğrenme Birimi:…
SÖYLE: Adımlar 23’ten 27’ye: çalıştırın, renk seçin, çizin, silin ve kaydedin. Hedef: Cizimler klasöründe kendi PNG dosyanız.

## Uygulama: yapacaklarımız
ETİKET: BİREYSEL UYGULAMA
1. Adım 21–22 · Akıllı Yaya Geçidi: çalıştırın, açık avuçla 30 saniyelik geçişi başlatın.
2. Adım 23 · Virtual Paint V2’yi çalıştırın.
3. Adım 24–25 · Bekleyerek renk seçin; tek parmakla çizin, iki parmakla gezin.
4. Adım 26–27 · Silin, fırçayı kalınlaştırın, geri alın; çizimi PNG olarak kaydedin.
5. Adım 28 · Sonraki açılışta çalıştırma ve seçim süresi ayarı.
> **Ürün** Açık avuçla çalışan Akıllı Yaya Geçidi simülasyonu ve Virtual Paint V2 ile çizilip Cizimler klasörüne PNG olarak kaydedilmiş bir çizim.
SÖYLE: Paint’te hangi adımdasınız? İşaretleyin; takılanlara önce geleceğim.

## Adım 23: sanal_paint.py: Virtual Paint V2
ETİKET: ADIM 23 · SPYDER · EDİTÖR
1. **Tamamını kopyala** (309 satır) → **File → New file** → yapıştırın → `sanal_paint.py` adıyla kaydedin → **Run ▶**.
2. Kodun tamamının yapıştığını kontrol edin: Editörde son satır `cv2.destroyAllWindows()` olmalı.
- Dosya: [sanal_paint.py](dosyalar/spyder-proje/sanal_paint.py)
> **Doğru sonuç** Üstte 13 araçlık çubuk; alt satırda `EL BEKLENIYOR | MAVI | FIRCA: 8`.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: IndentationError ya da SyntaxError: Kod eksik yapışmıştır. Editörü temizleyip yeniden kopyalayın ya da Dosyayı indir ile alın.

## Adım 24: Bekleyerek renk seçin
ETİKET: ADIM 24 · KAMERA PENCERESİ
1. Yalnız işaret parmağınızı kaldırın; parmak ucunu üstteki **MOR** kutusunun üzerine getirin.
2. Yeşil ilerleme çubuğu dolana kadar (0,8 saniye) kıpırdatmayın.
> **Doğru sonuç** Alt satırda `MOR` yazar.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: Seçilmiyorsa parmak ucunu kutunun ortasında sabit tutun; elinizi kameraya biraz yaklaştırın.

## Adım 25: Havada çizin
ETİKET: ADIM 25 · KAMERA PENCERESİ
1. İşaret ve orta parmak açık: Çizmeden tuvale inin (`SERBEST HAREKET`).
2. Orta parmağı kapatın, yalnız işaret parmağı açık kalsın: Çizin (`CIZILIYOR`).
3. Ara vermek için orta parmağı yeniden açın.
> **Doğru sonuç** Parmağınızın geçtiği yerde mor çizgi oluşur.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: Çizgi başlamıyorsa orta parmağı tam kapatın; işaret parmağını dik tutun.

## Adım 26: Silin, kalınlaştırın, geri alın
ETİKET: ADIM 26 · KAMERA PENCERESİ
1. **SILGI** üzerinde bekleyin; tek parmakla çizginin üzerinden geçerek silin (`SILINIYOR`).
2. Bir rengin üzerinde bekleyerek çizime dönün; **+** üzerinde bekleyerek fırçayı kalınlaştırın.
3. **GERI** son işlemi geri alır (klavyede Z); **TUVAL** beyaz zemine geçer (B).
> **Doğru sonuç** Alt satırda seçtiğiniz araç ve `FIRCA: 12` gibi fırça boyu görünür.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

## Adım 27: Çiziminizi kaydedin
ETİKET: ADIM 27 · KAMERA PENCERESİ · TERMİNAL / CMD
1. **KAYDET** üzerinde bekleyin (ya da pencere seçiliyken S).
2. Uygulamayı Q ile kapatın.
3. Kaydedilen çizimleri görmek için klasörü açın:
> **Doğru sonuç** Ekranda `CIZIM KAYDEDILDI`; klasörde beyaz fon üzerinde çiziminiz: `Cizim_tarih_saat.png`

```istem
# macOS
open ~/GoruntuIsleme/Cizimler

# Windows
explorer "%USERPROFILE%\GoruntuIsleme\Cizimler"
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

## Paint’te hangi adımdasınız?

```etkinlik
tur: oylama
soru: "Paint’te hangi adımdasınız?"
secenekler:
  - "27. adım: Çizimim PNG olarak kaydedildi"
  - "24. adım: Renk seçilmiyor"
  - "25. adım: Çizgi başlamıyor"
  - "23. adım: Kod hata verdi"
```

YAP: Yanıtların çoğu gelince sonucu gösterin; sonra kısaca yorumlayın.
NOT: Renk: parmak ucu kutunun ortasında 0,8 sn sabit. Çizgi: orta parmak tam kapalı. Kod hatası: 309 satırın tamamı yapışmamış; Dosyayı indir ile alınır.

# Hatalar, ayarlar ve ML

SÖYLE: 4. bölüme geçiyoruz: Hatalar, ayarlar ve ML.

## Karşılaştığınız bir hata ve çözümü

```etkinlik
tur: pano
soru: "Karşılaştığınız bir hata ve çözümü"
```

SÖYLE: Karşılaştığınız bir hatayı ve nasıl çözdüğünüzü panoya yazın; aynı hatayı yaşayan başkası çözümü oradan görsün.
SÖYLE: En sık hatalar: modül bulunamadı, kernel açılmadı, kamera False döndü, el algılanmadı. Çözümleri tabloda.

## Belirti → çözüm
ETİKET: SIK HATALAR

| Belirti | Çözüm |
|---|---|
| No module named cv2 | (.venv) etkinken pip install; Spyder yolu .venv mi? |
| Kernel başlamıyor | spyder-kernels 3.1.* → Restart kernel |
| No module named spyder | start.py’yi değil, kendi .py dosyanızı çalıştırın |
| Kamera False | İzin; diğer uygulamaları kapatın; MSMF / kamera 1 |
| El algılanmıyor | Önce el_test.py; ışık ve mesafe |
| Hep BEKLEYIN | Alt panelde Open_Palm var mı? Eşiği kaldırın |

> **AYAR** SECIM_SURESI 0.8 → 1.0 yavaş, 0.5 hızlı · açı 155 → 145: parmak daha kolay açık sayılır, istemsiz çizim artar
SÖYLE: Uygulamanın davranışını iki satırla değiştirebilirsiniz: seçim süresi ve parmak açısı. Açıyı düşürürseniz parmak daha kolay açık sayılır ama istemeden çizim artar.

## Bu projede makine öğrenmesi nerede?
ETİKET: ML NEREDE?

| ML kavramı | Bu projede |
|---|---|
| Eğitim verisi | Google’ın topladığı el görüntüleri |
| Model | `gesture_recognizer.task` |
| Problem türü | Sınıflandırma: Hangi hareket? |
| Çıktı | Etiket + güven (Open_Palm · %55,4) |
| Bizim kodumuz | Eşik, sayaç, parmak açısı kuralları |

> **SIRADA** Problem türleri, ML ders sayfanız ve yaya geçidinin web sürümünü yayına almak.
SÖYLE: Bu projede makine öğrenmesi nerede? Eğitim verisi: Google’ın topladığı el görüntüleri. Model: indirdiğimiz dosya. Problem türü: sınıflandırma. Çıktı: etiket ve güven. Eşik ve kurallar ise bizim kodumuz.

## Adım 28: Sonraki açılışta ve ayarlar
ETİKET: ADIM 28 · SPYDER · EDİTÖR · TERMİNAL / CMD
1. Spyder’ı açın → **File → Open** → `GoruntuIsleme` klasöründen dosyayı seçin → **Run ▶**. Kurulum ve model indirme tekrarlanmaz.
2. Terminal/CMD’de komut çalıştıracaksanız önce şu iki komutu çalıştırın:
3. İsteğe bağlı: `sanal_paint.py`’de `SECIM_SURESI = 0.8` değerini 1.0 yaparsanız seçim yavaşlar, 0.5 yaparsanız hızlanır.
> **Doğru sonuç** Uygulamalar kurulum yapmadan doğrudan çalışır.

```istem
# macOS
cd ~/GoruntuIsleme

# macOS
source .venv/bin/activate

# Windows
cd /d "%USERPROFILE%\GoruntuIsleme"

# Windows
.venv\Scripts\activate.bat
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

## İstem: Hatayı açıkla
ARAÇ: ChatGPT / Gemini

```istem
Spyder’da Python 3.12, OpenCV ve MediaPipe ile bir kamera uygulaması çalıştırıyorum. İşletim sistemim: [macOS / Windows]. Şu hatayı aldım:
[HATA MESAJININ TAMAMI]
Hatanın nedenini yeni başlayan birine 3 cümleyle açıkla. Sonra denemem gereken çözümleri en olasıdan başlayarak sırala. Bir komut önerirsen hangi pencerede (Terminal/CMD mi, Spyder konsolu mu) çalıştıracağımı yaz.
```

SÖYLE: Hata aldığınızda yapay zekâdan yardım isteyebilirsiniz: Hata mesajının tamamını ve işletim sisteminizi yazın.

## İstem: Uygulamayı geliştir
ARAÇ: ChatGPT / Gemini

```istem
Aşağıdaki Python kodu MediaPipe ve OpenCV ile çalışan bir sanal çizim uygulaması (Virtual Paint V2). İsteğim: [araç çubuğuna TURUNCU rengi ekle]. Yalnız değişen satırları, kodun hangi satırının altına ekleneceğini belirterek ver; kodun geri kalanını değiştirme. OpenCV’de renklerin BGR (mavi, yeşil, kırmızı) sırasıyla yazıldığını dikkate al.
[KODUN TAMAMI]
```

SÖYLE: Erken bitirenler uygulamayı geliştirebilir; örneğin araç çubuğuna turuncu renk ekletin. Yalnız değişen satırları isteyin; OpenCV renkleri mavi, yeşil, kırmızı sırasıyla yazar.

## Bu dersi ne kadar anladınız?

```etkinlik
tur: olcek
soru: "Bu dersi ne kadar anladınız?"
alt: "Hiç"
ust: "Tamamen"
```

SÖYLE: Bu uygulamalar şimdilik yalnız bu bilgisayarda çalışıyor. Bir sonraki blokta, GitHub dersinde, yaya geçidinin web sürümünü ücretsiz yayımlayıp telefonunuzda açacağız.

## Kendinizi yoklayın
ETİKET: DERS SONU SORULARI
- Ekranda “Open_Palm · Güven %55,4” görünüyor ama 0,75 eşikli kodda ışık yanmıyor. Neden?
- Eli sürekli açık tutan kişi neden 30 saniyeyi tekrar tekrar başlatamaz?
- Paint V2’de araç çubuğundan geçen parmak neden her rengi seçmez?
- Paint V2’de çizim ile serbest hareketi ne ayırır?
SOR: Ekranda “Open_Palm · Güven %55,4” görünüyor ama 0,75 eşikli kodda ışık yanmıyor. Neden?
CEVAP: Güven 0,554, eşik 0,75’in altında; koşul sağlanmadığı için ışık yanmaz. Eşik düşürülür ya da kaldırılır.
SOR: Eli sürekli açık tutan kişi neden 30 saniyeyi tekrar tekrar başlatamaz?
CEVAP: hazir değişkeni ilk tetiklemede False olur; ancak el inince (açık avuç kaybolunca) yeniden True olur.
SOR: Paint V2’de araç çubuğundan geçen parmak neden her rengi seçmez?
CEVAP: Seçim için parmağın aynı araç üzerinde 0,8 sn (TEMIZLE’de 1,5 sn) kalması gerekir; ilerleme çubuğu dolmadan seçim olmaz.
SOR: Paint V2’de çizim ile serbest hareketi ne ayırır?
CEVAP: Parmak açıları: Yalnız işaret parmağı açıksa çizer; işaret ve orta parmak açıksa çizmeden imleç hareket eder.
