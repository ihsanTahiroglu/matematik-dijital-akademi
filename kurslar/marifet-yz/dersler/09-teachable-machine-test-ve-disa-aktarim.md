---
id: 09-teachable-machine-test-ve-disa-aktarim
modul: "M4 · Makine Öğrenmesi, Veri Analitiği ve Uygulamaları"
baslik: "Teachable Machine: test ve dışa aktarım"
alt_baslik: "Teachable Machine ile Sınıflandırma Modelinin Test Edilmesi ve Dışa Aktarımı"
sure: 50
# Kaynak: MARİFET eğitmen sitesi, ders "g2s5". scripts/marifet-aktar.mjs ile üretildi; sonra elle düzenlenebilir.
urun: "İki turluk test tablosu (iyileştirme öncesi/sonrası doğruluk) ve kursiyerin GitHub Pages’teki ders sayfasında çalışan, gösterilen parmak sayısını yazan kendi modeli."
kazanimlar:
  - "Modeli eğitimde kullanılmayan örneklerle test eder; doğruluğu hesaplar ve en çok karışan sınıfları bulur."
  - "Test sonuçlarına göre veriyi iyileştirip modeli yeniden eğitir."
  - "Modeli dışa aktarır; bir YZ ajanıyla kendi web sayfasına ekleyip yayımlar ve çalıştırır."
  - "Görüntü sınıflandırma modelinin sınıftaki doğru ve yanlış kullanımlarını ayırt eder."
akis:
  - sure: "0–12"
    ad: "Modele sınav"
    amac: "Modelin hiç görmediği 20 el hareketi (her sayıdan 3–4; başka el, farklı açı ve ışık); tabloya “Gösterilen sayı / Model ne dedi?” yazılır → doğruluk = doğru ÷ 20. Yanlışlar sayılır: Hangi sayı hangisiyle karıştı?"
  - sure: "12–20"
    ad: "Eksiği tamamla, tekrar sına"
    amac: "En çok karışan sayıya farklı el, açı ve uzaklıkta yeni örnekler; sınıf sayılarını yaklaştır; yeniden eğit, aynı 20 hareketle tekrar sına."
  - sure: "20–42"
    ad: "Modeli kendi sayfana ekle ve yayımla"
    amac: "Export Model → Tensorflow.js → Download my model → zip’i aç (model.json, metadata.json, weights.bin) → ml-sayfam/model klasörüne koy → Antigravity’de “Modelimi sayfaya ekle” (tahmin büyük rakamla) → GitHub’a index.html…"
  - sure: "42–50"
    ad: "Doğru kullanım ve sınıfta"
    amac: "Hangi model sınıfa girer? Parmakla sayma, nesne ve yaprak türü evet; öğrenci yüzü, başarısı ve davranışı hayır. Öğrenciyle: Modeli öğrenci kurar, yanılan model tartışılır."
dosyalar:
  - ad: "Örnek ML ders sayfası (GitHub Pages için)"
    yol: "dosyalar/ml-sayfam/index.html"
    aciklama: "Antigravity ile üretilebilecek “Makine Nasıl Öğrenir?” sayfasının örneği: problem türleri, mini test ve Teachable…"
  - ad: "Teachable Machine Model Test Sayfası"
    yol: "araclar/tm-test.html"
    aciklama: "Teachable Machine’den “Upload my model” ile aldığınız paylaşılabilir bağlantıyı yapıştırın; web kamerasıyla canlı…"
  - ad: "Yazdırılabilir Kartlar ve Kanvaslar"
    yol: "araclar/kartlar.html"
    aciklama: "ML senaryo kartları, ajan senaryo kartları, STEM vaka kartları, etik vaka kartları, ML Problem Kanvası, Ajan Tasarım…"
kapanis:
  - "Bugünkü ürününüz: İki turluk test tablosu (iyileştirme öncesi/sonrası doğruluk) ve kursiyerin GitHub Pages’teki ders sayfasında çalışan, gösterilen parmak sayısını yazan kendi…"
  - "Modeli eğitimde kullanılmayan örneklerle test eder; doğruluğu hesaplar ve en çok karışan sınıfları bulur."
  - "Test sonuçlarına göre veriyi iyileştirip modeli yeniden eğitir."
