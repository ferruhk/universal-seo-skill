# Performance / Core Web Vitals Referansı

## Amaç
SITE'nin sayfa hızı ve Core Web Vitals durumunu ölçmek: lab (Lighthouse) + field (CrUX) verisini ayırt ederek, kanıta dayalı 0-100 performans skoru üretmek ve darboğazları LCP alt-parçalarına kadar teşhis etmek. Full modda ölçüm TEK sayfayla sınırlı kalmaz — §Örneklem'deki çok-sayfa stratejisi zorunludur.

## Modül Sınırı (koordinasyon kuralı)
Hero/LCP görselinin MARKUP bulguları (loading, fetchpriority, boyut varyantı, format) images modülünün sahasıdır (`references/images.md`). Bu modül yalnız ÖLÇÜM raporlar (LCP alt-parçaları, TTFB, render-blocking); hero markup şüphesi doğarsa images bulgusuna referans ver, ayrı/çelişen ikinci bulgu üretme — nihai özette tek bulgu.

## Eşikler (CWV — değişmedi, "sıkılaştırıldı" iddialarına inanma)

| Metrik | Good | Needs Improvement | Poor |
|--------|------|-------------------|------|
| LCP | ≤2.5s | 2.5–4.0s | >4.0s |
| INP | ≤200ms | 200–500ms | >500ms |
| CLS | ≤0.1 | 0.1–0.25 | >0.25 |

- INP, FID'in yerini aldı (Mart 2024); FID tüm Chrome araçlarından kaldırıldı (Eylül 2024). FID'e asla referans verme.
- Google değerlendirmesi: gerçek kullanıcı verisinin **75. persentili** (p75), hem sayfa hem origin seviyesinde. Mobil ağırlığı arttı; mobile-first indexing %100 tamamlandı.

## Lab vs Field
- **Field (CrUX)**: 28 günlük gerçek Chrome kullanıcı verisi. Google sıralamada BUNU kullanır. Varsa her zaman tercih et.
- **Lab (Lighthouse)**: tek seferlik simülasyon. Teşhis/debug aracıdır, sıralama verisi değildir.
- CrUX 404 dönerse = trafik yetersiz (auth hatası değil); lab verisine düş ve raporda belirt.

## Örneklem: Çok-Sayfa Stratejisi (full modda zorunlu)
Yalnız ana sayfayı ölçmek, sitenin performansını ölçmek DEĞİLDİR — şablon
farkları (yazı/arşiv/özel tip) tek sayfadan görünmez.

**Zorunlu örneklem:**
1. **Ana sayfa** (her zaman).
2. **GSC'de en çok tıklanan 3 sayfa** (GSC modülü SAYFALAR sekmesinden gelir;
   GSC verisi yoksa sitemap'ten en önemli 3 içerik seçilir ve rapora "GSC yerine
   sitemap örneklemi" notu düşülür).
3. **Şablon başına 1 temsilci:** tekil yazı (post), statik sayfa (page), arşiv
   (kategori/etiket), varsa özel içerik tipi (ör. podcast bölümü). 2. maddedeki
   sayfalar bir şablonu zaten kapsıyorsa o şablon için ek temsilci gerekmez —
   hedef, her şablonun örneklemde EN AZ bir kez bulunması.
4. GSC Deneyim raporunun "sorunlu URL grubu" örnek URL'leri (varsa) örnekleme
   eklenir — sorunlu grup temsil edilmeden denetim tamamlanmış sayılmaz.

**Ölçüm kuralı:** örneklemdeki HER sayfa için **mobil ölçüm zorunlu** (öncelik);
masaüstü ölçümü ana sayfa + en kötü çıkan sayfa için (kritik olanlara) yapılır.
Tipik örneklem 5-7 sayfadır; 8'i aşma — süre patlar, kazanç azalır.

