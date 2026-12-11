# Schema / Structured Data Denetimi

## Amaç
Yapılandırılmış veri (JSON-LD öncelikli) hem Google rich results hem de AI/GEO görünürlüğü için birincil makine-okur sinyaldir. AI modelleri entity'nin NE olduğunu, kime ait olduğunu ve diğer entity'lerle bağlantısını schema üzerinden kurar. Bu dosya: tespit → doğrulama → tip bazlı alan kontrolü → entity graph hijyeni → skorlama akışını tanımlar. Site-bağımsızdır; `SITE` placeholder'ını hedef domain ile değiştir.

## Kontrol Listesi

### 1. Ham HTML çek (KRİTİK — WebFetch tuzağı)
WebFetch HTML'i markdown'a çevirir ve `<head>` içeriğini siler → JSON-LD blokları kaybolur. Schema tespiti DAİMA curl/ham HTML ile yapılır:
```bash
curl -sL "https://SITE/" -A "Mozilla/5.0" -o /tmp/page.html
```

### 2. Üç formatı da tara
```bash
# JSON-LD blok sayısı
grep -c 'application/ld+json' /tmp/page.html
# JSON-LD içeriğini çıkar ve parse et (python, jq'dan sağlam)
python3 -c "
import re,json,sys
h=open('/tmp/page.html').read()
for i,m in enumerate(re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>',h,re.S)):
    try: d=json.loads(m); print(i, json.dumps(d, ensure_ascii=False)[:300])
    except Exception as e: print(i,'PARSE ERROR:',e)
"
# Microdata / RDFa varlığı (varsa JSON-LD'ye geçiş öner)
grep -oE 'itemscope|itemtype|itemprop' /tmp/page.html | sort | uniq -c
grep -oE ' typeof=| property=| vocab=' /tmp/page.html | sort | uniq -c
```

### 3. Sözdizimi ve temel doğrulama (her blok için)
- [ ] JSON geçerli (trailing comma, tırnaksız key yok)
- [ ] `@context` = `https://schema.org` (http değil)
- [ ] `@type` geçerli ve deprecated değil (aşağıdaki listeye bak)
- [ ] Zorunlu alanlar tam (tip tablosuna bak)
- [ ] Tarihler ISO 8601; URL'ler mutlak (relative değil)
- [ ] Placeholder metin yok (`[Business Name]` vb.)
- [ ] Nesting doğru (author = Person objesi, string değil)
- [ ] Çakışan/duplike bloklar yok
- [ ] **HTML entity artıkları yok** (kozmetik, düşük öncelik): JSON-LD metin alanlarında `&#8217;`, `&amp;`, `&quot;` kalıntısı taraması: `python3 -c "import re; h=open('/tmp/page.html').read(); [print(m[:120]) for m in re.findall(r'&#\d+;[^\"]{0,80}', h)][:5]"` — FAQ answer/description alanlarında entity artığı = 🟡 kozmetik not (parse'ı bozmaz ama AI'ya giden metni kirletir).

### 4. JS-injected schema kontrolü
```bash
# Ham HTML'de var mı? (curl çıktısında görünen = server-rendered, güvenli)
grep -c 'application/ld+json' /tmp/page.html
```
Ham HTML'de yoksa ama tarayıcıda görünüyorsa JS-injected'dır: Google gecikmeli işler (Aralık 2025 rehberi); AI crawler'lar (GPTBot, ClaudeBot, PerplexityBot) JS çalıştırmaz → schema tamamen görünmez. HIGH öncelikli bulgu. Yoast/Rank Math gibi WP eklentileri server-rendered üretir; tema/JS ile eklenenler risklidir.

