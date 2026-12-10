---
id: 12-spyder-projesi-3-yuz-piyano-prova-kabini
modul: "M4 · Makine Öğrenmesi, Veri Analitiği ve Uygulamaları"
baslik: "Spyder projesi 3: yüz, piyano, prova kabini"
alt_baslik: "Spyder ile Bilgisayarlı Görü 3: Yüz Analizi, Sanal Piyano ve Sanal Prova Kabini"
sure: 45
# Kaynak: MARİFET eğitmen sitesi, ders "x_py3". scripts/marifet-aktar.mjs ile üretildi; sonra elle düzenlenebilir.
urun: "Yüz hareketi skorlarını gösteren analiz paneli, iki elle çalınabilen sanal piyano ve Kombinler klasörüne kaydedilmiş bir prova kabini fotoğrafı."
kazanimlar:
  - "Yüz ve vücut noktası modellerini indirip doğrular; aynı Python ortamında üç farklı hazır modeli kullanır."
  - "Yüz hareketi skorlarını eşiklerle etikete çeviren bir uygulamayı çalıştırır; bu skorların duygu ölçümü olmadığını ve eğitimde öğrenci hakkında karar için kullanılamayacağını açıklar."
  - "Parmak ucu konumunu tuşlara eşleyen sanal piyanoyu çalar; bekleme süresinin yanlış basma ile hız arasındaki dengesini yorumlar."
  - "Sanal prova kabininde aksesuar ve kıyafetleri noktalara göre hizalar, kendi görselini ekler ve kombin fotoğrafını kaydeder."
akis:
  - sure: "0–3"
    ad: "Üç model, üç uygulama"
    amac: "Tahmin: Yüz modeli bir yüzde kaç nokta bulur? Yüz 478 nokta + 52 hareket skoru, el 21 nokta, vücut 33 nokta. Üçü de hazır eğitilmiş ve bilgisayarda çalışıyor."
  - sure: "3–17"
    ad: "Yüz ifadesi analizi"
    amac: "Adım 29–32: face_landmarker.task indir → konsolda doğrula → yuz_ifade_analizi.py → gülümse, kaş çat, göz kapat. “Gülümseme %80” ne demek? Skor yüz hareketidir, duygu değil; eğitimde öğrenciye uygulanmaz."
  - sure: "17–28"
    ad: "Sanal piyano"
    amac: "Adım 33–35: ses testi → sanal_piyano.py → işaret parmağıyla DO…DO’; iki elle iki nota. BEKLEME_SURESI 0,10 → yanlış basma ile hız dengesi."
  - sure: "28–42"
    ad: "Sanal prova kabini"
    amac: "Adım 36–39: pose_landmarker_lite.task → sanal_prova_kabini.py → şapka, gözlük, tişört; BUYUT, YUKARI; EKLE ile kendi görseli; FOTOGRAF CEK → Kombinler."
  - sure: "42–45"
    ad: "Kişisel veri ve kapanış"
    amac: "Adım 40: her oturumda kontrol. Yüz ve beden görüntüsü kişisel veridir: amaç, izin, saklama. Bu projede ML nerede?"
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
  - "Bugünkü ürününüz: Yüz hareketi skorlarını gösteren analiz paneli, iki elle çalınabilen sanal piyano ve Kombinler klasörüne kaydedilmiş bir prova kabini fotoğrafı."
  - "Yüz ve vücut noktası modellerini indirip doğrular; aynı Python ortamında üç farklı hazır modeli kullanır."
  - "Yüz hareketi skorlarını eşiklerle etikete çeviren bir uygulamayı çalıştırır; bu skorların duygu ölçümü olmadığını ve eğitimde öğrenci…"
otomatik_kilavuz:
  kapak:
    - "SÖYLE: Aynı kurulumla üç hazır model daha kullanılır. Yüz ifadesi analizinde Face Landmarker yüzde 478 nokta ve 52 yüz hareketi skoru verir; bizim eşiklerimiz bunları GULUMSEME, KIZGIN IFADE gibi etiketlere çevirir. Bu skorların duygu ölçümü olmadığı ve öğrenci…"
---
# Üç model, üç uygulama

