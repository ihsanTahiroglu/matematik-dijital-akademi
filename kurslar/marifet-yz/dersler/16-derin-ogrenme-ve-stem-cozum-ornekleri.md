---
id: 16-derin-ogrenme-ve-stem-cozum-ornekleri
modul: "M5 · Derin Öğrenme, Yapay Sinir Ağları ve STEM"
baslik: "Derin öğrenme ve STEM çözüm örnekleri"
alt_baslik: "Derin Öğrenmenin Çalışma Mantığı ve Gerçek Hayat Problemlerine STEM Odaklı YZ Çözüm Örnekleri"
sure: 50
# Kaynak: MARİFET eğitmen sitesi, ders "g3s1". scripts/marifet-aktar.mjs ile üretildi; sonra elle düzenlenebilir.
urun: "Eğitilmiş rakam tanıma modelinin test doğruluğu ve branşa uygun bir STEM tahmin fikri (girdi → tahmin → eylem → insan kontrolü)."
kazanimlar:
  - "Hazır bir not defteriyle bir sinir ağını eğitir, test eder ve tahmin yaptırır."
  - "Tahmin grafiğindeki skorları yorumlar; yüksek skorun kesinlik olmadığını açıklar."
  - "Kendi eğitilen model ile hazır eğitilmiş model arasındaki farkı açıklar."
  - "STEM odaklı YZ çözüm fikirlerini girdi, tahmin, eylem ve insan rolü açısından inceler."
akis:
  - sure: "0–5"
    ad: "Quick, Draw!"
    amac: "Herkes birkaç çizim yapar: Model nasıl tanıyor, nerede yanılıyor? Bu sırada not defteri indirilir."
  - sure: "5–30"
    ad: "Rakam tanıyan model"
    amac: "Colab’da not defteri yüklenir; 1A–1D hücreleri sırayla çalıştırılır: veriyi yükle, ağı kur ve 3 tur eğit, test et, tahmin yap. Tahmin grafiği okunur; i değeri değiştirilir."
  - sure: "30–37"
    ad: "Kendi modelimiz, hazır model"
    amac: "İsteyen kendi yazdığı rakamı dener (1E). Kendi eğittiğimiz model ile hazır el tanıma modeli karşılaştırılır."
  - sure: "37–50"
    ad: "STEM fikirleri"
    amac: "Tarım, afet ve sağlık vakaları; branşlara göre STEM fikir bankası: girdi → tahmin → eylem → insan kontrolü. Herkes branşına uygun bir fikri panoya yazar."
dosyalar:
  - ad: "Rakam tanıma atölyesi (Colab not defteri)"
    yol: "dosyalar/derin-ogrenme/tahmin-atolyesi.ipynb"
    aciklama: "Derin öğrenme dersi için: Google Colab’a yüklenip hücreleri sırayla çalıştırılır, kod yazmak gerekmez. 1A–1D: MNIST el…"
  - ad: "Yazdırılabilir Kartlar ve Kanvaslar"
    yol: "araclar/kartlar.html"
    aciklama: "ML senaryo kartları, ajan senaryo kartları, STEM vaka kartları, etik vaka kartları, ML Problem Kanvası, Ajan Tasarım…"
kapanis:
  - "Bugünkü ürününüz: Eğitilmiş rakam tanıma modelinin test doğruluğu ve branşa uygun bir STEM tahmin fikri (girdi → tahmin → eylem → insan kontrolü)."
  - "Hazır bir not defteriyle bir sinir ağını eğitir, test eder ve tahmin yaptırır."
  - "Tahmin grafiğindeki skorları yorumlar; yüksek skorun kesinlik olmadığını açıklar."
otomatik_kilavuz:
  kapak:
    - "SÖYLE: Quick, Draw! ile modellerin çok sayıda örnekten öğrendiği gözlenir. Ardından herkes Google Colab’da hazır bir not defteriyle el yazısı rakamları tanıyan bir sinir ağını eğitir, test eder ve tahmin grafiğini okur; kod yazmak gerekmez. Kendi eğittiğimiz model…"
---
# Quick, Draw!

