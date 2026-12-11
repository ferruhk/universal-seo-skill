# Podcast Modülü (yeni — hiçbir eski araçta yoktu)

## Amaç
Podcast odaklı bir sitenin (site profilinde `profil: podcast` olan ya da kullanıcının podcast olduğunu söylediği siteler) podcast
varlığının aranabilirlik/bulunabilirlik sağlığı: şema bütünlüğü, RSS feed, platform
varlığı, bölüm sayfası derinliği, indeksleme. Kontroller feed/HTML üzerinden çalışır —
CMS'e bağımlı değildir (WP + Seriously Simple Podcasting gibi kurulumların tipik
yolları yalnızca örnek olarak verilmiştir).

## Kontrol Listesi

### 1. Şema bütünlüğü (schema modülüyle koordineli — çift raporlama yapma)
- **PodcastSeries tekilliği:** arşiv sayfasında (`ARSIV` = arşiv path'i, ör.
  `/podcast-bolumleri/`) TEK PodcastSeries node olmalı.
  Doğrulama: `curl -s https://SITE/ARSIV/ | grep -c '"PodcastSeries"'`
  → 1'den fazlaysa mükerrer node (eklenti + snippet çakışması tipik neden; sitenin
  mükerrer-node geçmişi için bkz. site profilindeki Çözüm kaydı).
