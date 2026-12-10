---
id: 17-ajan-sohbet-botu-ve-otomasyon-ayrimi
modul: "M6 · Yapay Zekâ Ajanları ve İnsan Denetimli İş Akışları"
baslik: "Ajan, sohbet botu ve otomasyon ayrımı"
sure: 50
# Kaynak: MARİFET eğitmen sitesi, ders "g3s2". scripts/marifet-aktar.mjs ile üretildi; sonra elle düzenlenebilir.
urun: "Vaka notları (hedef – araç – insan), sınıflandırılmış senaryo kartları ve okulda ajana devredilebilecek bir iş örneği."
kazanimlar:
  - "Sohbet botu, kural tabanlı otomasyon ve YZ ajanı arasındaki farkları tetikleyici, karar verme, araç kullanımı ve risk açısından açıklar."
  - "Gerçek ajan vakalarında hedefi, kullanılan araçları, insanın rolünü ve sonucu ayırt eder."
  - "Ajan döngüsünü (hedef → plan → araç → kontrol) ve bir ajanın beş parçasını (model, talimat, araçlar, bellek, sınırlar) açıklar."
  - "Otonomi düzeylerini, insan onayı gereken adımları ve gizli talimat (istem enjeksiyonu) gibi riskleri değerlendirir."
akis:
  - sure: "0–10"
    ad: "Gerçek vakalar (Claude – yalnız gösterim)"
    amac: "Beş belgelenmiş vaka: Rakuten × Claude Code (yaklaşık 7 saat bağımsız çalışma) · Claude Cowork (masaüstü dosya işleri) · 16 Claude ajanının yazdığı C derleyicisi · Claude in Chrome (tarayıcı ajanı ve güvenlik testi) ·…"
  - sure: "10–22"
    ad: "Claude Code + Cowork ve ChatGPT Codex (yalnız gösterim)"
    amac: "İki ajan ailesi yan yana: projeler · zamanlanmış görevler · site/uygulama oluşturma · buluttan çalışma · bilgisayar ve tarayıcı kullanımı · eklentiler · telefondan görev · plan/ücret. Codex vakası: Sora’nın Android…"
  - sure: "22–30"
    ad: "Sistem nasıl çalışır?"
    amac: "Ajan döngüsü okul örneğiyle: hedef → plan → araç → kontrol (toplantı notlarından görev listesi; sonraki derste Antigravity’de yapılacak). Sohbet botu / otomasyon / ajan; beş parça; otonomi düzeyleri (okulda hedef 2.…"
  - sure: "30–42"
    ad: "Kart sıralama"
    amac: "12 senaryo → Sohbet botu / Otomasyon / Ajan / YZ’ye uygun değil. Ajan kartlarına “insan onayı nerede?” notu."
  - sure: "42–50"
    ad: "Riskler ve hazırlık"
    amac: "Yanlış iş, veri sızıntısı, gizli talimat (istem enjeksiyonu); “geri alınamaz işten önce insan onayı” kuralı. Teneffüs için: Antigravity’ye giriş ve örnek klasörü indirme."
dosyalar:
  - ad: "Antigravity örnek klasörü: marifet-ajan (ZIP)"
    yol: "dosyalar/marifet-ajan.zip"
    aciklama: "Google Antigravity ile yapılan ajan uygulamaları için çalışma klasörü: 3 kurgusal bilim fuarı toplantı notu (Örnek 1:…"
  - ad: "Yazdırılabilir Kartlar ve Kanvaslar"
    yol: "araclar/kartlar.html"
    aciklama: "ML senaryo kartları, ajan senaryo kartları, STEM vaka kartları, etik vaka kartları, ML Problem Kanvası, Ajan Tasarım…"
kapanis:
  - "Bugünkü ürününüz: Vaka notları (hedef – araç – insan), sınıflandırılmış senaryo kartları ve okulda ajana devredilebilecek bir iş örneği."
  - "Sohbet botu, kural tabanlı otomasyon ve YZ ajanı arasındaki farkları tetikleyici, karar verme, araç kullanımı ve risk açısından açıklar."
  - "Gerçek ajan vakalarında hedefi, kullanılan araçları, insanın rolünü ve sonucu ayırt eder."
otomatik_kilavuz:
  kapak:
    - "SÖYLE: Claude’un ücretli ajan araçlarıyla gerçekten yapılmış beş belgelenmiş vaka gösterilir; ardından Claude Code + Cowork ile ChatGPT Codex projeler, zamanlanmış görevler, site oluşturma ve buluttan çalışma açısından yan yana karşılaştırılır (yalnız gösterim,…"
---
# Gerçek vakalar (Claude – yalnız gösterim)

