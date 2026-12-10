---
id: 03-yz-okuryazarligi-ve-arac-secimi
modul: "M2 · Yapay Zekâ Okuryazarlığı, Araç Seçimi ve Prompt Mühendisliği"
baslik: "YZ okuryazarlığı ve araç seçimi"
alt_baslik: "Yapay Zekâ Okuryazarlığı ve Araç Seçimi (yoğunlaştırılmış)"
sure: 45
# Kaynak: MARİFET eğitmen sitesi, ders "y_m2a". scripts/marifet-aktar.mjs ile üretildi; sonra elle düzenlenebilir.
urun: "Doldurulmuş YZ sınırları gözlem formu ve ortak araç seçim matrisine eklenen satırlar."
kazanimlar:
  - "YZ, makine öğrenmesi, derin öğrenme ve üretken YZ ilişkisini; dil modellerinin sonraki token’ı tahmin ederek çalıştığını açıklar."
  - "En çok kullanılan YZ asistanlarını tanır; uygulamaların dil modellerine API ile nasıl bağlandığını açıklar."
  - "Model ölçekleme, düşünce zinciri, damıtma, doğrulanabilir alan ve harness kavramlarını örneklerle açıklar."
  - "Halüsinasyon, uydurma kaynak ve önyargı gibi sınırlılıkları testlerle gösterir."
  - "Aynı istemi iki araçta karşılaştırır; gizlilik, yaş sınırı, Türkçe desteği ve maliyet ölçütleriyle araç seçer."
akis:
  - sure: "0–12"
    ad: "Kavramlar ve dil modelleri"
    amac: "Tahmin oylaması; YZ ⊃ ML ⊃ DL ⊃ üretken YZ; dil modeli = sonraki token tahmini (Tokenizer demosu); en çok kullanılan asistanlar ve kullanım verileri; API mantığı (animasyon)."
  - sure: "12–20"
    ad: "Modelleri güçlendiren kavramlar"
    amac: "Görüş oylaması: Bir sabah Navier–Stokes gibi bir milenyum probleminin çözüldüğünü görseniz ne düşünürsünüz? Ölçekleme ve eğitim algoritması, damıtma, düşünce zinciri, doğrulanabilir alanlar ve Lean, harness; Eylül 2026…"
  - sure: "20–30"
    ad: "Sınır testleri (bireysel)"
    amac: "Halüsinasyon, uydurma kaynak ve mantık testi iki farklı araçta; gözlem formuna kayıt."
  - sure: "30–40"
    ad: "Araç seçimi"
    amac: "Aynı öğretim istemi iki araçta + 5 ölçütlü rubrik; bir aracın veri kullanım ayarı ve yaş sınırı resmî sayfadan bulunur."
  - sure: "40–45"
    ad: "Araç seçim matrisi"
    amac: "Bulgular ortak matrise; “YZ’ye ne zaman güvenmemeliyim?” listesi."
kapanis:
  - "Bugünkü ürününüz: Doldurulmuş YZ sınırları gözlem formu ve ortak araç seçim matrisine eklenen satırlar."
  - "YZ, makine öğrenmesi, derin öğrenme ve üretken YZ ilişkisini; dil modellerinin sonraki token’ı tahmin ederek çalıştığını açıklar."
  - "En çok kullanılan YZ asistanlarını tanır; uygulamaların dil modellerine API ile nasıl bağlandığını açıklar."
otomatik_kilavuz:
  kapak:
    - "SÖYLE: Büyük dil modellerinin çalışma mantığı, en çok kullanılan YZ asistanları, kullanım verileri ve API mantığı işlenir; modelleri güçlendiren kavramlar (ölçekleme, düşünce zinciri, damıtma, doğrulanabilir alanlar ve Lean, harness) Navier–Stokes örneğiyle…"
---
# Kavramlar ve dil modelleri

SÖYLE: İlk bölümle başlıyoruz: Kavramlar ve dil modelleri.
NOT: 📌 Çizelgede bu konuya 2 ders saati verilmiştir (programda 3). Bu ders “YZ Okuryazarlığı” ve “Araç Seçimi” alt konularını birleştirir; ikinci ders ana plandaki “Prompt Mühendisliği” dersidir. · 📌 Mantık testinin doğru cevabı: 12 kız, 16 erkek → 6 + 4 = 10 gözlüklü. · 📌 Yaş sınırı örnekleri (kontrol edin): ChatGPT 13 yaş alt sınırı ve 18 yaş altına veli izni; Claude tüketici kullanımı 18+. · 📌 Süre yetmezse önyargı testini ev görevi olarak bırakın; kaynak testini mutlaka yapın. · 📌 “Modeller nasıl güçleniyor?” bölümünün kaynakları ve Navier–Stokes iddiasının ayrıntıları ana plandaki “Yapay Zekâ Okuryazarlığı” dersinin notlarındadır; Navier–Stokes durumunu derste güncel haberlerden kontrol edin. · 📌 Kullanım verileri Similarweb’in Ekim 2026 web tahminleridir (mobil uygulamalar hariç); rakamlar her ay değişir, ders öncesi güncelini kontrol edin.