SÖYLE: İlk bölümle başlıyoruz: Üç model, üç uygulama.
NOT: 📌 Duygu değil, hareket: Face Landmarker’ın 52 skoru (blendshape) yüz kaslarının hareketini ölçer: mouthSmileLeft, jawOpen, browDownLeft, eyeBlinkLeft… Etiketi (GULUMSEME, KIZGIN IFADE) bizim eşiklerimiz verir. Gülümseyen biri üzgün, kaşını çatan biri yalnızca dikkatli olabilir. · 📌 Eğitimde sınır: Bu uygulama öğrencinin duygusunu, dikkatini ya da performansını değerlendirmek için kullanılmaz; yalnızca nasıl çalıştığını göstermek içindir. AB Yapay Zekâ Yasası, tıbbi ve güvenlik amaçları dışında eğitim kurumlarında duygu çıkarımı yapan sistemleri yasaklar. · 📌 Kişisel veri: Yüz analizi ve piyano görüntü kaydetmez. Prova kabini yalnız FOTOGRAF CEK ile Kombinler klasörüne kaydeder. Başkasının görüntüsünü kaydetmeden önce izin alınır; öğrenciyle kullanımda okulun kuralları ve veli izni gerekir. · 📌 Piyano mantığı: İşaret parmağı ucu (nokta 8) hangi tuşun dikdörtgenindeyse o tuş seçilir; siyah tuşlar önce kontrol edilir. Tuşta 0,10 sn kalınca nota çalar; aynı nota yeniden çalmak için parmak tuştan çıkmalıdır. Sesler kayıt değil, frekanstan (LA = 440 Hz) sinüs dalgalarıyla hesaplanır. · 📌 Prova kabini mantığı: Gözlük iki gözün (33, 263) ortasına, göz arası mesafenin 1,3 katı genişlikte; şapka alnın (10) üstüne, 1,9 katı; tişört iki omuz (11, 12) arasına, kalçalar görünürse boyu onlara göre. Görsel üç noktalı afin dönüşümle eğilir ve şeffaf kısmıyla birleştirilir. 2B bir prototiptir: kumaş, beden ölçüsü ya da 3B yoktur. · 📌 Doğrulama: Üç kod MediaPipe 1.3.0 ve 0.10.21 ile gerçek model dosyaları, sahte kamera görüntüsü ve senaryolu yüz, el ve vücut verisiyle denendi: ifade etiketleri sırayla değişti, piyano iki elle nota saydı, prova kabininde fare, klavye, Türkçe adlı görsel ekleme ve fotoğraf kaydetme çalıştı. Gerçek kamera, ses aygıtı ve Windows dosya seçici gerçek cihazda denenmedi. · 📌 Web’de yayın: Bu üç uygulama da “Spyder uygulamasını web’e taşı” istemiyle tarayıcıda çalışan tek bir index.html’ye dönüştürülüp GitHub dersindeki yolla (Adım 42–45) ayrı bir depoda yayımlanabilir. Dönüştürülen kod ilk denemede çalışmayabilir; telefonda denemeden paylaşmayın. Yüz ve beden görüntüsü işleyen sayfalarda da görüntü sunucuya gönderilmemeli, kaydedilmemelidir. · 📌 Bu projede ML nerede? Üç hazır model (yüz, el, vücut) noktaları ve skorları verir; problem türü noktaların konumunu tahmin etmektir. Etiket, tuş ve kıyafet yerleşimi gibi kararları bizim kodumuz verir.

## Tahmin: Yüz modeli bir yüzde kaç nokta bulur?

```etkinlik
tur: oylama
soru: "Tahmin: Yüz modeli bir yüzde kaç nokta bulur?"
secenekler:
  - "21"
  - "68"
  - "478"
  - "1000’den fazla"
```

SÖYLE: Kurulum hazır; bugün aynı ortamda üç uygulama daha çalıştıracağız. Adımlar 29’dan 40’a kadar.
SOR: Bir tahmin: Yüz modeli bir yüzde kaç nokta buluyor?
NOT: Face Landmarker 478 nokta ve 52 yüz hareketi skoru verir; el modeli 21, vücut modeli 33 nokta.

## Aynı kurulum, üç hazır model
ETİKET: ÜÇ MODEL
- **Yüz** (`face_landmarker.task`): 478 nokta + 52 hareket skoru → yüz ifadesi analizi.
- **El** (`gesture_recognizer.task`): 21 nokta + hareket etiketi → sanal piyano.
- **Vücut** (`pose_landmarker_lite.task`): 33 nokta → sanal prova kabini.
- Yeni paket yok: Yalnız iki model dosyası indirilir.
GÖRSEL: gorsel/spyder-uc-model.svg | Yüz, el ve vücut modelleri
SÖYLE: 478 nokta ve 52 yüz hareketi skoru. El modeli 21, vücut modeli 33 nokta veriyor. Üçünü de Google eğitti; biz kullanıyoruz ve hepsi bilgisayarda çalışıyor.
SÖYLE: Yeni paket kurmuyoruz; yalnız iki model dosyası indireceğiz.

# Yüz ifadesi analizi

SÖYLE: 2. bölüme geçiyoruz: Yüz ifadesi analizi.

## Panelde “Gülümseme %80” yazıyor. Bu ne anlama gelir?

```etkinlik
tur: yoklama
soru: "Panelde “Gülümseme %80” yazıyor. Bu ne anlama gelir?"
etiket: VAKA
secenekler:
  - "Kişi %80 mutlu"
  - "Ağız köşelerinin hareketi gülümsemeye %80 benziyor"
  - "Model %80 olasılıkla doğru duyguyu buldu"
dogru: 2
```

SÖYLE: İlk uygulama yüz ifadesi analizi. 29. adımda yüz modelini indiriyoruz, 30. adımda konsolda doğruluyoruz, 31. adımda kodu çalıştırıyoruz.
SÖYLE: Model 52 skor veriyor: ağız köşesi ne kadar yukarıda, çene ne kadar açık, kaşlar ne kadar aşağıda. GULUMSEME gibi etiketi ise bizim eşiklerimiz veriyor.
NOT: Skor yüz hareketini ölçer, duyguyu değil. Gülümseyen biri üzgün, kaşını çatan biri yalnızca dikkatli olabilir.

