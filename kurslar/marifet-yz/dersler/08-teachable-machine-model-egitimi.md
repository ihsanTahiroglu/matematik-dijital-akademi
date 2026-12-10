---
id: 08-teachable-machine-model-egitimi
modul: "M4 · Makine Öğrenmesi, Veri Analitiği ve Uygulamaları"
baslik: "Teachable Machine: model eğitimi"
alt_baslik: "Teachable Machine ile Örnek Bir Sınıflandırma Modeli Eğitimi"
sure: 50
# Kaynak: MARİFET eğitmen sitesi, ders "g2s4". scripts/marifet-aktar.mjs ile üretildi; sonra elle düzenlenebilir.
urun: "Her kursiyerin kendi eğittiği Parmak Sayacı modeli (Drive’a kaydedilmiş) ve “deney notları”: sınıf başına örnek sayısı, doğru/yanlış, karışan sayılar."
kazanimlar:
  - "Veri etiketlemeyi (görüntü + sınıf adı) açıklar; modelin etiketli örneklerden nasıl öğrendiğini ve yanlış etiketin etkisini yorumlar."
  - "Teachable Machine’de sınıf tanımlar ve web kamerasıyla örnek veri toplar."
  - "Bu modeldeki sayı tahmininin neden sınıflandırma olduğunu açıklar; sınıflandırma ile regresyonu örnekle ayırt eder."
  - "Veri miktarı ve çeşitliliğinin model başarısına etkisini deneyle gözlemler; hatalı tahminleri veri açısından yorumlar."
akis:
  - sure: "0–8"
    ad: "Dört adımda model"
    amac: "Eğitmen 2 sınıflı model (“0: yumruk / 5: açık el”) eğitir; 2 dakikada çalışan model. Dört adım: sınıf aç, örnek topla, eğit, dene. Veri etiketleme: Sınıf adı etikettir; kutuya atılan her fotoğraf etiketli örnektir.…"
  - sure: "8–30"
    ad: "Parmak Sayacı"
    amac: "6 sınıf (6 kutu): 0, 1, 2, 3, 4, 5. Her kutuya en az 30, mümkünse 100 fotoğraf; eli çevir (avuç içi/el sırtı), yaklaştır, uzaklaştır; aynı sayıyı farklı parmaklarla göster. Eğit ve dene. Sayı mı, sınıf mı? Model 0–5…"
  - sure: "30–42"
    ad: "Modeli kır: dört deney"
    amac: "(a) Az örnek: “4” sınıfında 20 fotoğraf bırak. (b) Başka el: Diğer elini ya da yanındakinin elini göster. (c) Boş ekran: Eli çek; model yine bir sayı söyler → “Boş” sınıfı ekle, yeniden eğit. (d) İki elle 6 göster."
  - sure: "42–50"
    ad: "Hata analizi"
    amac: "Model neden yanıldı? Eksik örnek (4 ↔ 5), dar veri (tek el, tek açı), öğretilmeyen durum (boş ekran, 6). Model veriyi yansıtır, gerçeği değil."
kapanis:
  - "Bugünkü ürününüz: Her kursiyerin kendi eğittiği Parmak Sayacı modeli (Drive’a kaydedilmiş) ve “deney notları”: sınıf başına örnek sayısı, doğru/yanlış, karışan sayılar."
  - "Veri etiketlemeyi (görüntü + sınıf adı) açıklar; modelin etiketli örneklerden nasıl öğrendiğini ve yanlış etiketin etkisini yorumlar."
  - "Teachable Machine’de sınıf tanımlar ve web kamerasıyla örnek veri toplar."
otomatik_kilavuz:
  kapak:
    - "SÖYLE: Teachable Machine’de kod yazmadan, web kamerasıyla bir “Parmak Sayacı” eğitilir: Model, kameraya gösterilen elde kaç parmak açık olduğunu (0–5) tahmin eder. Dört adım: sınıf aç, örnek topla, eğit, dene. Veri etiketleme mantığı işlenir: Sınıf adı (0, 1, 2…)…"