## Araç Sıralaması (fallback zinciri — net sıra)
1. **pagespeed.web.dev (PSI web arayüzü)** — tarayıcı oturumu varsa (Katman 1)
   birinci tercih: hem CrUX saha verisi hem lab sonucu tek ekranda, API anahtarı
   gerektirmez, oran limiti tarayıcı kullanımında API'den daha esnek. Yöntem:
   `https://pagespeed.web.dev/` → URL yapıştır → Analyze → sonuç sayfasında
   **Mobil sekmesi** screenshot (saha verisi bölümü + lab skoru ayrı ayrı görünür
   olacak şekilde; gerekirse iki screenshot) → kritik sayfalar için Desktop sekmesi
   de. Sonuç URL'si (`?url=...&form_factor=mobile`) rapora yazılır. Ardışık
   testler arasında ~10 sn bekle (arayüz de oran limitine takılabilir).
   - **ODAK sayfa için (veya Performance skoru <90 ise) ANALİZLER bölümündeki
     HER paneli tek tek aç ve oku — sadece üstteki özet skor kartı yeterli
     DEĞİLDİR** (araştırma/deneyim 2026-08-08: bu adım atlanınca gerçek kök
     nedenler — ör. hiç görsel olarak kullanılmayan ama gerçekten indirilen
     "ölü" bir Google Font ailesi, veya bağlantı havuzunu tıkayan çok sayıda
     düşük-öncelik istek — kaçırıldı). Açılacak paneller: **Ağ bağımlılık
     ağacı** (network dependency tree — kritik yol gecikmesini yaratan TAM
     istek zincirini, her isteğin süresini ve boyutunu gösterir; en yavaş/en
     sonda biten istek çoğu zaman asıl darboğazdır), **LCP dökümü** (TTFB/
     kaynak yükleme gecikmesi/kaynak yükleme süresi/öğe oluşturma gecikmesi alt
     parçaları — toplamları üstteki LCP değeriyle TUTARSIZSA bu bir bulgudur,
     yok sayma, not düş), **Zorunlu yeniden düzenleme** (forced reflow — en
     çok zaman alan fonksiyon çağrısını ve kaynağını kaydet), **3. taraflar**
     (third-parties — hangi harici script/domain ne kadar süre/boyut tüketiyor).
     Her panel için: aç → screenshot veya metin oku → varsa somut bulguyu
     (URL, dosya adı, süre/boyut) rapora kaydet.
2. **Yerel Lighthouse (lab)** — tarayıcı oturumu yoksa veya pagespeed.web.dev
   yanıt vermiyorsa (aşağıdaki tam komut). Saha verisi İÇERMEZ; field için
   3. adıma veya CrUX API'ye başvurulur. **Dikkat:** bu da headless Chrome kurulumu
   gerektirir — tarayıcısız/headless-Chrome'suz otomasyon ortamlarında
   bu adım fiilen ÇALIŞMAYABİLİR, o ortamlarda doğrudan 3. adıma (anahtarLI PSI API) geç.