YAP: Quick, Draw! açtırın; bu sırada herkes Dosyalar’dan tahmin-atolyesi.ipynb dosyasını indirsin.
NOT: 📌 Kaynak: Klasik makine öğrenmesi ile derin öğrenme farkı ve derin öğrenmenin başlıca uygulamaları MEB *Yapay Zekâ ve Makine Öğrenmesi 11-12* ders materyalinin 3. öğrenme biriminden uyarlanmıştır; metin kitaptan alınmamıştır. Rakam tanıma atölyesi TensorFlow’un resmî başlangıç örneğine (MNIST) dayanır. · 📌 Ders öncesi: Not defterini kendi Google hesabınızla Colab’da baştan sona bir kez çalıştırın (eğitim birkaç dakika sürer). Kursiyerlerin Google hesabı olmalıdır; hesabı olmayan yanındakiyle birlikte çalışır. · 📌 B planı: Colab açılmazsa ya da internet yavaşsa not defterini kendi ekranınızda çalıştırın, kursiyerler grafikleri sizinle okusun. Sonuçları önceden kaydedin. · 📌 Temel seviye: Kod satırlarını tek tek açıklamayın. Her hücre için yalnızca “Ne yaptı, ekranda ne gördük?” sorusunu sorun. Kod okuma ilgisi olan kursiyerlere ek olarak Flatten (resmi sayı dizisine çevirir), Dense (nöron katmanı) ve softmax (10 rakama toplamı 1 olan skor verir) kelimelerini gösterebilirsiniz. · 📌 Bu ortamda yapılan deneme çalıştırmasında test doğruluğu yaklaşık %97 çıktı; her çalıştırmada biraz değişir. Kursiyere belirli bir sonuç vaat etmeyin. · 📌 Not defterindeki Bölüm 2 (kıyafet tanıma) ve Bölüm 3 (sera sıcaklığı, sayı tahmini) ek uygulamadır; hızlı bitirenlere verin. Sera verisi yapaydır. · 📌 Kendi modelimiz / hazır model: Rakam modelini biz eğittik; el hareketi uygulamalarında başkasının eğittiği hazır modeli kullandık. İkisinde de modelin nerede yanıldığını test etmek bize düşer. · 📌 STEM vakalarında her zaman “insan rolü” sorusunu sorun: Sağlıkta YZ karar destek aracıdır, tanıyı hekim koyar; afette uydu analizi ekiplerin önceliklendirmesine yardım eder. Örnekler genel uygulama alanlarıdır; belirli bir şirket ya da ürün övgüsünden kaçının. · 📌 Quick, Draw! veri seti açık lisanslıdır (CC BY 4.0) ve araştırmacılarca kullanılır: “Oyun oynarken veri üretiyoruz” fikrini tartışın.

## Quick, Draw! bize ne gösteriyor?
ETİKET: DERİN ÖĞRENME
- Model milyonlarca insanın çiziminden öğrendi.
- Çiziminiz o örneklere benziyorsa tanır, benzemiyorsa yanılır.
- Oynarken biz de **veri üretiyoruz**.
> **ŞİMDİ** Biz de bir model eğiteceğiz: el yazısı rakamları tanıyan bir ağ.
GÖRSEL: gorsel/quickdraw.svg | Çizdikçe tahmin eden model
SÖYLE: Bir oyunla başlıyoruz. Quick, Draw!’da birkaç çizim yapın; her biri için 20 saniyeniz var.
SÖYLE: Sonuç ekranında model hangi çizimlerinizi tanıdı, hangisinde yanıldı? Bu model milyonlarca insanın çiziminden öğrendi. Sizin çiziminiz o örneklere benzemiyorsa tanıyamıyor.
SÖYLE: Şimdi biz de bir model eğiteceğiz: el yazısı rakamları tanıyan bir sinir ağı.

# Rakam tanıyan model

YAP: Not defterini kendi ekranınızda açın; adımları birlikte yapın.

## Rakam tanıyan modeli eğitelim
ETİKET: COLAB ATÖLYESİ
- Dosyayı indirin: **Dosyalar → tahmin-atolyesi.ipynb**.
- colab.research.google.com → **Dosya → Not defteri yükle**.
- Hücreleri **sırayla** çalıştırın: 1A, 1B, 1C, 1D.
> **KOD YAZMIYORUZ** Yalnızca çalıştırıyor ve sonucu okuyoruz.
GÖRSEL: gorsel/dl-colab-adimlar.svg | Not defterini çalıştırmak
SÖYLE: Colab, tarayıcıda çalışan bir Python ortamı; kurulum gerekmiyor. Google hesabınızla girin, Dosya menüsünden Not defteri yükle’yi seçin ve indirdiğiniz dosyayı açın.