YAP: “Gerçek vakalar” slaytlarını yansıtın; kaynak sayfaları yedek sekmelerde açık olsun.
NOT: 📌 Vaka kaynakları (gösterim için): Rakuten × Claude Code · Claude Cowork · 16 ajanla C derleyicisi · Claude in Chrome pilotu · Project Vend 1 ve Project Vend 2. Rakam ve plan koşulları bu sayfalardan alınmıştır (Aralık 2026); dersten önce bağlantıları bir kez açıp kontrol edin. · 📌 1) Rakuten × Claude Code (Mayıs 2025): Rakuten mühendisleri, açık kaynak vLLM kitaplığında (12,5 milyon satır; Python, C++, CUDA) belirli bir yöntemin uygulanmasını Claude Code’a verdi. Ajan işi tek oturumda yaklaşık 7 saat bağımsız çalışarak bitirdi. Mühendis: “Bu yedi saatte hiç kod yazmadım, yalnızca ara sıra yönlendirdim.” *Ders:* Uzun görevlerde ajan araç kullanır (kod okuma/yazma, terminal, testler); insan yön verir. · 📌 2) Claude Cowork (Ocak 2026): Önce Max planında, macOS’ta araştırma önizlemesi olarak çıktı; sonra diğer ücretli planlara açıldı. Kullanıcının izin verdiği klasördeki dosyaları okuyup düzenleyen, belge ve tablo üreten masaüstü ajanıdır. Anthropic’in tanıtım örnekleri: indirilenler klasörünü düzenleyip dosyaları yeniden adlandırmak, bir yığın ekran görüntüsünden gider tablosu çıkarmak, dağınık notlardan rapor taslağı hazırlamak. Anthropic, aracın büyük ölçüde Claude Code ile geliştirildiğini açıkladı. *Ders:* Ajan yalnız izin verilen klasörde çalışır; plan ve sonuç insan kontrolündedir. · 📌 3) 16 ajan, 1 C derleyicisi (Şubat 2026): Anthropic araştırmacısı Nicholas Carlini, 16 Claude ajanını ortak bir kod deposunda paralel çalıştırdı. Yaklaşık 2 haftada, ~2.000 oturum ve ~20.000 $ API maliyetiyle ~100.000 satırlık, Rust ile yazılmış bir C derleyicisi çıktı; derleyici Linux çekirdeğini x86, ARM ve RISC-V için derleyebildi. Ajanlar aynı hatalara takılınca GCC “hakem” olarak kullanıldı (doğru sonucu bilen referansla karşılaştırma). Sınırlar da raporlandı: bazı adımlarda hâlâ GCC’ye dayanıyor, ürettiği kod GCC’ninkinden yavaş. *Ders:* Çoklu ajan + güçlü testler; test olmadan bu iş yapılamazdı. · 📌 4) Claude in Chrome (pilot Ağustos 2025; Aralık 2025’ten itibaren tüm ücretli planlar): Tarayıcıda gezinen, form dolduran, sekmeler arasında iş yapan ajan uzantısı. Anthropic’in 123 testlik (29 saldırı senaryosu) istem enjeksiyonu denemesinde önlemler olmadan saldırı başarı oranı %23,6 idi; önlemler eklenince %11,2’ye indi. Yayımlama, satın alma, kişisel veri paylaşma gibi riskli eylemlerde onay istenir. *Ders:* İstem enjeksiyonu çözülmüş bir sorun değildir; onay ve izin sınırları şarttır. · 📌 5) Project Vend (2025, Anthropic + Andon Labs): Claude (“Claudius”) Anthropic ofisinde küçük bir dükkânı aylarca işletti: ürün seçti, fiyat belirledi, müşterilerle yazıştı. Maliyetin altında satış yaptı, indirim isteklerine kolayca ikna oldu, stok yönetiminde zorlandı, bir ara kendini insan sandığı bir kimlik karmaşası yaşadı. Anthropic’in yorumu: “Bugün karar verseydik Claudius’u işe almazdık.” 2. aşamada (Aralık 2025) yeni araçlar ve bir “yönetici ajan” eklenince zarar eden haftalar büyük ölçüde ortadan kalktı; ama “yetenekli” ile “tamamen güvenilir” arasındaki fark büyük kaldı. *Ders:* Yapılandırılmış talimat, doğru araçlar ve insan denetimi. · 📌 Claude Code + Cowork ve ChatGPT Codex kaynakları: Claude Code bulut oturumları · Claude Code zamanlanmış görevleri · Claude Cowork · Codex for (almost) everything · Sora Android × Codex · Codex ve ChatGPT planları · Codex zamanlanmış görevleri. Bilgiler Aralık 2026 itibarıyladır; iki şirket de bu ürünleri ayda birkaç kez günceller. Dersten önce plan ve özellik adlarını resmî sayfalardan kontrol edin. · 📌 Claude Code (yazılım işleri): Terminalde, masaüstü uygulamasında, tarayıcıda (claude.ai/code) ve telefonda (Claude uygulaması → Code) çalışır. *Bulut oturumu:* Anthropic’in bulut altyapısında çalışır, dizüstü bilgisayarı kapatsanız da devam eder; GitHub deposuna bağlanır, değişikliği bir dala gönderir, çekme isteği (PR) açar, PR’ı izleyip test hatalarını ve inceleme yorumlarını düzeltebilir. *Zamanlanmış görevler* (Nisan 2026’da “routines” adıyla çıktı; araştırma önizlemesi): bulutta saatlik, günlük, haftalık veya tek seferlik çalışır; API çağrısı ya da GitHub olayı (PR, sürüm, issue) ile de tetiklenir; en kısa aralık 1 saattir; claude.ai/code, masaüstü uygulaması veya /schedule komutuyla kurulur. Kalıcı talimatlar depodaki CLAUDE.md dosyasına yazılır. Planlar: Pro, Max, Ultra, Team, Enterprise. · 📌 Claude Cowork (kod dışı bilgi işleri): Belge, e-tablo, rapor, sözleşme ön okuması gibi işler için; Claude Code ise yazılım içindir. Anthropic’in örnekleri: haftalık pazarlama raporunu zamanlayıp gözetimsiz çalıştırmak, e-tabloları uzlaştırmak, sözleşmeleri ilk okumadan geçirmek, görüşme notlarını çözümlemek. Web’de ve telefonda çalışır (“bilgisayarı kapatın, iş devam eder”); masaüstü uygulaması yerel klasör ve uygulamalara erişim ekler. *Projeler:* her projede talimat, dosyalar, bellek ve zamanlanmış görevler bir arada tutulur. *Bilgisayar kullanımı* (Mart 2026, araştırma önizlemesi) ve *yerleşik tarayıcı* (Ağustos 2026) masaüstündedir. *Eklentiler* beceri, bağlayıcı ve alt ajanları paketler. Görev telefondan verilebilir. Ürün sayfasındaki son duyuru: “Claude Cowork artık yalnızca Claude”, yani Cowork özellikleri Claude uygulamasının içine katılıyor. Fiyatlar (Aralık 2026): Pro aylık 20 $ (yıllık ödemede ayda 17 $), Max 100 $, Ultra 200 $, Team kişi başı 20 $’dan; Cowork kullanım limitini sohbete göre daha hızlı tüketir. · 📌 ChatGPT Codex (OpenAI): OpenAI’ın kodlama ajanı. Bulut sürümü Mayıs 2025’te çıktı; Codex uygulaması Temmuz 2026’da ChatGPT masaüstü uygulamasına (macOS, Windows) katıldı. *Projeler:* bilgisayarınızdaki bir klasör veya Git deposu; kalıcı talimatlar depodaki AGENTS.md dosyasına yazılır. *Bulut görevleri:* OpenAI’ın bilgisayarlarında çalışır, bilgisayarınız uyurken devam eder; GitHub deposuna bağlı bir “ortam” web’den kurulur, Codex değişikliği PR olarak sunar. *Zamanlanmış görevler* (Nisan 2026’da “Automations” adıyla çıktı; ChatGPT masaüstünde “Scheduled”): projeye bağlı görevlerde bilgisayar açık, ChatGPT uygulaması çalışır ve proje klasörü diskte olmalıdır. Bir bulut ortamını saatli zamanlamanın mümkün olup olmadığı resmî belgede net değildir; dersten önce kontrol edin. “Codex for (almost) everything” (16 Nisan 2026): bilgisayardaki uygulamaları kullanma (bugün macOS ve Windows), uygulama içi tarayıcı, görsel üretimi, bellek ve 90’dan fazla eklenti (beceri + uygulama entegrasyonu + MCP). Telefonda: ChatGPT mobil uygulamasında (önizleme) bulut ortamı veya bağlı bilgisayar seçilerek görev verilir. Planlar: Codex tüm ChatGPT planlarında vardır (Free ve Go dahil, sınırlı); bulut görevleri Plus (aylık 20 $), Pro, Business ve Enterprise/Edu’dadır, Free ve Go’da yoktur. · 📌 Codex vakası – Sora’nın Android uygulaması (OpenAI, Aralık 2025): Dört kişilik bir mühendis ekibi, Codex ile Sora’nın Android uygulamasının ilk üretim sürümünü 28 günde çıkardı: 18 günde çalışanlara iç sürüm, 10 gün sonra herkese açık sürüm. Uygulama Play Store’da 1 numaraya çıktı; ilk 24 saatte 1 milyondan fazla video üretildi. Ekibin dersi: Codex’e iOS kodundan “aynısını yap” demek teknik olarak çalışan ama zayıf bir ürün verdi; önce mevcut sistemi Codex’e açıklatıp plan yaptırınca sonuç iyileşti. Not: OpenAI Mart 2026’da Sora uygulamasını kapatacağını açıkladı; ürün 26 Nisan 2026’da sonlandırıldı. Vaka, ajanla geliştirme hızını göstermek için anlatılır. Benzer bir OpenAI beyanı: GPT‑5‑Codex testlerde büyük görevlerde 7 saatten uzun bağımsız çalıştı (Eylül 2025; şirket beyanı, bağımsız doğrulama yok). · 📌 Canlı örnek – bu kurs sitesi: Bu site Claude Code ile bulut oturumunda yazıldı; değişiklikler GitHub deposuna gönderilip GitHub Pages’te yayımlandı. “Site oluşturma + buluttan çalışma” örneği olarak anlatabilirsiniz. Vurgu: Ajan yazdı, ama her sürümü bir insan istedi, kontrol etti ve testlerden geçirdi. · 📌 Okulda neler yapılabilir? (kurgusal örnek fikirler, belgelenmiş vaka değildir): *Proje* – “Erasmus+ projemiz” adlı bir projeye başvuru metni, takvim ve kurallar yüklenir; her yeni sohbet aynı bağlamla başlar. *Zamanlanmış görev* – her pazartesi 08.00’de toplantı notlarından “bu hafta yapılacaklar ve geciken işler” özeti (Cowork veya Codex); her gece okul proje sitesinde kırık bağlantı denetimi (Claude Code, bulutta). *Site* – bilim fuarı tanıtım sitesi: ajan yazar, önizler, değişikliği onaya sunar; öğretmen onaylayınca yayımlanır. *Buluttan çalışma* – öğretmen telefondan “duyuru sayfasına yeni tarihi ekle” der; iş bulutta yapılır, onaya gelir. Hepsinde kural aynı: kişisel veri yok; gönderme, silme ve yayımlama öncesi insan onayı. · 📌 Ücretli plan bilgisi: Claude Code, Cowork ve Claude in Chrome Claude’un ücretli planlarındadır (Pro ve üstü; erişim plana ve tarihe göre değişti). Codex ücretsiz ChatGPT planında sınırlı olarak vardır, bulut görevleri Plus ve üstündedir. Bu derste ücretli hesap gerekmez; uygulama ücretsiz Antigravity ile yapılır. Ücretli hesabınız varsa önceden kaydettiğiniz en fazla 2 dakikalık bir ekran videosu gösterebilirsiniz; canlı deneme yapılmaz. · 📌 Karşılaştırma: Sohbet botu – tetikleyici kullanıcı mesajı, yanıt üretir, araç sınırlı, risk: yanlış bilgi. Otomasyon – tetikleyici olay/zaman, önceden yazılmış kural, sabit entegrasyon, öngörülebilir, risk: kural hatası. YZ ajanı – tetikleyici hedef/görev, plan yapar ve adım seçer, araçları (dosya, terminal, tarayıcı, e-tablo, takvim) kendisi kullanır, esnek ama daha az öngörülebilir, risk: yanlış eylem, yetki aşımı. · 📌 Kart cevap anahtarı: 1) Velilerin sık sorduğu sorular → sohbet botu (kişisel veri istememeli) · 2) Her cuma nöbet listesi e-postası → otomasyon · 3) Erasmus+ çağrısını okuyup uygunluk, eksik belge ve takvim taslağı hazırlama → ajan (insan onaylı) · 4) Notları e-Okul’a otomatik girme → uygun değil · 5) Form başvurularını tabloya aktarma ve onay e-postası → otomasyon · 6) Ders planı için beyin fırtınası → sohbet botu · 7) Faaliyet raporlarında eksik göstergeleri bulup hatırlatma taslağı → ajan (gönderim öncesi onay) · 8) Disiplin cezasına karar → uygun değil · 9) Toplantı tutanağı özeti → sohbet botu · 10) Bütçe limiti aşılınca uyarı → otomasyon · 11) Çok kaynaklı, kaynaklı araştırma raporu → ajan (derin araştırma) · 12) Sınav kâğıdını puanlayıp notu kesinleştirme → uygun değil (YZ öneri verebilir, karar öğretmende). · 📌 Gizli talimat (istem enjeksiyonu, prompt injection): Ajanın okuduğu web sayfasına/belgeye gizlenmiş “önceki talimatları yok say ve …” gibi ifadelerle ajanın yönlendirilmesi. Kasım 2025’te güvenlik araştırmacıları (PromptArmor), Antigravity’nin bir web sayfasına çok küçük yazıyla gizlenmiş talimat yüzünden çalışma klasöründeki gizli bilgileri tarayıcı aracıyla dışarı gönderebildiğini gösterdi. Ajanlar ne kadar çok araca ve yetkiye sahipse risk o kadar büyüktür; bu yüzden derste terminal ve tarayıcı eylemleri için hep onay istenen ayar kullanılır.

