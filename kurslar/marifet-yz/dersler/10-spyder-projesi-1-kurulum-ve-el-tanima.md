---
id: 10-spyder-projesi-1-kurulum-ve-el-tanima
modul: "M4 · Makine Öğrenmesi, Veri Analitiği ve Uygulamaları"
baslik: "Spyder projesi 1: kurulum ve el tanıma"
alt_baslik: "Spyder ile Bilgisayarlı Görü 1: Kurulum, Kamera ve El Tanıma"
sure: 55
# Kaynak: MARİFET eğitmen sitesi, ders "x_py1". scripts/marifet-aktar.mjs ile üretildi; sonra elle düzenlenebilir.
urun: "Spyder’a bağlı, kütüphaneleri kurulu bir Python sanal ortamı; açılan kamera görüntüsü (kamera.py) ve elin 21 noktasını ve hareket etiketini gösteren el_test.py."
kazanimlar:
  - "Makine öğrenmesini tanımlar; modelin örneklerden nasıl öğrendiğini açıklar, günlük hayattan ve güncel alanlardan örnekler verir."
  - "Denetimli, denetimsiz ve pekiştirmeli öğrenmeyi birer örnekle ayırt eder."
  - "Python’u ve Spyder’ı kurar; kodun hangi pencereye (Terminal, Spyder Editör, Spyder Konsol) yazılacağını ayırt eder; proje için sanal ortam (.venv) oluşturup gerekli kütüphaneleri macOS veya Windows komutlarıyla yükler."
  - "Spyder’ı sanal ortamdaki Python’a bağlar ve bağlantıyı konsolda doğrular."
  - "Kamera izinlerini düzenler; kamera açılmadığında arka ucu ve kamera numarasını değiştirerek sorunu çözer."
  - "Hazır eğitilmiş bir modeli (MediaPipe Gesture Recognizer) indirip kendi kodunda çalıştırır ve çıktısını (21 nokta, hareket etiketi) yorumlar."
akis:
  - sure: "0–15"
    ad: "Makine öğrenmesi nedir?"
    amac: "İndirmeleri başlat (Spyder 6, Python 3.12.10). Oylama: Bu sabahtan beri kaç kez ML kullandınız? Örnekten tahmine: ML nedir → Model nasıl öğrenir: tahmin et, hatayı ölç, düzelt → Bir günde ML → Nerelerde: sağlık, tarım,…"
  - sure: "15–18"
    ad: "Proje: el hareketiyle çalışan iki uygulama"
    amac: "Akıllı Yaya Geçidi (açık avuç → 30 sn yeşil ışık) ve Virtual Paint V2 (havada çizim). Elin tanınması Google’ın hazır eğittiği MediaPipe modeliyle: Model eğitmiyoruz, kullanıyoruz. Bu ders altyapı ve el tanıma; sonraki…"
  - sure: "18–30"
    ad: "Python, Spyder ve sanal ortam"
    amac: "Adım 1–10: Python 3.12.10 ve Spyder 6 kur → kodlar nereye yazılır → Terminal/CMD → GoruntuIsleme klasörü → .venv → etkinleştir → pip ile opencv-python, mediapipe, pygame, numpy, spyder-kernels → “Kurulum basarili” →…"
  - sure: "30–37"
    ad: "Spyder’ı ortama bağla"
    amac: "Adım 11–14: Tools → Preferences → Python Interpreter → .venv yolu → Apply. Uyarı çıkarsa spyder-kernels → Restart kernel → konsolda “Baglanti basarili” → merhaba.py ile ilk Run ▶."
  - sure: "37–45"
    ad: "Kamera izni ve ilk test"
    amac: "Adım 15–17: Mac: Gizlilik ve Güvenlik → Kamera; Windows: Gizlilik → Kamera (masaüstü uygulamaları). Terminalde True/False testi → kamera.py → ayna görüntü, Q ile kapat."
  - sure: "45–55"
    ad: "Hazır model ve el tanıma"
    amac: "Adım 18–20: gesture_recognizer.task indir → konsolda model.exists() True → el_test.py → 21 nokta ve Open_Palm, Closed_Fist, Victory etiketleri. “Bu hangi hareket?” bir sınıflandırma sorusu."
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
  - "Bugünkü ürününüz: Spyder’a bağlı, kütüphaneleri kurulu bir Python sanal ortamı; açılan kamera görüntüsü (kamera.py) ve elin 21 noktasını ve hareket etiketini gösteren el_test.py."
  - "Makine öğrenmesini tanımlar; modelin örneklerden nasıl öğrendiğini açıklar, günlük hayattan ve güncel alanlardan örnekler verir."
  - "Denetimli, denetimsiz ve pekiştirmeli öğrenmeyi birer örnekle ayırt eder."
otomatik_kilavuz:
  kapak:
    - "SÖYLE: Makine öğrenmesi modülü 15 dakikalık bir girişle açılır: Makine öğrenmesi nedir, model örneklerden nasıl öğrenir, günlük hayatta ve güncel alanlarda nerede kullanılır; yapay zekâ, makine öğrenmesi ve derin öğrenme ilişkisi; denetimli, denetimsiz ve…"
---
# Makine öğrenmesi nedir?