## Dört hücre, dört iş
ETİKET: NE GÖRECEKSİNİZ?

| Hücre | Ne yapar? | Ekranda ne var? |
|---|---|---|
| 1A | Veriyi yükler | İlk 10 rakam ve doğru cevapları |
| 1B | Ağı kurar, 3 tur eğitir | accuracy artar, loss azalır |
| 1C | 10.000 yeni rakamla sınar | Test doğruluğu |
| 1D | Bir rakamı tahmin eder | Resim ve 0–9 skor grafiği |

> **TERİMLER** accuracy = doğruluk · loss = hata · epoch = tur
SÖYLE: Kod yazmayacağız. Her hücrenin solundaki çalıştır düğmesine sırayla basacağız ve ekranda ne olduğunu okuyacağız.

## Skorları nasıl okuruz?
ETİKET: TAHMİN GRAFİĞİ
- En yüksek çubuk = modelin tahmini.
- İki çubuk yakınsa model kararsızdır.
- `i` sayısını değiştirip yanlış tahmin edilen bir örnek arayın.
> **DİKKAT** Yüksek skor “kesin doğru” demek değildir.
GÖRSEL: gorsel/dl-tahmin-skoru.svg | Net ve belirsiz iki örnek
YAP: Tahtadaki maddeleri kısaca açıklayın; her birine branştan bir örnek isteyin.