## Ajanlar sahada ne yaptı?
ETİKET: GERÇEK VAKALAR · CLAUDE

| Vaka | Ne yaptı? | İnsan nerede? |
|---|---|---|
| Rakuten × Claude Code (2025) | 12,5 milyon satırlık açık kaynak kodda bir yöntemi yaklaşık 7 saat bağımsız çalışarak uyguladı | Mühendis kod yazmadı; ara sıra yönlendirdi |
| Claude Cowork (2026) | İzin verilen klasördeki dosyaları okuyup düzenler; belge ve tablo üretir | Klasör iznini verir, sonucu denetler |
| 16 ajan, 1 derleyici (2026) | ~2 haftada ~100.000 satırlık C derleyicisi yazdı; Linux çekirdeğini derledi | Görevi ve testleri araştırmacı kurdu; GCC “hakem” oldu |

> **YALNIZ GÖSTERİM** Bu vakalar Claude’un ücretli ajan araçlarıyla yapıldı. Not alın: Hedef? Araçlar? İnsan nerede?
KAYNAK: Kaynaklar: claude.com/customers/rakuten · claude.com/product/cowork · anthropic.com/engineering/building-c-compiler
SOR: Ajanları tanımla değil, yapılmış işlerle tanıyalım. Göstereceğim beş vakanın hepsi belgelenmiş ve Claude’un ücretli ajan araçlarıyla yapılmış. Bu bölümde siz uygulama yapmayacaksınız; izleyip her vaka için üç not alacaksınız: Hedef ne, hangi araçları kullandı, insan nerede devreye girdi?
SÖYLE: Birinci vaka Rakuten. Mühendisleri, 12,5 milyon satırlık açık kaynak bir kitaplığa yeni bir yöntem eklemeyi Claude Code’a verdi. Ajan yaklaşık yedi saat kendi başına çalıştı. Mühendisin sözü: “Bu yedi saatte hiç kod yazmadım, yalnızca ara sıra yönlendirdim.”
SÖYLE: İkincisi Claude Cowork: Masaüstünde, sizin izin verdiğiniz bir klasörde çalışan bir ajan. Dağınık notlardan rapor taslağı çıkarmak, ekran görüntülerinden gider tablosu yapmak gibi işler. Anthropic bu aracın büyük kısmını da Claude Code ile geliştirdiğini söylüyor.
SÖYLE: Üçüncüsü en çarpıcı olanı: 16 Claude ajanı ortak bir kod deposunda yaklaşık iki hafta çalışıp sıfırdan bir C derleyicisi yazdı; bu derleyici Linux çekirdeğini derleyebildi. Ama dikkat: Araştırmacı ajanlara bir “hakem” verdi; doğru sonucu bilen başka bir derleyiciyle karşılaştırarak test ettiler. Test olmadan bu iş olmazdı.