## Skor yüz hareketidir
ETİKET: YÜZ ANALİZİ
- Model 52 skor verir: `mouthSmileLeft`, `jawOpen`, `browDownLeft`, `eyeBlinkLeft`…
- Etiketi **bizim eşiklerimiz** verir: Gülümseme 0,40’ı geçerse GULUMSEME; 0,50’yi geçip çene de açıksa KAHKAHA BENZERI.
- Yeni etiket için hareket 0,25 sn sürmeli; tek karelik titreme etiketi değiştirmez.
- Panel altı çubuk gösterir; M noktalar, Q çıkış.
> **DİKKAT** Gülümseme skoru mutluluğu, kaş çatma skoru kızgınlığı kanıtlamaz: Yüz hareketi duygu değildir.
GÖRSEL: gorsel/yuz-analizi.svg | Yüz noktaları ve hareket skorları
SOR: Bir soru: Panelde “Gülümseme yüzde 80” yazıyor. Bu ne anlama geliyor?

## Sınıfta yüz analizi
ETİKET: ETİK

| Soru | Yanıt |
|---|---|
| Ne ölçer? | Yüz kaslarının hareketini (0–1 skor) |
| Ne ölçmez? | Duygu, dikkat, ilgi, başarı |
| Öğrenciye uygulanır mı? | Değerlendirme ya da izleme için hayır; yalnız nasıl çalıştığını göstermek için |
| Mevzuat | AB Yapay Zekâ Yasası, eğitim kurumlarında duygu çıkarımını (tıbbi ve güvenlik amaçları dışında) yasaklar |
| Görüntü kaydı | Bu uygulama kaydetmez |

SÖYLE: Ağız köşelerinin hareketi gülümsemeye yüzde 80 benziyor. Kişinin mutlu olduğunu göstermez: Gülümseyen biri üzgün, kaşını çatan biri yalnızca dikkatli olabilir.