YAP: Spyder ve Python yükleyicilerini ders öncesi indirmeyenlere indirmeyi şimdi başlattırın; giriş bitene kadar iner.
NOT: 📌 Çizelgede: Bu ders her şubede makine öğrenmesini açar; ardından Teachable Machine ile veri etiketleme ve model eğitimi gelir. Makine öğrenmesine 2 blok verilen şubelerde Spyder’ın 2. ve 3. dersi işlenmez; Akıllı Yaya Geçidi ve Virtual Paint V2 kılavuzun 21–28. adımlarıyla ders dışında sürdürülebilir. · 📌 Giriş (0–15): Yükleyicileri ders öncesi indirmeyenlere indirmeyi ilk dakikada başlatın; giriş bitene kadar iner. Girişte problem türlerine girilmez: Sınıflandırma, regresyon, kümeleme ve boyut azaltma bir sonraki bloktaki “Problem Türleri” dersinde işlenir. · 📌 Ders öncesi (önemli): Spyder ve Python yükleyicileri büyüktür. Kursiyerlerden ders öncesi indirip kurmalarını isteyin; kurulumu yetişmeyen kursiyer derste ekranı izler, kurulumu adım adım kılavuz sayfasından ders sonrası tamamlar. · 📌 Sanal ortam (.venv): Projeye ayrılmış Python kopyasıdır; kütüphaneler yalnız buraya kurulur. Satır başında (.venv) yokken pip çalıştırılırsa paketler başka Python’a kurulur ve Spyder “No module named cv2” der. · 📌 Neden Python 3.12.10? Eğitimde bu sürümle çalışıldı; MediaPipe’ın desteklediği Python sürümleri zamanla değişir. 3.12.10, 3.12 dalının sonraki güvenlik yamalarını içermez. · 📌 Hazır model: gesture_recognizer.task (≈8 MB), Google’ın MediaPipe ekibinin eğittiği el hareketi modelidir: 21 el noktası ve 7 hareket (Open_Palm, Closed_Fist, Pointing_Up, Thumb_Up, Thumb_Down, Victory, ILoveYou), tanınmayan için None. Biz modeli eğitmiyor, kullanıyoruz; ML modülünde sonra Teachable Machine’de kendi modelimizi eğitiyoruz. · 📌 Gizlilik: Model bilgisayarda çalışır; kamera görüntüsü kaydedilmez ve bir yere gönderilmez. Öğrenciyle yapılacak uygulamalarda yine de okulun kamera kullanım kurallarına uyun. · 📌 Doğrulama: Akış eğitimde Mac üzerinde baştan sona (1–28. adımlar) çalıştırıldı. Kodlar ayrıca MediaPipe 1.3.0 ve Intel Mac’in kurduğu 0.10.21 sürümüyle, gerçek model dosyası, sahte kamera görüntüsü ve senaryolu el verisiyle denendi; Türkçe karakterli kullanıcı klasöründe de çalıştı. Windows’ta kamera uyumu gerçek cihazda denenmedi: CAP_DSHOW olmazsa CAP_MSMF ya da kamera numarası 1. · 📌 Bu ders, çizelgede ML konusuna verilen ek saatle modülün başına eklenmiştir; hazır eğitilmiş bir sınıflandırma modelini (dışa aktarılmış .task dosyası) kendi uygulamasında kullanmayı gösterir.

## Bu sabah uyandığınızdan beri kaç kez makine öğrenmesi kullandınız?

```etkinlik
tur: oylama
soru: "Bu sabah uyandığınızdan beri kaç kez makine öğrenmesi kullandınız?"
secenekler:
  - "Hiç"
  - "1–3 kez"
  - "4–10 kez"
  - "10’dan fazla"
```

SOR: Makine öğrenmesinde ilk uygulamamıza geçiyoruz. Önce bir soru: Bu sabah uyandığınızdan beri kaç kez makine öğrenmesi kullandınız?
SÖYLE: Klasik bir programda kuralı insan yazar. Makine öğrenmesinde ise bilgisayara doğru cevabı belli örnekler veririz; kuralı kendisi çıkarır. Bu kurala model diyoruz.
NOT: Telefon kilidi, navigasyon, spam filtresi, öneriler, klavyenin kelime tahmini… Çoğumuz farkında olmadan günde 10’dan fazla kez kullanıyoruz.