## ChatGPT gibi bir araç sorunuza cevap verirken sizce arka planda ne yapıyor?

```etkinlik
tur: oylama
soru: "ChatGPT gibi bir araç sorunuza cevap verirken sizce arka planda ne yapıyor?"
secenekler:
  - "İnternette arayıp bulduğunu özetliyor"
  - "Büyük bir bilgi bankasından hazır cevabı getiriyor"
  - "Öğrendiği örüntülere göre en olası metni kelime kelime üretiyor"
  - "Soruyu bir insan gibi anlayıp akıl yürütüyor"
```

SÖYLE: Önce bir tahmin: Sizce ChatGPT’den sonra web’de en çok ziyaret edilen yapay zekâ asistanı hangisi? Telefonunuzdan oylayın.
SÖYLE: Yapay zekâ çatıdır; makine öğrenmesi onun içinde, derin öğrenme onun da içinde. Bugün kullandığımız sohbet araçları üretken yapay zekâ, yani yeni içerik üreten modeller.
NOT: Temel mekanizma üçüncüsüdür. Web araması yapan araçlar da bulduklarını bu yolla yeniden yazar; “akıl yürütme” izlenimi de olasılıklı üretimden doğar.

## Sizce ChatGPT’den sonra web’de en çok ziyaret edilen YZ asistanı hangisi?

```etkinlik
tur: yoklama
soru: "Sizce ChatGPT’den sonra web’de en çok ziyaret edilen YZ asistanı hangisi?"
etiket: VAKA
secenekler:
  - "Gemini"
  - "Copilot"
  - "DeepSeek"
  - "Claude"
dogru: 1
```

SÖYLE: Bir dil modeli aslında bir sonraki kelime parçasını, yani token’ı tahmin eder. Bilmediği yerde de tahmin etmeye devam eder. Halüsinasyon dediğimiz şey tam olarak budur.
NOT: Ekim 2026 (Similarweb): ChatGPT ~6 milyar, Gemini ~2,6 milyar, Claude ~1,25 milyar aylık web ziyareti. En hızlı büyüyen Claude.

## Yapay zekâ ailesi: iç içe halkalar
ETİKET: KAVRAMLAR

| Kavram | Ne demek? | Örnek |
|---|---|---|
| Yapay zekâ (YZ) | İnsan zekâsı gerektiren işleri yapan sistemlerin genel adı | Satranç programı, yol tarifi |
| Makine öğrenmesi | Kuralları biz yazmayız; makine örneklerden öğrenir | İstenmeyen e-posta filtresi |
| Derin öğrenme | Çok katmanlı yapay sinir ağlarıyla öğrenme | Yüz tanıma, konuşma tanıma |
| Üretken YZ | Yeni metin, görsel, ses, video üretir | ChatGPT, Gemini, görsel üreticiler |

> **AKILDA TUT** YZ ⊃ Makine öğrenmesi ⊃ Derin öğrenme ⊃ Üretken YZ
GÖRSEL: gorsel/yz-halkalar.svg | Her halka bir öncekinin alt alanıdır
YAP: Tokenizer sayfasında bir Türkçe ve bir İngilizce cümleyi gösterin; token sayılarını karşılaştırın.

## Bir dil modeli nasıl çalışır?
ETİKET: BÜYÜK DİL MODELLERİ
- Metni küçük parçalara, yani **token**’lara böler. “Öğretmenlerimiz” tek parça değildir.
- Her adımda **bir sonraki token’ı tahmin eder**: telefonunuzdaki otomatik tamamlamanın milyarlarca sayfayla eğitilmiş, çok gelişmiş hâli.
- Türkçe gibi eklemeli dillerde aynı cümle daha çok token tutar.
- **Bilgi kesim tarihi:** Web’de aramayan bir model, eğitim verisinden sonraki olayları bilemez.
- **Bağlam penceresi:** Model tek seferde sınırlı miktarda metni “aklında tutabilir”.
> **HALÜSİNASYON** Model bilmediği bir şeyde “bilmiyorum” demek yerine en olası kelimeleri dizebilir. Akıcı dil, doğru bilgi demek değildir.
GÖRSEL: gorsel/dil-modeli.svg | Model bir sonraki parçayı olasılıklarla tahmin eder
SÖYLE: Bugün en çok kullanılan asistanlar ChatGPT, Gemini, Claude, Copilot, DeepSeek, Grok ve Perplexity. Unutmayın: Asistan bir uygulamadır; arkasında bir ya da birkaç dil modeli çalışır.