---
# Dört adımda model

YAP: Teachable Machine’de canlı olarak 2 sınıflı model eğitin.
NOT: 📌 Basit benzetmeler: *Sınıf* = kutu etiketi (0, 1, 2…); *örnek* = kutuya atılan fotoğraf. *Dengesiz veri* = modele 100 tane “5”, 20 tane “4” fotoğrafı göstermek: kararsız kaldığı her ele “5” der. *Boş sınıfı* = “burada el yok” cevabını da öğretmek. · 📌 Sayı mı, sınıf mı? Model parmak saymaz; “0”, “1”… adlı kutulardan birini seçer. Bu yüzden öğretilmeyen 6’yı ya da 2,5’i söyleyemez. Sürekli bir sayıyı tahmin etmek (sıcaklık, ev fiyatı) regresyondur; Problem Türleri dersine bağlayın. · 📌 Komşu sayılar el şekli olarak da birbirine benzer; en çok 3 ↔ 4 ve 4 ↔ 5 karışır. Bu sınıflara daha çok ve çeşitli örnek ekleyin. · 📌 Eğitim ayarlarını (Advanced) değiştirmeye gerek yoktur; varsayılanlar yeterlidir. Eğitim tamamen tarayıcıda yapılır; görüntüler kaydedilmedikçe sunucuya gitmez. · 📌 “Boş” sınıfı önemlidir: yoksa model kamerada el yokken bile bir sayı “uydurur”. · 📌 Kameraya yalnız el girsin, yüz girmesin (kişisel veri). Eli düz kartonun önünde tutun. Save project to Drive örnek fotoğrafları da kaydeder; dışa aktarılan model dosyaları ise fotoğraf içermez. · 📌 Dengesiz veri deneyinde model çoğunluk sınıfına kayar; tek elle eğitilen modelin başka elde yanılması da aynı nedendendir. Bu, gerçek hayattaki veri önyargısının en somut gösterimidir: Veri, modeli kullanacak herkesi temsil etmelidir. · 📌 Kamera yoksa B planı: her sınıf için 30–50 fotoğrafı telefonla çekip Upload ile yükleyin. · 📌 Teachable Machine nasıl çalışır? Görüntü modeli sıfırdan eğitilmez: Görüntüleri tanımayı önceden öğrenmiş bir ağın (MobileNet) üzerine, sizin etiketli örneklerinizle küçük bir sınıflandırıcı eğitilir (transfer öğrenme). Bu yüzden sınıf başına birkaç düzine örnekle ve tarayıcıda kısa sürede eğitilir. Model etiketin doğru olduğunu varsayar; yanlış kutuya atılan fotoğraf modele yanlışı öğretir. · 📌 Eğitim yavaşsa: görüntü sayısını sınıf başına 60’a düşürün; eski bilgisayarlarda tarayıcıda başka sekme açık olmasın.

## “4” kutusuna 20 tane üç parmaklı fotoğraf da atılırsa sizce model ne yapar?

```etkinlik
tur: yoklama
soru: "“4” kutusuna 20 tane üç parmaklı fotoğraf da atılırsa sizce model ne yapar?"
etiket: VAKA
secenekler:
  - "Yanlış etiketleri fark edip atlar"
  - "Bazı 3’lere “4” demeye başlar"
  - "Eğitim hata verip durur"
  - "Hiç etkilenmez"
dogru: 2
```

SÖYLE: Bakın, iki kutu açıyorum: “0”, yani yumruk, ve “5”, yani açık el. Her kutuya kamerayla örnek fotoğraf atıyorum, “Eğit” diyorum. İki dakikada çalışan bir model.
SÖYLE: Dört adım: sınıf aç, örnek topla, eğit, dene. Hiç kural yazmadım; yalnızca örnek gösterdim.