### 5. Entity graph hijyeni
- [ ] Her ana node'da `@id` var mı? (örn. `https://SITE/#organization`, `https://SITE/#person`, sayfa bazında `...#article`)
- [ ] Bloklar arası referans `@id` ile mi yapılıyor? (author → `{"@id": ".../#person"}` — kopyala-yapıştır duplike Person yerine)
- [ ] Orphan node var mı? (hiçbir yerden referans almayan, hiçbir şeye bağlanmayan node)
- [ ] Duplike node var mı? (aynı entity iki blokta farklı içerikle — çelişki sinyali)
- [ ] `@graph` deseni kullanılıyorsa tek blokta toplu ve tutarlı mı?
- [ ] **publisher/imprint @id bağı:** `Book.publisher`, `Article.publisher` gibi alt-marka/imprint düğümleri kanonik `#organization`'a `@id` ile bağlanmalı — bağsız string veya bağımsız inline Organization (yayın serisi / alt-marka imprint'i gibi) = graph-hijyen bulgusu 🟡. Doğrulama: publisher değerinin `{"@id": ...}` mi yoksa string/inline obje mi olduğuna bak.
- [ ] **alternateName kontrolü:** Organization/WebSite `name` özel karakter/işaret içeriyorsa ("Marka ®", "Marka™") sade yazımlı `alternateName` alanı olmalı (entity eşleşmesi: AI/KG sistemleri "Marka" araması ile "Marka ®" düğümünü eşleyemeyebilir). Yoksa 🟡.
- [ ] `sameAs` denetimi: Organization/Person üzerinde platform profilleri listeli mi? Öncelik: Wikipedia > Wikidata > LinkedIn > YouTube > Twitter/X > Instagram > Facebook > GitHub > podcast dizinleri (Spotify/Apple Podcasts). Her URL çalışıyor mu (404/redirect değil)? Platformlardaki bilgi (isim, açıklama) tutarlı mı?
- [ ] `knowsAbout` Organization/Person üzerinde 3+ konu ile var mı? (güçlü GEO sinyali)
- [ ] **Entity bağlama — `about`/`mentions` → Wikidata QID (2026 pratiği):** Article/BlogPosting düğümünde sayfada işlenen ana kavramlar `about`, geçen yan varlıklar `mentions` property'siyle Wikidata/Wikipedia URL'lerine bağlanmış mı? Örnek hedef değer: `{"@type":"Thing","name":"Yapay zeka","sameAs":"https://www.wikidata.org/wiki/Q11660"}`. Kanıt tabanı: marka mention'ları ↔ AIO alıntıları korelasyonu 0.664 (backlink 0.218); entity-linking sonrası AIO görünürlüğü +%19.72 (Schema App vakası). Sınıflama: ana içerik sayfalarında hiç yok = 🟡 (öneri); var ama QID'siz serbest metin = kısmi; QID'li = 🟢.