- **Arşiv sayfası ItemList markup'ı:** arşiv sayfasında bölüm listesi
  `ItemList` → `itemListElement` → (`ListItem` → `url`/`item` = PodcastEpisode sayfası)
  olarak işaretlenmiş mi? Doğrulama:
  ```bash
  curl -s https://SITE/ARSIV/ -A "Mozilla/5.0" | grep -c '"ItemList"'
  curl -s https://SITE/ARSIV/ -A "Mozilla/5.0" | grep -c '"itemListElement"'
  ```
  Sınıflama: ItemList + itemListElement var ve bölüm URL'lerini listeliyor = 🟢;
  ItemList var ama boş/eksik itemListElement = 🟡; hiç yok = 🟡 (öneri: hazır JSON-LD
  taslağıyla raporla — AI'ların arşivden bölüm envanteri çıkarmasını sağlar).
  Bu kontrolün SAHİBİ podcast modülüdür; schema modülü çapraz-referans verir, çift
  raporlamaz.
- **PodcastEpisode alanları:** her bölüm sayfasında `PodcastEpisode` içinde en az:
  `name`, `url`, `datePublished`, `partOfSeries` (kanonik @id'ye referans — inline kopya
  değil), `author`, `episodeNumber`, `image`, `associatedMedia`/`audio` (ses URL'si).
  Doğrulama: 2-3 bölüm sayfasından JSON-LD çek (curl, WebFetch DEĞİL), jq/görsel kontrol.
- **Organization.sameAs:** Spotify + Apple Podcasts + YouTube URL'leri sameAs dizisinde
  olmalı. Doğrulama: ana sayfa JSON-LD'sinde grep.

### 2. RSS feed sağlığı
- Feed URL tespiti: `curl -s https://SITE/ | grep -oE 'type="application/rss\+xml"[^>]*href="[^"]*"'`
  (SSP'de tipik: `/feed/podcast/`). Head'deki feed linki 301 zinciriyle mi gidiyor —
  hop'ları not et (doğrudan 200 ideal).
- Feed 200 + `content-type` XML dönmeli: `curl -sI <feed-url>`.
- iTunes etiketleri: `itunes:author`, `itunes:image`, `itunes:category`,
  `itunes:explicit`, kanal `description` dolu mu:
  `curl -s <feed-url> | grep -oE '<itunes:(author|image|category|explicit)[^>]*>' | sort | uniq -c`
- Her `<item>`'da `<enclosure>` (ses dosyası URL + type + length) var mı; enclosure
  URL'lerinden 1-2 tanesi gerçekten 200/206 dönüyor mu (HEAD isteği).
- **Enclosure MIME tutarlılığı:** feed'de beyan edilen `type` ile sunucunun gerçek
  `Content-Type`'ı aynı mı:
  ```bash
  curl -sI <enclosure-url> | grep -i content-type   # beyan: type="audio/mpeg" ↔ gerçek?
  ```
  Uyumsuzluk (ör. beyan `audio/mpeg`, gerçek `audio/mp4`) = 🟡 — bazı dizinler/player'lar
  dosyayı reddedebilir veya yanlış işleyebilir.
- **Bölüm açıklaması kalitesi (AI bulunabilirliği):** feed'deki her `<item>` için
  `<description>`/`<itunes:summary>` en az ~50 kelime mi; konu + konuk adı + ele alınan
  anahtar sorular açıkça yazılmış mı? AI asistanlar podcast'i SES üzerinden değil METİN
  üzerinden tanır — başlık+açıklama+transkript belirleyicidir. <20 kelimelik jenerik
  açıklama = 🟡. Doğrulama: son 3 item'ın description'ını çekip kelime say.
- Bölüm sayısı feed'de ≙ sitedeki bölüm sayısı (büyük fark = feed güncellenmiyor);
  aynı bölümün feed'de mükerrer görünmediğini de kontrol et (duplicate guid/başlık).

### 3. Platform varlığı
- WebSearch ile: `"<podcast adı>" spotify`, `"<podcast adı>" apple podcasts`,
  `"<podcast adı>" youtube` → resmi listing bulunuyor mu, doğru show mu?
- **Platform transkript durumu:** Apple Podcasts otomatik transkript ve Spotify
  transkriptleri platform-içi aramayı besler. Listing'de transkript görünüyor mu —
  WebSearch/manuel kontrol notu olarak raporla (dışarıdan tam doğrulanamıyorsa
  "doğrulanamadı" yaz, yok sayma).
- Sitedeki platform linkleri (header/footer/hero butonları) gerçek listing'e gidiyor mu:
  href'leri çıkar, her birine HEAD isteği (301 zincirlerini not et).
  Tuzak: boş/bozuk href kalıbını (`href="http://."` gibi tema/widget artıkları) özellikle
  ara: `grep -oE 'href="https?://\.?"'` (yaşanmış vaka için bkz. site profilindeki Çözüm kaydı).
- YouTube kanalı varsa: kanal handle'ı şemadaki sameAs ile tutarlı mı; Apple Podcasts
  listing'i farklı ülke mağazalarında (tr/us) tutarlı mı (ID ve show adı).

### 4. Bölüm sayfası içerik derinliği
- Örneklem: en yeni 3 bölüm sayfası. Her biri için ana içerik kelime sayısı
  (nav/footer hariç — `curl` + HTMLParser tabanlı metin çıkarımı; content modülüyle AYNI
  sayım yöntemi — modüller arası sayı çelişkisi üretme; yöntemi kanıtta belirt).
- Eşikler: <150 kelime = 🔴 thin (sadece player + 1 paragraf); 150-400 = 🟡;
  >400 veya transkript var = 🟢.
- Sayfa içi transkript var mı (aria/class'ta "transcript", veya uzun düz metin bloğu)?
  Sayfa içi transkript ChatGPT/Perplexity önerilerini besler (platform transkriptinden
  bağımsız değer). Zaman damgası/bölüm başlıkları (chapters) var mı? Konuk adı + bio
  linki var mı?
- Not: site profilinde "Bilinen durum" olarak kayıtlı içerik-derinliği sorunları (ör. thin
  bölüm sayfaları, bekleyen transkriptler) yeni bulgu olarak değil mevcut durum teyidi
  olarak raporlanır (bkz. site profilindeki Bilinen durum bölümü).
- **Chapter/zaman-damgası → Clip/SeekToAction şeması (araştırma 2026-09, skor-dışı bonus madde):**
  sayfada görünür zaman-damgalı chapter listesi VARSA (yukarıdaki soru), her chapter için
  formal `Clip` node'u (partOfEpisode → PodcastEpisode @id, name, startOffset, endOffset,
  url = bölüm URL'i + `#t=` fragment) + `potentialAction: SeekToAction` şeması var mı kontrol
  et: `curl -s https://SITE/BOLUM | grep -oE '"@type":"(Clip|SeekToAction)"'`. Chapters sayfada
  YOKSA önce onu öner (yukarıdaki madde), şema ikinci adım — chapters var ama şema yoksa 🟡
  (kaçırılmış GEO fırsatı, Google'ın Key Moments özelliğini besler), chapters da yoksa bu madde
  N/A. **Skor dışı/bonus** — mevcut "İçerik derinliği: 15" bloğunu bozmaz, ayrı puan kalemi
  AÇILMAZ. Tip tanımı `schema.md`'nin AKTİF listesinde zaten var, burada sadece UYGULAMA
  denetlenir (çift raporlama yapma).

### 5. İndeksleme
- GSC oturumu varsa (Katman 1): 2-3 bölüm URL'sini URL denetimiyle kontrol et.
- Yoksa: `WebSearch` ile bölüm başlığı tam-ifade araması (`site:` kullanma — güvenilmez
  yöntem, bilinen yanlış-alarm sınıfı). Bulunamazsa "indeks belirsiz" de, "indekste yok" DEME.

## Skorlama (0-100)
- Şema bütünlüğü: 30 (Series tekil 8, Episode alanları 12, arşiv ItemList 5, sameAs 5)
- RSS feed: 25 (erişilebilirlik 8, iTunes etiketleri 7, enclosure sağlığı + MIME 5,
  bölüm açıklaması kalitesi 5)
- Platform varlığı: 20 (listing'ler 10, site linkleri sağlam 10)
- İçerik derinliği: 15 (kelime eşiği 10, transkript/chapters 5)
- İndeksleme: 10
- Veri alınamayan alt kalem = o kalem N/A, ağırlığı kalan kalemlere orantılı dağıt.

## Kanıt Kuralı
Her bulgu: çalıştırılan curl/WebSearch sorgusu + ham çıktının ilgili satırları.
Kelime sayımlarında sayım yöntemini belirt. Platform listing iddialarında URL ver.
MIME bulgularında hem feed beyanını hem header çıktısını birebir yapıştır.

## Tuzaklar
- JSON-LD'yi WebFetch ile çekme (head kırpılır) — curl kullan.
- Feed büyük olabilir; tamamını değil grep'lenmiş özetini kanıta koy.
- Player iframe'leri (Spotify embed vb.) kelime sayımına dahil etme.
- partOfSeries inline kopya ile @id referansını karıştırma — inline kopya mükerrer
  node yaratır (schema modülünün orphan/duplicate kontrolüyle çakışırsa tek yerde raporla).
- Bot-block'lu platform sayfalarını (403 dönen listing) "kırık link" sayma —
  "doğrulanamadı (bot koruması)" yaz.