3. **PSI API — anahtarLI (araştırma 2026-09, GÜNCELLENDİ — tarayıcısız ortamda
   BİRİNCİL tercih, "son çare" DEĞİL):** Cloud Console'da "PageSpeed Insights API"yi
   ücretsiz etkinleştirip key alınca kota **25.000 sorgu/gün, 240 istek/dakika** —
   anahtarsız moddan çok daha cömert, kart/faturalama gerektirmez. Tek çağrıda hem lab
   (Lighthouse simülasyonu) hem field (CrUX) verisi döner:
   ```bash
   curl -s "https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=SITE&key=$PSI_API_KEY&strategy=mobile&category=performance&category=seo&category=accessibility&category=best-practices"
   ```
   Key yoksa (anahtarsız mod) düşük kota/429 riski gerçek — o zaman "son çare" statüsü
   geçerli kalır, 429 alınca tekrar deneme sarmalına GİRME, "API kota — ölçülemedi" yaz.
   **CrUX API/CrUX History API** (`chromeuxreport.googleapis.com`, AYRI bir API key —
   GSC/PSI key'iyle ortak kullanılamaz, 150 sorgu/dk ücretsiz) düşük-trafikli sitelerde
   origin-seviyesinde field veri + 6 aylık trend sağlayabilir (GSC'nin "yeterli veri yok"
   dediği CWV saha raporu boşluğunu kısmen kapatır) — henüz script'i yok, ROADMAP.md'de
   `crux_query.py` olarak planlı, ana oturuma/kullanıcıya sorulmadan kurulmaz.

Hangi katman kullanıldıysa rapora yazılır — "PSI" deyip geçme; "pagespeed.web.dev
(tarayıcı)", "yerel Lighthouse", "PSI API (anahtarlı)" veya "PSI API (anahtarsız)"
olarak belirt.

## Kontrol Listesi

1. **Field verisi (öncelik)** — birincil yol pagespeed.web.dev (yukarıdaki sıra); API fallback komutu:
   ```bash
   curl -s "https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=SITE&strategy=mobile" 
   ```
   `loadingExperience` (URL seviyesi) ve `originLoadingExperience` içinden p75 LCP/INP/CLS oku. Hem `strategy=mobile` hem `desktop` çalıştır. URL-seviyesi veri yoksa origin-seviyesine düş ve raporda "origin verisi" diye işaretle.
2. **Lokal Lighthouse (lab)** — tam komut:
   ```bash
   npx -y lighthouse <URL> --quiet --chrome-flags="--headless=new --no-sandbox" --only-categories=performance --output=json
   ```
   `categories.performance.score` (×100) ve metrik audits'lerini oku. **2-3 kez tekrarla** — sonuçlar makine yüküne göre değişir; medyanı raporla. Çok-sayfa örneklemde koşu tekrarı ana sayfa + en kötü sayfa için 3, diğerleri için 2 koşudur (süre dengesi).
3. **Soğuk-cache TTFB çapraz kontrolü** — lab skoru sıcak cache'e bağlı "kırılgan iyilik hali" olabilir. curl ile hem HIT hem MISS senaryosunu ölç:
   ```bash
   for i in 1 2 3; do curl -s -o /dev/null -w 'TTFB=%{time_starttransfer}s cache=%{header_json}\n' -H 'Cache-Control: no-cache' "URL?nocache=$RANDOM"; done
   curl -sI "URL" | grep -iE 'x-cache|cf-cache-status|age'
   ```
   Sınıflama: MISS TTFB >3s = 🔴 (cache düşen her ilk ziyaretçi/crawler bunu yaşar); 1.5-3s = 🟡; <1.5s = 🟢. Lab skoru yüksekken MISS TTFB kötüyse ikisini BİRLİKTE raporla — "97 puan ama soğuk cache 9s" tek cümlede. Soğuk-cache ölçümü ana sayfa + 1 içerik sayfası için yeterlidir (origin-seviyesi bulgudur, her sayfada tekrarlamaya gerek yok).
4. **Insight audit anahtarları — TEK format (Lighthouse 13+, Eki 2025; araştırma 2026-08):** Lighthouse 13 legacy audit'leri tamamen kaldırdı; insight audit'ler artık tek format (PSI ve API'ye de yansıdı, skor hesabı değişmedi). Birincil anahtarlar: `audits["render-blocking-insight"]`, `audits["image-delivery-insight"]`, `audits["lcp-breakdown-insight"]`, `audits["document-latency-insight"]` (TTFB), `audits["network-dependency-tree-insight"]`, `audits["third-parties-insight"]`, `audits["dom-size-insight"]`, `audits["font-display-insight"]`. Legacy anahtarlar (`render-blocking-resources` vb.) yalnız eski Lighthouse sürümü fallback'idir. **Tuzak:** legacy anahtar boş/yok dönerse "audit temiz" SANMA — anahtar Lighthouse 13'te mevcut değildir; insight karşılığına bak.
5. **LCP alt-parça analizi** — LCP = TTFB + resourceLoadDelay + resourceLoadDuration + elementRenderDelay:
   - TTFB hedef <800ms (ideal <200ms; CDN/cache)
   - resourceLoadDelay yüksek → LCP görseli geç keşfediliyor (preload; lazy-load şüphesi → images modülüne devret)
   - resourceLoadDuration yüksek → dosya büyük (WebP/AVIF, sıkıştırma — boyut varyantı denetimi images modülünde)
   - elementRenderDelay yüksek → render-blocking CSS/JS
   - **Saha LCP subparts çapraz doğrulaması (araştırma 2026-08):** CrUX artık LCP alt-parça verisini saha verisi olarak da sunar (yalnız görsel-LCP ziyaretlerinde; PSI arayüzünde görünmez — CrUX API veya CrUX Vis'te: https://cruxvis.withgoogle.com). Varsa lab dökümüyle çapraz doğrula.
   - **RTT p75 (araştırma 2026-08):** CrUX API'de kaba bağlantı kategorileri (ECT, "4g" vb.) kaldırıldı; yerine ince taneli p75 RTT geldi. TTFB kötüyse RTT p75'e bak: yüksek RTT = sorunun AĞ bileşeni (kullanıcı gecikmesi), sunucu değil — yanlış hedefe optimizasyon önerme.
   - Alt-parça analizi en az "odak sayfa" (aşağıda) için yapılır; diğer sayfalar için yalnız kötü metriklerde derinleş.
6. **Render-blocking**: birincil anahtar `audits["render-blocking-insight"]` (Lighthouse 13+); `audits["render-blocking-resources"]` yalnız eski sürüm fallback'i (araştırma 2026-08). Kritik CSS inline, JS defer/async öner. Yapısal sayı (ör. 102 stylesheet) ile ÖLÇÜLEN blokaj süresini ayır — ölçüm sıfırsa "yapısal risk, güncel etki yok" diye raporla.
7. **Ölü ağırlık taraması (unused-css / unused-preconnect)**:
   - Lighthouse `audits["unused-css-rules"]` çıktısındaki kullanılmayan `@font-face` blokları (yüklenmeyen fontun CSS'te tanımlı kalması — ör. terk edilmiş Roboto tanımı) → düşük-öncelik temizlik maddesi.
   - HTML head'deki `preconnect`/`dns-prefetch` origin'lerini gerçek kaynak istekleriyle karşılaştır: `curl -s URL | grep -oE '<link[^>]*(preconnect|dns-prefetch)[^>]*>'` — hiçbir kaynağın yüklenmediği origin'e preconnect = ölü kod 🟡 (düşük). NOT: bu, kapalı "font konsolidasyonu" konusunu YENİDEN AÇMAZ — ölü kod temizliği ayrı ve küçük bir kalemdir.
8. **Yaygın darboğaz taraması**: hero görsel optimizasyonu (sahibi: images modülü), web font (font-display: swap + preload), third-party script'ler, DOM boyutu (>1.500 element INP riski — ham açılış-etiketi sayımı DEĞİL Lighthouse dom-size ölçümü esas), boyutsuz img/iframe (CLS).
9. **Trend** (CrUX History erişimi varsa): 25 haftalık p75 trendi — iyileşiyor / stabil / kötüleşiyor.
10. **Byte / İstek Bütçesi (HTML boyutu + toplam istek sayısı) — ⚪ DÜŞÜK SEO-DEĞERİ, bilgi amaçlı** (araştırma 2026-08: "<50KB HTML" ve "<20 istek" eşikleri GTmetrix/Pingdom döneminden kalma keyfi kurallardır, Google'ın kendi güncel rehberliğiyle ÇELİŞİR — aşağıda düzeltilmiş çerçeve):
    - **Google'ın güncel bütçe yaklaşımı (web.dev/articles/performance-budgets-101):** performans bütçesi evrensel bayt/istek sayısına değil, **ölçülen CWV metriklerine** (FCP, TBT/INP gibi) ve sitenin KENDİ rotalarına/ürün toleransına bağlanmalı — "HTML 50KB'ı geçti" gibi sabit bir sayı tek başına anlamlı bir hedef değildir. 3MB'lık bir sayfa bile kritik render yolu hızlıysa CWV'yi geçebilir; tersine küçük bir sayfa render-blocking kaynak yüzünden başarısız olabilir. Bu modülün asıl bütçe mantığı zaten madde 5-9'daki LCP alt-parça/render-blocking/DOM ölçümleridir — HTML boyutu/istek sayısı bunların YERİNE geçmez, ek bir "vanity metric" notudur.
    - **İstek sayısı özelinde:** HTTP/2 (ve HTTP/3) çoklamayla (multiplexing) tek bir bağlantı üzerinden paralel istek taşındığından, modern altyapıda (yönetilen hosting altyapıları dahil) çıplak istek SAYISI ile yükleme süresi arasındaki bağ HTTP/1.1 dönemine göre büyük ölçüde kopmuştur — "her istek bir round-trip" varsayımı artık geçerli değil. WordPress siteleri (özellikle sayfa oluşturucu + birden fazla eklenti) genellikle 40-80+ istek üretir; bu TEK BAŞINA sorun değildir — asıl soru isteklerin render-blocking olup olmadığı ve toplam boyut/süreye etkisidir (madde 6 render-blocking, madde 7 ölü ağırlık ile birlikte oku).
    - Doğrulama komutları (bilgi amaçlı, referans için tut): HTML doküman boyutu `curl -s https://SITE/SAYFA | wc -c`; toplam istek sayısı Lighthouse `network-requests` audit'i veya PSI/DevTools Network sekmesi.
    - Sınıflama: **skor/kesinti üretmez, salt bağlam notu.** HTML boyutu yalnız aşırı uç değerlerde (>150-200KB gibi, sıkıştırma kapalı/inline script-style şişkinliği şüphesiyle) ve gerçek bir CWV bulgusuyla (madde 5-7) BİRLİKTE anlamlıysa 🟡 düşük-öncelik not düşülür; tek başına "HTML >50KB" veya "istek >20" bulgusu rapora GİRMEZ — eski dış-araç eşiği olarak anılabilir ama aksiyon maddesi üretilmez.
11. **Dosya-Bazlı Minifikasyon Taraması (eklenti/tema JS-CSS)**: madde 7'deki "ölü ağırlık taraması" TOPLAM/agregatif kullanılmayan CSS'i bulur; bu AYRI bir kontrol — HER JS/CSS dosyasını tek tek açıp minify edilip edilmediğine bakar.
    - Sayfanın yüklediği tüm JS/CSS dosya URL'lerini çıkar: `curl -s https://SITE/SAYFA | grep -oE '(src|href)="[^"]*\.(js|css)[^"]*"'`
    - Her dosyayı fetch edip minify durumuna bak (whitespace/satır yoğunluğu gösterge): `curl -s DOSYA_URL | wc -l` — birkaç satırda dosyanın tamamıysa muhtemelen minify edilmiş; yüzlerce/binlerce okunabilir satır + boşluk/yorum varsa minify EDİLMEMİŞ
    - Minify edilmemiş dosyaları isim isim listele (eklenti/tema kaynağını URL path'inden çıkar, ör. `/wp-content/plugins/X/assets/script.js`) — "bazı dosyalar minify değil" gibi genel ifade YETERSİZ, bulgu HER ZAMAN dosya adı/path ile raporlanır (gerçek vaka: bir sitede 2 eklenti JS dosyası minify edilmemiş bulundu)
    - Not: bazı dosyalar `.min.js`/`.min.css` adında olup içerik minify GÖRÜNMEYEBİLİR (debug modu/kaynak haritası servisi) — bu ayrı bir bulgu (yanlış etiketli dosya)
    - Sınıflama: minify edilmemiş 1-2 küçük dosya = 🟡 düşük öncelik; çok sayıda büyük (>20KB) minify edilmemiş dosya = 🟡 orta öncelik
12. **DOM/HTML Geçerliliği — Duplicate ID Taraması**: madde 8'deki DOM boyutu eşiği (>1.500 element) İLİŞKİLİ ama AYRI bir kontrol; bu madde element SAYISINA değil, `id` attribute TEKİL'liğine bakar.
    - Tüm `id="..."` değerlerini çıkar ve tekrarları bul: `curl -s https://SITE/SAYFA | grep -oE 'id="[^"]*"' | sort | uniq -c | sort -rn | awk '$1>1'`
    - Tekrar eden ID'lerin hangi elementlerde olduğunu ham HTML üzerinden teyit et (yanlış-pozitif riski: bazı SVG/embed içerikleri farklı DOM scope'unda görünebilir)
    - Risk: HTML spesifikasyonuna aykırı (id benzersiz olmalı); `document.getElementById()` yalnız İLK eşleşmeyi döner (form/JS davranışını bozabilir); `aria-describedby`/`aria-labelledby` referansları çakışan ID'de belirsizleşir (erişilebilirlik riski)
    - Sınıflama: 1-2 düşük-etkili duplicate (ör. dekoratif SVG) = 🟡 düşük; form/interaktif elementte duplicate ID = 🟠 orta (işlevsel risk)

## Ajan Tabanlı Tarama (PSI "Agentic Browsing" kategorisi — 2026-08-08 itibariyle mevcut, full modda kontrol edilir)
pagespeed.web.dev sonuç sayfasında Performans/Erişilebilirlik/En İyi Uygulamalar/
SEO'nun yanında beşinci bir kategori olarak görünür: **"Ajan Tabanlı Tarama"**
(İng. "Agentic Browsing" / "Agent-Based Crawling"). Google'ın kendi açıklaması:
"yapay zeka ajanları için yüksek kaliteli, göz atılabilir web siteleri sağlar ve
WebMCP entegrasyonlarının doğruluğunu onaylar" — kategori hâlâ geliştirme
aşamasında (skor formatı `x/y`, klasik 0-100 değil).
- **GEO hedefli siteler için (bu skill'in ana amaçlarından biri) bu kategori
  ÖZELLİKLE önemlidir** — atlanmaz, "yeni/deneysel" diye görmezden gelinmez.
- Bilinen alt-denetimler: **"Erişilebilirlik ağacı düzgün biçimlendirilmemiş"**
  (AI ajanlarının sayfa yapısını doğru okuyup okuyamadığı), **llms.txt /
  llms-full.txt fetch kontrolü** (dosya var mı, zaman aşımına uğramadan
  yanıt veriyor mu — "Fetch of llms.txt failed: Timed out fetching resource"
  gibi bir hata çıkarsa bu 🔴, dosyanın kendisi geo.md'nin konusu ama PSI'daki
  bu spesifik zaman-aşımı bulgusu performance modülüne kaydedilir).
- **WebMCP form/tool kaydı (deneysel — henüz resmi standart DEĞİL; kaynak
  düzeltmesi, araştırma 2026-08):** Bu, DebugBear'a ait bir kategori DEĞİLDİR —
  "Agentic Browsing" kategorisinin kendisi (WebMCP denetimi dahil dördüncü
  alt-kontrol olarak) doğrudan **Google Lighthouse 13.3**'ün kendi çekirdeğinde
  yaşıyor ve PSI/pagespeed.web.dev bunu native gösteriyor; DebugBear yalnız
  Lighthouse-tabanlı kendi ürününde aynı kategoriyi yeniden sunan VE konuyla
  ilgili yazan üçüncü bir araç (kaynak karıştırılmasın). WebMCP (Web *Model
  Context Protocol*, Anthropic'in MCP'siyle isim benzerliği dışında ayrı bir
  girişim) sayfadaki formların/etkileşimli elementlerin AI ajanları tarafından
  `navigator.modelContext.registerTool` gibi bir API veya form-anotasyonuyla
  programatik keşfedilip kullanılabilmesini sağlıyor. **Spesifikasyon durumu
  (net):** W3C Web Machine Learning Community Group'un **Draft Community Group
  Report**'u (Şub 2026 tarihli taslak) — W3C Standartlar Yolu'nda DEĞİL, resmi
  W3C Recommendation'dan uzak; öneri Ağustos 2025'te Microsoft Edge ekibinden
  Patrick Brosset tarafından başlatıldı, kısa süre sonra Google katıldı
  (editörler: Microsoft'tan Brandon Walderman, Google'dan Khushal Sagar ve
  Dominic Farolino) — tek-vendor değil ama iki büyük tarayıcı üreticisinin ortak
  taslağı. Chrome 149-156 arası origin trial ile üretim trafiğinde test
  ediliyor (Şub 2026 duyurusu), Chrome 146 Canary'de "WebMCP for testing"
  bayrağı arkasında erken önizleme mevcut. Repo: github.com/webmachinelearning/webmcp
  (108+ açık issue, aktif tartışma — olgunluk düşük). Dosyanın "deneysel"
  etiketi DOĞRU ve hatta hafif YUMUŞAK kalıyor — "gelişmekte olan taslak
  spesifikasyon" ifadesi yerine net biçimde "W3C Community Group taslağı,
  standartlar yolunda değil, origin-trial aşamasında" diye yaz. Full modda ODAK
  sayfa için PSI çıktısında bu sinyal görünürse not düş; görünmüyorsa "henüz
  uygulanmıyor, W3C CG taslağı/origin-trial aşaması" diye düşük-öncelik bilgi
  maddesi olarak raporla — otomatik kesinti üretme, regresyon sayma (madde:
  llms.txt zaman-aşımı bulgusuyla aynı ihtiyat ilkesi geçerli).
- Skor formatı `x/3` gibi görünür; "BAŞARILI DENETİMLER" ve "GEÇERLİ DEĞİL"
  alt listelerini de aç, geçerli-değil denetimlerin neden uygulanamadığını
  (ör. sayfa tipi ilgisiz) bir cümleyle not et.
- Bu kategori her iki modda (quick/full) da ODAK sayfa için en azından bir kez
  kontrol edilir — çok yeni bir kategori olduğu için önceki denetim anlık
  görüntülerinde YOKSA "yeni eklendi, ilk ölçüm" notuyla raporlanır, regresyon
  sayılmaz.

## Sayfa-Bazlı Karşılaştırma Tablosu (full modda zorunlu çıktı)
Örneklemdeki HER sayfa tek tabloda yan yana:

| Sayfa | Şablon | LCP | CLS | TBT | Lighthouse skor | Kaynak |
|-------|--------|-----|-----|-----|-----------------|--------|
| / | ana sayfa | ... | ... | ... | ... | pagespeed.web.dev (mobil) |
| /ornek-yazi | yazı | ... | ... | ... | ... | ... |

- Field verisi olan sayfalarda field p75 değerleri ayrı sütunda veya ikinci
  satırda gösterilir — lab ve field aynı hücrede KARIŞTIRILMAZ.
- **Odak sayfa:** tablodaki en kötü sayfa (öncelik sırası: en kötü field LCP →
  yoksa en düşük lab skoru) "ODAK" olarak işaretlenir; LCP alt-parça analizi ve
  aksiyon önerileri öncelikle bu sayfa üzerinden yazılır.
- **Şablon-kaynaklı sorun ipucu:** sayfalar arası büyük fark (bir sayfanın LCP'si
  diğerinin **2 katından fazla** veya skor farkı >25 puan) = sorun sayfaya değil
  ŞABLONA işaret eder (o şablona özgü script/görsel/embed). Bulguyu "X şablonu"
  düzeyinde yaz ve aynı şablonun diğer örneğiyle doğrula. Tüm sayfalar benzer
  kötüyse = origin-seviyesi sorun (tema/sunucu/cache) — tek tek sayfa önerisi yazma.

## Skorlama (0-100)

| Bileşen | Ağırlık | Kaynak |
|---------|---------|--------|
| Field CWV p75 (LCP/INP/CLS, mobil öncelik) | 50 | CrUX/PSI |
| Lighthouse performance skoru (örneklem medyanı) | 25 | Lab |
| Teşhis temizliği (render-blocking, image delivery, ölü css/preconnect) | 15 | Lab audits |
| Soğuk-cache TTFB sağlığı | 10 | curl ölçümü |

- Her CWV metriği: Good = tam puan, NI = yarım, Poor = 0.
- Soğuk-cache: MISS TTFB <1.5s tam; 1.5-3s yarım; >3s 0.
- **Çok-sayfa kuralı:** Lab bileşeni örneklemdeki sayfa skorlarının medyanıdır
  (yalnız ana sayfa değil); field bileşeninde URL-seviyesi veri olan sayfaların
  en kötüsü esas alınır (p75 mantığıyla tutarlı — en zayıf halka), URL verisi
  yoksa origin.
- **"Kısmi" etiketi:** full modda örneklem koşulamayıp yalnız TEK sayfa
  ölçüldüyse skor rapora **"kısmi — tek sayfa örneklemi"** etiketiyle girer ve
  skordan bağımsız olarak 🟡 not düşülür ("şablon farkları ölçülmedi"). Quick
  modda tek sayfa (ana sayfa) normaldir — etiket "quick" olarak yazılır, 🟡 üretilmez.
- Field verisi yoksa: lab %50 + teşhis %30 + soğuk-cache %20'ye yeniden dağıt, rapora "yalnızca lab verisi — gerçek kullanıcı verisi yok" notu düş ve skoru en fazla 85 ile sınırla.
- Madde 11-12 (dosya-bazlı minifikasyon, duplicate ID) ayrı bir puan kategorisi AÇMAZ — mevcut "Teşhis temizliği" (15 puan) bucket'ının kapsamına eklenir; madde 10 (byte/istek bütçesi, GTmetrix/Pingdom-eşiği değil Google'ın kendi CWV-bağlı bütçe çerçevesi) ve WebMCP (Ajan Tabanlı Tarama) ise tamamen bilgi amaçlıdır, skoru etkilemez.

## Kanıt Kuralı
- Her metrik değerinin yanına kaynağını yaz: `CrUX p75 (field)`, `pagespeed.web.dev (mobil, screenshot)`, `Lighthouse lab (3 koşu medyanı)` veya `curl soğuk-cache (3 ölçüm)`.
- pagespeed.web.dev kullanıldıysa her sayfa için screenshot kanıt + sonuç URL'si zorunlu.
- Lab/field çelişirse ikisini de raporla; sıralama kararlarında field esas alınır.
- Ölçülemeyen metrik için tahmini değer üretme — "veri yok" yaz.
- Komut çıktısı veya screenshot'ı olmayan hiçbir sayı rapora girmez.

## Tuzaklar
- Tek Lighthouse koşusuna güvenme — makine yüküne göre ±10 puan oynar; 2-3 koşu medyanı al.
- Lab skorunu "Google'ın gördüğü performans" olarak sunma; ranking sinyali field'dır.
- FID raporlama — kaldırıldı, tek etkileşim metriği INP.
- CrUX CLS değerleri string döner ("0.05") — sayıya çevirmeyi unutma.
- SPA'larda soft navigation ölçümü artık deneysel DEĞİL (araştırma 2026-08): Chrome 147'de yeni origin trial, Chrome 151+ ile bayraksız herkese açık (GA); CrUX soft-nav kapsamı genişliyor. SPA denetiminde soft-nav metriklerinin raporlanıp raporlanmadığını kontrol et — eski "kör nokta" uyarısını otomatik üretme. (SPA olmayan sitelerde bu kontrol uygulanmaz.)
- Cache'li CDN arkasındaki siteyi ölçerken cache purge sonrası ilk istek TTFB'yi şişirir; sıcak ölçüm için ikinciyi esas al — AMA soğuk ölçümü de ayrıca raporla (madde 3): ikisi ayrı bulgudur, biri diğerini geçersiz kılmaz.
- Statik sayımdan (etiket/byte) CWV riski TÜRETME — "102 CSS var, LCP kötüdür" çıkarımı ölçümle çelişebilir; skor yalnız ölçülmüş değerlerden üretilir.
- Site sahibinin bilinçli KAPATTIĞI konuları (site profilindeki "Bilinçli kapatılan konular") 1 numaralı aksiyon diye yeniden açma — sadece durum notu düş.
- pagespeed.web.dev'de art arda çok test = arayüz de yavaşlar/limitlenir; örneklemi sıralı ve aralıklı koş, paralel sekme açma.
- Sayfalar arası karşılaştırmada AYNI araç ve AYNI form faktörünü kıyasla — bir sayfanın pagespeed.web.dev mobil skorunu diğerinin yerel Lighthouse masaüstü skoruyla karşılaştırma; araç karışıksa tabloda Kaynak sütunu zorunludur.