otomatik_kilavuz:
  kapak:
    - "SÖYLE: Eğitilen Parmak Sayacı’na sınav yapılır: Modelin hiç görmediği 20 el hareketi (başka el, açı, ışık) gösterilir, doğrular sayılır (ör. 17/20 = %85) ve yanlışlar sayılarak en çok karışan sayılar bulunur. Karışan sınıflara yeni örnek eklenip model yeniden…"
---
# Modele sınav

SÖYLE: İlk bölümle başlıyoruz: Modele sınav.
NOT: 📌 Basit anlatım: *Test* = modele sınav; sorular, eğitimde görmediği el hareketleridir. *Doğruluk* = doğru sayısı ÷ soru sayısı (17/20 = %85). *Yanlışları saymak* = gösterilen dört “4”ün 2’sine “5” dediyse tabloya “4 → 5: 2” yazılır. *İyileştirme* = öğrencinin eksik konusunu tekrar çalışması gibi, karışan sınıfa yeni örnek eklemek. *Dışa aktarım* = modeli Teachable Machine’den alıp başka bir sayfada ya da cihazda kullanmak; bir belgeyi bağlantıyla paylaşmak gibi. · 📌 Program bu konuda tek bir örnek sınıflandırma modelinin eğitimi ve dışa aktarımını ister; bu yüzden iki ders aynı model üzerinde ilerler (ilk ders veri etiketleme ve eğitim, ikinci ders test-iyileştirme-dışa aktarım). · 📌 Bu derste yalnız Tensorflow.js sekmesi kullanılır: Upload bağlantı verir, Download dosyaları indirir. Download ile model dosyaları sizde kalır ve kendi sayfanızla birlikte yayımlanır. · 📌 Neden önce yayın, sonra deneme? Tarayıcılar kamerayı yalnız güvenli (https://) sayfalarda açar ve model dosyaları file:// ile çift tıklanarak açılan sayfadan yüklenemez. Bu yüzden deneme GitHub Pages adresinde yapılır. Bilgisayardaki yerel deneme hata verirse bu normaldir. · 📌 İndirilen model küçüktür (weights.bin genellikle birkaç MB); GitHub’ın web yüklemesi için uygundur. Klasör adı tam olarak model olmalı ve üç dosya doğrudan içinde durmalıdır. Model dosyaları eğitim fotoğraflarını içermez. · 📌 Model Test Sayfası (B planı) yalnızca görüntü modelleriyle çalışır. Upload ile model Google sunucusunda barındırılır; bağlantıya sahip herkes kullanabilir. · 📌 Eğitim ekranında görülen başarı, gerçek ortamdakinden yüksek olabilir; bu yüzden “hiç görmediği el hareketleriyle sınav” adımı önemlidir. · 📌 Ders fikri: Sayfaya “2 + 3 = ?” gibi bir soru ekletin; öğrenci cevabı parmaklarıyla gösterir, tahmin doğruysa sayfa “Doğru!” yazar. Bunu Antigravity’ye ikinci bir istemle yaptırabilirsiniz. · 📌 Doğru kullanım: Parmakla sayma, nesne, yaprak ya da atık türünü ayıran model sınıfa girer. Öğrencinin başarısını ya da davranışını tahmin eden, öğrenci yüzüyle eğitilen model girmez. Tereddütte kurumunuza danışın.

## Modele sınav yapalım
ETİKET: TEST
- Modelin **hiç görmediği** 20 el hareketi gösterin: başka el, açı, ışık.
- Her denemede yazın: **Gösterilen sayı** · **Model ne dedi?**
- **Doğruluk** = doğru ÷ 20. Örnek: 17 doğru → %85.
> **SORU** Doğruluk neyi gizler? Kaç doğru değil; hangileri yanlış?
GÖRSEL: gorsel/model-sinavi.svg | Modele sınav
SÖYLE: Teachable Machine’in ilk dersinde Parmak Sayacı’nı eğittiniz; şimdi ona sınav yapacağız. Projenizi Drive’dan açın.
SÖYLE: Sınavın kuralı: Sorular, modelin hiç görmediği el hareketleri olacak: başka el, farklı açı, farklı ışık. Her sayıdan üç-dört tane, toplam yirmi deneme yapın; tabloya “Gösterilen sayı” ve “Model ne dedi?” yazın.
SÖYLE: Doğruluk basit: doğru sayısı bölü yirmi. On yedi doğru varsa yüzde seksen beş.

## Yanlışları sayalım
ETİKET: HANGİLERİ YANLIŞ?

| Gösterilen | Model dedi | Kaç kez? |
|---|---|---|
| 4 | 5 | 2 |
| 2 | 3 | 1 |

> **SONUÇ** Model en çok 4’ü 5 ile karıştırdı. İyileştirmeye buradan başlarız.
SÖYLE: Ama doğruluk tek başına yetmez: Kaç doğru değil, hangileri yanlış? Yanlışları sayalım.
SÖYLE: Bu örnekte model iki kez 4’e “5”, bir kez 2’ye “3” demiş. En çok 4’ü 5 ile karıştırmış; iyileştirmeye buradan başlıyoruz.

# Eksiği tamamla, tekrar sına

SÖYLE: 2. bölüme geçiyoruz: Eksiği tamamla, tekrar sına.

## Eksiği tamamla, tekrar sına
ETİKET: İYİLEŞTİRME
- Karışan sayılara **yeni ve çeşitli** fotoğraf ekleyin: başka el, açı, uzaklık.
- Kutulardaki fotoğraf sayılarını birbirine yaklaştırın.
- Yeniden eğitin; **aynı 20 hareketle** tekrar sınayın.
> **BENZETME** Öğrencinin eksik konusunu tekrar çalışması gibi.
GÖRSEL: gorsel/iyilestirme-dongusu.svg | Eksiği tamamla, tekrar sına
SÖYLE: Modeliniz en çok hangi iki sayıyı karıştırdı? O kutulara yeni fotoğraflar ekleyin: başka el, farklı açı ve uzaklık. Kutulardaki fotoğraf sayılarını birbirine yaklaştırın.
SÖYLE: Yeniden eğitin ve aynı yirmi hareketle tekrar sınayın. Not yükseldi mi? Makine öğrenmesinde iyileştirmenin yolu çoğu zaman daha iyi veridir; tıpkı öğrencinin eksik konusunu tekrar çalışması gibi.

# Modeli kendi sayfana ekle ve yayımla

SÖYLE: 3. bölüme geçiyoruz: Modeli kendi sayfana ekle ve yayımla.

## Modeli eklediğiniz sayfayı sizce neden bilgisayardaki dosyadan değil GitHub Pages…

```etkinlik
tur: yoklama
soru: "Modeli eklediğiniz sayfayı sizce neden bilgisayardaki dosyadan değil GitHub Pages adresinden denemeliyiz?"
etiket: VAKA
secenekler:
  - "Daha hızlı olduğu için"
  - "Kamera yalnız https:// sayfalarda açılır"
  - "Teachable Machine ister"
  - "Bilgisayarda çalışmaz"
  - "Zorunlu değildir"
dogru: 2
```

SÖYLE: Modeli eğitmek yetmez, başka yerde de kullanabilmeliyiz. Buna dışa aktarım diyoruz. Şimdi modelinizi problem türleri dersinde yayımladığınız kendi sayfanıza taşıyacağız.

## Modeli dışarı taşımanın iki yolu
ETİKET: DIŞA AKTARIM

| Yol | Ne olur? | Ne zaman? |
|---|---|---|
| Upload (bağlantı al) | Model bir bağlantıyla açılır | En kolayı; Model Test Sayfası’nda deneyin |
| Download (indir) | Üç dosya bilgisayarınıza iner | Kendi sayfanıza eklemek için |

> **BU DERSTE** Modeli indirip problem türleri dersinde yayımladığınız sayfaya ekliyoruz.
SÖYLE: “Export Model”e tıklayın, TensorFlow.js sekmesinde “Download” seçeneğini işaretleyip “Download my model” deyin. İnen zip’in içinde üç dosya var: model.json, metadata.json ve weights.bin.

## Modeliniz kendi sayfanızda
ETİKET: MODELİ SAYFAYA EKLE
- Zip’i açın; üç dosyayı `ml-sayfam/model` klasörüne koyun.
- Antigravity → “**Modelimi sayfaya ekle**” → planı onaylayın.
- GitHub’a yükleyin; telefonda açıp kameraya bir sayı gösterin. Sayfa tahmini büyük rakamla yazar.
> **NEDEN YAYINDAN SONRA?** Kamera yalnız https:// adresli sayfalarda açılır.
GÖRSEL: gorsel/tm-sayfaya.svg | İndir → klasöre koy → ajanla ekle → yayımla
SÖYLE: Masaüstündeki ml-sayfam klasörünüzde “model” adlı bir klasör açın ve bu üç dosyayı içine koyun.

## Bu derste kullanacaklarımız
ETİKET: ARAÇLAR VE KAYNAKLAR
- [Teachable Machine](https://teachablemachine.withgoogle.com): Görüntü, ses ve poz sınıflandırma modelini kodsuz eğitir. Eğitim tarayıcıda yapılır. Dışa aktarım:…
- [Google Antigravity](https://antigravity.google): Google’ın ajan öncelikli geliştirme platformu; 2.0 sürümü (Mayıs 2026) Windows, macOS ve Linux için masaüstü…
- [GitHub + GitHub Pages](https://github.com): Dosyaları sürüm geçmişiyle saklayan “depo” (repository) hizmeti. GitHub Pages depodaki index.html’yi…
YAP: “Modelimi sayfaya ekle” istemini yansıtın.

## Uygulama: yapacaklarımız (1/3)
ETİKET: BİREYSEL UYGULAMA
1. Drive’a kaydettiğiniz Teachable Machine projesini açın (☰ → **Open project from Drive**) ve modeli yeniden eğitin.
2. **Modele sınav yapın:** Eğitimde kullanmadığınız 20 el hareketi gösterin (her sayıdan 3–4; başka el, farklı açı ve ışık). Test tablosuna her deneme için “gösterilen sayı” ve “model ne dedi?” yazın.
3. **Doğruluğu hesaplayın:** doğru tahmin sayısı ÷ 20. Örnek: 17 doğru → 17 ÷ 20 = %85.
4. **Yanlışları sayın:** Test tablosundaki yanlış tahminleri “Gösterilen → Model dedi” biçiminde yazın (ör. 4 → 5: 2). En çok karışan sayı çiftini bulun.
> **Ürün** İki turluk test tablosu (iyileştirme öncesi/sonrası doğruluk) ve kursiyerin GitHub Pages’teki ders sayfasında çalışan, gösterilen parmak sayısını yazan kendi modeli.
YAP: Adımları birlikte okuyun; sonra sınıfta dolaşarak destek verin.

## Uygulama: yapacaklarımız (2/3)
ETİKET: BİREYSEL UYGULAMA
1. Karışan sayılar için farklı el, açı ve uzaklıkta yeni örnekler ekleyin; sınıflardaki örnek sayılarını birbirine yaklaştırın; yeniden eğitip **aynı 20 testi** tekrarlayın. Doğruluk değişti mi?
2. **Export Model** → **Tensorflow.js** sekmesi → **Download** → **Download my model**. İnen zip’i açın: `model.json`, `metadata.json`, `weights.bin`.
3. Masaüstündeki `ml-sayfam` klasöründe `model` adlı bir klasör açın ve bu üç dosyayı içine koyun.
4. Antigravity’de `ml-sayfam` klasörünü açın → “**Modelimi sayfaya ekle**” istemini yapıştırın → planı okuyup onaylayın. Ajan yalnız “Modelim” bölümünü değiştirmeli.
SÖYLE: Antigravity’de ml-sayfam klasörünü açıp istemi yapıştırın. Plan yalnız “Modelim” bölümünü değiştirmeli; uygunsa onaylayın.

## Uygulama: yapacaklarımız (3/3)
ETİKET: BİREYSEL UYGULAMA
1. GitHub’da `ml-sayfam` deposu → **Add file → Upload files** → yeni `index.html`’yi ve **model klasörünü** birlikte sürükleyin → **Commit changes**. 1–2 dakika bekleyin.
2. Sayfanızı telefonda açın (`https://kullaniciadi.github.io/ml-sayfam/`) → **Modeli yükle ve kamerayı aç** → kamera izni verin → parmaklarınızla bir sayı gösterin. Sayfa tahmini büyük rakamla yazar; modeliniz artık sizin sayfanızda çalışıyor.
3. **B planı:** Export Model → Tensorflow.js → **Upload my model** → bağlantıyı kopyalayın → [Model Test Sayfası](araclar/tm-test.html)’na yapıştırın → **Modeli yükle ve kamerayı başlat**.
4. Tartışın: Bu model sınıfta neyle eğitilir, neyle eğitilmez? El hareketi, nesne ve yaprak fotoğrafı evet; öğrenci yüzü, başarısı ve davranışı hayır.
SÖYLE: GitHub’da Add file, Upload files: yeni index.html ile model klasörünü birlikte sürükleyip Commit changes deyin.

## İstem: Test sonuçlarını yorumla
ARAÇ: ChatGPT / Gemini

```istem
Teachable Machine’de eğittiğim Parmak Sayacı modelinin 20 testlik sonuçları: 0 → 3/3, 1 → 3/3, 2 → 3/4, 3 → 3/3, 4 → 2/4, 5 → 3/3 doğru. Genel doğruluğu hesapla, en zayıf sınıfı belirt ve modeli iyileştirmek için veri toplama açısından 3 öneri ver.
```

SÖYLE: Bir iki dakika sonra sayfanızı telefonda açın ve kameraya parmaklarınızla bir sayı gösterin; sayfa tahmini büyük rakamla yazacak. Kamera yalnız https sayfalarda açılır; bu yüzden denemeyi yayından sonra yapıyoruz.
NOT: Doğru cevap: 17/20 = %85; en zayıf sınıf 4 (%50).

## İstem: Modelimi sayfaya ekle
ARAÇ: Antigravity – Agent Manager (Planning)

```istem
GÖREV: index.html’deki "Modelim" bölümüne Teachable Machine görüntü modelimi ekle. Model, elde kaç parmak açık olduğunu tahmin ediyor.

MODEL: Bu klasördeki model/ klasöründe (model.json, metadata.json, weights.bin). Sınıflar: [0, 1, 2, 3, 4, 5, Boş].

İSTENEN:
- TensorFlow.js ve @teachablemachine/image kütüphanelerini jsDelivr’den sürüm numarasıyla yükle.
- "Modeli yükle ve kamerayı aç" düğmesi: Model ./model/ klasöründen yüklensin, web kamerası açılsın.
- Her karede tahmin yap; en olası sınıfı büyük rakamla ("Gösterilen sayı: 3") ve yüzdesiyle, tüm sınıfları da yüzde çubuklarıyla göster. En olası sınıf "Boş" ise "Kameraya elinizi gösterin" yaz.
- Model veya kamera açılmazsa Türkçe, anlaşılır bir uyarı göster.
- Sayfanın geri kalanını değiştirme; telefonda düzgün görünsün.

ÖNCE: Planını göster ve onayımı bekle. Bittiğinde neyi değiştirdiğini maddeler hâlinde yaz.
```

SÖYLE: Takılan olursa B planı: Upload my model ile bağlantı alın ve Model Test Sayfası’na yapıştırın.
NOT: Örnek sonuç: Dosyalar → ml-sayfam/index.html (Modelim bölümü). Kamera ve model yükleme yalnız https:// adresinde çalışır; denemeyi yayından sonra yapın.

## İstem: Sınıfta tartışma soruları
ARAÇ: ChatGPT / Gemini

```istem
Teachable Machine ile elde kaç parmak açık olduğunu tahmin eden bir model eğittik. [Ortaokul] öğrencileriyle "Model neden yanıldı?" ve "Bu model nerede kullanılmamalı?" konularında 5 tartışma sorusu yaz. Sorulardan biri öğrenci yüzü ve kişisel veriyle model eğitilmemesi gerektiğini tartıştırsın. Kısa ve sade yaz.
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

# Doğru kullanım ve sınıfta

SÖYLE: 4. bölüme geçiyoruz: Doğru kullanım ve sınıfta.

## Sizce hangi model sınıfta kullanılabilir?

```etkinlik
tur: yoklama
soru: "Sizce hangi model sınıfta kullanılabilir?"
etiket: VAKA
secenekler:
  - "Öğrencinin başarısını tahmin eden model"
  - "Parmak sayısını tahmin eden model"
  - "Öğrenci yüzüyle eğitilen model"
  - "Öğrencinin davranışını tahmin eden model"
dogru: 2
```

SÖYLE: Hangi model sınıfa girer? Parmak sayısını tahmin eden, yaprak türünü tanıyan, el ve nesne görüntüleriyle eğitilen model girer.

## Hangi model sınıfa girer?
ETİKET: DOĞRU KULLANIM

| Doğru kullanım | Yanlış kullanım |
|---|---|
| Parmak sayısını tahmin eden model | Öğrencinin başarısını tahmin eden model |
| Yaprak türlerini tanıyan model | Öğrencinin davranışını tahmin eden model |
| El ve nesne görüntüleriyle eğitilen model | Öğrenci yüzüyle eğitilen model |

> **SINIR** Öğrenci verisiyle model eğitilmez; tereddütte kuruma danışın.
GÖRSEL: gorsel/dogru-yanlis-kullanim.svg | Doğru ve yanlış kullanım
SÖYLE: Öğrencinin başarısını ya da davranışını tahmin eden, öğrenci yüzüyle eğitilen model girmez. Öğrenci verisiyle model eğitilmez; tereddütte kurumunuza danışın.

## Teachable Machine öğrencilerle
ETİKET: SINIFTA
- Modeli **öğrenci kendisi kursun**: sınıfları seçsin, örnek toplasın.
- **Yanılan modeli tartışın**: “Neden yanıldı?”
- Matematikte: “2 + 3 = ?” sorusuna parmakla cevap, model kontrol eder.
- Kameraya yalnız el ya da nesne girsin; öğrenci yüzüyle model eğitmeyin.
> **SON SÖZ** Modeli veri yapar, veriyi öğretmen seçer.
SÖYLE: Teachable Machine’i öğrencilerle kullanırken modeli öğrenci kendisi kursun: sınıfları seçsin, örnek toplasın. Matematikte “iki artı üç kaç?” sorusuna parmakla cevap verip modelin kontrol etmesi güzel bir etkinlik olur. Model yanılınca “Neden yanıldı?” diye tartışın.

## Bu dersi ne kadar anladınız?

```etkinlik
tur: olcek
soru: "Bu dersi ne kadar anladınız?"
alt: "Hiç"
ust: "Tamamen"
```

SÖYLE: Akılda kalacak cümle: Modeli veri yapar, veriyi öğretmen seçer.

## Kendinizi yoklayın
ETİKET: DERS SONU SORULARI
- 20 testten 17’si doğruysa doğruluk kaçtır?
- Test tablosunda “4 → 5: 2” ne demektir?
- Modeli kendi sayfanıza eklemek için hangi yol seçilir?
- Modeli eklediğiniz sayfayı neden bilgisayarda çift tıklayarak değil, GitHub Pages adresinde denersiniz?
- Öğrenci yüzüyle model eğitilir mi?
SOR: 20 testten 17’si doğruysa doğruluk kaçtır?
CEVAP: %85 (17 ÷ 20).
SOR: Test tablosunda “4 → 5: 2” ne demektir?
CEVAP: Model gösterilen 4’ü iki kez 5 sandı; iyileştirmeye “4” sınıfına yeni ve çeşitli örnekler ekleyerek başlanır.
SOR: Modeli kendi sayfanıza eklemek için hangi yol seçilir?
CEVAP: Export Model → Tensorflow.js → Download. Üç dosya (model.json, metadata.json, weights.bin) sayfayla birlikte yayımlanır.
SOR: Modeli eklediğiniz sayfayı neden bilgisayarda çift tıklayarak değil, GitHub Pages adresinde denersiniz?
CEVAP: Kamera yalnız https:// sayfalarda açılır ve model dosyaları file:// ile açılan sayfadan yüklenemez.
SOR: Öğrenci yüzüyle model eğitilir mi?
CEVAP: Hayır. Yüz kişisel veridir; el hareketi ya da nesne kullanılır ve kameraya yüz girmez.