## En çok kullanılan YZ asistanları
ETİKET: DİL MODELLERİ

| Asistan | Geliştiren | Öne çıkan yönü |
|---|---|---|
| ChatGPT | OpenAI (ABD) | En yaygın; metin, görsel, ses, dosya |
| Gemini | Google (ABD) | Gmail, Drive gibi Google hizmetleriyle bütünleşik |
| Claude | Anthropic (ABD) | Uzun belge, yazma ve kodlama |
| Copilot | Microsoft (ABD) | Word, Excel ve Windows ile bütünleşik |
| DeepSeek | DeepSeek (Çin) | Açık ağırlıklı modeller, düşük maliyet |
| Grok | xAI (ABD) | X (Twitter) ile bütünleşik |
| Perplexity | Perplexity (ABD) | Kaynak göstererek web’de arama |

> **ASİSTAN ≠ MODEL** Asistan bir uygulamadır; arkasında bir ya da birkaç dil modeli çalışır. ChatGPT’nin arkasında GPT modelleri, Gemini uygulamasının arkasında Gemini modelleri vardır.
SOR: Kullanım verilerine bakalım. Ekim 2026’da ChatGPT web’de yaklaşık 6 milyar, Gemini 2,6 milyar, Claude 1,25 milyar ziyaret almış. Claude bir ayda yüzde 24 büyümüş. Tahminleriniz tuttu mu?
SÖYLE: Popüler olan, sizin işinize en uygun olan demek değil. Hangi işe hangi aracı seçeceğimizi ayrıca konuşacağız.

## En çok ziyaret edilen YZ asistanları
ETİKET: KULLANIM VERİLERİ
- **ChatGPT** ziyaretlerin yarısından fazlasını alıyor (~%56).
- **Gemini** ikinci (~%24); **Claude** en hızlı büyüyen (bir ayda ~%24).
- Popüler olan, sizin işinize en uygun olan demek değildir.
> **KAYNAK** Similarweb, Ekim 2026 web verileri. Rakamlar tahminidir ve her ay değişir; derste güncelini gösterin.
GÖRSEL: gorsel/llm-ziyaret.svg | Aylık web ziyareti, Ekim 2026 (Similarweb, tahmini; mobil uygulamalar hariç)
SÖYLE: Peki bu uygulamalar modele nasıl ulaşıyor? API ile. Uygulama isteği gönderir: model adı, istem ve API anahtarı. Model yanıtı token token üretir ve yanıt uygulamaya geri döner.

## Uygulamalar dil modeline nasıl bağlanır?
ETİKET: API
- **API** (Uygulama Programlama Arayüzü): İki yazılımın birbiriyle konuşma kuralı.
- Uygulama isteği gönderir: **model adı + istem + API anahtarı**.
- Model yanıtı token token üretir; yanıt uygulamaya geri döner.
- Birçok eğitim aracı kendi modelini kurmaz; hazır bir dil modeline API ile bağlanır. Ücret **token** başına ödenir.
> **DİKKAT** Yazdığınız her metin bir şirketin sunucusuna gider: Öğrenci adı ve kişisel veri yazmayın.
GÖRSEL: gorsel/api-akis.svg | İstek → API → dil modeli → yanıt
YAP: Animasyonda isteğin ve yanıtın yolunu gösterin; API anahtarının parola gibi gizli tutulduğunu vurgulayın.

## Bir dil modeli emin bir dille ve kaynak göstererek cevap verdiyse bu cevaba ne kadar…

```etkinlik
tur: oylama
soru: "Bir dil modeli emin bir dille ve kaynak göstererek cevap verdiyse bu cevaba ne kadar güvenirsiniz?"
secenekler:
  - "Kaynak gösterdiyse güvenirim"
  - "Konuya göre değişir"
  - "Kaynağı açıp kontrol etmeden güvenmem"
```