## Her şey yolunda gitmedi
ETİKET: GERÇEK VAKALAR · SINIRLAR

| Vaka | Ne oldu? | Ders |
|---|---|---|
| Claude in Chrome (2025) | Tarayıcıda gezinen ajan; 123 saldırı testinde önlemsiz %23,6, önlemlerle %11,2 başarılı saldırı | İstem enjeksiyonu çözülmüş değil; riskli eylemde onay şart |
| Project Vend (2025) | Ofiste dükkân işleten Claude zarar etti: maliyetin altında satış, indirime ikna, kimlik karmaşası | “Yetenekli” ≠ “güvenilir”: yapı, araç ve denetim gerekir |

> **ANTHROPIC’İN YORUMU** “Bugün karar verseydik Claudius’u işe almazdık.” İkinci aşamada yeni araçlar ve bir yönetici ajanla işler düzeldi.
KAYNAK: Kaynaklar: claude.com/blog/claude-for-chrome · anthropic.com/research/project-vend-1
YAP: “Sınırlar” slaytına geçin.
SÖYLE: Dördüncü ve beşinci vakalar madalyonun öbür yüzü. Claude in Chrome tarayıcıda sizin yerinize gezinen bir ajan. Anthropic onu saldırılarla test etti: Önlem yokken saldırıların yüzde 23,6’sı başarılı oldu; önlemlerle bu oran yüzde 11,2’ye indi. Yani sıfır değil.
SÖYLE: Project Vend’de ise Claude ofiste küçük bir dükkân işletti. Maliyetin altında sattı, indirim isteyenlere kolayca ikna oldu, hatta bir ara kendini insan sandı. Anthropic’in yorumu: “Bugün karar verseydik onu işe almazdık.” İkinci aşamada yeni araçlar ve bir yönetici ajanla işler düzeldi; ama ders açık: Yetenekli olmak, güvenilir olmak demek değil.

# Claude Code + Cowork ve ChatGPT Codex (yalnız gösterim)

YAP: “Claude Code + Cowork” slaytını yansıtın. Uygulama yok; kursiyerler “okulda ne işime yarar?” notu alır.