## Bu derste kullanacaklarımız
ETİKET: ARAÇLAR VE KAYNAKLAR
- [Quick, Draw!](https://quickdraw.withgoogle.com): 20 saniyede çizdiğiniz nesneyi sinir ağı tahmin eder. Milyonlarca çizimden oluşan açık veri seti vardır.
- [Google Colab](https://colab.research.google.com): Tarayıcıda çalışan Python not defteri (.ipynb); kurulum gerekmez. Dosya → Not defteri yükle ile dosya…
- [ChatGPT](https://chatgpt.com): OpenAI’nin sohbet botu. Metin, tablo, görsel üretimi, dosya analizi. Ayarlar → Veri kontrolleri’nden…
SÖYLE: 1A veriyi indirir: 70.000 el yazısı rakam. 1B ağı kurar ve üç tur eğitir; her turda accuracy, yani doğruluk artıyor mu, loss, yani hata azalıyor mu, bakın.

## Uygulama: yapacaklarımız (1/2)
ETİKET: BİREYSEL UYGULAMA
1. [Quick, Draw!](https://quickdraw.withgoogle.com) → “Hadi çizelim!” → birkaç çizim; sonuç ekranında modelin tahminlerine bakın.
2. [tahmin-atolyesi.ipynb](dosyalar/derin-ogrenme/tahmin-atolyesi.ipynb) dosyasını bilgisayarınıza indirin.
3. [colab.research.google.com](https://colab.research.google.com) → Google hesabınızla giriş → **Dosya → Not defteri yükle** → indirdiğiniz dosyayı seçin.
4. **1A** hücresinin solundaki ▶ düğmesine basın: Veri iner, ilk 10 rakam görünür.
5. **1B** ▶: Ağ kurulur ve 3 tur eğitilir. Her turda *accuracy* (doğruluk) artıyor, *loss* (hata) azalıyor mu?
> **Ürün** Eğitilmiş rakam tanıma modelinin test doğruluğu ve branşa uygun bir STEM tahmin fikri (girdi → tahmin → eylem → insan kontrolü).
YAP: Adımları birlikte okuyun; sonra sınıfta dolaşarak destek verin.

## Uygulama: yapacaklarımız (2/2)
ETİKET: BİREYSEL UYGULAMA
1. **1C** ▶: Test doğruluğunu okuyun ve oylamada işaretleyin.
2. **1D** ▶: Tahmin grafiğini okuyun. `i=17` sayısını değiştirip (0–9999) yeniden çalıştırın: Yanlış tahmin edilen bir örnek bulabilir misiniz?
3. İsteğe bağlı **1E**: Kâğıda kalın bir rakam yazın, fotoğrafını yükleyin. Model tanıdı mı? Tanımadıysa neden?
4. STEM fikir bankasından branşınıza uygun bir fikri “girdi → tahmin → eylem → insan kontrolü” sırasıyla panoya yazın.
SÖYLE: 1C modeli hiç görmediği 10.000 rakamla sınar. 1D bir rakamı tahmin eder ve skor grafiğini çizer. En yüksek çubuk modelin tahmini.

## İstem: Hata mesajını açıkla
ARAÇ: ChatGPT / Gemini

```istem
Google Colab’da bir hücreyi çalıştırınca şu hata çıktı:
[HATA METNİ]
Kod bilmeyen bir öğretmene sade dille açıkla: Ne oldu, nasıl düzeltirim? En fazla 3 madde yaz.
```

YAP: Takılan kursiyere yardım edin; en sık sorun hücrelerin sırayla çalıştırılmaması.
NOT: En sık neden: Hücreler sırayla çalıştırılmamıştır. Üst menüden Çalışma zamanı → Tümünü çalıştır da kullanılabilir.

## İstem: Eğitim sonucunu yorumla
ARAÇ: ChatGPT / Gemini

```istem
El yazısı rakam tanıyan bir sinir ağını 3 tur eğittim. Son turda eğitim doğruluğu [..], doğrulama doğruluğu [..]; test doğruluğu [..]. Bu sonuçları teknik terim kullanmadan yorumla: Model öğrenmiş mi, ezberlemiş mi? Sınıfta öğrencilere nasıl anlatırım?
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

## Modelinizin test doğruluğu kaç çıktı?

```etkinlik
tur: oylama
soru: "Modelinizin test doğruluğu kaç çıktı?"
secenekler:
  - "%90’ın altında"
  - "%90–95"
  - "%95–97"
  - "%97’nin üstünde"
  - "Çalıştıramadım"
```

SOR: i sayısını değiştirip yeniden çalıştırın. Yanlış tahmin edilen bir örnek bulan var mı? Skorlar ne kadar yakın?

## Model bir rakam için 4’e %41, 9’a %44 skor verdi. Ne yapılmalı?

```etkinlik
tur: yoklama
soru: "Model bir rakam için 4’e %41, 9’a %44 skor verdi. Ne yapılmalı?"
etiket: VAKA
secenekler:
  - "9 kabul edilir, sorun yok"
  - "Model kararsız; örnek insan tarafından incelenmeli"
  - "Model bozulmuş, baştan kurulmalı"
  - "İki skor toplanıp %85 sayılır"
dogru: 2
```

YAP: Yanıtların çoğu gelince sonucu gösterin; sonra kısaca yorumlayın.

# Kendi modelimiz, hazır model

SÖYLE: 3. bölüme geçiyoruz: Kendi modelimiz, hazır model.

## Kendi modelimiz mi, hazır model mi?
ETİKET: İKİ YAKLAŞIM
- **Kendi modelimiz:** Etiketli veriyle ağı biz eğittik.
- **Hazır model:** El tanıma modelini başkası eğitti; biz kuralı yazdık.
- İkisinde de hataları test etmek bize düşer.
> **KENDİ RAKAMINIZ** İsteyen 1E hücresiyle kendi yazdığı rakamı dener.
GÖRSEL: gorsel/dl-hazir-kendi.svg | Kendi eğittiğimiz ve hazır model
SÖYLE: Bugün kendi modelimizi eğittik: Etiketli veriyi verdik, ağırlıkları eğitim ayarladı. El hareketi uygulamalarında ise başkasının eğittiği hazır bir modeli kullanmıştık; biz yalnızca kuralı yazdık.
SÖYLE: İki durumda da modelin nerede yanıldığını test etmek bize düşüyor. Model yüksek skorla da yanılabilir.
SOR: Kâğıda kendi rakamını yazan varsa 1E hücresiyle deneyebilir. Tanımadıysa neden olabilir?

# STEM fikirleri

YAP: “STEM vakaları” slaytını yansıtın.

## Gerçek hayatta YZ çözümleri
ETİKET: STEM VAKALARI

| Alan | Problem | İnsanın rolü |
|---|---|---|
| Tarım | Yaprak hastalığını erken fark etmek | Çiftçi karar verir |
| Afet | Hasarlı binaları hızlı bulmak | Ekipler sahada doğrular |
| Sağlık | Röntgende şüpheli bölgeyi işaretlemek | Tanıyı hekim koyar |

> **VAKA SORULARI** Problem ne? Veri nereden? İnsan nerede karar verir?
SOR: Üç gerçek alan: Tarımda yaprak hastalığını erken fark etmek, afette hasarlı binaları hızlı bulmak, sağlıkta röntgende şüpheli bölgeyi işaretlemek. Her vakada sorun: Problem ne? Veri nereden? İnsan nerede karar veriyor?

## Branşınızda tahmin nerede?
ETİKET: STEM FİKİR BANKASI
- **Girdi:** Model neye bakıyor?
- **Tahmin:** Bir sınıf mı, bir sayı mı?
- **Eylem:** Tahmin yanlışsa kim düzeltir?
> **KURAL** Veriyi öğrenciler toplar; kişisel veri kullanılmaz.
GÖRSEL: gorsel/stem-fikir-bankasi.svg | Altı branştan tahmin fikri
SÖYLE: Sağlıkta yapay zekâ taramayı hızlandırıyor ama tanıyı hekim koyuyor. Afette ekipler sahada doğruluyor; tarımda kararı çiftçi veriyor.

## İstem: STEM proje fikri
ARAÇ: ChatGPT / Gemini

```istem
"[Afet Bilinci]" konusunda [lise] öğrencilerinin Teachable Machine, Orange veya basit sensörlerle yapabileceği 3 YZ destekli STEM proje fikri öner. Her fikir için tablo: Problem | Girdi (veri) | Tahmin | Eylem | İnsan kontrolü | Gerekli malzeme | Etik risk. Kişisel veri gerektirmeyen fikirleri önceliklendir.
```

SÖYLE: Hangi yapay zekâdan bahsediyoruz? Hastalığı erken yakalayan sistem de silahlı dronlardaki sistem de benzer görüntü tanıma tekniklerine dayanıyor. Fark tekniğin kendisinde değil; kimin, hangi amaçla ve hangi denetimle kullandığında.

## İstem: Jüri gözüyle eleştir
ARAÇ: ChatGPT / Gemini

```istem
Aşağıdaki STEM proje fikrini bir bilim fuarı jüri üyesi gibi değerlendir: özgünlük, bilimsel yöntem, uygulanabilirlik, toplumsal fayda ve etik açısından 1–5 puan ver; her ölçüt için bir somut iyileştirme önerisi yaz.
Fikir: [FİKİR]
```

YAP: “STEM fikir bankası” slaytına geçin.

## Branşınızda bir tahmin fikri: Girdi → tahmin → eylem → insan kontrolü

```etkinlik
tur: pano
soru: "Branşınızda bir tahmin fikri: Girdi → tahmin → eylem → insan kontrolü"
```

SÖYLE: Her branşta bir tahmin fikri var: Girdi ne, tahmin ne, tahmin yanlışsa ne olur, kim düzeltir? Branşınıza uygun bir fikri bu sırayla panoya yazın.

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
- Bir modeli kendimiz eğitmek ile hazır bir modeli kullanmak arasındaki fark nedir?
- Model bir rakam için %86 skor verdi. Tahmin kesin doğru mudur?
- El hareketini tanıyan model akıllı yaya geçidinde yanlış sınıflandırırsa hangi risk doğar?
SOR: Bir modeli kendimiz eğitmek ile hazır bir modeli kullanmak arasındaki fark nedir?
CEVAP: Kendi modelimizde etiketli veriyle ağırlıkları biz ayarlarız (eğitim); hazır modelde eğitimi başkası yapmıştır, biz yalnızca kullanır ve test ederiz.
SOR: Model bir rakam için %86 skor verdi. Tahmin kesin doğru mudur?
CEVAP: Hayır. En yüksek skor modelin tahminidir; model yüksek skorla da yanılabilir. Belirsiz örneklerde insan kontrolü gerekir.
SOR: El hareketini tanıyan model akıllı yaya geçidinde yanlış sınıflandırırsa hangi risk doğar?
CEVAP: Yanlış zamanda geçiş izni ya da gereksiz bekleme; gerçek bir sistemde insan denetimi ve emniyet kuralları gerekir.