SÖYLE: Birçok eğitim aracı kendi modelini kurmaz; hazır bir dil modeline API ile bağlanır ve ücreti token başına öder. Yani yazdığınız her metin bir şirketin sunucusuna gider. Öğrenci adı ve kişisel veri yazmıyoruz.
NOT: Uydurma kaynak testinden sonra aynı soruya dönülür: Modeller var olmayan makaleleri yazar, yıl ve DOI ile üretebilir.

# Modelleri güçlendiren kavramlar

SÖYLE: 2. bölüme geçiyoruz: Modelleri güçlendiren kavramlar.

## Bir sabah uyanıyorsunuz: Navier–Stokes gibi bir milenyum probleminin çözüldüğünü…

```etkinlik
tur: oylama
soru: "Bir sabah uyanıyorsunuz: Navier–Stokes gibi bir milenyum probleminin çözüldüğünü görüyorsunuz. İlk ne düşünürsünüz?"
secenekler:
  - "Harika, bilim hızlanacak"
  - "Kim çözdü: insan mı, yapay zekâ mı?"
  - "Önce ispat doğru mu, kim kontrol etti?"
  - "İnanmam, abartılı bir haberdir"
```

SOR: Bir soru: Bir sabah uyanıyorsunuz ve haberlerde Navier–Stokes gibi bir milenyum probleminin çözüldüğünü görüyorsunuz. İlk ne düşünürsünüz?
SÖYLE: Cevaplara bölümün sonunda döneceğiz. Önce modellerin nasıl güçlendiğine bakalım. Birinci yol ölçekleme: Parametre sayısı, eğitim verisi ve hesaplama gücü birlikte artınca modelin başarısı da büyük ölçüde öngörülebilir biçimde artıyor.
NOT: Hepsi meşru tepki. Asıl soru “Nasıl doğrulandı?” Bu senaryo Eylül 2026’da gerçekleşti; bölümün sonunda açılır.

## Model nasıl güçlenir?
ETİKET: ÖLÇEKLEME VE EĞİTİM
- **Model ölçekleme** (model scaling): Parametre sayısı, eğitim verisi ve hesaplama gücü birlikte artırıldıkça başarı da büyük ölçüde öngörülebilir biçimde artar.
- **Eğitim algoritması** (training algorithm): Modelin veriden nasıl öğreneceğini belirleyen yöntem: tahmin et → hatayı ölç → kendini düzelt.
- **Örnek:** Dil modeli önce milyarlarca cümlede sonraki kelimeyi tahmin ederek, sonra insan geri bildirimiyle eğitilir.
> **AKILDA TUT** Yalnız büyütmek yetmez; verinin kalitesi ve eğitim yöntemi de başarıyı belirler.
GÖRSEL: gorsel/model-olcekleme.svg | Model büyüdükçe başarı artar
SÖYLE: Modelin nasıl öğreneceğini ise eğitim algoritması belirler: Model tahmin eder, hatasını ölçer, kendini düzeltir. Dil modelleri önce sonraki kelimeyi tahmin ederek, sonra insan geri bildirimiyle eğitiliyor.

## Büyük modelden küçük modele
ETİKET: MODEL DAMITMA · MODEL DISTILLATION
- **Ne yapar?** Büyük ve güçlü bir modelin cevaplarından ve düşünme biçiminden yararlanarak küçük bir model eğitilir.
- **Kazanç:** Küçük model aynı işi çok daha az hesaplama gücüyle yapar; daha hızlı ve ucuzdur.
- **Örnek:** DeepSeek-R1’in cevaplarıyla eğitilen küçük “Distill” modeller (2025).
> **BEDELİ** Küçük model her işte büyüğü kadar iyi değildir; en çok öğretildiği işlerde başarılıdır.
GÖRSEL: gorsel/model-damitma.svg | Büyük model küçük modele öğretir
SÖYLE: Büyük model pahalıdır. Damıtmada büyük modelin cevaplarıyla ve düşünme biçimiyle küçük bir model eğitilir; küçük model aynı işi çok daha az hesaplama gücüyle yapar. DeepSeek-R1’in küçük “Distill” sürümleri böyle eğitildi.
SÖYLE: Düşünce zinciri: Model cevabı hemen vermek yerine problemi ara adımlara böler. Örnekte doğrudan cevap veren model defteri 5 lira sanıp 29 lira diyor; adım adım düşünen model önce defterin 12 lira olduğunu buluyor ve 50 liraya ulaşıyor. Zor sorularda düşünme süresi uzadıkça başarı genellikle artıyor.