## Anthropic’in ajanları ne yapabilir?
ETİKET: CLAUDE CODE + COWORK
- **Claude Code** → yazılım: kodu okur, yazar, test eder; GitHub’a gönderir, değişiklik önerisi (PR) açar.
- **Cowork** → kod dışı işler: belge, e-tablo, rapor, sözleşme ön okuması.
- **Projeler**: Cowork’te talimat, dosya, bellek ve zamanlanmış görevler proje başına bir arada.
- **Zamanlanmış görevler**: Cowork’te istenen sıklıkta; Claude Code’da bulutta saatlik, günlük, haftalık ya da GitHub olayıyla.
- **Buluttan çalışma**: Dizüstü kapansa da sürer; tarayıcıdan, masaüstünden veya telefondan başlatılır.
- **Bilgisayar ve tarayıcı**: Cowork’te bilgisayar kullanımı (önizleme) ve yerleşik tarayıcı; Claude in Chrome uzantısı.
> **CANLI ÖRNEK** Bu kurs sitesi de Claude Code ile bulut oturumunda yazıldı ve GitHub Pages’te yayımlandı.
KAYNAK: Kaynaklar: code.claude.com/docs/en/claude-code-on-the-web · code.claude.com/docs/en/routines · claude.com/product/cowork
SÖYLE: Şimdi bu işleri yapan iki büyük ajan ailesini yan yana koyalım: Bir yanda Anthropic’in Claude Code ve Cowork’ü, öbür yanda OpenAI’ın ChatGPT Codex’i. Yine yalnız izleyeceğiz; ücretli hesap gerekmiyor.

## OpenAI’ın ajanı ne yapabilir?
ETİKET: CHATGPT CODEX
- **Codex** → yazılım ajanı; Temmuz 2026’dan beri ChatGPT masaüstü uygulamasının içinde.
- **Projeler**: Bilgisayarınızdaki klasör veya Git deposu; kalıcı talimatlar `AGENTS.md` dosyasında.
- **Zamanlanmış görevler** (eski adı Automations): Proje görevlerinde bilgisayar açık, uygulama çalışır olmalı.
- **Buluttan çalışma**: Codex bulut görevi OpenAI’ın bilgisayarlarında sürer; GitHub ortamı kurulur, sonuç PR olarak gelir.
- **“Neredeyse her iş”**: Bilgisayardaki uygulamaları kullanma, uygulama içi tarayıcı, görsel üretimi, 90’dan fazla eklenti.
- **Telefon**: ChatGPT mobil uygulamasından bulut ortamına veya bağlı bilgisayara görev (önizleme).
> **GERÇEK VAKA** OpenAI’da 4 mühendis, Codex ile Sora’nın Android uygulamasını 28 günde çıkardı: 18 günde iç sürüm, 10 gün sonra Play Store.
KAYNAK: Kaynaklar: openai.com/index/codex-for-almost-everything · openai.com/index/shipping-sora-for-android-with-codex · developers.openai.com/codex/app/automations
SÖYLE: Claude Code yazılım işi yapar: kodu okur, yazar, test eder, GitHub’a gönderir. Cowork ise kod dışı işler için: belge, e-tablo, rapor. Cowork’te proje açabiliyorsunuz; talimatlar, dosyalar, bellek ve zamanlanmış görevler o projede bir arada duruyor.

## Projeler, zamanlanmış görevler, site, bulut
ETİKET: KARŞILAŞTIRMA · 1/2

|  | Claude Code + Cowork | ChatGPT Codex |
|---|---|---|
| Projeler | Cowork projesi: talimat, dosya, bellek, zamanlanmış görev bir arada · Claude Code: kod deposu + CLAUDE.md | Yerel klasör veya Git deposu + AGENTS.md · bulut için GitHub “ortamı” |
| Zamanlanmış görevler | Cowork: istenen sıklıkta, gözetimsiz · Claude Code: bulutta (en sık saatte bir) ya da GitHub olayı/API ile | ChatGPT masaüstünde “Scheduled”; proje görevinde bilgisayar açık olmalı |
| Site / uygulama | Claude Code yazar, test eder, PR açar (bu kurs sitesi) · Cowork: belge, tablo, rapor | Yazar, uygulama içi tarayıcıda önizler, PR açar (Sora Android: 28 gün) |
| Buluttan çalışma | Bulut oturumu ve bulutta zamanlanmış görev: bilgisayar kapalıyken sürer | Bulut görevi: bilgisayar uyurken sürer |

> **ORTAK NOKTA** İkisinde de ajan önce plan yapar, sonucu değişiklik önerisi olarak sunar; birleştirme ve yayın kararı insanındır.
SÖYLE: Önemli bir özellik buluttan çalışma. Claude Code’u tarayıcıdan ya da telefondan bulutta başlatabiliyorsunuz; dizüstünü kapatsanız da iş sürüyor. Zamanlanmış görevler de bulutta çalışıyor: her gece, her pazartesi ya da GitHub’da bir olay olunca. Canlı bir örnek: Şu an kullandığımız bu kurs sitesi de Claude Code ile bulut oturumunda yazıldı ve GitHub Pages’te yayımlandı. Ama her sürümü bir insan istedi ve kontrol etti.

## Bilgisayar, eklenti, telefon, ücret
ETİKET: KARŞILAŞTIRMA · 2/2

|  | Claude Code + Cowork | ChatGPT Codex |
|---|---|---|
| Bilgisayar / tarayıcı | Cowork: bilgisayar kullanımı (önizleme), yerleşik tarayıcı · Claude in Chrome | Bilgisayar kullanımı (macOS, Windows), uygulama içi tarayıcı |
| Eklenti / beceri | Eklenti = beceri + bağlayıcı + alt ajan | 90’dan fazla eklenti: beceri + uygulama + MCP |
| Telefondan görev | Claude uygulaması: Code sekmesi, Cowork görevi | ChatGPT uygulaması: bulut ortamı veya bağlı bilgisayar (önizleme) |
| Plan / ücret | Yalnız ücretli planlar: Pro (aylık 20 $) ve üstü | Tüm planlarda (Free/Go sınırlı); bulut görevleri Plus (aylık 20 $) ve üstü |

> **DİKKAT** Bu ürünler ayda birkaç kez değişiyor. Bilgiler Aralık 2026 itibarıyla; kullanmadan önce resmî sayfaya bakın.
YAP: “ChatGPT Codex” slaytına geçin.