## İndirme sürerken makine öğrenmesine giriş
ETİKET: ÖNCE İNDİRİN
- **Python 3.12.10**: [python.org/downloads/release/python-31210](https://www.python.org/downloads/release/python-31210/)
- **Spyder 6**: [spyder-ide.org/download](https://www.spyder-ide.org/download) (Mac: Apple Silicon ya da Intel · Windows: 64-bit)
- Şimdilik yalnız indirin; kurulumu 1. ve 2. adımda birlikte yapacağız.
- Ders öncesi indirdiyseniz bu adımı atlayın.
SÖYLE: Örnek: Spam ya da normal diye işaretlenmiş binlerce e-posta. Model ödül, hemen, şifre gibi ipuçlarını kendisi bulur ve hiç görmediği yeni bir e-posta için tahmin yapar: yüzde 96 spam.

## Örneklerden öğrenen bilgisayar
ETİKET: MAKİNE ÖĞRENMESİ
- **Klasik program**: Kuralı insan yazar.
- **Makine öğrenmesi**: Bilgisayara doğru cevabı belli örnekler verilir; kuralı kendisi çıkarır.
- Örneklerden çıkan karar kuralına **model** denir.
- Model, hiç görmediği yeni örnek için **tahmin** yapar: “SPAM, %96”.
> **TANIM** Makine öğrenmesi: Bilgisayarın açıkça programlanmadan, verideki örüntülerden öğrenerek yeni durumlar için tahmin yapması.
GÖRSEL: gorsel/ml-nedir.svg | Örnekten tahmine
SÖYLE: Peki nasıl öğrenir? Önce kötü bir tahminle başlar, yanlışlarını sayar, kendini biraz düzeltir ve yeniden dener. Hata azalana kadar sürer. Bu tekrara eğitim diyoruz.

## Model nasıl öğrenir?
ETİKET: EĞİTİM
- Model önce kötü bir tahminle başlar: 6 yanlış.
- Her denemede yanlışlarını ölçer ve kendini biraz düzeltir: 2 yanlış.
- Hata azalınca eğitim biter: 0 yanlış.
- Eğitilmiş model artık hiç görmediği örnekleri tahmin eder.
> **ÇÖP GİRERSE ÇÖP ÇIKAR** Model yalnız gördüğü örnekler kadar iyidir: Eksik ya da hatalı veriyle eğitilen model hatalı tahmin yapar.
GÖRSEL: gorsel/ml-nasil-ogrenir.svg | Dene, ölç, düzelt
SÖYLE: Bu yüzden veri çok önemli: Model yalnız gördüğü örnekler kadar iyidir. Eksik ya da hatalı örnekle eğitilen model hatalı tahmin yapar.

## Bir günde makine öğrenmesi
ETİKET: HAYATIMIZDA ML
- Telefon kilidi: **Bu yüz sahibinin mi?**
- Navigasyon: **Yol kaç dakika sürer?**
- Kartla ödeme: **Bu işlem şüpheli mi?**
- Klavye: **Sıradaki kelime ne?**
> **ORTAK NOKTA** Hepsi geçmiş örneklerden öğrenmiş bir modelin tahminidir.
GÖRSEL: gorsel/ml-bir-gun.svg | Gün boyu tahmin yapan modeller
SÖYLE: Gün boyu farkında olmadan kullanıyoruz: telefon kilidi, navigasyonun varış süresi, spam filtresi, kartla ödemede şüpheli işlem kontrolü, çeviri, öneriler, klavyenin sıradaki kelime tahmini.

## Makine öğrenmesi nerelerde?
ETİKET: GÜNCEL ÖRNEKLER
- **Sağlık**: Göz ve röntgen görüntülerinde hastalık belirtisi arar.
- **Tarım ve çevre**: Yaprak fotoğrafından bitki hastalığı; orman yangını dumanını erken fark etme.
- **Finans ve üretim**: Şüpheli kart işlemi; banttaki kusurlu ürün.
- **Erişilebilirlik**: Otomatik altyazı, fotoğraf betimleme, el hareketi tanıma.
> **BU PROJEDE** El hareketini tanıyan model erişilebilirlik uygulamalarının temelidir: Akıllı Yaya Geçidi bunun bir örneği.
GÖRSEL: gorsel/ml-alanlar.svg | Güncel kullanım alanları
SÖYLE: Güncel alanlarda da var: göz ve röntgen görüntülerinde hastalık belirtisi arama, yaprak fotoğrafından bitki hastalığı, orman yangını dumanını erken fark etme, otomatik altyazı. Ama son kararı insan verir.

## İç içe üç halka
ETİKET: YZ · ML · DL
- **Yapay zekâ**: İnsan zekâsı gerektiren işleri yapan sistemlerin tümü.
- **Makine öğrenmesi**: Örneklerden öğrenen yapay zekâ.
- **Derin öğrenme**: Çok katmanlı yapay sinir ağlarıyla öğrenen makine öğrenmesi; görüntü ve seste güçlü.
- **Üretken YZ**: Metin, görsel ve ses üreten derin öğrenme modelleri.
GÖRSEL: gorsel/yz-halkalar.svg | Her halka bir öncekinin içindedir
SÖYLE: Hatırlayalım: Yapay zekâ en geniş halka. Makine öğrenmesi örneklerden öğrenen yapay zekâ. Derin öğrenme, çok katmanlı yapay sinir ağlarıyla öğrenen makine öğrenmesi.

## Üç öğrenme biçimi
ETİKET: ÖĞRENME BİÇİMLERİ
- **Denetimli**: Doğru cevap belli (etiketli örnek): spam filtresi, el hareketi.
- **Denetimsiz**: Etiket yok; model benzerleri gruplar: müşteri grupları.
- **Pekiştirmeli**: Deneme–yanılma, ödül ve ceza: oyun oynayan programlar.
- Bugün kullanacağımız el modeli **denetimli** öğrenmeyle eğitildi.
GÖRSEL: gorsel/ml-ogrenme-turleri.svg | Denetimli, denetimsiz, pekiştirmeli
SÖYLE: Model üç biçimde öğrenebilir. Denetimli: Doğru cevap belli, örneğin spam ya da normal. Denetimsiz: Etiket yok, model benzerleri gruplar. Pekiştirmeli: Deneme–yanılma; iyi hamle ödül, kötü hamle ceza.

## Hangisi makine öğrenmesi örneği değildir?

```etkinlik
tur: yoklama
soru: "Hangisi makine öğrenmesi örneği değildir?"
etiket: VAKA
secenekler:
  - "E-postanın spam olup olmadığını tahmin eden filtre"
  - "Navigasyonun varış süresi tahmini"
  - "Hesap makinesinin iki sayıyı toplaması"
  - "Video uygulamasının izleme önerisi"
dogru: 3
```

SÖYLE: Bugün kullanacağımız el tanıma modeli denetimli öğrenmeyle eğitildi: binlerce etiketli el görüntüsüyle. Biz o modeli hazır alıp kendi kodumuzda kullanacağız.
NOT: Hesap makinesi insanın yazdığı kesin bir kuralı uygular; örneklerden öğrenmez. Diğerleri geçmiş verilerden öğrenmiş modellerin tahminidir.

# Proje: el hareketiyle çalışan iki uygulama

SÖYLE: Modeli sıfırdan eğitmek gerçekten uzun sürer; binlerce etiketli el görüntüsü gerekir. Biz modeli eğitmeyeceğiz: Google’ın hazır eğittiği MediaPipe modelini kendi kodumuzda kullanacağız. Bu yüzden bir ders saati yetiyor.

## Kameradaki el hareketini tanıyan bir uygulamayı sıfırdan yazmak sizce ne kadar sürer?

```etkinlik
tur: oylama
soru: "Kameradaki el hareketini tanıyan bir uygulamayı sıfırdan yazmak sizce ne kadar sürer?"
secenekler:
  - "Birkaç ay"
  - "Birkaç hafta"
  - "Birkaç gün"
  - "Bir ders saati"
```

SOR: Şimdi bunu bir projede kullanacağız. Önce bir tahmin: Kameradaki el hareketini tanıyan bir uygulamayı sıfırdan yazmak sizce ne kadar sürer?
YAP: Oylamayı açın; sonuçları gösterin.
NOT: Hazır eğitilmiş modelle bir ders saatinde çalışır: Modeli Google eğitti, biz kullanıyoruz. Modeli sıfırdan eğitmek binlerce etiketli el görüntüsü ister.

## Kamerayla çalışan iki uygulama
ETİKET: PROJE
- **Akıllı Yaya Geçidi**: Açık avuç görülünce 30 saniye yeşil ışık ve geri sayım.
- **Virtual Paint V2**: İşaret parmağıyla havada çizim; bekleyerek renk ve araç seçimi.
- El, Google’ın **hazır eğittiği** MediaPipe modeliyle tanınır: Model eğitmiyoruz, kullanıyoruz.
- Bu ders: kurulum, kamera, el tanıma. Sonraki ders: iki uygulama.
> **SİMÜLASYON** Gerçek trafik sistemine bağlanmaz; el hareketiyle çalışan bir yaya butonu fikrini sınıfta denemek içindir.
GÖRSEL: gorsel/spyder-iki-uygulama.svg | Akıllı Yaya Geçidi ve Virtual Paint V2
SÖYLE: İki uygulama yapacağız. Akıllı Yaya Geçidi: Kameraya açık avucunuzu gösterince ışık 30 saniye yeşil yanıyor. Virtual Paint: İşaret parmağınızla havada çiziyorsunuz.
SÖYLE: Kılavuzda 46 adım var. Bu derste 1’den 20’ye kadar: kurulum, Spyder bağlantısı, kamera ve el tanıma. Her adımı tahtada birlikte yapacağız; komutları kendi sayfanızdan tek tek kopyalayacaksınız.

# Python, Spyder ve sanal ortam

SÖYLE: 3. bölüme geçiyoruz: Python, Spyder ve sanal ortam.

## Beş adımda kurulum
ETİKET: KURULUM
- **Python 3.12.10**: Eğitimde kullanılan sürüm.
- **Spyder 6**: Python kod editörü (editör + konsol).
- **.venv**: Projeye ayrılmış Python; kütüphaneler buraya kurulur.
- **opencv-python · mediapipe · numpy**: kamera, model, sayı dizileri; **pygame** sanal piyanonun sesleri için.
- **Kod nereye?** Komutlar Terminal / Komut İstemi’ne, .py dosyaları Spyder Editör’e, kısa testler Spyder Konsol’a.
GÖRSEL: gorsel/spyder-kurulum.svg | Kurulum sırası
SÖYLE: Kurulum on adım: Önce Python ve Spyder’ı kuruyoruz. Sonra Terminal’de proje klasörü, sanal ortam ve kütüphaneler. Bunlar bitmeden Spyder’da kod çalıştırmıyoruz.
SÖYLE: 3. adım önemli: Kod nereye yazılır? Her kod kutusunun üstünde bir etiket var: Terminal ya da Komut İstemi, Spyder Editör, Spyder Konsol. Kodu yalnız o pencereye yapıştırın.

## Bu derste kullanacaklarımız
ETİKET: ARAÇLAR VE KAYNAKLAR
- [Spyder 6](https://www.spyder-ide.org/download): Bilimsel Python için kod editörü: solda editör, sağ altta IPython konsolu, değişken gezgini. Windows, macOS…
- [MediaPipe Gesture Recognizer](https://ai.google.dev/edge/mediapipe/solutions/vision/gesture_recognizer/python): Google’ın hazır eğitilmiş el hareketi modeli: elin 21 noktasını bulur, 7 hareketi (Open_Palm, Closed_Fist,…
- [Kaynak kitap: Yapay Zekâ ve Makine Öğrenmesi 11-12 (MEB)](https://meslek.meb.gov.tr/upload/dersmateryali/pdf/YAPAY%20ZEK%C3%82%20VE%20MAK%C4%B0NE%20%C3%96%C4%9ERENMES%C4%B0%2011-12%20(Bili%C5%9Fim%20Teknolojileri).pdf): MEB Mesleki ve Teknik Eğitim Genel Müdürlüğü ders materyali (Bilişim Teknolojileri). 2. Öğrenme Birimi:…
SÖYLE: Sanal ortam bu projeye ayrılmış bir Python. Kütüphaneleri buraya kuruyoruz; bilgisayardaki diğer işler etkilenmiyor.

## Uygulama: yapacaklarımız (1/2)
ETİKET: BİREYSEL UYGULAMA
1. Giriş · Spyder ve Python yükleyicilerini indirmeye başlayın (ders öncesi indirmediyseniz); indirme sürerken makine öğrenmesine giriş.
2. Adım 1–3 · Python 3.12.10 ve Spyder’ı kurun; kodun hangi pencereye yazılacağını öğrenin.
3. Adım 4–10 · Terminal (Mac) ya da Komut İstemi’nde (Windows): proje klasörü, sanal ortam, kütüphaneler ve Python yolu.
> **Ürün** Spyder’a bağlı, kütüphaneleri kurulu bir Python sanal ortamı; açılan kamera görüntüsü (kamera.py) ve elin 21 noktasını ve hareket etiketini gösteren el_test.py.
YAP: Katılımcı sayfasında “Bilgisayarım: macOS / Windows” seçtirin; her adımda yalnız kendi komutlarını görsünler.

## Uygulama: yapacaklarımız (2/2)
ETİKET: BİREYSEL UYGULAMA
1. Adım 11–14 · Spyder’ı sanal ortama bağlayın, bağlantıyı doğrulayın, ilk dosyayı çalıştırın.
2. Adım 15–17 · Kamera izni, kamera testi ve kamera.py.
3. Adım 18–20 · Modeli indirin, doğrulayın; el_test.py ile elinizi tanıtın.
SÖYLE: Her adımın altında “Doğru sonuç” yazıyor. Onu görmeden sonraki adıma geçmeyin; görmüyorsanız “Olmazsa” kutusuna bakın.

## Adım 1: Python 3.12.10’u kurun
ETİKET: ADIM 1 · TARAYICI
1. Tarayıcıda [python.org → Python 3.12.10](https://www.python.org/downloads/release/python-31210/) sayfasını açın; en alttaki **Files** tablosuna inin.
2. **macOS:** **macOS 64-bit universal2 installer** dosyasını indirin, açın; **Continue** ve **Install** ile kurun.
3. **Windows:** **Windows installer (64-bit)** dosyasını indirin, açın. İlk ekranda alttaki **Add python.exe to PATH** kutusunu işaretleyin, sonra **Install Now**.
GÖRSEL: gorsel/spyder-kurulum.svg | Kurulum sırası
> **Doğru sonuç** Kurulum “successful” (başarılı) mesajıyla biter.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: Kurulum parola isterse bilgisayarınızın açılış parolasını girin. Bilgisayarda başka bir Python olması sorun değildir: 3.12.10 yanına kurulur; sonraki komutlar özellikle 3.12’yi çağırır.

## Adım 2: Spyder’ı kurun
ETİKET: ADIM 2 · TARAYICI
1. Tarayıcıda [spyder-ide.org/download](https://www.spyder-ide.org/download) adresini açın.
2. **macOS:** İşlemcinize bakın: Apple menüsü → **Bu Mac Hakkında**. “Apple M1, M2, M3…” yazıyorsa **Apple Silicon**, “Intel” yazıyorsa **Intel** sürümünü indirin.
3. **Windows:** **Windows 64-bit** kurulum dosyasını indirin.
4. İndirilen dosyayı açın ve yönergeleri izleyerek kurun. Anaconda gerekmez.
5. Kurulum bitince Spyder’ı bir kez açın ve açık bırakın: İlk açılış 1–2 dakika sürebilir. **Henüz kod yazmayın**; Spyder 11. adımda projeye bağlanır.
> **Doğru sonuç** Spyder açılır: Solda **Editor**, sağ altta **IPython Console** görünür.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: Kurulum parola isterse bilgisayarınızın açılış parolasını girin.

## Adım 3: Kodlar nereye yazılır?
ETİKET: ADIM 3 · TERMİNAL · SPYDER EDİTÖR · SPYDER KONSOL
1. 💻 **Terminal** (Mac) / **Komut İstemi** (Windows): `cd`, `pip`, `curl` komutları.
2. 📝 **Spyder Editör** (sol): `.py` dosyaları → kaydet → **Run ▶**.
3. 🐍 **Spyder Konsol** (sağ alt, `In [1]:`): Kısa testler → Enter.
4. 4–10. adımlar bitmeden Spyder’da kod çalıştırmayın.
GÖRSEL: gorsel/kod-nereye.svg | Üç pencere: Terminal, Spyder Editör, Spyder Konsol
> **Doğru sonuç** Her kod kutusunun üstündeki etiket pencereyi söyler; kodu yalnız oraya yapıştırırsınız.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: Spyder’da SyntaxError ya da Terminal’de “command not found” / “tanınmıyor”: Kod yanlış pencerede; etikete bakın.

## Adım 4: Terminal’i açın, proje klasörüne girin
ETİKET: ADIM 4 · TERMİNAL (MAC) · KOMUT İSTEMİ (WİNDOWS)
1. **macOS:** Command+Space → `Terminal` yazın → Enter.
2. **Windows:** Başlat menüsüne `cmd` yazın → **Komut İstemi**’ni açın. PowerShell değil, Komut İstemi olmalı.
3. Komutları **tek tek** kopyalayıp yapıştırın; her birinden sonra Enter’a basın.
4. Bu pencereyi 10. adım bitene kadar kapatmayın.
> **Doğru sonuç** Satırda klasör adı görünür. Mac: `GoruntuIsleme %` · Windows: `C:\Users\adınız\GoruntuIsleme>`

```istem
# macOS
mkdir -p ~/GoruntuIsleme

# macOS
cd ~/GoruntuIsleme

# Windows
mkdir "%USERPROFILE%\GoruntuIsleme" 2>nul

# Windows
cd /d "%USERPROFILE%\GoruntuIsleme"
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

## Adım 5: Python sürümünü kontrol edin
ETİKET: ADIM 5 · TERMİNAL (MAC) · KOMUT İSTEMİ (WİNDOWS)
> **Doğru sonuç** `Python 3.12.10`

```istem
# macOS
python3.12 --version

# Windows
py -3.12 --version
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: Mac’te “command not found”, Windows’ta “py tanınmıyor” ya da “No suitable Python runtime”: 1. adımı tamamlayın, pencereyi kapatıp yeniden açın ve 4. adımdan devam edin.

## Adım 6: Sanal ortamı oluşturun
ETİKET: ADIM 6 · TERMİNAL (MAC) · KOMUT İSTEMİ (WİNDOWS)
1. Komutu çalıştırın; 10–30 saniye sürebilir.
2. Sanal ortam (`.venv`), yalnız bu projeye ait bir Python kopyasıdır; kütüphaneler buraya kurulur.
> **Doğru sonuç** Hiçbir şey yazmaz, yeni satır gelir. Bu normaldir.

```istem
# macOS
python3.12 -m venv .venv

# Windows
py -3.12 -m venv .venv
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

## Adım 7: Sanal ortamı etkinleştirin
ETİKET: ADIM 7 · TERMİNAL (MAC) · KOMUT İSTEMİ (WİNDOWS)
1. Komutu çalıştırın.
2. Pencereyi kapatırsanız yeniden açtığınızda önce 4. adımdaki `cd` komutunu, sonra bu komutu tekrar çalıştırın.
> **Doğru sonuç** Satırın başında `(.venv)` görünür.

```istem
# macOS
source .venv/bin/activate

# Windows
.venv\Scripts\activate.bat
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: Windows’ta “betik çalıştırma devre dışı” hatası PowerShell’de olduğunuzu gösterir: Pencereyi kapatın, Komut İstemi açın; 4. adımdaki cd komutunu ve bu komutu çalıştırın.

## Adım 8: pip’i güncelleyin
ETİKET: ADIM 8 · TERMİNAL (MAC) · KOMUT İSTEMİ (WİNDOWS)
1. `(.venv)` görünürken çalıştırın. Bu komut Mac ve Windows’ta aynıdır.
> **Doğru sonuç** `Successfully installed pip-…` ya da `Requirement already satisfied`.

```istem
python -m pip install --upgrade pip
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

## Adım 9: Kütüphaneleri kurun
ETİKET: ADIM 9 · TERMİNAL (MAC) · KOMUT İSTEMİ (WİNDOWS)
1. Tek komut; internet hızına göre 2–5 dakika sürer. Son satır gelene kadar bekleyin.
2. OpenCV kamera, MediaPipe el modeli, NumPy sayılar içindir; spyder-kernels Spyder’ın bu ortama bağlanmasını sağlar.
> **Doğru sonuç** Son satırda `Successfully installed …` yazar.

```istem
python -m pip install opencv-python mediapipe pygame numpy "spyder-kernels==3.1.*"
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: “No matching distribution found for mediapipe”: Satır başında (.venv) yoksa 7. adımı yapın; varsa 5. adımda 3.12 gördüğünüzden emin olun.

## Adım 10: Kurulumu doğrulayın, Python yolunu kopyalayın
ETİKET: ADIM 10 · TERMİNAL (MAC) · KOMUT İSTEMİ (WİNDOWS)
1. İki komutu sırayla çalıştırın.
2. İkinci komutun yazdığı yolu fareyle seçip kopyalayın (Mac Command+C, Windows Ctrl+C) ve bir yere not edin: 11. adımda gerekecek.
> **Doğru sonuç** `Kurulum basarili` (üstteki “Hello from the pygame community” satırı normaldir) ve Python yolu. Mac: `/Users/adınız/GoruntuIsleme/.venv/bin/python` · Windows: `C:\Users\adınız\GoruntuIsleme\.venv\Scripts\python.exe`

```istem
python -c "import cv2, mediapipe, pygame, numpy; print('Kurulum basarili')"

python -c "import sys; print(sys.executable)"
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

## Kurulumda hangi adımdasınız?

```etkinlik
tur: oylama
soru: "Kurulumda hangi adımdasınız?"
secenekler:
  - "10. adım: “Kurulum basarili” yazdı"
  - "9. adım: Kütüphaneler hâlâ iniyor"
  - "7. adım: (.venv) görünmüyor"
  - "1–5. adım: Python ya da Spyder kurulumu"
```

SÖYLE: Hangi adımdasınız? İşaretleyin; takılanlara önce geleceğim.
NOT: Takılanlara önce gidin. (.venv) görünmüyorsa 4. adımdaki cd ve 7. adımdaki komut yeniden çalıştırılır; Windows’ta PowerShell değil Komut İstemi kullanılır.

# Spyder’ı ortama bağla

SÖYLE: 4. bölüme geçiyoruz: Spyder’ı ortama bağla.

## Adım 11: Spyder’ı sanal ortama bağlayın
ETİKET: ADIM 11 · SPYDER · AYARLAR
1. Spyder’da **Tools → Preferences** açın (Mac’te Spyder menüsünde **Settings** adıyla da görünebilir).
2. Soldan **Python interpreter** bölümünü seçin.
3. **Use the following Python interpreter** seçeneğini işaretleyin; kutuya 10. adımda kopyaladığınız yolu yapıştırın.
4. **Apply** ve **OK**; ardından menüden **Consoles → Restart kernel**.
GÖRSEL: gorsel/spyder-baglanti.svg | Spyder Preferences → Python interpreter
> **Doğru sonuç** Konsol yeniden başlar ve `In [1]:` görünür. Uyarı yoksa 12. adımı atlayıp 13. adıma geçin.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: Konsolda “spyder-kernels” uyarısı görürseniz 12. adıma geçin.

## Adım 12: Yalnız uyarı varsa: spyder-kernels
ETİKET: ADIM 12 · TERMİNAL (MAC) · KOMUT İSTEMİ (WİNDOWS)
1. Uyarı yoksa bu adımı atlayın.
2. Uyarı `>=3.1.0,<3.2.0` gibi bir aralık yazar. Terminal/CMD’de `(.venv)` görünürken komutu çalıştırın. Uyarıda 3.0 yazıyorsa komuttaki `3.1`’i `3.0` yapın.
3. Spyder’da **Consoles → Restart kernel**. Olmazsa Spyder’ı tamamen kapatıp açın (Mac Command+Q, Windows File → Quit).
> **Doğru sonuç** Uyarı kaybolur; konsolda `In [1]:` görünür.

```istem
python -m pip install "spyder-kernels==3.1.*"
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

## Adım 13: Bağlantıyı doğrulayın
ETİKET: ADIM 13 · SPYDER · IPYTHON CONSOLE
1. Satırları sağ alttaki **konsola** (Terminal’e değil) tek tek yapıştırıp Enter’a basın.
> **Doğru sonuç** İlk satır 10. adımdaki yolu (…`GoruntuIsleme`…`.venv`…) yazar; en sonda `Baglanti basarili`.

```istem
import sys; print(sys.executable)

import cv2, mediapipe, pygame, numpy

print("Baglanti basarili")
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: Yolda spyder-runtime görünüyorsa Spyder hâlâ kendi Python’unu kullanıyor: 11. adımı tekrarlayın. No module named cv2: 11. adımdaki yol yanlış ya da 9. adım (.venv) olmadan yapılmış.

## Adım 14: İlk dosya: kaydetme ve çalıştırma kuralı
ETİKET: ADIM 14 · SPYDER · EDİTÖR
1. Her uygulama için: **File → New file** → kodu yapıştırın → **File → Save as** → adımda yazan adla kaydedin.
2. Kaydetme yeri: Mac’te kullanıcı klasörünüzdeki `GoruntuIsleme`, Windows’ta `C:\Users\adınız\GoruntuIsleme`.
3. Şimdi deneyin: Aşağıdaki satırı yeni dosyaya yapıştırın, `merhaba.py` adıyla kaydedin, **Run ▶**’e basın.
4. Kendi dosyanız açıkken **Run ▶**’e basın. Spyder’ın kendi `start.py` dosyasını çalıştırmayın.
> **Doğru sonuç** Editör sekmesinde `merhaba.py` görünür; sağ alttaki konsolda `Merhaba Yapay Zeka` yazar.

```istem
print("Merhaba Yapay Zeka")
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: Kopyalamak zor gelirse katılımcı sayfasından spyder-proje.zip’i indirip dosyaları GoruntuIsleme klasörüne çıkarın; Spyder’da File → Open ile açın.

## 13. adımda konsolda ne gördünüz?

```etkinlik
tur: oylama
soru: "13. adımda konsolda ne gördünüz?"
secenekler:
  - "“Baglanti basarili”"
  - "Yolda spyder-runtime yazıyor"
  - "No module named cv2"
  - "spyder-kernels uyarısı"
```

SÖYLE: Spyder kendi Python’uyla geliyor. Ona “bizim sanal ortamımızı kullan” diyeceğiz: 11’den 14’e kadar dört adım. 14. adımda ilk dosyamızı, merhaba.py’yi Editör’de çalıştırıyoruz.
YAP: 11. adımı tahtada kendi Spyder’ınızda gösterin; kopyalanan yolu yapıştırdığınız yeri işaret edin.
NOT: spyder-runtime: 11. adımda yol seçilmemiş. No module named cv2: yol yanlış ya da 9. adım (.venv) olmadan yapılmış. Uyarı: 12. adım.

# Kamera izni ve ilk test

SÖYLE: 5. bölüme geçiyoruz: Kamera izni ve ilk test.

## Adım 15: Kamera iznini açın
ETİKET: ADIM 15 · SİSTEM AYARLARI
1. **macOS:** Apple menüsü → **Sistem Ayarları → Gizlilik ve Güvenlik → Kamera**: **Terminal** ve **Spyder** açık olsun. Listede yoksalar ilk kamera denemesinde çıkan soruya **İzin Ver** deyin.
2. **Windows:** **Ayarlar → Gizlilik ve güvenlik → Kamera**: “Kamera erişimi”, “Uygulamaların kameranıza erişmesine izin verin” ve “Masaüstü uygulamalarının kameranıza erişmesine izin verin” açık olsun.
3. Kamerayı kullanan Zoom, Teams, FaceTime, Kamera gibi uygulamaları kapatın.
> **Doğru sonuç** İzinler açık; kamerayı başka uygulama kullanmıyor.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: İzni sonradan açtıysanız Spyder’ı ve Terminal’i tamamen kapatıp yeniden açın.

## Adım 16: Kamerayı Terminal’den sınayın
ETİKET: ADIM 16 · TERMİNAL (MAC) · KOMUT İSTEMİ (WİNDOWS)
1. Terminal/CMD’de `(.venv)` görünürken çalıştırın. Pencereyi kapattıysanız önce 4. adımdaki `cd`, sonra 7. adımdaki komutu çalıştırın.
> **Doğru sonuç** `True`: Kamera açılıyor.

```istem
# macOS
python -c "import cv2; k=cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION); print(k.isOpened()); k.release()"

# Windows
python -c "import cv2; k=cv2.VideoCapture(0, cv2.CAP_DSHOW); print(k.isOpened()); k.release()"
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: False: 15. adımdaki izinleri ve kamerayı kullanan uygulamaları kontrol edin. Windows’ta komuttaki CAP_DSHOW yerine CAP_MSMF yazıp deneyin; harici kamerada 0 yerine 1 yazın.

## Adım 17: kamera.py: ilk uygulama
ETİKET: ADIM 17 · SPYDER · EDİTÖR
1. **Tamamını kopyala** → Spyder’da **File → New file** → yapıştırın → `kamera.py` adıyla kaydedin.
2. **Run ▶**’e basın.
3. Kapatmak için kamera penceresine bir kez tıklayın, sonra Q ya da Esc.
- Dosya: [kamera.py](dosyalar/spyder-proje/kamera.py)
> **Doğru sonuç** “Kamera Testi” penceresinde görüntünüz ayna gibi açılır.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: Pencere görünmüyorsa Spyder’ın arkasında kalmıştır (Mac’te Dock’taki Python simgesi). Konsolda “Kamera goruntusu alinamadi” yazıyorsa 15 ve 16. adımlara dönün.

## kamera.py çalıştı mı?

```etkinlik
tur: oylama
soru: "kamera.py çalıştı mı?"
secenekler:
  - "Görüntüm ayna gibi açıldı"
  - "Terminal testi False verdi"
  - "Pencere görünmüyor"
  - "Konsolda hata var"
```

SÖYLE: Kameraya izin vermeden kod çalışmaz. 15. adımda izni açıyoruz, 16. adımda Terminal’den True görüyoruz, 17. adımda ilk uygulama: kamera.py.
YAP: kamera.py’yi tahtada çalıştırın; pencereye tıklayıp Q ile kapatmayı gösterin.
NOT: False: 15. adımdaki izinler ve kamerayı kullanan uygulamalar; Windows’ta CAP_MSMF. Pencere görünmüyorsa Spyder’ın arkasında kalmıştır.

# Hazır model ve el tanıma

SÖYLE: 6. bölüme geçiyoruz: Hazır model ve el tanıma.

## Model, kameradaki elin hangi hareketi yaptığına karar verirken neye bakar?

```etkinlik
tur: yoklama
soru: "Model, kameradaki elin hangi hareketi yaptığına karar verirken neye bakar?"
etiket: VAKA
secenekler:
  - "Tenin rengine"
  - "Elin 21 noktasının konumuna"
  - "Elin ekrandaki büyüklüğüne"
  - "Arka planın rengine"
dogru: 2
```

SOR: Bir soru: Model, elin hangi hareketi yaptığına karar verirken neye bakıyor?
NOT: Model önce bilek, eklemler ve parmak uçlarından oluşan 21 noktayı bulur; hareketi bu noktaların birbirine göre konumundan çıkarır.

## Model eli nasıl tanır?
ETİKET: HAZIR MODEL
- `gesture_recognizer.task` (≈8 MB): Google’ın eğittiği el hareketi modeli; tek komutla indirilir.
- Model elin **21 noktasını** bulur: 0 bilek, 4 başparmak ucu, 8 işaret parmağı ucu…
- Hareketi bir etikete atar: `Open_Palm`, `Closed_Fist`, `Pointing_Up`, `Thumb_Up`, `Thumb_Down`, `Victory`, `ILoveYou`; tanımazsa `None`.
- “Bu hangi hareket?” sorusu bir **sınıflandırma** problemidir.
GÖRSEL: gorsel/el-21-nokta.svg | 21 el noktası ve hareket olasılıkları
SÖYLE: Model elin 21 noktasını buluyor: bilek, parmak eklemleri ve parmak uçları. Ten rengi ya da arka plan değil, noktaların birbirine göre konumu önemli.

## Adım 18: Hazır modeli indirin
ETİKET: ADIM 18 · TERMİNAL (MAC) · KOMUT İSTEMİ (WİNDOWS)
1. Komutları tek tek çalıştırın. Dosya yaklaşık 8 MB’tır.
2. Bu model Google’ın hazır eğittiği el hareketi modelidir; biz eğitmiyoruz, kullanıyoruz.
> **Doğru sonuç** İndirme tablosunda `100` görünür; `GoruntuIsleme` klasöründe `gesture_recognizer.task` oluşur.

```istem
# macOS
cd ~/GoruntuIsleme

# macOS
curl -fL "https://storage.googleapis.com/mediapipe-models/gesture_recognizer/gesture_recognizer/float16/1/gesture_recognizer.task" -o gesture_recognizer.task

# Windows
cd /d "%USERPROFILE%\GoruntuIsleme"

# Windows
curl.exe -fL "https://storage.googleapis.com/mediapipe-models/gesture_recognizer/gesture_recognizer/float16/1/gesture_recognizer.task" -o gesture_recognizer.task
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: İndirme olmazsa modeli bu bağlantıyla tarayıcıdan indirin; dosyayı İndirilenler’den GoruntuIsleme klasörüne taşıyın. Adı tam olarak gesture_recognizer.task olmalı.

## Adım 19: Modeli doğrulayın
ETİKET: ADIM 19 · SPYDER · IPYTHON CONSOLE
1. İki parçayı sırayla konsola yapıştırıp Enter’a basın; çalışmazsa bir kez daha Enter.
> **Doğru sonuç** Sürüm numarası (`1.3.0`; Intel işlemcili Mac’te `0.10.21`), `True` ve `Yapay zeka modeli hazir`.

```istem
import mediapipe as mp
from pathlib import Path
print(mp.__version__)
klasor = Path.home() / "GoruntuIsleme"
model = klasor / "gesture_recognizer.task"
print(model.exists())

gr = mp.tasks.vision
ayarlar = gr.GestureRecognizerOptions(
    base_options=mp.tasks.BaseOptions(
        model_asset_buffer=model.read_bytes()))
tanima = gr.GestureRecognizer.create_from_options(ayarlar)
print("Yapay zeka modeli hazir")
tanima.close()
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: False ya da “No such file”: Model GoruntuIsleme klasöründe değil ya da adı farklı; 18. adıma dönün.

## Adım 20: el_test.py: el ve parmak tanıma
ETİKET: ADIM 20 · SPYDER · EDİTÖR
1. **Tamamını kopyala** → **File → New file** → yapıştırın → `el_test.py` adıyla kaydedin → **Run ▶**.
2. Elinizi kameraya 40–60 cm uzaktan, tamamı görünecek şekilde gösterin.
3. Açık avuç, yumruk ve zafer işareti deneyin. Kapatmak için Q.
- Dosya: [el_test.py](dosyalar/spyder-proje/el_test.py)
> **Doğru sonuç** Elde yeşil noktalar ve beyaz çizgiler; sol üstte `Open_Palm`, `Closed_Fist`, `Victory` gibi etiketler.
YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Olmazsa: El algılanmıyorsa ortamı aydınlatın ve elin tamamını gösterin. Hata yazıyorsa 19. adımı tekrar edin.

## el_test.py’de ne görüyorsunuz?

```etkinlik
tur: oylama
soru: "el_test.py’de ne görüyorsunuz?"
secenekler:
  - "Noktalar ve hareket adı görünüyor"
  - "El algılanmıyor"
  - "Model hatası (19. adım)"
  - "Pencere açılmadı"
```

SÖYLE: Sonra hareketi bir etikete atıyor: açık avuç, yumruk, zafer işareti gibi. “Bu hangi hareket?” sorusu bir sınıflandırma sorusu.
NOT: El algılanmıyorsa ışık ve mesafe; model hatasında 18–19. adımlar. Herkes etiketi görünce ders biter; sonraki derste aynı model trafik ışığına ve Paint’e bağlanır.

## Bu dersi ne kadar anladınız?

```etkinlik
tur: olcek
soru: "Bu dersi ne kadar anladınız?"
alt: "Hiç"
ust: "Tamamen"
```

SÖYLE: el_test.py’de ne görüyorsunuz? Durumunuzu işaretleyin. Kılavuzun 21–28. adımlarında bu etiket bir trafik ışığına ve Paint’e bağlanıyor.

## Kendinizi yoklayın
ETİKET: DERS SONU SORULARI
- Klasik bir programla makine öğrenmesi modeli arasındaki temel fark nedir?
- Satır başında (.venv) görünmeden pip install çalıştırılırsa ne olur?
- Spyder konsolu Python yolunu spyder-runtime içinde gösteriyorsa sorun nedir?
- Windows’ta kamera testi False dönerse neler denenir?
- MediaPipe modeli “Bu hangi hareket?” sorusunu yanıtlarken hangi problem türünü çözer?
SOR: Klasik bir programla makine öğrenmesi modeli arasındaki temel fark nedir?
CEVAP: Klasik programda kuralı insan yazar. Makine öğrenmesinde model, doğru cevabı belli örneklerden kuralı kendisi çıkarır ve hiç görmediği yeni örnekler için tahmin yapar.
SOR: Satır başında (.venv) görünmeden pip install çalıştırılırsa ne olur?
CEVAP: Kütüphaneler bilgisayardaki başka bir Python’a kurulur; Spyder .venv’e bağlıysa “No module named cv2” hatası alınır.
SOR: Spyder konsolu Python yolunu spyder-runtime içinde gösteriyorsa sorun nedir?
CEVAP: Spyder hâlâ kendi ortamını kullanıyordur; Preferences → Python Interpreter’da .venv içindeki Python seçilmelidir.
SOR: Windows’ta kamera testi False dönerse neler denenir?
CEVAP: Kamerayı kullanan diğer uygulamalar kapatılır, CAP_DSHOW yerine CAP_MSMF (ya da yalnız VideoCapture(0)) denenir, kamera numarası 0 yerine 1 yapılır.
SOR: MediaPipe modeli “Bu hangi hareket?” sorusunu yanıtlarken hangi problem türünü çözer?
CEVAP: Sınıflandırma: Elin 21 noktasına bakıp hareketi hazır etiketlerden birine (Open_Palm, Victory…) atar.