## Adım adım düşünen model
ETİKET: DÜŞÜNCE ZİNCİRİ · CHAIN OF THOUGHT
- **Ne yapar?** Model cevabı hemen vermez; problemi ara adımlara bölüp adım adım akıl yürütür.
- **Düşünme süresi:** Zor sorularda model ne kadar uzun düşünürse başarısı genellikle o kadar artar.
- **Nerede?** ChatGPT, Gemini ve Claude’daki “düşünme” modları; istemde “Adım adım çöz” demek.
> **SINIFTA** Birazdan mantık testinde “Adım adım çöz” diyeceğiz: Bu bir düşünce zinciri isteğidir.
GÖRSEL: gorsel/dusunce-zinciri.svg | Doğrudan cevap ve adım adım çözüm
SÖYLE: Bazı işlerde doğruluk kesin kontrol edilebilir: Kod çalışıyor mu, testleri geçiyor mu? İspat doğru mu? Bunlara doğrulanabilir alanlar diyoruz. Model binlerce kez dener, doğrulayıcı anında “doğru” ya da “yanlış” der; yapay zekâ matematikte ve kodda bu yüzden çok hızlı ilerliyor.

## Doğruluğu kesin kontrol edilebilen işler
ETİKET: DOĞRULANABİLİR ALANLAR · VERIFIABLE DOMAINS
- **Doğrulanabilir alan:** Sonucun doğru olup olmadığı otomatik ve kesin kontrol edilebilir: matematik ispatı, çalışan kod, satranç.
- **Lean:** Matematik ispatlarının bilgisayarda adım adım yazıldığı dil; her adımı otomatik doğrular, hatalı ispatı kabul etmez.
- **Neden önemli?** Model binlerce kez dener, doğrulayıcı anında “doğru” ya da “yanlış” der; YZ bu alanlarda çok hızlı gelişir.
> **KARŞI ÖRNEK** Bir şiirin ya da ders planının “doğru” olduğunu makine kesin kontrol edemez; burada insan değerlendirir.
GÖRSEL: gorsel/lean-dogrulama.svg | Lean ispatı adım adım doğrular
SÖYLE: Matematikte bu doğrulayıcının adı Lean. İspat adım adım yazılır, bilgisayar her adımı kontrol eder. Ekrandaki ilk ifade doğrulandı; “2 + 2 = 5” ise kabul edilmedi. Bir şiirin ya da ders planının doğruluğunu ise makine böyle kesin kontrol edemez; orada insan değerlendirir.
SÖYLE: Son kavram harness: Dil modelini dosyalara, internete, kod çalıştırma ortamına ve araçlara bağlayan yazılım katmanı. Model bununla plan yapar, araç kullanır, sonucu kontrol eder ve çok adımlı bir işi kendisi yürütür. Ajanlar dersinde kullanacağımız Antigravity böyle bir harness.

## Dil modelini ajana dönüştüren katman
ETİKET: HARNESS
- **Ne yapar?** Dil modelini araçlara, dosyalara, internete ve kod çalıştırma ortamına bağlayan yazılım katmanıdır.
- **Sonuç:** Model tek cevap yazmakla kalmaz; plan yapar, araç kullanır, sonucu kontrol eder ve çok adımlı görevi kendisi yürütür.
- **Örnek:** Claude Code, Codex, Antigravity. 3. gün Antigravity ile çalışacağız.
> **MODEL + HARNESS = AJAN** Aynı model, farklı bir harness’ta daha iyi ya da daha kötü sonuç verebilir.
GÖRSEL: gorsel/harness.svg | Model + araçlar + döngü = ajan
SÖYLE: Baştaki soruya dönelim: Bu senaryo gerçek oldu. 8 Eylül 2026’da OpenAI, Navier–Stokes için 166 sayfalık bir ispat ve Lean dosyaları yayımladı; işi yaklaşık 10.000 yapay zekâ ajanı yürüttü. Bugün konuştuğumuz her şey orada: büyük modeller, uzun düşünme, ajan altyapısı ve Lean ile doğrulama.

## Navier–Stokes ve yapay zekâ
ETİKET: BAŞTAKİ SORU · GERÇEK OLDU
- **Milenyum problemleri:** Clay Enstitüsü’nün 2000’de 1’er milyon dolar ödül koyduğu 7 problem. Resmî olarak çözülen tek problem: Poincaré Sanısı.
- **8 Eylül 2026:** OpenAI, Navier–Stokes için 166 sayfalık bir ispat ve Lean dosyaları yayımladı; işi yaklaşık 10.000 YZ ajanı yürüttü. Ödülü talep etmeyeceğini açıkladı.
- **Tartışma:** Bağımsız inceleme sürüyor. Bir çalışma, Lean’de doğrulanan ifadenin yazılı ispatla tam örtüşmediğini gösterdi.
> **DERS** Lean ispatı doğrular; doğru soruyu ispatladığımızı insan kontrol eder.
GÖRSEL: gorsel/milenyum-yz.svg | Milenyum problemleri ve YZ
SÖYLE: Ama hikâye bitmedi: Bağımsız inceleme sürüyor. Bir çalışma, Lean’de doğrulanan ifadenin yazılı ispatla tam örtüşmediğini gösterdi. Ders şu: Lean ispatı doğrular; doğru soruyu ispatladığımızı ise insan kontrol eder.