## Dört adımda model
ETİKET: TEACHABLE MACHINE
- **1. Sınıf aç**: Her sayı bir kutu (0, 1, 2 … 5).
- **2. Örnek topla**: Kamerayla her kutuya el fotoğrafı.
- **3. Eğit**: Train Model.
- **4. Dene**: Parmaklarınızla bir sayı gösterin, tahmini görün.
> **ADRES** teachablemachine.withgoogle.com · kod yok, kurulum yok.
GÖRSEL: gorsel/tm-uc-adim.svg | Kod yazmadan model: dört adım
SÖYLE: Kutunun adı bir etiket. Kutuya attığım her fotoğraf o etiketi alıyor; buna veri etiketleme diyoruz.
SÖYLE: Model, etiketli örneklerden hangi görüntünün hangi etikete ait olduğunu çıkarıyor. Yeni bir görüntüde her etiketin olasılığını veriyor; en yüksek olan cevap oluyor.

## Model etiketli örnekten öğrenir
ETİKET: VERİ ETİKETLEME
- **Etiket**: Sınıfın adı (0, 1, 2, 3, 4, 5).
- **Etiketli örnek**: Kutuya attığınız her fotoğraf o etiketi alır.
- **Eğit**: Model, hangi görüntünün hangi etikete ait olduğunu örneklerden çıkarır.
- **Tahmin**: Yeni görüntüde her sayının olasılığını verir; en yükseği cevaptır.
> **DİKKAT** 3 parmaklı fotoğraf “4” kutusuna atılırsa model yanlışı da öğrenir.
GÖRSEL: gorsel/tm-etiketleme.svg | Etiketle, eğit, tahmin et
SÖYLE: Model etiketin doğru olduğunu varsayar: Üç parmaklı fotoğraf “4” kutusuna atılırsa model yanlışı öğrenir.

# Parmak Sayacı

YAP: Herkes A3 kartonu kameranın karşısına koysun; herkes kendi modelini eğitecek.

## 0–5 ile eğitilen Parmak Sayacı’na iki elle 6 gösterirsek sizce ne der?

```etkinlik
tur: yoklama
soru: "0–5 ile eğitilen Parmak Sayacı’na iki elle 6 gösterirsek sizce ne der?"
etiket: VAKA
secenekler:
  - "6"
  - "0–5 etiketlerinden birini"
  - "Hiçbir şey demez"
  - "Hata verir"
dogru: 2
```

SÖYLE: Göreviniz bir “Parmak Sayacı” eğitmek: Model, elde kaç parmak açık olduğunu tahmin edecek. Altı kutu: 0, 1, 2, 3, 4 ve 5.

## Sayı tahmin ediyor, ama sınıflandırma
ETİKET: SAYI MI, SINIF MI?

|  | Parmak Sayacı | Regresyon |
|---|---|---|
| Soru | Kaç parmak açık? | Yarın hava kaç derece? |
| Cevap | 0, 1, 2, 3, 4, 5’ten biri | Sürekli bir sayı (ör. 23,7) |
| Öğretilmeyen değer | 6’yı söyleyemez | Ara değer üretebilir |

> **KURAL** Cevap bir etiket listesinden seçiliyorsa sınıflandırmadır.
YAP: Tahtadaki maddeleri kısaca açıklayın; her birine branştan bir örnek isteyin.

## Zayıf set, iyi set
ETİKET: İYİ VERİ

| Zayıf set | İyi set |
|---|---|
| Hep aynı el, aynı açı | İki el; avuç içi ve el sırtı |
| Hep aynı uzaklık ve ışık | Farklı uzaklık ve ışık |
| Bir kutuda 100, ötekinde 20 fotoğraf | Her kutuda benzer sayıda fotoğraf |

> **KURAL** Kameraya yalnız el girsin, yüz girmesin; eli düz kartonun önünde gösterin.
GÖRSEL: gorsel/iyi-veri.svg | Altı kutu, çeşitli fotoğraflar
SÖYLE: Her kutuya en az 30 fotoğraf; düğmeyi basılı tutunca hızla çoğalır, 100 iyi olur. Eli çevirin, avuç içi ve el sırtını gösterin, yaklaştırın, uzaklaştırın. Aynı sayıyı farklı parmaklarla da gösterin.