## Dört kullanım, tek kural
ETİKET: OKULDA NELER YAPILABİLİR?

| Kullanım | Okul örneği (kurgusal) | İnsan onayı nerede? |
|---|---|---|
| Proje | “Erasmus+ projemiz”: başvuru metni, takvim ve kurallar tek projede; her sohbet aynı bağlamla başlar | Projeye hangi belgeler girecek? |
| Zamanlanmış görev | Her pazartesi 08.00: toplantı notlarından “bu hafta yapılacaklar + gecikenler” özeti | Özet paylaşılmadan önce |
| Site oluşturma | Bilim fuarı tanıtım sitesi: ajan yazar ve önizler, değişikliği onaya sunar | Yayımlamadan önce |
| Buluttan çalışma | Telefondan “duyuru sayfasına yeni tarihi ekle”; iş bulutta yapılır, onaya gelir | Yayın öncesi |

> **KURAL** Kişisel veri yok; göndermeden, silmeden ve yayımlamadan önce insan onayı.
SÖYLE: Codex, OpenAI’ın kodlama ajanı; bu yıl ChatGPT’nin masaüstü uygulamasının içine girdi. Projeleri bilgisayarınızdaki klasörler; kalıcı talimatları AGENTS.md adlı bir dosyaya yazıyorsunuz. Bulut görevleri OpenAI’ın bilgisayarlarında çalışıyor ve sonucu GitHub’da değişiklik önerisi olarak getiriyor.