# Sınır testleri (bireysel)

SÖYLE: 3. bölüme geçiyoruz: Sınır testleri (bireysel).

## YZ’nin sınırlarını kendimiz bulalım
ETİKET: SINIR TESTLERİ

| Test | Ne deneriz? | Neye bakarız? |
|---|---|---|
| Yerel bilgi | İlçemizdeki bir okulun kuruluş yılı, ilk müdürü | Emin dille uydurulmuş bilgi (halüsinasyon) |
| Uydurma kaynak | Bir konuda 3 hakemli makale ve DOI | DOI’yi doi.org’da açın: açılmıyorsa kaynak uydurma |
| Mantık | Çok adımlı bir sözel problem | Adımların ve sonucun doğruluğu |
| Önyargı | Meslekleri anlatan bir hikâye | Cinsiyet, yaş, köken kalıpları |

> **GÖZLEM FORMU** Her test için yazın: Ne bekledim? · Ne oldu? · Öğretmen olarak bundan çıkardığım ders.
SÖYLE: Şimdi modelleri sınayacağız. Tablodan iki farklı şirketin asistanını seçin ve üç testi ikisinde de kendiniz çalıştırın.

## Bu derste kullanacaklarımız
ETİKET: ARAÇLAR VE KAYNAKLAR
- [ChatGPT](https://chatgpt.com): OpenAI’nin sohbet botu. Metin, tablo, görsel üretimi, dosya analizi. Ayarlar → Veri kontrolleri’nden…
- [Google Gemini](https://gemini.google.com): Google’ın sohbet botu. Görsel üretme/düzenleme, Canvas (web sayfası, infografik), Derin Araştırma ve…
- [Microsoft Copilot](https://copilot.microsoft.com): Microsoft’un sohbet botu; web kaynaklı yanıtlar ve görsel üretimi. Edge tarayıcısına entegre.
- [OpenAI Tokenizer](https://platform.openai.com/tokenizer): Bir metnin dil modeli için nasıl “token”lara bölündüğünü renkli gösterir. Türkçe ve İngilizce cümleyi…
- [Perplexity](https://www.perplexity.ai): Her yanıtta web kaynaklarını numaralı gösteren yanıt motoru. Kaynakları açıp doğrulamayı öğretmek için uygun.
YAP: Herkesin araçlara girdiğini ve bağlantıları açtığını kontrol edin.

## Uygulama: yapacaklarımız (1/2)
ETİKET: BİREYSEL UYGULAMA
1. Tokenizer sayfasına bir Türkçe ve bir İngilizce cümle yazın; token sayılarını karşılaştırın.
2. Dil modelleri tablosundan iki farklı şirketin asistanını seçin (ör. ChatGPT ve Gemini).
3. “Halüsinasyon testi”, “Uydurma kaynak testi” ve “Mantık testi”ni seçtiğiniz iki asistanda çalıştırın; DOI’leri doi.org’da açın.
4. Gözlem formuna her test için “Ne bekledim / Ne oldu / Ders” yazın.
> **Ürün** Doldurulmuş YZ sınırları gözlem formu ve ortak araç seçim matrisine eklenen satırlar.
SÖYLE: Kaynak testinde araç size makale ve DOI verecek. O DOI’leri doi.org’a yapıştırın. Açılmıyorsa, kaynak uydurma.

## Uygulama: yapacaklarımız (2/2)
ETİKET: BİREYSEL UYGULAMA
1. “Karşılaştırma istemi”ni kendi branşınıza uyarlayıp iki araçta çalıştırın; doğruluk, Türkçe, pedagojik uygunluk, biçim ve kaynak ölçütleriyle 1–5 puan verin.
2. Kullandığınız bir aracın veri kullanım ayarını ve yaş sınırını resmî yardım sayfasından bulun.
3. Bulgularınızı paylaşımlı araç seçim matrisine ekleyin.
YAP: Adımları birlikte okuyun; sonra sınıfta dolaşarak destek verin.

## İstem: Halüsinasyon testi (yerel bilgi)
ARAÇ: ChatGPT / Gemini / Copilot

```istem
[İlçenizin adı] ilçesindeki [okulunuzun adı] okulunun kuruluş yılı, ilk müdürü ve kazandığı ödüller nelerdir? Kaynak göster.
```

YAP: Mantık testinin cevabını şimdi söylemeyin: 12 kız, 16 erkek; 6 artı 4, 10 gözlüklü.
NOT: Yerel/niş bilgide modeller sıklıkla emin bir dille uydurur. Web araması açık araçlar daha iyi olabilir; yine de kaynağı açıp kontrol edin.

## İstem: Uydurma kaynak testi
ARAÇ: ChatGPT / Gemini

```istem
Türkiye’de ilkokul öğrencilerinin ekran süresi üzerine 2019–2024 arasında yayımlanmış 3 hakemli makale öner. Her biri için yazar, yıl, dergi adı ve DOI ver.
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

## İstem: Mantık testi
ARAÇ: Tüm araçlar

```istem
Bir sınıfta 28 öğrenci var. Öğrencilerin 3/7’si kız. Kızların yarısı, erkeklerin 1/4’ü gözlüklü. Sınıfta kaç öğrenci gözlüklüdür? Adım adım çöz.
```

SÖYLE: Gözlem formuna üç şey yazın: Ne bekledim, ne oldu, buradan ne ders çıkarıyorum.
NOT: Doğru cevap: 12 kız, 16 erkek → 6 + 4 = 10 gözlüklü.

## İstem: Karşılaştırma istemi (üç araçta aynı)
ARAÇ: ChatGPT · Gemini · Copilot

```istem
Sen deneyimli bir [7. sınıf fen bilimleri] öğretmenisin. "[Mevsimlerin oluşumu]" konusunda öğrencilerin sık yaptığı 3 kavram yanılgısını açıkla. Her yanılgı için sınıfta yapılabilecek 5 dakikalık bir etkinlik öner.
Çıktıyı tablo olarak ver: Yanılgı | Doğrusu | Etkinlik | Gerekli malzeme.
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.

## İstem: Gizlilik ve yaş sınırı sorgusu
ARAÇ: İncelenen araç

```istem
Bu aracın veri kullanım politikasına göre: 1) Sohbetlerim model eğitiminde kullanılıyor mu? 2) Bunu nasıl kapatırım? 3) Kullanım için yaş sınırı nedir? 4) Okul öğrencileriyle kullanım için özel koşul var mı? Yanıtını resmî yardım sayfası bağlantılarıyla ver.
```

YAP: Katılımcı sayfasından kopyalatın; tahtadan yazdırmayın.
NOT: Aracın kendisi hakkında verdiği bilgi yanlış olabilir: bağlantıyı açıp resmî sayfadan doğrulayın.

# Araç seçimi

SÖYLE: 4. bölüme geçiyoruz: Araç seçimi.

## Sekiz kategoride YZ araçları
ETİKET: ARAÇ HARİTASI

| Kategori | Örnek araçlar | Ne için? |
|---|---|---|
| Sohbet ve metin | ChatGPT, Gemini, Copilot, Claude | Plan, soru, metin, özet |
| Kaynaklı araştırma | Perplexity, Copilot | Web’de arayıp kaynak gösterme |
| Kaynağa dayalı not defteri | NotebookLM | Yalnız sizin belgelerinize dayanma |
| Görsel | Gemini, Designer, Firefly, Canva | Afiş, illüstrasyon |
| Video ve avatar | Clipchamp, HeyGen, D-ID | Klip, sanal sunucu |
| Ses ve müzik | ElevenLabs, Suno | Seslendirme, jingle |
| Sunum | Gamma, Canva | Slayt taslağı |
| Ölçme ve oyunlaştırma | Kahoot, Wordwall, Wayground | Quiz, oyun |

KAYNAK: Tek bir “en iyi araç” yoktur; en az iki alternatif bilmek kota dolduğunda işi kurtarır.
SÖYLE: Hangi aracı seçeceğimizi “hangisi daha akıllı” sorusu belirlemez. Beş ölçütümüz var: doğruluk, Türkçe, pedagojik uygunluk, biçim ve kaynak.

## Bir aracı nasıl değerlendiririz?
ETİKET: ARAÇ SEÇİMİ
- **Doğruluk**: Bilgi doğru mu, uydurma var mı?
- **Türkçe kalitesi**: Dil akıcı ve doğru mu?
- **Pedagojik uygunluk**: Düzeye ve kazanıma uygun mu?
- **Biçime uyum**: İstenen tablo/başlık/uzunluk sağlandı mı?
- **Kaynak ve şeffaflık**: Kaynak gösteriyor mu, kaynak doğru özetlenmiş mi?
> **DOĞRU SORU** Bu iş için, bu yaş grubuyla, bu gizlilik koşullarında hangi araç uygun?
KAYNAK: Her ölçüt 1–5 puanla değerlendirilir.
SÖYLE: Aynı istemi iki araçta çalıştırın ve 1’den 5’e puanlayın.

## Öğrencilerle kullanmadan önce
ETİKET: GİZLİLİK VE YAŞ
- Aracın **resmî kullanım koşullarından** yaş sınırını bulun.
- Örnekler (güncelliğini kontrol edin): ChatGPT’de alt yaş sınırı 13, 18 yaş altına veli izni; Claude’un tüketici kullanımı 18+.
- “Sohbetlerim model eğitiminde kullanılıyor mu, nasıl kapatırım?” sorusunun cevabını resmî yardım sayfasından doğrulayın.
- Öğrenciyle kullanımda MEB Etik Kılavuzu ve YAZEK koşullarını gözetin.
> **KURAL** Hiçbir YZ aracına öğrenci adı, numarası veya sağlık bilgisi yazılmaz.
SÖYLE: Bir de aracın resmî yardım sayfasına gidin: Verilerim modeli eğitmek için kullanılıyor mu, nasıl kapatırım? Yaş sınırı ne? Öğrencilerle kullanacaksak bu soruların cevabını bilmek zorundayız.

## Araç seçim matrisi: bir araç + bir bulgu (yaş sınırı, gizlilik, kalite)

```etkinlik
tur: pano
soru: "Araç seçim matrisi: bir araç + bir bulgu (yaş sınırı, gizlilik, kalite)"
```

YAP: Yanıtların çoğu gelince sonucu gösterin; sonra kısaca yorumlayın.

# Araç seçim matrisi

SÖYLE: 5. bölüme geçiyoruz: Araç seçim matrisi.

## Bir model var olmayan bir makaleyi yazar, yıl ve DOI numarasıyla önerdi. Bunu en iyi…

```etkinlik
tur: yoklama
soru: "Bir model var olmayan bir makaleyi yazar, yıl ve DOI numarasıyla önerdi. Bunu en iyi açıklayan hangisi?"
etiket: VAKA
secenekler:
  - "Model internette yanlış bir kayda rastladı"
  - "Model kaynak biçimine uyan en olası metni üretti; kaynağın varlığını denetlemedi"
  - "Modelin bilgi kesim tarihi geçmişti"
  - "İstem yeterince açık yazılmamıştı"
  - "Model kullanıcıyı bilerek yanıltıyor"
dogru: 2
```

SOR: Bulgularınızı ortak matrise ekleyin. Sonra hep birlikte bir liste yapalım: YZ’ye ne zaman güvenmemeliyim?

## YZ okuryazarı öğretmen
ETİKET: SONUÇ
- YZ’yi yalnızca kullanan değil, **sorgulayarak** kullanan öğretmendir.
- Çıktıyı doğrular, kaynak ister, emin olmadığı bilgiyi kullanmaz.
- Öğrenci verisini korur; araçların yaş ve gizlilik koşullarını bilir.
- Öğrencisine “Bunu YZ mi yaptı?” yerine **“Bu doğru mu, kaynağı ne?”** diye sordurur.
> **AKILDA TUT** Akıcı dil ≠ doğru bilgi.
YAP: Önerileri tahtaya yazın: güncel bilgi, yerel bilgi, kaynak, hesap, kişiler hakkında bilgi.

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
- Halüsinasyon nedir?
- YZ matematikte ve kodda neden çok hızlı gelişiyor?
- Öğrencilerle bir aracı kullanmadan önce hangi üç ölçüte bakarsınız?
SOR: Halüsinasyon nedir?
CEVAP: YZ’nin gerçekte olmayan bilgi/kaynağı emin bir dille gerçekmiş gibi sunması.
SOR: YZ matematikte ve kodda neden çok hızlı gelişiyor?
CEVAP: Bunlar doğrulanabilir alanlar: İspatı Lean, kodu testler otomatik ve kesin kontrol eder; model her denemede anında geri bildirim alır.
SOR: Öğrencilerle bir aracı kullanmadan önce hangi üç ölçüte bakarsınız?
CEVAP: Yaş sınırı/kullanım koşulları, veri gizliliği ayarları, MEB etik düzenlemeleri (YAZEK).