## Bu derste kullanacaklarımız
ETİKET: ARAÇLAR VE KAYNAKLAR
- [Teachable Machine](https://teachablemachine.withgoogle.com): Görüntü, ses ve poz sınıflandırma modelini kodsuz eğitir. Eğitim tarayıcıda yapılır. Dışa aktarım:…
- [ChatGPT](https://chatgpt.com): OpenAI’nin sohbet botu. Metin, tablo, görsel üretimi, dosya analizi. Ayarlar → Veri kontrolleri’nden…
YAP: Herkesin araçlara girdiğini ve bağlantıları açtığını kontrol edin.

## Uygulama: yapacaklarımız (1/2)
ETİKET: BİREYSEL UYGULAMA
1. [teachablemachine.withgoogle.com](https://teachablemachine.withgoogle.com/train) → **Get Started** → **Image Project** → **Standard image model**.
2. “Class 1” adını **0** yapın (yumruk) → **Webcam** → kamera izni verin → elinizi kartonun önünde tutup **Hold to Record** düğmesini basılı tutun; eli çevirip yaklaştırıp uzaklaştırarak en az 30 (mümkünse 100) görüntü toplayın.
3. “Class 2” → **1**; **Add a class** ile **2**, **3**, **4** ve **5** sınıflarını ekleyip aynı şekilde veri toplayın. Aynı sayıyı farklı parmaklarla da gösterin (2 = işaret + orta ya da başparmak + işaret).
4. **Train Model**’e basın. Eğitim tarayıcıda yapılır: **sekmeyi değiştirmeyin**.
5. **Preview** bölümünde 0’dan 5’e parmak gösterin. Çubuklardaki yüzdeler, modelin her sayıdan “ne kadar emin” olduğunu gösterir.
> **Ürün** Her kursiyerin kendi eğittiği Parmak Sayacı modeli (Drive’a kaydedilmiş) ve “deney notları”: sınıf başına örnek sayısı, doğru/yanlış, karışan sayılar.
SÖYLE: Dikkat: Bu model sayı tahmin ediyor ama yaptığı iş sınıflandırma. Her sayı bir etiket; model bu altı etiketten birini seçiyor. Öğretmediğimiz 6’yı söyleyemez. Yarın havanın kaç derece olacağını tahmin etmek ise regresyon olurdu; orada cevap sürekli bir sayıdır.

## Uygulama: yapacaklarımız (2/2)
ETİKET: BİREYSEL UYGULAMA
1. **Deney (a):** “4” sınıfındaki örneklerin çoğunu silin (yaklaşık 20 kalsın) ve yeniden eğitin. Model 4’ü hâlâ tanıyor mu, hangi sayıyla karıştırıyor?
2. **Deney (b):** Eğitimde kullanmadığınız diğer elinizi ya da yanınızdakinin elini gösterin. Tahmin bozuluyorsa veri yalnız bir eli temsil ediyordur.
3. **Deney (c):** Elinizi kameradan çekin. Model yine bir sayı söylüyor mu? **Add a class** → **Boş** (yalnızca karton) sınıfını ekleyip yeniden eğitin.
4. **Deney (d):** İki elle 6 gösterin. Model 6 diyemez; yalnızca öğrettiğiniz etiketlerden birini seçer. Sayı tahmini gibi görünse de bu bir sınıflandırmadır.
5. Projeyi kaydedin: menü (☰) → **Save project to Drive** veya **Download project as file**. Teachable Machine’in ikinci dersinde (test ve dışa aktarım) kullanılacak.
YAP: Adımları birlikte okuyun; sonra sınıfta dolaşarak destek verin.

## İstem: Karışan sınıflar için öneri
ARAÇ: ChatGPT / Gemini

```istem
Teachable Machine’de elde kaç parmak açık olduğunu tahmin eden "0, 1, 2, 3, 4, 5, Boş" sınıflı bir görüntü modeli eğittim. 4 ve 5 sık karışıyor. Veri toplama açısından olası 5 nedeni ve her biri için uygulanabilir bir çözüm öner. Kısa ve maddeli yaz.
```

SÖYLE: Kameraya yalnızca eliniz girsin, yüzünüz girmesin. Eğitirken tarayıcı sekmesini değiştirmeyin.

## İstem: Sınıflandırma mı, regresyon mu?
ARAÇ: ChatGPT / Gemini

```istem
Teachable Machine’de elde kaç parmak açık olduğunu (0–5) tahmin eden bir model eğittim. Bu model sayı tahmin ettiği hâlde neden regresyon değil sınıflandırmadır? İki cümleyle açıkla; regresyon olan bir sayı tahmini örneği ver.
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Beklenen: Model 0–5 adlı etiketlerden birini seçer, ara değer ya da öğretilmeyen 6 üretemez. Regresyon örneği: geçmiş ölçümlerden yarınki sıcaklığı tahmin etmek.

## İstem: Öğrenci etkinliğine dönüştür
ARAÇ: ChatGPT / Gemini

```istem
[Ortaokul] öğrencileriyle Teachable Machine kullanarak 40 dakikalık bir "[Parmak Sayacı]" etkinliği planla. Model elde kaç parmak açık olduğunu (0–5) tahmin etsin. Öğrenci yüzünün kameraya girmemesi için önlem, veri çeşitliliği deneyi (başka el, boş ekran) ve "model neden yanıldı?" tartışma soruları içersin.
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

# Modeli kır: dört deney

SÖYLE: İkinci deney: Diğer elinizi ya da yanınızdakinin elini gösterin. Tahmin bozuluyorsa veri yalnız bir eli temsil ediyordur.

## Bir sınıfın örneklerini 20’ye düşürüp modeli yeniden eğitirsek sizce ne olur?

```etkinlik
tur: yoklama
soru: "Bir sınıfın örneklerini 20’ye düşürüp modeli yeniden eğitirsek sizce ne olur?"
etiket: VAKA
secenekler:
  - "Hiç değişmez"
  - "Çoğunluk sınıflarına kayar"
  - "Daha iyi olur"
  - "Eğitilemez"
  - "Yalnız o sınıfı tanır"
dogru: 2
```

SÖYLE: Şimdi modelinizi kandırmayı deneyin; dört deney.
SOR: Birinci deney: “4” kutusunda 20 fotoğraf bırakın, gerisini silin, yeniden eğitin. 4 gösterince model ne diyor?

## Modelinizi kandırmayı deneyin
ETİKET: MODELİ KIR

| Deney | Ne yapıyoruz? | Ne görüyoruz? |
|---|---|---|
| Az örnek | “4”te 20 fotoğraf bırak | 4’ü 3 ya da 5 ile karıştırır |
| Başka el | Diğer eli ya da yanındakinin elini göster | Tek elle eğitilen model yanılır |
| Boş ekran | Eli kameradan çek | Yine bir sayı uydurur → “Boş” sınıfı ekle |
| İki el | İki elle 6 göster | 6 diyemez; yalnız öğrettiği etiketleri bilir |

> **AMAÇ** Modelin nerede yanıldığını bulmak, iyileştirmenin ilk adımıdır.
GÖRSEL: gorsel/tm-deneyler.svg | Modeli kır: dört deney
SÖYLE: Üçüncü deney: Elinizi kameradan çekin. Model yine bir sayı söylüyor mu? Söylüyorsa “Boş” adlı yedinci bir kutu açın, yalnız kartonu gösterip yeniden eğitin.
SÖYLE: Dördüncü deney: İki elle 6 gösterin. Model 6 diyemez; yalnız öğrettiğimiz etiketleri bilir.
SÖYLE: Modelin nerede yanıldığını bulmak, iyileştirmenin ilk adımıdır.

# Hata analizi

SÖYLE: 4. bölüme geçiyoruz: Hata analizi.

## Modeliniz en çok hangi sayıyı hangisiyle karıştırdı, neden?

```etkinlik
tur: pano
soru: "Modeliniz en çok hangi sayıyı hangisiyle karıştırdı, neden?"
```

SOR: Modeliniz en çok hangi sayıyı hangisiyle karıştırdı? Neden?
YAP: 2–3 cevap alın.

## Model neden yanıldı?
ETİKET: HATA ANALİZİ
- **Eksik örnek**: “4”te az fotoğraf varsa 4’ü 3 ya da 5 sanır.
- **Dar veri**: Hep aynı elle çekildiyse başka elde yanılır.
- **Dengesiz veri**: 100 tane “5”, 20 tane “4” görürse kararsız kaldığında “5” der.
- **Öğretilmeyen durum**: Boş ekran ve 6 için etiket yoksa yine de bir sayı seçer.
> **AYNA** Model veriyi yansıtır, gerçeği değil.
GÖRSEL: gorsel/veri-onyargisi.svg | Az örnek = önyargı
SÖYLE: Dört neden var. Eksik örnek: “4”te az fotoğraf varsa 4’ü 3 ya da 5 sanır. Dar veri: Hep aynı elle çekildiyse başka elde yanılır. Dengesiz veri: 100 tane “5”, 20 tane “4” görürse kararsız kaldığında “5” der. Öğretilmeyen durum: Boş ekran için etiket yoksa yine de bir sayı seçer.
SÖYLE: Model veriyi yansıtır, gerçeği değil. Gerçek hayatta buna veri önyargısı diyoruz.

## Bu dersi ne kadar anladınız?

```etkinlik
tur: olcek
soru: "Bu dersi ne kadar anladınız?"
alt: "Hiç"
ust: "Tamamen"
```

SÖYLE: Projenizi Drive’a kaydedin; Teachable Machine’in ikinci dersinde modele sınav yapıp kendi sayfanıza ekleyeceğiz.

## Kendinizi yoklayın
ETİKET: DERS SONU SORULARI
- İki elle 6 gösterildiğinde model neden “6” diyemez?
- Veri etiketleme nedir; yanlış etiket modeli nasıl etkiler?
- “Boş” sınıfı neden eklenir?
- Model sizin elinizde doğru, yanınızdakinin elinde yanlış tahmin ediyorsa ne anlarsınız?
- Dengesiz veri modele nasıl yansır?
SOR: İki elle 6 gösterildiğinde model neden “6” diyemez?
CEVAP: Model yalnızca öğretilen etiketlerden (0–5) birini seçer; bu bir sınıflandırmadır. 6 için ayrı bir sınıf ve örnek gerekir.
SOR: Veri etiketleme nedir; yanlış etiket modeli nasıl etkiler?
CEVAP: Her örneğe doğru sınıf adını vermektir (görüntü + etiket). Model etiketin doğru olduğunu varsayar; “4” kutusuna atılan 3 parmaklı fotoğraflar modele 3’ü 4 sanmayı öğretir.
SOR: “Boş” sınıfı neden eklenir?
CEVAP: Kamerada el yokken modelin bir sayı “uydurmaması” için; “burada el yok” cevabını da öğretiriz.
SOR: Model sizin elinizde doğru, yanınızdakinin elinde yanlış tahmin ediyorsa ne anlarsınız?
CEVAP: Veri yalnız bir eli temsil ediyor; farklı ellerden, açılardan ve uzaklıklardan örnek ekleyip yeniden eğitmek gerekir.
SOR: Dengesiz veri modele nasıl yansır?
CEVAP: Model çok örneği olan sınıfa kayar, az örnekli sınıfı zayıf tanır: 100 tane “5”, 20 tane “4” fotoğrafıyla eğitilen model kararsız kaldığı ele “5” der.