## Bu derste kullanacaklarımız
ETİKET: ARAÇLAR VE KAYNAKLAR
- [Spyder 6](https://www.spyder-ide.org/download): Bilimsel Python için kod editörü: solda editör, sağ altta IPython konsolu, değişken gezgini. Windows, macOS…
- [MediaPipe Gesture Recognizer](https://ai.google.dev/edge/mediapipe/solutions/vision/gesture_recognizer/python): Google’ın hazır eğitilmiş el hareketi modeli: elin 21 noktasını bulur, 7 hareketi (Open_Palm, Closed_Fist,…
- [ChatGPT](https://chatgpt.com): OpenAI’nin sohbet botu. Metin, tablo, görsel üretimi, dosya analizi. Ayarlar → Veri kontrolleri’nden…
- [Kaynak kitap: Yapay Zekâ ve Makine Öğrenmesi 11-12 (MEB)](https://meslek.meb.gov.tr/upload/dersmateryali/pdf/YAPAY%20ZEK%C3%82%20VE%20MAK%C4%B0NE%20%C3%96%C4%9ERENMES%C4%B0%2011-12%20(Bili%C5%9Fim%20Teknolojileri).pdf): MEB Mesleki ve Teknik Eğitim Genel Müdürlüğü ders materyali (Bilişim Teknolojileri). 2. Öğrenme Birimi:…
SÖYLE: Bu yüzden bu uygulama öğrencinin duygusunu, dikkatini ya da başarısını değerlendirmek için kullanılmaz. AB Yapay Zekâ Yasası da eğitim kurumlarında duygu çıkarımı yapan sistemleri yasaklıyor; tıbbi ve güvenlik amaçları hariç.

## Uygulama: yapacaklarımız
ETİKET: BİREYSEL UYGULAMA
1. Adım 29–32 · Yüz modelini indirin ve doğrulayın; yüz ifadesi analizini çalıştırıp hareketleri deneyin.
2. Adım 33–35 · Ses çıkışını sınayın; sanal piyanoyu çalıştırıp tek ve iki elle çalın.
3. Adım 36–37 · Vücut modelini indirin; sanal prova kabinini çalıştırın.
4. Adım 38–39 · Kıyafet seçin, hizalayın, kendi görselinizi ekleyin; kombin fotoğrafını kaydedin.
5. Adım 40 · Her oturumda yapılacak kontrol.
> **Ürün** Yüz hareketi skorlarını gösteren analiz paneli, iki elle çalınabilen sanal piyano ve Kombinler klasörüne kaydedilmiş bir prova kabini fotoğrafı.
YAP: Tahtada gülümseyip kaş çatarak etiketlerin ve çubukların değişimini gösterin.

## Adım 29: Yüz modelini indirin
ETİKET: ADIM 29 · TERMİNAL (MAC) · KOMUT İSTEMİ (WİNDOWS)
1. Açık bir uygulama penceresi varsa Q ile kapatın.
2. Yeni paket gerekmez; yalnız model dosyası (yaklaşık 4 MB) indirilir. İki komutu sırayla çalıştırın.
> **Doğru sonuç** İndirme çubuğu %100’e ulaşır, hata yazmaz. Klasörde `face_landmarker.task` oluşur.

```istem
# macOS
cd ~/GoruntuIsleme

# macOS
curl -fL "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task" -o face_landmarker.task

# Windows
cd /d "%USERPROFILE%\GoruntuIsleme"

# Windows
curl.exe -fL "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task" -o face_landmarker.task
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: İndirme hatası: Bağlantıyı tarayıcıda açıp dosyayı GoruntuIsleme klasörüne aynı adla (face_landmarker.task) kaydedin. Dosyayı açmayın, adını değiştirmeyin.

## Adım 30: Yüz modelini doğrulayın
ETİKET: ADIM 30 · SPYDER · IPYTHON CONSOLE
1. Kodu konsola yapıştırıp Enter’a basın; çalışmazsa bir kez daha Enter.
> **Doğru sonuç** Önce `True` ve 0’dan büyük bir sayı (dosya boyutu), sonra `True`.

```istem
from pathlib import Path
import mediapipe as mp
klasor = Path.home() / "GoruntuIsleme"
p = klasor / "face_landmarker.task"
print(p.is_file(), p.stat().st_size if p.is_file() else 0)
print(hasattr(mp.tasks.vision, "FaceLandmarker"))
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: False 0: Model indirilmemiş ya da adı farklı; 29. adıma dönün. İkinci satır False ya da hata veriyorsa Spyder .venv’e bağlı değildir; 11. adıma dönün.

## Adım 31: yuz_ifade_analizi.py: yüz analizi paneli
ETİKET: ADIM 31 · SPYDER · EDİTÖR
1. **Tamamını kopyala** → **File → New file** → yapıştırın → `yuz_ifade_analizi.py` adıyla kaydedin → **Run ▶**.
2. Yüzünüz kameraya dönük ve iyi aydınlatılmış olsun.
- Dosya: [yuz_ifade_analizi.py](dosyalar/spyder-proje/yuz_ifade_analizi.py)
> **Doğru sonuç** Yüzünüzde yeşil noktalar ve renkli bir çerçeve; sağda `CANLI YUZ ANALIZI` paneli ve altı çubuk; üstte `FPS`.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: FileNotFoundError: Yuz modeli bulunamadi: 29. adım. Pencere görünmüyorsa Spyder’ın arkasında kalmıştır.

## Adım 32: Yüz hareketlerini deneyin
ETİKET: ADIM 32 · KAMERA PENCERESİ
1. Gülümseyin → `GULUMSEME`; gülümseyip ağzınızı açın → `KAHKAHA BENZERI`.
2. Kaşlarınızı çatın → `KIZGIN IFADE`; dudak köşelerinizi indirin → `UZGUN IFADE`.
3. Gözlerinizi ve ağzınızı açın → `SASKIN IFADE`; gözlerinizi kapatın → `GOZLER KAPALI`.
4. M noktaları açar/kapatır; Q çıkış.
> **Doğru sonuç** Hareketi 0,25 saniye tuttuğunuzda etiket değişir; çubuklar hareketle birlikte dolup boşalır.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: Etiket değişmiyorsa ışığı artırın, yüzü kameraya düz çevirin. Çubuklar yüz hareketinin skorudur, duygu ölçümü değildir.

## Yüz analizinde hangi adımdasınız?

```etkinlik
tur: oylama
soru: "Yüz analizinde hangi adımdasınız?"
secenekler:
  - "32. adım: Etiketler değişiyor"
  - "31. adım: Pencere açılmadı"
  - "30. adım: False 0 yazdı"
  - "29. adım: Model inmedi"
```

SÖYLE: 32. adımda hareketleri deneyin; durumunuzu işaretleyin.
NOT: False 0 ya da model inmediyse 29. adım; dosyayı tarayıcıdan da indirebilirler. Pencere görünmüyorsa Spyder’ın arkasında kalmıştır.

# Sanal piyano

SOR: Bir soru: Bu bekleme süresi 0,10’dan 0,30 saniyeye çıkarılırsa ne olur?

## Piyanoda BEKLEME_SURESI 0,10’dan 0,30’a çıkarılırsa ne olur?

```etkinlik
tur: yoklama
soru: "Piyanoda BEKLEME_SURESI 0,10’dan 0,30’a çıkarılırsa ne olur?"
etiket: VAKA
secenekler:
  - "Nota daha geç çalar, yanlışlıkla çalınan nota azalır"
  - "Nota daha hızlı çalar"
  - "Sesler kalınlaşır"
dogru: 1
```

SÖYLE: İkinci uygulama sanal piyano. 33. adımda ses çıkışını sınıyoruz, 34. adımda kodu çalıştırıyoruz.
SÖYLE: İşaret parmağınızın ucu hangi tuşun içindeyse o tuş seçiliyor. Tuş önce sarı oluyor, kısa bir bekleyişten sonra yeşile dönüp nota çalıyor.
NOT: Parmak tuşta 0,30 sn kalmadan nota çalmaz: Tuşların üzerinden geçen parmak artık her notayı çalmaz ama hızlı çalmak zorlaşır.

## Parmak ucu → tuş → nota
ETİKET: SANAL PİYANO
- İşaret parmağı ucu (nokta 8) hangi tuşun içindeyse o tuş seçilir; siyah tuşlar önce denetlenir.
- **Sarı**: bekliyor · **yeşil**: çaldı. `BEKLEME_SURESI = .10` sn.
- Aynı notayı yeniden çalmak için parmak tuştan çıkar.
- Sesler kayıt değil: LA = 440 Hz’den hesaplanan sinüs dalgaları.
> **İKİ EL** Model iki eli ayrı izler: İki parmakla aynı anda iki nota çalınabilir.
GÖRSEL: gorsel/sanal-piyano.svg | Sanal piyano ve iki el
SÖYLE: Nota daha geç çalar; buna karşılık parmak tuşların üzerinden geçerken yanlışlıkla çalınan notalar azalır. Hız ile doğruluk arasında bir denge seçiyoruz.
SÖYLE: Sesler kayıt değil; her notanın frekansından hesaplanıyor. Model iki eli ayrı izlediği için iki parmakla aynı anda iki nota çalabilirsiniz.
YAP: Hoparlörün açık olduğunu kontrol ettirin; tahtada DO’dan DO’ya çalın.

## Adım 33: Ses çıkışını sınayın
ETİKET: ADIM 33 · SPYDER · IPYTHON CONSOLE
1. Hoparlörü düşük sesle açın; pygame 9. adımda kuruldu.
2. Kodu konsola yapıştırıp Enter’a basın.
> **Doğru sonuç** `(44100, -16, 2)` ya da benzer üç sayı.

```istem
import pygame
pygame.mixer.init(frequency=44100, size=-16, channels=2)
print(pygame.mixer.get_init())
pygame.mixer.quit()
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: No module named pygame: Terminal/CMD’de (.venv) görünürken python -m pip install pygame. Ses aygıtı hatası: Bilgisayarın ses çıkışını seçin, sesi açın.

## Adım 34: sanal_piyano.py: sanal piyano
ETİKET: ADIM 34 · SPYDER · EDİTÖR
1. **Tamamını kopyala** → **File → New file** → yapıştırın → `sanal_piyano.py` adıyla kaydedin → **Run ▶**.
- Dosya: [sanal_piyano.py](dosyalar/spyder-proje/sanal_piyano.py)
> **Doğru sonuç** Altta 8 beyaz, 5 siyah tuş; üstte `AI VIRTUAL PIANO PRO`, sağ altta `SES: ACIK`.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: pygame.error: Ses aygıtı yok ya da meşgul; ses çalan diğer uygulamaları kapatıp 33. adımı tekrarlayın.

## Adım 35: Piyanoyu çalın
ETİKET: ADIM 35 · KAMERA PENCERESİ
1. İşaret parmağınızın ucunu bir tuşa getirin: **sarı** bekliyor, **yeşil** çaldı (0,10 sn).
2. Aynı notayı yeniden çalmak için parmağı tuştan çıkarıp geri getirin.
3. İki elle iki tuşa aynı anda basabilirsiniz; siyah tuşlar beyazların üst kısmındadır.
4. M iskelet · S ses aç/kapat · R sayacı sıfırla · Q çıkış.
> **Doğru sonuç** Nota duyulur; üstte `SON NOTA: MI` gibi notanın adı ve `Calinan nota` sayısı artar.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: Ses yoksa sağ altta SES: KAPALI mı bakın (S). İsteğe bağlı: BEKLEME_SURESI = .10 değerini .20 yaparsanız daha kontrollü, .05 yaparsanız daha hızlı çalar.

# Sanal prova kabini

SÖYLE: 4. bölüme geçiyoruz: Sanal prova kabini.

## Prova kabini gözlüğün genişliğini neye göre belirler?

```etkinlik
tur: yoklama
soru: "Prova kabini gözlüğün genişliğini neye göre belirler?"
etiket: VAKA
secenekler:
  - "Ekranın genişliğine"
  - "İki göz noktası (33 ve 263) arasındaki mesafeye"
  - "Yüzün renk tonuna"
dogru: 2
```

SÖYLE: Üçüncü uygulama sanal prova kabini. 36. adımda vücut modelini indiriyoruz; listede üç model görünmeli.
SÖYLE: 37. adımdaki kod uzun: Tamamını kopyalayın ya da dosyayı indirin. Çalışınca kameradan biraz uzaklaşın; omuzlarınız görünmeli.
NOT: Gözlük, iki göz arası mesafenin 1,3 katı genişlikte ve iki gözü birleştiren çizginin açısıyla yerleştirilir: Başı eğince gözlük de eğilir.

## Noktalara göre yerleştir
ETİKET: PROVA KABİNİ
- **Gözlük**: iki göz (33, 263) arası × 1,3 genişlik, aynı eğim.
- **Şapka**: alnın (10) üstüne, göz arası × 1,9.
- **Tişört**: omuzlar (11, 12) arası; kalçalar (23, 24) görünürse boy ona göre.
- Görsel üç noktayla eğilir, şeffaf kısmıyla birleşir: 2B prototip, beden ölçüsü değil.
GÖRSEL: gorsel/prova-kabini.svg | Sanal prova kabini
SOR: Bir soru: Uygulama gözlüğün genişliğini neye göre belirliyor?
SÖYLE: İki gözün noktaları arasındaki mesafeye göre: Gözlük bu mesafenin 1,3 katı genişlikte ve aynı açıyla yerleşiyor. Başınızı eğince gözlük de eğiliyor. Şapka alna, tişört omuzlara göre yerleşiyor.

## Panel ve klasörler
ETİKET: SANAL DOLAP

| Ne? | Nasıl? |
|---|---|
| Kategori | SAPKA · GOZLUK · TISORT (1 2 3) |
| Tasarım | < > (A D) · RASTGELE KOMBIN (R) |
| Hizalama | BUYUT / KUCULT · YUKARI / ASAGI |
| Kendi görselim | EKLE (I) → şeffaf PNG → `SanalDolap` klasörü |
| Fotoğraf | FOTOGRAF CEK (P) → `Kombinler` klasörü |

> **GÖRSEL** Önden çekilmiş, şeffaf fonlu PNG en iyi sonucu verir; desenli fonlu görsel reddedilir.
SÖYLE: Sağdaki panelden kategori ve tasarım seçin; büyütüp küçültün. EKLE ile kendi görselinizi ekleyebilirsiniz; şeffaf fonlu bir PNG en iyi sonucu verir.
SÖYLE: Fotoğraf çek düğmesi kombini Kombinler klasörüne kaydeder. Başka birinin görüntüsünü kaydetmeden önce izin alın.

## Adım 36: Vücut modelini indirin
ETİKET: ADIM 36 · TERMİNAL (MAC) · KOMUT İSTEMİ (WİNDOWS)
1. Yüz modeli 29. adımda indi; şimdi vücut modelini indirin.
2. Son komut klasördeki model dosyalarını listeler.
> **Doğru sonuç** Listede üç model: `face_landmarker.task`, `gesture_recognizer.task`, `pose_landmarker_lite.task`.

```istem
# macOS
cd ~/GoruntuIsleme

# macOS
curl -fL "https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task" -o pose_landmarker_lite.task

# macOS
ls *.task

# Windows
cd /d "%USERPROFILE%\GoruntuIsleme"

# Windows
curl.exe -fL "https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task" -o pose_landmarker_lite.task

# Windows
dir *.task
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: Biri eksikse: yüz modeli için 29. adım, el modeli için 18. adım.

## Adım 37: sanal_prova_kabini.py: sanal prova kabini
ETİKET: ADIM 37 · SPYDER · EDİTÖR
1. **Tamamını kopyala** (362 satır) → **File → New file** → yapıştırın → `sanal_prova_kabini.py` adıyla kaydedin → **Run ▶**.
2. Editörde son satır `cv2.destroyAllWindows()` olmalı.
3. Kameradan biraz uzaklaşın: başınız, omuzlarınız ve mümkünse beliniz görünsün.
- Dosya: [sanal_prova_kabini.py](dosyalar/spyder-proje/sanal_prova_kabini.py)
> **Doğru sonuç** Üzerinizde şapka, gözlük ve tişört; altta `YUZ: OK | VUCUT: OK`; sağda `SANAL DOLABIM` paneli.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: Model bulunamadi: 36. adım. VUCUT: YOK: Omuzlarınız görünene kadar geri çekilin. IndentationError: Kod eksik yapışmış; Dosyayı indir ile alın.

## Adım 38: Kıyafet seçin, kendi görselinizi ekleyin
ETİKET: ADIM 38 · KAMERA PENCERESİ (FARE)
1. Panelde **SAPKA**, **GOZLUK** ya da **TISORT** başlığına tıklayın; **<** ve **>** ile tasarımı değiştirin; **KALDIR** o kategoriyi kapatır.
2. **BUYUT / KUCULT** ve **YUKARI / ASAGI** ile hizalayın; **RASTGELE KOMBIN** hepsini değiştirir.
3. **EKLE** → önden çekilmiş, şeffaf fonlu bir PNG seçin (düz beyaz fonlu JPG de olur).
4. Klavye: 1 2 3 kategori · A D önceki/sonraki · I ekle · R rastgele.
> **Doğru sonuç** Altta `Yeni kiyafet eklendi`; görsel seçtiğiniz kategoride kalır ve sonraki açılışta da gelir.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: Karmasik fon: seffaf PNG kullanin: Görselin fonu düz değil; şeffaf fonlu PNG seçin. Windows’ta seçim penceresi açılmazsa Python 3.12 yükleyicisini yeniden açın → Modify → tcl/tk and IDLE kutusunu işaretleyin.

## Adım 39: Kombin fotoğrafı çekin, klasörleri açın
ETİKET: ADIM 39 · KAMERA PENCERESİ · TERMİNAL / CMD
1. **FOTOGRAF CEK**’e tıklayın (ya da P). Başka birinin görüntüsünü kaydetmeden önce izin alın.
2. Uygulamayı Q ile kapatın; klasörleri açın:
> **Doğru sonuç** Ekranda `Kombin kaydedildi`. `Kombinler`’de `Kombin_tarih_saat.png`; `SanalDolap`’ta SAPKA, GOZLUK, TISORT klasörleri ve eklediğiniz görseller.

```istem
# macOS
open ~/GoruntuIsleme/Kombinler

# macOS
open ~/GoruntuIsleme/SanalDolap

# Windows
explorer "%USERPROFILE%\GoruntuIsleme\Kombinler"

# Windows
explorer "%USERPROFILE%\GoruntuIsleme\SanalDolap"
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

## Prova kabininde hangi adımdasınız?

```etkinlik
tur: oylama
soru: "Prova kabininde hangi adımdasınız?"
secenekler:
  - "39. adım: Kombin fotoğrafım kaydedildi"
  - "38. adım: Görsel eklenmiyor"
  - "37. adım: VUCUT: YOK yazıyor"
  - "36. adım: Bir model eksik"
```

SÖYLE: Hangi adımdasınız? İşaretleyin; takılanlara önce geleceğim.
NOT: VUCUT: YOK: omuzlar görünene kadar geri çekilin. Görsel eklenmiyorsa şeffaf PNG; Windows’ta seçim penceresi arkada kalmış olabilir.

# Kişisel veri ve kapanış

SÖYLE: 5. bölüme geçiyoruz: Kişisel veri ve kapanış.

## Karşılaştığınız bir hata ve çözümü

```etkinlik
tur: pano
soru: "Karşılaştığınız bir hata ve çözümü"
```

SÖYLE: 40. adım her oturumda yapılacak kontrol: klasöre geçin, ortamı etkinleştirin, OK yazısını görün.

## Üç uygulamada makine öğrenmesi
ETİKET: ML NEREDE?

|  | Model ne verir? | Bizim kodumuz ne yapar? |
|---|---|---|
| Yüz analizi | 478 nokta + 52 hareket skoru | Eşiklerle etiket, çubuklar |
| Sanal piyano | 21 el noktası (iki el) | Tuş eşleme, bekleme süresi, ses |
| Prova kabini | Yüz noktaları + 33 vücut noktası | Ölçek, açı, yerleştirme, kayıt |

> **KİŞİSEL VERİ** Yüz ve beden görüntüsü kişisel veridir. Başkasını kaydetmeden önce izin alın; öğrenciyle kullanımda okul kuralları ve veli izni gerekir.
SÖYLE: Bu projede makine öğrenmesi nerede? Üç hazır model noktaları ve skorları veriyor. Etiket, tuş ve kıyafet yerleşimi gibi kararları bizim kodumuz veriyor.

## Adım 40: Her oturumda yapılacak kontrol
ETİKET: ADIM 40 · TERMİNAL (MAC) · KOMUT İSTEMİ (WİNDOWS)
1. Bir uygulama açıkken diğerini başlatmayın; önce Q ile kapatın.
2. Model ve paketler yeniden kurulmaz. Ortamı denetlemek için üç komutu sırayla çalıştırın:
> **Doğru sonuç** Son satırda `OK`.

```istem
# macOS
cd ~/GoruntuIsleme

# macOS
source .venv/bin/activate

# macOS
python -c "import cv2, mediapipe, pygame, numpy; print('OK')"

# Windows
cd /d "%USERPROFILE%\GoruntuIsleme"

# Windows
.venv\Scripts\activate.bat

# Windows
python -c "import cv2, mediapipe, pygame, numpy; print('OK')"
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: ModuleNotFoundError: Satır başında (.venv) yok; ikinci komutu tekrar çalıştırın.

## İstem: Hatayı açıkla
ARAÇ: ChatGPT / Gemini

```istem
Spyder’da Python 3.12, OpenCV ve MediaPipe ile bir kamera uygulaması çalıştırıyorum (yüz analizi / sanal piyano / sanal prova kabini). İşletim sistemim: [macOS / Windows]. Şu hatayı aldım:
[HATA MESAJININ TAMAMI]
Hatanın nedenini yeni başlayan birine 3 cümleyle açıkla. Sonra denemem gereken çözümleri en olasıdan başlayarak sırala. Bir komut önerirsen hangi pencerede (Terminal/CMD mi, Spyder konsolu mu) çalıştıracağımı yaz.
```

SÖYLE: Yüz ve beden görüntüsü kişisel veridir. Öğrenciyle kullanmayı düşünüyorsanız amaç yalnızca öğretim olmalı; kayıt yapılacaksa izin, saklama süresi ve okulun kuralları belirlenmeli.

## İstem: Kişisel veri kontrolü
ARAÇ: ChatGPT / Gemini

```istem
Sınıfta bir kamera uygulaması kullanmayı düşünüyorum: [uygulamayı ve ne amaçla kullanacağımı yaz]. Öğrencilerin yüz ve beden görüntüsü işlenecek. Bu kullanımın kişisel veri ve etik açısından risklerini listele. Hangi durumda kullanılmaması gerektiğini, kimden izin alınması gerektiğini, görüntülerin kaydedilip kaydedilmemesi ve saklama süresi için önerilerini madde madde yaz. Okulumun kurallarına ve mevzuata bakmam gereken noktaları ayrıca belirt; kesin hukuki görüş verme.
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

## İstem: Spyder uygulamasını web’e taşı
ARAÇ: ChatGPT / Gemini

```istem
Sana verdiğim Python uygulamasını (OpenCV ve MediaPipe ile çalışıyor) tarayıcıda çalışan bir web uygulamasına dönüştür: [UYGULAMA: ör. sanal_paint.py / sanal_piyano.py / yuz_ifade_analizi.py].

İSTEKLER:
- HTML, CSS ve JavaScript ile tek bir index.html dosyası yaz.
- El, yüz ya da vücut tanıma için MediaPipe Tasks Vision’ın JavaScript sürümünü kullan; model tarayıcıda çalışsın.
- Kamera için getUserMedia, çizim için Canvas, ses gerekiyorsa Web Audio ya da SpeechSynthesis kullan.
- Python sürümündeki işlevleri, süreleri ve eşikleri koru.
- Kamerayı Başlat / Kapat düğmeleri, Türkçe hata mesajları ve telefonda düzgün görünüm olsun.
- Kamera görüntüsünü hiçbir sunucuya gönderme, kaydetme. Ücretli API, gizli anahtar ya da sunucu kullanma; GitHub Pages’te çalışsın.
- Sayfaya “Eğitim amaçlı simülasyondur.” notu ekle.

ÇIKTI: Önce index.html’nin tam kodu; sonra Python sürümünden farklı olan noktaları 3 maddede açıkla.

[PYTHON KODUNUN TAMAMI]
```

SÖYLE: Karşılaştığınız bir hatayı ve çözümünü panoya yazın. Hata aldığınızda yapay zekâdan yardım isteyebilirsiniz: Hata mesajının tamamını ve işletim sisteminizi yazın.
NOT: Gelen kodu yeni bir depoda index.html olarak yayımlayın (Adım 42–45). İlk denemede çalışmazsa “Yayın sorununu çöz” istemini kullanın.

## İstem: Piyanoyu geliştir
ARAÇ: ChatGPT / Gemini

```istem
Aşağıdaki Python kodu MediaPipe, OpenCV ve pygame ile çalışan bir sanal piyano. İsteğim: [tuşların altına ikinci bir oktav ekle / çalınan notaları ekranın üstünde bir satırda sırayla göster]. Yalnız değişen satırları, kodun hangi satırının altına ekleneceğini belirterek ver; kodun geri kalanını değiştirme. Nota frekanslarını yazarken hangi değerleri kullandığını açıkla.
[KODUN TAMAMI]
```

SÖYLE: Yaya geçidini GitHub Pages’te yayımlamıştık. Piyano ya da yüz analizi için de aynısı mümkün: “Spyder uygulamasını web’e taşı” istemine Python kodunu yapıştırın, gelen index.html’yi yeni bir depoda yayımlayın. Telefonda denemeden paylaşmayın.

## Bu dersi ne kadar anladınız?

```etkinlik
tur: olcek
soru: "Bu dersi ne kadar anladınız?"
alt: "Hiç"
ust: "Tamamen"
```

YAP: Yanıtların çoğu gelince sonucu gösterin; sonra kısaca yorumlayın.

## Kendinizi yoklayın
ETİKET: DERS SONU SORULARI
- Yüz analizi panelinde “Gülümseme %80” görünüyor. Bu ne anlama gelir?
- Sanal piyanoda BEKLEME_SURESI 0,10’dan 0,30’a çıkarılırsa ne olur?
- Prova kabini gözlüğün boyutunu ve açısını nasıl belirler?
- Bu uygulamaları öğrencilerle kullanmadan önce nelere dikkat edilir?
SOR: Yüz analizi panelinde “Gülümseme %80” görünüyor. Bu ne anlama gelir?
CEVAP: Ağız köşelerinin gülümseme hareketine benzerlik skoru 0,80’dir. Kişinin mutlu olduğunu ya da duygusunu göstermez.
SOR: Sanal piyanoda BEKLEME_SURESI 0,10’dan 0,30’a çıkarılırsa ne olur?
CEVAP: Nota daha geç çalar; buna karşılık parmak tuşların üzerinden geçerken yanlışlıkla çalınan notalar azalır.
SOR: Prova kabini gözlüğün boyutunu ve açısını nasıl belirler?
CEVAP: İki gözün (33 ve 263) noktaları arasındaki mesafeye ve eğime göre; gözlük bu mesafenin 1,3 katı genişlikte, aynı açıyla yerleştirilir.
SOR: Bu uygulamaları öğrencilerle kullanmadan önce nelere dikkat edilir?
CEVAP: Amaç yalnızca öğretim olmalı; duygu, dikkat ya da performans değerlendirmesi yapılmaz. Görüntü kaydedilecekse izin alınır, saklama süresi ve okulun kuralları belirlenir.