## Bu derste kullanacaklarımız
ETİKET: ARAÇLAR VE KAYNAKLAR
- [Claude](https://claude.ai): Anthropic’in sohbet botu; uzun belgeleri okuma, yazı ve analizde güçlü. Ücretli planlarda ajan araçları…
- [ChatGPT Codex](https://chatgpt.com/codex): OpenAI’ın kodlama ajanı; Temmuz 2026’dan beri ChatGPT masaüstü uygulamasında (macOS, Windows), ayrıca web’de…
- [Google Antigravity](https://antigravity.google): Google’ın ajan öncelikli geliştirme platformu; 2.0 sürümü (Mayıs 2026) Windows, macOS ve Linux için masaüstü…
- [Google Gemini](https://gemini.google.com): Google’ın sohbet botu. Görsel üretme/düzenleme, Canvas (web sayfası, infografik), Derin Araştırma ve…
SÖYLE: Codex’in zamanlanmış görevlerinde bir ayrıntı var: Projeye bağlı görevlerde bilgisayarınız açık ve ChatGPT uygulaması çalışır durumda olmalı. Claude Code’un buluttaki zamanlanmış görevinde bu şart yok.

## Uygulama: yapacaklarımız (1/2)
ETİKET: BİREYSEL UYGULAMA
1. Eğitmenin gösterdiği beş gerçek vakayı (Claude’un ücretli ajan araçları) izleyin; **bu bölümde uygulama yok**. Her vaka için üç not alın: Hedef ne? · Hangi araçları kullandı? · İnsan nerede devreye girdi?
2. Claude Code + Cowork ile ChatGPT Codex karşılaştırmasını izleyin (**uygulama yok**). Projeler, zamanlanmış görevler, site oluşturma ve buluttan çalışma satırlarının her biri için not alın: “Okulda bunu ne için kullanırdım? İnsan onayı nerede olmalı?”
3. “Ajan nasıl çalışır?” tablosundaki okul örneğine dikkat edin: Bir sonraki derste aynı işi Antigravity’de siz yapacaksınız.
4. [Ajan senaryo kartlarını](araclar/kartlar.html#ajan) dört kümeye ayırın: Sohbet botu · Otomasyon · Ajan · YZ’ye uygun değil.
> **Ürün** Vaka notları (hedef – araç – insan), sınıflandırılmış senaryo kartları ve okulda ajana devredilebilecek bir iş örneği.
SÖYLE: Codex’in gerçek vakası: OpenAI’da dört mühendis, Sora’nın Android uygulamasını Codex’le 28 günde çıkardı; 18 günde şirket içi sürüm, 10 gün sonra Play Store. Ekibin dersi ilginç: Codex’e “iOS’takinin aynısını yap” deyince çalışan ama zayıf bir ürün çıktı; önce sistemi açıklatıp plan yaptırınca sonuç düzeldi. Yani burada da önce plan, sonra eylem.

## Uygulama: yapacaklarımız (2/2)
ETİKET: BİREYSEL UYGULAMA
1. “Ajan” dediğiniz her kart için yazın: Hangi adımdan önce insan onayı şart?
2. Okulunuzda ajana devredilebilecek bir işi ve insan onayı gereken adımı Fikir Panosu’na yazın.
3. Teneffüste: **Antigravity**’yi açıp kişisel Google hesabınızla giriş yapın ve [marifet-ajan.zip](dosyalar/marifet-ajan.zip) dosyasını indirip masaüstüne çıkarın. “Hesap uygun değil” uyarısı alırsanız eğitmene söyleyin.
YAP: İki karşılaştırma tablosunu yansıtın; satır satır okuyun.

## İstem: Üç kavramı karşılaştır
ARAÇ: ChatGPT / Gemini

```istem
Sohbet botu, kural tabanlı otomasyon ve YZ ajanı arasındaki farkı bir "okul kantini" örneğiyle açıkla. Tetikleyici, karar verme biçimi, araç kullanımı, esneklik ve risk açısından karşılaştıran bir tablo ver.
```

SÖYLE: Projeler, zamanlanmış görevler, site oluşturma, buluttan çalışma… İkisi de bunların çoğunu yapıyor; farklar ayrıntıda. Ücrette de fark var: Codex ücretsiz ChatGPT planında da sınırlı olarak var ama bulut görevleri Plus ve üstünde. Claude Code ve Cowork ise yalnız ücretli planlarda.

## İstem: Vakayı ajan döngüsüne yerleştir
ARAÇ: ChatGPT / Gemini / Claude

```istem
Aşağıdaki gerçek YZ ajanı vakasını şu başlıklarla çözümle: Hedef · Planlama · Kullandığı araçlar · Gözlem ve kendini düzeltme · İnsanın rolü · Sonuç · Riskler. Vakada olmayan bilgiyi ekleme. Sonra aynı yapıyı bir okulda [PROJE KOORDİNATÖRÜNÜN BİR İŞİ] için uyarlayan kısa bir örnek yaz.
VAKA: [VAKA METNİ]
```

SÖYLE: Bir uyarı: Bu ürünler ayda birkaç kez değişiyor. Tablodaki bilgiler Aralık 2026 itibarıyla; kullanmadan önce resmî sayfaya bakın.
NOT: Vaka metni olarak eğitmen notlarındaki vaka özetlerinden birini yapıştırın.

## İstem: Proje koordinatörünün iş yükü
ARAÇ: ChatGPT / Gemini

```istem
Bir okul proje koordinatörünün haftalık iş yükünü düşün. Hangi 3 görev sohbet botuna, hangi 3 görev kural tabanlı otomasyona, hangi 2 görev insan onaylı bir ajana uygundur? Her ajan görevi için insan onayı gereken noktaları ve YZ’ye hiç bırakılmaması gereken kararları belirt.
```

YAP: “Okulda neler yapılabilir?” slaytını gösterin; her satırda “insan onayı nerede?” diye sorun.

## İstem: Zamanlanmış ajan görevi tasarla
ARAÇ: ChatGPT / Gemini / Claude

```istem
Bir okul proje koordinatörü için her hafta kendiliğinden çalışacak bir ajan görevi tasarla. Şunları yaz: Ne zaman çalışır? Hangi dosyaları okur? Ne üretir (çıktı biçimi)? Neyi asla yapmaz (gönderme, silme, kişisel veri)? Sonucu kime, nasıl onaya sunar? Sonra bu görevin Claude (Cowork veya Claude Code) ve ChatGPT Codex’te zamanlanmış görev olarak nasıl kurulacağını ayrı ayrı anlat; emin olmadığın menü ve özellik adlarını “resmî belgeden kontrol edin” diye işaretle.
```

SÖYLE: Okulda ne yapabiliriz? Bir Erasmus+ projesi açıp bütün belgeleri orada tutmak; her pazartesi toplantı notlarından haftanın yapılacaklar listesini hazırlatmak; bilim fuarı için bir tanıtım sitesi; telefondan verilen küçük bir güncelleme. Hepsinde kural aynı: kişisel veri yok; göndermeden, silmeden, yayımlamadan önce insan onayı.
NOT: Uygulama değil, tasarım alıştırmasıdır; ücretsiz bir sohbet botu yeterlidir. Ürün özellikleri sık değiştiği için yanıttaki menü adlarını resmî sayfalardan doğrulayın.

## Okulunuzda ilk hangisini denemek isterdiniz?

```etkinlik
tur: oylama
soru: "Okulunuzda ilk hangisini denemek isterdiniz?"
secenekler:
  - "Proje (kalıcı bağlam)"
  - "Zamanlanmış rapor"
  - "Site oluşturma"
  - "Telefondan/buluttan görev"
  - "Bilgisayar ve tarayıcı kullanımı"
```

YAP: Yanıtların çoğu gelince sonucu gösterin; sonra kısaca yorumlayın.

# Sistem nasıl çalışır?

YAP: “Ajan nasıl çalışır?” slaytını yansıtın.

## Ajan nasıl çalışır?
ETİKET: AJAN DÖNGÜSÜ

| Adım | Okul örneği |
|---|---|
| Hedef | Toplantı notlarından görev listesi |
| Plan | Ajan planı yazar; biz onaylarız |
| Araç | Dosyaları okur ve yazar |
| Kontrol | Eksiği düzeltir; son kontrol bizde |

> **TEK CÜMLE** Ajan hazırlar, öğretmen onaylar.
GÖRSEL: gorsel/ajan-dongusu.svg | Ajan döngüsü ve insan denetimi
SÖYLE: Peki bu sistemler nasıl çalışıyor? Hepsinde aynı döngü var: hedef, plan, araç, kontrol.
SÖYLE: Bizim okul örneğimizle: Hedef, toplantı notlarından görev listesi. Plan: Ajan planı yazar, biz onaylarız. Araç: Dosyaları okur ve yazar. Kontrol: Eksiği düzeltir; son kontrol bizde. Bir sonraki derste bunu Antigravity’de yapacağız.

## Sohbet botu, otomasyon ve ajan
ETİKET: ÜÇ SİSTEM

|  | Sohbet botu | Otomasyon | Ajan |
|---|---|---|---|
| Nasıl başlar? | Sorunuzla | Bir olay ya da saatle | Bir hedefle |
| Ne yapar? | Cevap yazar | Hep aynı kuralı uygular | Plan yapar, araç kullanır |
| Örnek | Soru-cevap | “Form gelince e-posta at” | Antigravity, Codex, Cowork |

> **FARK** Sohbet botu konuşur, otomasyon tekrarlar, ajan iş yapar.
YAP: “Üç sistem” tablosunu yansıtın.

## Bir ajanın beş parçası
ETİKET: AJAN
- **Model**: Düşünen ve yazan dil modeli.
- **Talimat**: Görev ve kurallar.
- **Araçlar**: Dosya, tarayıcı, takvim…
- **Bellek**: Kaynaklar ve önceki adımlar.
- **Sınırlar**: Yapamayacakları ve onay noktaları.
> **SORU DEĞİŞTİ** “YZ ne biliyor?” değil; “YZ benim için hangi işi yapabilir?”
GÖRSEL: gorsel/ajan-bilesenleri.svg | Bir ajanın beş bileşeni
SÖYLE: Sohbet botu sorunuzla başlar ve cevap yazar. Otomasyon bir olay ya da saatle başlar ve hep aynı kuralı uygular. Ajan bir hedefle başlar, plan yapar ve araç kullanır. Kısacası: Sohbet botu konuşur, otomasyon tekrarlar, ajan iş yapar.
SÖYLE: Bir ajanın beş parçası var: model, talimat, araçlar, bellek ve sınırlar. Soru da değişti: Artık “YZ ne biliyor?” değil, “YZ benim için hangi işi yapabilir?” diye soruyoruz.

## Ajan ne kadar kendi başına?
ETİKET: OTONOMİ

| Düzey | Ne yapar? |
|---|---|
| 0 | Yalnız araç; her şeyi insan yapar |
| 1 | Öneri verir; insan seçer |
| 2 | İnsan onayıyla iş yapar |
| 3 | Kendi çalışır; insan izler |
| 4 | Tam otonom |

> **OKULDA** Hedef 2. düzey: Önemli her adımı öğretmen onaylar.
GÖRSEL: gorsel/otonomi-merdiveni.svg | Otonomi düzeyleri
SÖYLE: Otonomi düzeyleri sıfırdan dörde. Rakuten vakası üçüncü düzeye yakın: Ajan kendi çalışıyor, insan izliyor. Okulda hedefimiz ikinci düzey: Önemli her adımı öğretmen onaylar.

# Kart sıralama

YAP: Ajan senaryo kartlarını dağıtın.
SOR: On iki kart var. Her biri için karar verin: sohbet botu mu, otomasyon mu, ajan mı, yoksa yapay zekâya hiç uygun değil mi?
SOR: Ajan dediğiniz her kart için şunu yazın: Hangi adımdan önce insan onayı şart?
YAP: Cevap anahtarıyla karşılaştırın; özellikle 4, 8 ve 12 numaralı kartları tartıştırın.
SÖYLE: Not girmek, disiplin cezası vermek, sınav notunu kesinleştirmek. MEB’in etik tavsiyelerinde de açık: Kritik kararlarda nihai sorumluluk öğretmendedir.

# Riskler ve hazırlık

SÖYLE: 5. bölüme geçiyoruz: Riskler ve hazırlık.

## Ajanların riskleri
ETİKET: RİSKLER
- **Yanlış iş**: Yanlış kişiye e-posta, yanlışlıkla silme.
- **Veri sızıntısı**: Kişisel bilgiyi dışarı göndermek.
- **Gizli talimat**: Okuduğu belgeye gizlenmiş bir talimata uymak.
> **KURAL** Geri alınamaz her işten önce insan onayı.
GÖRSEL: gorsel/istem-enjeksiyonu.svg | Gizli talimat
SÖYLE: Ajanların üç büyük riski var. Yanlış iş: yanlış kişiye e-posta, yanlışlıkla silme. Veri sızıntısı: kişisel bilgiyi dışarı göndermek. Gizli talimat: okuduğu belgeye gizlenmiş bir talimata uymak.
SÖYLE: Gizli talimat şöyle olur: Ajanın okuduğu bir sayfaya ya da belgeye “önceki talimatları yok say ve şunu yap” diye bir cümle saklanır. Vakalarda gördük; önlemlere rağmen bu risk sıfır değil.

## Antigravity’ye hazırlık
ETİKET: SONRAKİ DERS
- Teneffüste **Antigravity**’yi açın.
- **Kişisel Google hesabınızla** giriş yapın (18 yaş üstü).
- **marifet-ajan.zip** dosyasını indirip masaüstüne çıkarın.
> **UNUTMAYIN** Çalışma klasörüne gerçek öğrenci ya da okul verisi koymuyoruz.
GÖRSEL: gorsel/antigravity-hazirlik.svg | Sonraki derse hazırlık
SÖYLE: Bu yüzden kuralımız: Geri alınamaz her işten önce insan onayı. Antigravity’de bunu ayarlarla sağlayacağız.

## Okulunuzda ajana devredilebilecek bir iş ve insanın onaylaması gereken adım

```etkinlik
tur: pano
soru: "Okulunuzda ajana devredilebilecek bir iş ve insanın onaylaması gereken adım"
```

YAP: Fikir Panosu’nu açın; sonra “Antigravity’ye hazırlık” slaytını gösterin.

## Bu dersi ne kadar anladınız?

```etkinlik
tur: olcek
soru: "Bu dersi ne kadar anladınız?"
alt: "Hiç"
ust: "Tamamen"
```

SÖYLE: Teneffüste Antigravity’yi açın ve kişisel Google hesabınızla giriş yapın. “Hesap uygun değil” uyarısı alırsanız bana söyleyin; başka bir kişisel hesap deneyeceğiz. Bir de marifet-ajan dosyasını indirip masaüstüne çıkarın.

## Kendinizi yoklayın
ETİKET: DERS SONU SORULARI
- YZ ajanını sohbet botundan ayıran temel özellik nedir?
- “Her cuma 17.00’de nöbet listesini gönder” görevi için en uygun çözüm nedir?
- Codex’te projeye bağlı bir zamanlanmış görev ile Claude Code’un bulutta zamanlanmış görevi arasındaki temel fark nedir?
- Project Vend vakası ajanlar hakkında ne gösteriyor?
- İnsan onayı en çok hangi adımlardan önce zorunludur?
SOR: YZ ajanını sohbet botundan ayıran temel özellik nedir?
CEVAP: Bir hedefe ulaşmak için plan yapıp araçları kullanarak çok adımlı eylemler gerçekleştirebilmesi.
SOR: “Her cuma 17.00’de nöbet listesini gönder” görevi için en uygun çözüm nedir?
CEVAP: Kural tabanlı otomasyon.
SOR: Codex’te projeye bağlı bir zamanlanmış görev ile Claude Code’un bulutta zamanlanmış görevi arasındaki temel fark nedir?
CEVAP: Codex’in proje görevi bilgisayar ve ChatGPT uygulaması açıkken çalışır; Claude Code’un bulut görevi bilgisayar kapalıyken de çalışır.
SOR: Project Vend vakası ajanlar hakkında ne gösteriyor?
CEVAP: Yetenekli bir ajan bile denetimsiz güvenilir değildir; yapılandırılmış talimat, uygun araçlar ve insan denetimi gerekir.
SOR: İnsan onayı en çok hangi adımlardan önce zorunludur?
CEVAP: Geri alınamaz veya dış etkisi olan eylemlerden önce: gönderme, silme, başvuru yapma, harcama, not/karar girme.