### 6. Şema-UI Tutarlılığı (Görünür İçerik Doğrulaması)
Kaynak doğrulandı (developers.google.com/search/docs/appearance/structured-data/sd-policies, "General Structured Data Guidelines", araştırma 2026-08) — **birebir alıntı:** "Don't mark up content that is not visible to readers of the page" ve "Your structured data must be a true representation of the page content." Genel ilke: her majör şema tipini karşılık gelen görünür UI öğesiyle eşleştir, sadece breadcrumb'a özgü değil.
**Sonuç kesinliği (önemli nüans — dosyanın eski hâli bunu bulanıklaştırıyordu):** Google'ın kendi metni sonucu net ayırıyor: "A structured data manual action means that a page loses eligibility for appearance as a rich result; **it doesn't affect how the page ranks in Google web search**." Yani risk kapsamı — sıralama cezası DEĞİL, rich-result/zengin sonuç uygunluğunun kaybı (ve "possibly cause it to be marked as spam" ifadesiyle ağır ihlallerde manuel işlem). Bulguyu raporlarken "sıralamayı düşürür" gibi abartma — doğru çerçeve: "rich result görünürlüğünü kaybettirir, manuel işlem riski taşır; organik sıralamayı doğrudan etkilemez."
- [ ] **BreadcrumbList ↔ breadcrumb navigasyonu:** JSON-LD'de BreadcrumbList varsa sayfada görünür breadcrumb UI (ör. "Ana Sayfa > Kategori > Sayfa" linkleri, genelde başlığın üstünde) var mı? Doğrulama: `grep -c 'BreadcrumbList' /tmp/page.html` ile şema varlığını doğrula, ardından ham HTML'de breadcrumb'a özgü class/nav izini ara (`grep -oE '<nav[^>]*breadcrumb[^>]*>|class="[^"]*breadcrumb[^"]*"' /tmp/page.html`) veya sayfayı görsel/render olarak kontrol et. Şema var ama UI karşılığı yoksa: 🔴 "BreadcrumbList şeması var ama sayfada görünür breadcrumb yok" (dış araçlar tarafından da tespit edilebilen bir örnek — doğrula ve gerekirse breadcrumb UI ekle ya da şemayı kaldır).
- [ ] **FAQPage ↔ görünür Soru-Cevap bloğu:** mainEntity'deki her Question/Answer çifti sayfa metninde okunabilir mi (accordion/collapsed kabul edilir, ama `display:none`/hiç render edilmeyen gizli metin DEĞİL)?
- [ ] **Review/AggregateRating ↔ görünür yorum/puan içeriği:** sayfada gerçek kullanıcı yorumu metni veya görünür yıldız/puan gösterimi var mı, yoksa şema tek başına (kullanıcıya hiç gösterilmeden) mi üretilmiş?
- [ ] **Event ↔ görünür etkinlik bilgisi:** startDate/location/offers gibi şemada beyan edilen bilgiler sayfa metninde de okunabilir mi?
- [ ] **Genel kontrol sorusu (her tip için):** "şemada iddia edilen X, sayfada gerçekten görünüyor mu?" — karşılığı yoksa şema-UI tutarsızlığı olarak 🔴 işaretle, Google Rich Results Test ile çapraz doğrula ve önerilen düzeltmeyi belirt (UI ekle veya şemayı kaldır — schema'yı "sessizce" bırakma).

### 7. speakable kontrolü — ŞABLON KAPSAMI ölçülür
`speakable` (SpeakableSpecification + `cssSelector`/`xpath`) AI asistan/sesli okuma için en uygun pasajları işaretler; az kullanılan, doğrudan GEO sinyali. **"Var/yok" değil kapsam denetlenir:** blog yazısı + podcast bölümü + kitap/ürün sayfası + ana sayfa şablonlarının KAÇINDA var?
```bash
for u in URL_BLOG URL_PODCAST URL_KITAP URL_ANA; do echo "$u: $(curl -s "$u" -A 'Mozilla/5.0' | grep -c '"speakable"')"; done
```
Sınıflama: 0 şablon = yok (öneri üret); 1 şablon = 🟡 kısmi (diğer şablonlara yayılım öner); içerik şablonlarının tümü = 🟢.

### 8. Doğrulama araçları
- Google Rich Results Test: https://search.google.com/test/rich-results
- Schema.org Validator: https://validator.schema.org/
- Search Console → Enhancements raporları

## Tip Bazlı Zorunlu/Önerilen Alanlar

| Tip | Zorunlu | Önerilen (SEO+GEO) |
|---|---|---|
| Organization | name, url, logo | @id, sameAs, description, alternateName (name'de ® vb. varsa), foundingDate, founder, address, contactPoint, knowsAbout, award |
| Person | name, url | @id, sameAs, jobTitle, worksFor, knowsAbout, alumniOf, image (≥696px — aşağıdaki nota bak), description, award |
| WebSite | name, url | potentialAction (SearchAction + target urlTemplate + query-input), publisher @id, alternateName |
| Article / BlogPosting | headline, image, datePublished, author (Person/Org, name+url) | dateModified, publisher (@id ile Org), **description**, mainEntityOfPage, articleSection, wordCount, speakable, inLanguage, **about, mentions** (Wikidata QID'li) |
| BreadcrumbList | itemListElement (position, name, item) | — (son öğede item opsiyonel) |
| FAQPage | mainEntity (Question + acceptedAnswer/Answer.text) | — (kısıtlı tip, aşağı bak) |
| Book | name, author | isbn, bookFormat, publisher (@id ile Org'a bağlı), datePublished, inLanguage, numberOfPages, image, offers, sameAs |
| Event | name, startDate, location | endDate, eventAttendanceMode, eventStatus, image, description, offers (price, priceCurrency, availability, validFrom), organizer, performer |
| LocalBusiness | name, address (PostalAddress), telephone, openingHoursSpecification | geo (GeoCoordinates), priceRange, aggregateRating, review, hasMap, image, url |
| PodcastSeries | name, url | @id, description, image, author/creator (Person @id), webFeed (RSS URL — kritik), inLanguage, genre, sameAs (Spotify, Apple Podcasts, YouTube), publisher, actor/host |
| PodcastEpisode | name, url, partOfSeries (PodcastSeries @id) | episodeNumber, seasonNumber, datePublished, duration (ISO 8601, örn. PT38M), description, associatedMedia (MediaObject/AudioObject + contentUrl), author, image, inLanguage, transcript |
| Product | name, image, offers (price, priceCurrency, availability) | sku/gtin/mpn, brand, aggregateRating, review, description, category |
| VideoObject | name, description, thumbnailUrl, uploadDate | duration, contentUrl (gerçek video dosyası, sayfa URL'i DEĞİL), embedUrl |
| SoftwareApplication | name, offers, applicationCategory | operatingSystem, aggregateRating, featureList, screenshot, softwareVersion |
| MedicalWebPage (opsiyonel, YMYL-sağlık/eczacılık/tıp içerikli sayfalar için — araştırma 2026-09) | — (Google'a özel rich result yok, zorunlu alan tanımlı değil) | reviewedBy (Person, İDEAL OLARAK yazarın DIŞINDA ikinci bir sağlık uzmanı), lastReviewed, specialty, aspect (diagnosis/treatment/tanım) — health-lifesci.schema.org uzantısı |

Notlar:
- **MedicalWebPage/reviewedBy ne zaman önerilir:** içerik konusu sağlık (tıp/ilaç/eczacılık dahil) ise (podcast/local profilinden BAĞIMSIZ, içerik-konusu bayrağı) — Article/BlogPosting'in YANINDA ek katman olarak, onun yerine geçmez. Google'ın bu tip için özel bir doğrulama/rich-result kuralı YOK (araştırmada teyit edildi) — bulgu her zaman 🟡 (opsiyonel, düşük-risk/yüksek-değer), asla 🔴 yapılmaz, "zorunlu" diye raporlanmaz. Kanıt: `curl -s https://SITE/SAYFA | grep -oE '"@type":"(Medical[A-Za-z]*|HealthTopicContent)"'` — sağlık/ilaç/tedavi konulu sayfalarda sonuç boşsa 🟡 not düş, MedicalWebPage kullanılmayan sitelerde bunu her full koşuda tekrar sorma (site profilinde "kasıtlı kullanılmıyor" kaydı varsa atla).
- **Clip/SeekToAction (podcast bölüm-içi chapter/zaman-damgası şeması):** tip zaten AKTİF listede — podcast sitelerinde UYGULAMASININ denetimi `references/podcast.md`'nin işi (orada ayrı madde var), burada sadece tip tanımı yaşar, çift raporlama yapılmaz.
- **Article.description:** eksikliği sık gözden kaçar — her Article/BlogPosting düğümünde ayrıca kontrol et (meta description'dan bağımsız alan; AI özetleyicilere doğrudan sinyal). Yoksa 🟡.
- **Person.image boyutu:** Google/AI kaynak paneli için ≥696px genişlik önerilir; ≤200px görsel = 🟡. Doğrulama: `curl -sI <image-url> | grep -i content-length` + URL'deki boyut eki (`-200x200`) veya gerçek dosyayı `python3 -c "from PIL import Image; print(Image.open('f').size)"` ile ölç.
- Podcast tipleri Google rich result üretmez ama AI platformları ve podcast dizinleri için güçlü entity sinyalidir; `webFeed` + `partOfSeries` + `associatedMedia.contentUrl` üçlüsü asıl değeri taşır.
- Kişisel marka sitelerinde standalone Person şeması (About/Bio sayfasında, zengin sameAs+knowsAbout ile) Organization kadar kritiktir; ProfilePage sarmalayıcı ekstra sinyaldir.
- Podcast ARŞİV sayfası ItemList kontrolünün sahibi podcast modülüdür (`references/podcast.md` §1) — burada çift raporlama yapma, çapraz referans ver.

## Deprecated/Kısıtlı Tipler
(En güncel kaynak: Ağustos 2026 durumu, araştırma 2026-08 — çelişkide bu liste geçerli)

**DEPRECATED (asla önerme; varsa kaldırmayı değerlendir):**
| Tip | Durum |
|---|---|
| HowTo | Rich results kaldırıldı (Eyl 2023). Google faydası sıfır; AI parse değeri düşük — kaldır |
| SpecialAnnouncement | Deprecated (31 Tem 2025) — COVID kalıntısı, kaldır |
| CourseInfo, EstimatedSalary, LearningVideo | Emekli (Haz 2025) |
| ClaimReview | Rich results'tan emekli (Haz 2025) |
| VehicleListing | Rich results'tan emekli (Haz 2025) |
| Practice Problem | Rich results'tan emekli (2025 sonu) |
| Dataset | Rich results'tan emekli (2025 sonu) |

**KISITLI:**
- **FAQPage**: Rich result TAMAMEN kaldırıldı (7 May 2026 — devlet/sağlık otoritesi istisnası da bitti; araştırma 2026-08). Google artık FAQPage'den rich result ÜRETMEZ; "sağlık sitesinde hâlâ değerli" notu bayattır, rich result beklentisiyle asla önerme. Takvim: Haz 2026'da GSC FAQ raporu + Rich Results Test desteği, Ağu 2026'da Search Console API desteği kalkıyor — **GSC'de FAQ raporunun görünmemesi bulgu DEĞİLDİR.** Markup geçerli kalır, hata üretmez; AI/LLM soru-cevap çıkarımı (GEO) değeri ayrıca değerlendirilir — mevcutsa TUT, yeni ekleme sadece GEO gerekçesiyle.

**AKTİF (serbestçe öner):** Organization, LocalBusiness, Product (+Certification, Nis 2025), ProductGroup, Offer, Service, Article, BlogPosting, NewsArticle, Review, AggregateRating, BreadcrumbList, WebSite, WebPage, Person, ProfilePage, ContactPage, VideoObject, ImageObject, Event, JobPosting, Course, DiscussionForumPosting, SoftwareApplication, BroadcastEvent, Clip, SeekToAction. Book Actions: Şub 2026 itibarıyla hâlâ çalışır durumda.

## Skorlama
Schema Score (0-100):

| Bileşen | Puan | Kriter |
|---|---|---|
| Organization/Person (ana entity) | 15 | Tam (sameAs 3+ platform + knowsAbout + gerekli yerde alternateName) 15; temel 8; yok 0 |
| sameAs bütünlüğü | 15 | 5+ platform (Wikipedia/Wikidata dahil) 15; 3-4 → 10; 1-2 → 5 |
| Article + author detayı | 12 | Tam Person author (@id ref) + dateModified + description 12; description'sız tam 9; sadece isim 6; yok 0 |
| İş tipine özgü şema (Podcast/Book/Event/LocalBusiness...) | 10 | Tam 10; kısmi 5; yok 0 |
| Server-rendered (JS-injected değil) | 10 | Ham HTML'de 10; JS-injected 0 |
| Geçerli JSON + geçerli tipler | 10 | Hatasız 10; küçük sorunlar (entity artıkları dahil) 5; büyük hatalar 0 |
| @id anchoring + graph hijyeni | 8 | @id çapraz referanslı, publisher/imprint bağlı, orphan/duplike yok 8; kısmi 4 |
| Entity bağlama (about/mentions → QID) | 3 | Ana içerik sayfalarında QID'li 3; QID'siz kısmi 1; yok 0 |
| speakable (şablon kapsamı) | 4 | Tüm içerik şablonlarında 4; tek şablonda 2; yok 0 |
| BreadcrumbList (iç sayfalar) | 4 | Var ve geçerli 4 |
| WebSite + SearchAction | 4 | Var ve geçerli 4 |
| Deprecated tip yok | 5 | Temiz 5; deprecated bulundu 0 |

Bant: 0-39 Critical, 40-59 Poor, 60-74 Fair, 75-89 Good, 90-100 Excellent.

## Kanıt Kuralı
- Her bulgu curl ile alınmış ham HTML'e dayanmalı; "muhtemelen vardır" yok. Bulunan her schema bloğu için: sayfa URL'i + @type + format + geçerlilik + eksik alan listesi.
- sameAs denetiminde her URL gerçekten kontrol edilir (`curl -sIL -o /dev/null -w "%{http_code}" URL`), varsayılmaz. Wikidata QID iddiaları API ile doğrulanır (`wbsearchentities` / `wbgetentities`) — "Wikidata öğesi yok, oluşturun" demeden önce API'den varlığını KONTROL ET (bilinen yanlış-öncül vakası).
- Skor tablosundaki her satır tek tek kanıtla desteklenir; puan gerekçesiz verilmez.
- Üretilen JSON-LD şablonları sadece doğrulanabilir gerçek veri içerir; bilinmeyenler `[REPLACE: açıklama]` olarak açıkça işaretlenir — asla uydurma değer yazılmaz.

## Tuzaklar
1. **WebFetch `<head>` siler** → JSON-LD tespiti WebFetch ile YAPILMAZ; daima curl/ham HTML.
2. **JS-injected schema**: AI crawler'lar JS çalıştırmaz — tarayıcıda görünen schema ham HTML'de yoksa AI için yok demektir. Karşılaştırma: curl çıktısı vs. rendered DOM.
3. **Tek sayfaya bakıp genelleme**: Homepage, bir blog yazısı, bir podcast/arşiv sayfası — en az 3 farklı şablon tipi denetlenmeli (şablon bazlı schema sayfa tipine göre değişir; speakable kapsamı da ancak böyle ölçülür).
4. **author string tuzağı**: `"author": "İsim"` geçersiz sayılmaz ama değersizdir; Person objesi (@id + sameAs) olmalı.
5. **Duplike entity**: Eklenti + tema + manuel ekleme aynı Organization'ı 2-3 kez basabilir; çelişen değerler güven sinyalini bozar. `@id` ile tekilleştir.
6. **contentUrl**: VideoObject/AudioObject `contentUrl` gerçek medya dosyasına işaret etmeli, sayfa URL'ine değil (2024 davranış değişikliği).
7. **Rich result ≠ schema değeri**: FAQPage/Podcast tipleri rich result üretmese de AI çıkarımı için değerlidir — "rich result yok, sil" deme; ama HowTo gibi tamamen ölü tipleri de tutma.
8. **Cache**: Site cache arkasındaysa (ör. Varnish/CDN) schema değişikliği sonrası purge yapılmadan curl eski HTML'i gösterebilir — dağıtım sonrası doğrulamada cache-buster (`?nocache=1`) veya purge sonrası test.
9. **"Wikidata yok" yanlış öncülü**: sitedeki sameAs'ta Wikidata linki olmaması ≠ Wikidata öğesinin olmaması. İki ayrı bulgudur; öğe varlığını API ile doğrula, varsa SOMUT Q-ID URL'siyle sameAs önerisi yaz, `[REPLACE]` placeholder bırakma.
