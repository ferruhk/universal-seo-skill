# Teknik SEO Denetimi — technical.md

## Amaç
Sitenin taranabilirlik, indekslenebilirlik ve teknik sağlık temelini denetler: robots.txt, sitemap, canonical, meta description, redirect hijyeni, güvenlik header'ları, mobil sinyaller, JS-rendering bağımlılığı, IndexNow ve hreflang. Her bulgu ham çıktıyla kanıtlanır; tahmin yok.
AI crawler erişimi (GPTBot, ClaudeBot, PerplexityBot vb. robots.txt kuralları) bu modülün kapsamı DIŞINDADIR — `references/geo.md` modülüne bak.

## Zorunlu Örneklem Kuralı
Sayfa-bazlı kontroller (canonical, meta description, header, SSR) tek sayfayla verilemez. Örneklem EN AZ şunları içermeli:
- Ana sayfa
- 1 blog yazısı (post)
- 1 **Page post-type** sayfası (yazı değil — WP'de Pages şablonu farklı meta davranışı gösterir)
- 1 iletişim/yardımcı sayfa (Elementor vb. sayfa-oluşturucu şablonlu — `/iletisim/` benzeri)
- (varsa) 1 kategori/arşiv sayfası

## Kontrol Listesi
`SITE` = denetlenen alan adı (örn. `example.com`). Her komutta yerine koy.

### 1. robots.txt
- [ ] Dosya var ve 200 dönüyor: `curl -s -o /dev/null -w '%{http_code}' https://SITE/robots.txt`
- [ ] İçerik geçerli: `curl -s https://SITE/robots.txt` — her bloğun `User-agent:` ile başladığını, `Disallow:` / `Allow:` sözdizimini kontrol et
- [ ] `Disallow: /` ile tüm site yanlışlıkla kapatılmamış; önemli path'ler (CSS/JS dahil) engellenmemiş
- [ ] `Sitemap:` satırı var ve tam URL: `curl -s https://SITE/robots.txt | grep -i sitemap`
- [ ] `Crawl-delay` yok veya gerekçeli (indekslemeyi yavaşlatır)

### 2. XML Sitemap
- [ ] Erişilebilir: `curl -s -o /dev/null -w '%{http_code}' https://SITE/sitemap.xml` (yoksa `/sitemap_index.xml` ve robots.txt referansını dene)
- [ ] Geçerli XML: `curl -s https://SITE/sitemap.xml | xmllint --noout - && echo VALID`
- [ ] URL sayısı ≤50.000/dosya; aşıyorsa sitemap index kullanılmalı: `curl -s https://SITE/sitemap.xml | grep -c '<loc>'`
- [ ] `<lastmod>` var VE tarihler gerçekçi (hepsi aynı gün = şüpheli): `curl -s https://SITE/sitemap.xml | grep -o '<lastmod>[^<]*' | sort | uniq -c | sort -rn | head`
- [ ] `<priority>` / `<changefreq>` varsa bilgi notu (Google yok sayar, hata değil)
- [ ] Örneklem URL'ler 200 dönüyor (5-10 URL seç): `for u in $(curl -s https://SITE/sitemap.xml | grep -o '<loc>[^<]*' | sed 's/<loc>//' | head -10); do echo "$u $(curl -s -o /dev/null -w '%{http_code}' "$u")"; done`
- [ ] Sitemap'te noindex'li, redirect'li, non-canonical veya HTTP URL yok (örneklem URL'lerin canonical ve meta robots'unu kontrol et)
- [ ] Index sitemap kullanılıyorsa alt sitemap'lerin her biri fetch edilip ayrı ayrı doğrulanmalı (eklenti-üretimi yan sitemap'ler — ör. Elementor header/footer — redirect'li URL barındırabilir)

### 3. Canonical + Duplicate Yönetimi
- [ ] Her indekslenebilir sayfada tek bir `<link rel="canonical">` var: `curl -s https://SITE/SAYFA | grep -o '<link[^>]*canonical[^>]*>'`
- [ ] Self-referencing: canonical URL, sayfanın kendi nihai URL'siyle birebir aynı (protokol, host, trailing slash dahil)
- [ ] HTML canonical ile HTTP header canonical çelişmiyor: `curl -sI https://SITE/SAYFA | grep -i '^link:'`
- [ ] Canonical zinciri yok (A→B→C değil, A→C): canonical hedefini fetch edip onun canonical'ını kontrol et
- [ ] Canonical + noindex aynı sayfada birlikte değil (çelişkili sinyal)
- [ ] JS ile enjekte edilen canonical, ham HTML'dekiyle aynı (fark varsa Google ikisinden birini keyfi seçebilir — Aralık 2025 Google dokümantasyonu)
- [ ] **Duplicate küme + iç-link yönü analizi:** duplicate/demo sayfa kümesi tespit edilirse (aynı içerik iki slug'da, ör. `-demo` sürümleri) analiz varlıkla BİTMEZ — her sürümün iç-link profilini kıyasla:
  ```bash
  curl -s https://SITE/ -o /tmp/home.html
  grep -c 'href="[^"]*DEMO-SLUG' /tmp/home.html      # demo sürüme giden linkler
  grep -c 'href="[^"]*TEMIZ-SLUG' /tmp/home.html     # kanonik adaya giden linkler
  ```
  Aynı taramayı ilgili-yazılar bloklarında (2-3 içerik sayfası) tekrarla. Sınıflama: kanonik aday sıfır iç link alıyor + duplicate sürüm linkleniyor = 🔴 (link equity yanlış sürümde, kanonik aday YETİM); ikisi de linkleniyor = 🟡; yalnız kanonik linkleniyor = 🟢.

### 4. Meta Description
- [ ] Örneklemdeki HER sayfada varlık: `curl -s https://SITE/SAYFA | grep -oiE '<meta name="description"[^>]*>'`
- [ ] Uzunluk 50-160 karakter (içerik değerini `content="..."` içinden ölç): `curl -s https://SITE/SAYFA | grep -oiE '<meta name="description" content="[^"]*"' | awk -F'content="' '{print length($2)-1}'`
- [ ] İçerik sayfaya özgü mü (şablon/duplicate description değil — örneklem içinde birebir aynı description = 🟡)
- Sınıflama: indekslenebilir sayfada hiç yok = 🟡 (3+ sayfada sistematik yokluk = 🔴); <50 veya >160 karakter = 🟡; sayfaya özgü ve aralıkta = 🟢. Not: Google çoğu zaman yeniden yazar ama yokluk CTR ve Bing/Copilot tarafında somut kayıptır.
- Tuzak: demo→canlı içerik taşımalarında SEO eklentisi (Yoast vb.) alanları taşınmaz — duplicate küme bulunduysa description kontrolünü İKİ sürümde de yap.

### 5. HTTP Durum / Redirect Hijyeni
- [ ] http→https 301: `curl -sI http://SITE/ | head -5`
- [ ] www / non-www tek varyanta 301: `curl -sI -o /dev/null -w '%{http_code} %{redirect_url}\n' https://www.SITE/` (ve tersi)
- [ ] Trailing slash tutarlı — bir varyant 301 ile diğerine gitmeli: `curl -sI -o /dev/null -w '%{http_code} %{redirect_url}\n' https://SITE/sayfa/` ve `.../sayfa`
- [ ] Büyük/küçük harf varyantı 301 veya 404 dönüyor (200 = duplicate riski): `curl -s -o /dev/null -w '%{http_code}' https://SITE/SAYFA-BUYUK-HARF`
- [ ] Zincir yok (max 1 hop) — tüm atlama zincirini gör: `curl -sIL -o /dev/null -w '%{http_code} %{url_effective}\n' http://www.SITE/sayfa` ve adım adım: `curl -sI URL | grep -iE '^(HTTP|location)'` her hop için tekrarla
- [ ] Kalıcı taşımalar 302/307 değil 301/308
- [ ] Redirect döngüsü yok (`curl -sIL` "Maximum redirects" hatası vermiyor)
- [ ] Hata sayfaları gerçekten 404/410 dönüyor, soft-404 değil: `curl -s -o /dev/null -w '%{http_code}' https://SITE/var-olmayan-sayfa-xyz123`

### 6. Güvenlik Header'ları
Tek komutla topla: `curl -sI https://SITE/ | grep -iE 'strict-transport|content-security|x-content-type|x-frame|referrer-policy|permissions-policy'`
- [ ] `Strict-Transport-Security`: `max-age=31536000` (ideali `includeSubDomains` ile). `preload` direktifi yoksa DÜŞÜK-önem bilgi notu — preload geri dönüşü zor bir taahhüttür, otomatik öneri YAPMA, sadece durumu raporla.
- [ ] `X-Content-Type-Options: nosniff`
- [ ] `X-Frame-Options: DENY` veya `SAMEORIGIN` (ya da CSP `frame-ancestors`)
- [ ] `Referrer-Policy: strict-origin-when-cross-origin` veya daha sıkı
- [ ] `Content-Security-Policy` tanımlı (kapsamı raporda özetle; `Content-Security-Policy-Report-Only` varsa enforce edilmediğini belirt)
- [ ] `Permissions-Policy` tanımlı (eksikse düşük öncelik)
- [ ] SSL sertifikası geçerli/süresi dolmamış: `curl -sI https://SITE/ >/dev/null && echo OK` (hata verirse `curl -v` ile detay al)
- [ ] Mixed content yok: `curl -s https://SITE/ | grep -oE '(src|href)="http://[^"]*"' | head` (boş olmalı)
- [ ] WP REST API yüzeyi (bilgi düzeyi): `curl -s -o /dev/null -w '%{http_code}' https://SITE/wp-json/` — 200 ise bilgi-düzeyi madde: `/wp-json/wp/v2/users` üzerinden yazar/kullanıcı adı enumeration mümkün mü diye ek kontrol et (`curl -s https://SITE/wp-json/wp/v2/users | head -c 300`). Skoru etkilemez; güvenlik notu olarak raporla.

### 7. Mobil Uyumluluk Sinyalleri (HTML kaynak analizi)
- [ ] Viewport meta: `curl -s https://SITE/ | grep -o '<meta[^>]*viewport[^>]*>'` — `width=device-width, initial-scale=1` beklenir
- [ ] Responsive sinyaller: media query'ler, `srcset`/`sizes`/`<picture>` kullanımı kaynak kodda görünüyor
- [ ] Sabit genişlikli (viewport'tan geniş) elemanlar yok; taban font ≥16px
- [ ] Mobil içerik paritesi: masaüstünde görünen içerik mobilde de var (Temmuz 2024'ten beri Google SADECE mobil Googlebot ile tarar)
- Not: dokunma hedefi (≥48x48px) ve yatay kaydırma ancak render ile kesinleşir; kaynak analizi "risk göstergesi" olarak raporla

### 8. JS-Rendering / SSR Bağımlılığı
- [ ] Ham HTML'de ana içerik var (JS çalıştırmadan): `curl -s https://SITE/SAYFA | grep -oE '<h1[^>]*>[^<]*' ` ve gövde metninden bir cümle ara: `curl -s URL | grep -c 'BEKLENEN_METIN'`
- [ ] Gövde boş kök div değil: `<div id="root"></div>` / `<div id="app"></div>` + boş body = kritik CSR bulgusu
- [ ] Title, meta description, canonical, JSON-LD ham HTML'de (JS enjeksiyonu değil)
- [ ] Dahili linkler (navigasyon + içerik) ham HTML'de mevcut
- [ ] SSR sinyalleri: `__NEXT_DATA__`, `__NUXT__`, `data-server-rendered` veya klasik CMS çıktısı = olumlu
- [ ] `<noscript>` fallback'i var mı ve anlamlı mı (JS-bağımlı birincil içerik göstergesi)
- [ ] Non-200 sayfalarda JS'e güvenilmiyor (Google non-200'lerde JS render etmez)
- Ciddiyet: body tamamen boş = KRİTİK; ana içerik var ama nav/ikincil içerik JS'li = ORTA; tam SSR = GEÇTİ

### 9. IndexNow
- [ ] Key dosyası var mı: `curl -s -o /dev/null -w '%{http_code}' https://SITE/$(KEY).txt` — key bilinmiyorsa CMS eklentisi/entegrasyon var mı diye sor veya kaynakta ipucu ara
- [ ] Yoksa öneri olarak raporla: Bing/Yandex/Naver anında indeksleme sağlar; ChatGPT ve Copilot Bing indeksini kullandığı için dolaylı AI görünürlük etkisi vardır. Google desteklemez.
- Tuzak (bilinen yanlış-alarm sınıfı): "kanıt bulunamadı" ≠ "kurulu değil" — eklenti tabanlı kurulum dışarıdan görünmeyebilir. Site profilinin Bilinen durum / Çözüm kaydı bölümlerini kontrol etmeden "IndexNow yok" bulgusu ÜRETME (bkz. site profili `<çıktı kökü>/<site>/profile.md`).
- **Google Indexing API — KAPSAM DIŞI, kullanma (araştırma 2026-09 doğrulandı):** bu API
  yalnızca `JobPosting` veya `BroadcastEvent` (canlı yayın) içeren sayfalar içindir —
  blog/podcast/genel içerik sitesi için kapsam dışı. Google mühendisleri bunun evergreen
  sayfalarda YANLIŞ kullanımının indekslemeyi KÖTÜLEŞTİRDİĞİNİ gözlemlediklerini belirtti.
  "Hızlı indeksleme için Indexing API kullanalım" önerisi bu site tipleri için HER ZAMAN
  reddedilmeli — IndexNow (yukarıda) veya normal sitemap/GSC akışı doğru yol.

### 10. Hreflang (çok dilli site ise)
Toplama: `curl -s https://SITE/SAYFA | grep -o '<link[^>]*hreflang[^>]*>'` (sitemap yöntemi kullanılıyorsa sitemap'teki `xhtml:link` girdilerini kontrol et)
- [ ] Self-referencing etiket var ve canonical URL ile birebir aynı (yoksa Google tüm seti yok sayar)
- [ ] Karşılıklılık (return tags): A→B varsa B→A da var — her alternatif URL'yi fetch edip setini karşılaştır (tam mesh)
- [ ] `x-default` var, sette tek ve tüm versiyonlardan dönüş etiketi alıyor
- [ ] Dil kodları ISO 639-1 (`en`, `tr`; `eng`✗, `jp`✗→`ja`), bölge ISO 3166-1 Alpha-2 (`en-GB`; `en-uk`✗)
- [ ] Hreflang yalnızca canonical URL'lerde; protokol (hepsi HTTPS) ve trailing slash seti içinde tutarlı
- [ ] HTML + sitemap çifte implementasyon yok (tek yöntem; büyük sitede sitemap tercih)
- Tuzak: çeviri sayfası ana sayfaya değil TEMATİK karşılığına eşlenebilir (ör. `/en/` ↔ `/hakkinda/`) — bu tasarım kararıdır, "eksik hreflang" değil; site profilindeki bilinen eşleşmeleri kontrol etmeden yanlış alarm üretme.

### 11. URL Yapısı
- [ ] Temiz, okunabilir slug'lar: küçük harf, tire ile ayrım (underscore değil), session ID / gereksiz parametre yok
- [ ] Mantıklı hiyerarşi (`/kategori/sayfa`), >4 seviye derinlik yok, URL <100 karakter tercih
- [ ] Parametre varyantları duplicate üretmiyor (canonical veya robots ile yönetiliyor)
- [ ] Önemli sayfalar ana sayfadan ≤3 tık derinlikte (dahili link kontrolü)
- Doğrulama: sitemap'ten 10-20 URL örnekle, kalıpları gözle değerlendir: `curl -s https://SITE/sitemap.xml | grep -o '<loc>[^<]*' | sed 's/<loc>//' | head -20`

### 12. E-posta / DNS Güvenliği (SPF, DMARC) — ⚪ SEO-DIŞI (sıralama faktörü değil, genel alan-adı/e-posta hijyeni)
Not: bu madde SİTENİN KENDİSİNİ değil, alan adının DNS TXT kayıtlarını denetler — herhangi bir WP eklentisi (form bildirimi, bülten, transactional mail) alan adı üzerinden e-posta gönderiyorsa SPF/DMARC eksikliği spoofing/phishing riski ve teslim edilebilirlik (deliverability) sorunu yaratır. Standartlar: SPF = RFC 7208, DMARC = RFC 7489 (DKIM = RFC 6376 ayrı bir mekanizmadır, tek bir TXT kaydı olarak DNS'te aranamaz — bu maddenin kapsamı dışında).
- [ ] SPF kaydı var: `curl -s "https://dns.google/resolve?name=SITE&type=TXT" | grep -o 'v=spf1[^"]*'` — `dig` kuruluysa alternatif: `dig +short TXT SITE | grep spf1`
- [ ] DMARC kaydı var (`_dmarc.SITE` alt alanında): `curl -s "https://dns.google/resolve?name=_dmarc.SITE&type=TXT" | grep -o 'v=DMARC1[^"]*'` — alternatif: `dig +short TXT _dmarc.SITE`
- [ ] SPF mekanizma sayısı ≤10 DNS lookup (RFC 7208 §4.6.4 zorunlu limit — `include`/`a`/`mx`/`ptr`/`exists`/`redirect` her biri 1 lookup sayar): limit aşılırsa alıcı sunucu kaydı `permerror` ile TAMAMEN YOK SAYAR — kayıt DNS'te var görünse de fiilen devre dışı olabilir; mekanizmaları elle say veya şüphede belirt
- [ ] DMARC policy (`p=`) değeri raporda belirtilir — `p=none` izleme-only, `p=quarantine`/`p=reject` daha güçlü koruma (eksiklik değil ama düşük-güvenlik notu); `sp=` (subdomain policy) yoksa alt alan adları `p=`'den miras alır, bu genelde gözden kaçar
- Sınıflama: SPF veya DMARC hiç yok = 🟡 (site e-posta gönderen bir eklenti/form KULLANIYORSA 🔴'ya yükselt); ikisi de var + DMARC `p=quarantine`/`reject` = 🟢
- **Kapsam sınırı (önemli — yanlış güven tuzağı):** bu kontrol yalnız kaydın DNS'te VAR OLUP OLMADIĞINI doğrular. SPF'in fiilen sitenin gönderen IP'leriyle HİZALI (aligned) olduğunu KANITLAMAZ — üçüncü-parti gönderim aracı (SMTP relay, form eklentisi, bülten servisi) `include:` listesine eklenmemişse veya `envelope-from` (Return-Path) domaini görünen `From:` domainiyle hizalı değilse, kayıt DNS'te mevcut olsa bile o e-postayı KORUMAZ. Bu yalnız canlı test e-postası gönderip header'ları (`Authentication-Results`) inceleyerek veya DMARC RUA rapor verisiyle doğrulanabilir — basit DNS TXT sorgusu bunu YAPAMAZ. Bulguyu "kayıt mevcut" olarak raporla, "gönderim güvenli/hizalı" olarak ASLA raporlama.
- Tuzak: `dns.google` gibi public resolver kullan — yerel/ISP DNS cache'i eski sonuç dönebilir; şüphede `https://1.1.1.1/dns-query` (header: `accept: application/dns-json`) ile çapraz doğrula.

### 13. Domain Kayıt / RDAP-WHOIS İzleme
Not (2026 güncel durum): ICANN, 28 Ocak 2025 itibarıyla gTLD'ler için WHOIS protokolünü resmen "sunset" etti ve RDAP'ı (Registration Data Access Protocol) birincil/yetkili kaynak yaptı — .com/.name/.post istisna, bu üçü hâlâ WHOIS sunmak ZORUNDA (alan adı .com ise whois hâlâ çalışır). RDAP yapılandırılmış JSON döner, RFC/ICANN politikası açısından ÖNCELİKLİ yöntem olarak kullanılmalı; whois ikincil/yedek yöntem.
- [ ] Domain expiry (bitiş) tarihi — önce RDAP dene: `curl -s https://rdap.org/domain/SITE` (rdap.org, IANA bootstrap kaydına göre doğru registry RDAP sunucusuna yönlendiren public redirector'dır) — JSON içinde `"eventAction": "expiration"` olan `events` girdisini ara: `jq` varsa `curl -s https://rdap.org/domain/SITE | jq -r '.events[] | select(.eventAction=="expiration") | .eventDate'`, yoksa `curl -s https://rdap.org/domain/SITE | grep -A1 expiration`
- [ ] RDAP başarısız/boş dönerse (bazı ccTLD'ler — ör. `.tr` — henüz tam RDAP desteklemiyor) klasik whois'e düş: `whois SITE | grep -iE 'expir'`
- [ ] Expiry tarihi bugünden itibaren >90 gün uzakta
- Sınıflama: <30 gün = 🔴 KRİTİK (süresi dolan domain = site tamamen ÇÖKER, tüm SEO değeri sıfırlanır — geri dönüşü zor); 30-90 gün = 🟡; >90 gün = 🟢
- Tuzak: registrar'a göre whois alan adı farklı (`Registry Expiry Date`, `Expiration Date`, `paid-till`) — regex'i esnek tut, tek bir alan adına güvenme; RDAP JSON'da bu alan standarttır (`eventAction: expiration`) ama bazı registry'ler ek olay tiplerini (`registration`, `last changed`) de aynı diziye ekler, doğru `eventAction` filtresine dikkat et. Otomatik yenileme (auto-renew) açık olsa bile kart/ödeme süresi gibi ikincil riskler var; raporda "otomatik yenileme kullanıcıya soruldu mu" notu düş, bu kontrolü tek seferlik sayma — her denetimde tekrarla.
- [ ] **DNS kayıt envanteri (bilgi amaçlı, skor etkilemez):** `dig A SITE`, `dig AAAA SITE`, `dig CNAME SITE`, `dig NS SITE`, `dig MX SITE` (public resolver: `dig @8.8.8.8 ...` veya `curl -s "https://dns.google/resolve?name=SITE&type=NS"`) — kayıt sayıları/değerleri raporda tek satır özet geçer. Amaç aktif bulgu üretmek değil, beklenmeyen DNS sürprizlerini (unutulmuş eski MX, fazladan A kaydı) yakalamak.
- [ ] **Hosting IP/coğrafya (bilgi amaçlı):** çözümlenen IP'nin coğrafi konumu (ör. `curl -s https://ipapi.co/IP/json/`) — CDN/proxy (Cloudflare vb.) arkasındaysa dönen IP gerçek origin değil proxy edge'idir, bunu raporda açıkça belirt (yanlış-alarm tuzağı: "sunucu X ülkesinde" bulgusu aslında sadece CDN edge konumu olabilir).

### 14. Dış Bağlantı Güvenliği (target="_blank" + rel="noopener") — ⚪ DÜŞÜK SEO-DEĞERİ (2020'den beri tarayıcı varsayılanı, risk fiilen ortadan kalktı)
- [ ] `target="_blank"` içeren linkler `rel="noopener"` veya `rel="noreferrer"` taşıyor: `curl -s https://SITE/SAYFA | grep -oE '<a[^>]*target="_blank"[^>]*>'` — her eşleşmede `rel=` değerini kontrol et
- Risk: eksik `rel="noopener"`, açılan sayfanın `window.opener` üzerinden orijinal sekmeyi manipüle edebilmesine izin verir (tabnabbing — bkz. MDN: `rel="noopener"` HTML attribute value); `rel="noreferrer"` da AYNI `window.opener` korumasını sağlar (ek olarak `Referer` header'ını da bastırır), bu yüzden ikisinden biri (ikisi birden değil) yeterlidir
- Sınıflama: örneklemde 1+ eksik = 🟡; tema/eklenti şablonunda sistematik (tüm dış linkler eksik) = 🟠
- Not (2026 güncel durum — önem seviyesi güncellendi): HTML Living Standard, Mayıs 2020'den beri `target="_blank"` için `noopener` davranışını TARAYICI VARSAYILANI yaptı — Chrome, Firefox ve Safari `rel` etiketi hiç yazılmasa da `window.opener`'ı otomatik `null` döner (bkz. chromestatus.com/feature/6140064063029248 "Anchor target=_blank implies rel=noopener by default"; caniuse `mdn-html_elements_a_implicit_noopener`). Bu nedenle **tabnabbing riski modern evergreen tarayıcılarda fiilen ORTADAN KALKMIŞTIR** ve bu maddenin ciddiyeti düşürülmelidir — ama tamamen atlanmamalı, çünkü: (a) `Referer` header'ı `noreferrer` açıkça yazılmadıkça hâlâ sızar (gizlilik/analytics kirliliği — varsayılan davranış bunu KAPSAMAZ), (b) bazı gömülü WebView/eski tarayıcı ortamları varsayılanı desteklemeyebilir, (c) üçüncü-parti denetim araçları (AIOSEO, SEOptimer, Sitechecker — gerçek bir denetimde üçü de bu bulguyu bağımsız verdi) hâlâ eksikliği rapor eder ve açıkça `rel` yazmak hâlâ best-practice kabul edilir. Sonuç: madde DÜŞÜK ÖNCELİK best-practice notu olarak raporlanmalı, kritik güvenlik açığıymış gibi ÇERÇEVELENMEMELİ.

### 15. Dış Bağlantı Sağlığı (Link Rot)
- [ ] Sayfadaki dış (site dışı) linkleri çıkar: `curl -s https://SITE/ | grep -oE 'href="https?://[^"]*"' | grep -v 'SITE'`
- [ ] Örneklenen dış linklerin (özellikle footer/header sosyal medya ikonları) HTTP durumu 2xx/3xx: `for u in ...; do echo "$u $(curl -s -o /dev/null -w '%{http_code}' "$u")"; done`
- Sınıflama: 4xx/5xx dönen dış link = 🟡 (kullanıcı deneyimi + marka güvenilirliği; sıralama etkisi dolaylı ama somut)
- Not: yalnız ana sayfa + footer/header (site geneli görünen) linkler örneklenir, içerik-içi dış linklerin TAMAMI taranmaz (kapsam dışı). Bilinen vaka: bir sitede footer sosyal medya linklerinden biri 4xx/5xx dönüyordu — bulgu 3 bağımsız harici araç tarafından ayrı ayrı doğrulandı.
- Ölçek notu: bu skill kapsamında yukarıdaki `curl` döngüsü yeterlidir (kurulum gerektirmez, hızlı örneklem). Tüm site genelinde kapsamlı link taraması gerekirse (yüzlerce içerik sayfası) açık-kaynak alternatifler var: `linkchecker` (Python/GPL, recursive crawl + çoklu çıktı formatı — HTML/CSV/XML) veya `muffet` (Go, çok hızlı ama agresif hız yüzünden hedef sunucudan 429 riski taşır, `--rate-limit` ile yavaşlatılmalı). Bu araçlar skill'in zorunlu adımı DEĞİL, isteğe bağlı derinleştirme; kurulum gerektirdikleri için varsayılan yöntem olarak önerilmez.

### 16. URL Parametre Enjeksiyonu — ⚪ SEO-DIŞI (güvenlik konusu, sıralama faktörü değil; ⚠️ yalnız yüzeysel sinyal — kesin bulgu üretme)
Bu madde tek bir zafiyet değil, ÜÇ farklı sınıfı kapsar — raporlarken karıştırma:
- **Reflected XSS**: query parametresi sunucu tarafında sanitize/encode edilmeden HTML yanıtına ham yazılıyor; tarayıcı bunu script olarak çalıştırır (kalıcı değil, yalnız o isteğe özel — link tıklanmadan tetiklenmez)
- **Open redirect**: bir redirect parametresi (`?redirect=`, `?next=`, `?return_url=`) whitelist'e bağlı değil, keyfi harici domaine yönlendirebiliyor — genelde tek başına değil, phishing zincirinin bir adımı olarak (güvenilir domain üzerinden harici siteye atlatma) kullanılır
- **Web cache poisoning via unkeyed parameters**: önünde CDN/sayfa cache'i varsa ve cache anahtarı (cache key) BAZI query parametrelerini dışarıda bırakıyorsa (ör. `utm_*`, tracking parametreleri — "unkeyed"), bu parametreye zararlı bir payload (ör. reflected XSS string'i) koymak zehirli yanıtın CACHE'LENMESİNE ve sonra o URL'yi normal ziyaret eden TÜM kullanıcılara servis edilmesine yol açabilir (bkz. PortSwigger Web Security Academy: "Web cache poisoning via an unkeyed query parameter") — reflected XSS'i tek istekten TÜM ziyaretçilere yayan bir çarpan etkisidir, bu yüzden CDN'li sitelerde diğer ikisinden daha ciddiye alınmalı
- [ ] Rastgele/bilinmeyen query parametresi HTML çıktısında ham (escape edilmemiş) şekilde yansıyor mu: `curl -s "https://SITE/?xyzTest=<script>alert(1)</script>"` çıktısında string'in encode edilmeden göründüğüne bak
- [ ] Redirect parametreleri (`?redirect=`, `?next=`, `?return_url=` vb.) varsa hedefin whitelist'e mi bağlı yoksa keyfi harici URL'e mi izin verdiği kontrol edilir (open redirect riski)
- [ ] Arama/filtre parametreleri (`?s=`, `?query=`) HTML'e yazılırken sanitize ediliyor mu
- [ ] CDN/cache varsa (Bölüm 6/Tuzaklar'daki `x-cache`, `cf-cache-status` header'larıyla tespit edilir), rastgele bir query parametresi ekleyip yanıtın cache durumunu ve parametrenin yansıyıp yansımadığını birlikte kontrol et: `curl -sI "https://SITE/?xyzCacheTest=1" | grep -iE 'x-cache|cf-cache-status|age'` — yansıma VE cache HIT birlikteyse unkeyed-parameter poisoning riski özellikle vurgulanmalı
- **Önemli çekince:** bir dış araç bunu KRİTİK diye işaretlemiş olabilir ama bu madde yalnız yüzeysel bir sinyal testidir — kesin XSS/injection doğrulaması derinlemesine test (payload çeşitlendirme, encoding bypass, WAF davranışı) ister. Bu skill kapsamında **"potansiyel risk, manuel/güvenlik-uzmanı doğrulaması önerilir"** olarak raporla; kesin güvenlik açığı bulgusu ÜRETME.
- Sınıflama: yansıma tespit edilirse = 🟡 (doğrulanmamış potansiyel risk); CDN cache HIT ile birlikte yansıma tespit edilirse = 🟠 (çarpan etkisi riski, öncelik yükselt); asla otomatik 🔴 verilmez.

### 17. Favicon Eksiksizliği — ⚪ DÜŞÜK SEO-DEĞERİ (kozmetik/UX, doğrudan sıralama etkisi yok)
Google'ın resmi gereksinimi (bkz. developers.google.com/search/docs/appearance/favicon-in-search): favicon KARE (1:1 en-boy oranı) olmalı ve EN AZ 8x8px — ama yüksek-DPI ekranlarda net görünmesi için 48x48px'in ÜZERİNDE bir boyut ayrıca önerilir. Google hostname başına yalnız TEK favicon destekler (alt dizinler değil, sadece alt alan adları ayrı favicon alabilir); dosyanın Googlebot/Googlebot-Image tarafından crawl edilebilir (robots.txt'te engellenmemiş) ve URL'sinin STABİL olması şart.
- [ ] `.ico` dosyası kök dizinde: `curl -s -o /dev/null -w '%{http_code}' https://SITE/favicon.ico`
- [ ] HTML'de `<link rel="icon">` etiketleri: `curl -s https://SITE/ | grep -oE '<link[^>]*icon[^>]*>'`
- [ ] Birden fazla `sizes` varyantı var (16x16, 32x32, 180x180 Apple touch icon, 192x192/512x512 Android) — tek boyut = eksik kapsam
- [ ] `type` attribute doğru (`image/png`, `image/x-icon` vb.)
- [ ] Web app manifest var: `curl -s https://SITE/ | grep -oE '<link[^>]*manifest[^>]*>'` — varsa manifest içeriğini fetch edip icon listesini doğrula (Android artık manifest'te vektör değil raster/PNG icon bekliyor)
- 2026 güncel pratik notu: yaygınlaşan minimal favicon stratejisi 3 dosyaya indi — `icon.svg` (modern tarayıcılar; ölçeklenebilir, `prefers-color-scheme` ile dark-mode desteği verebilir), `favicon.ico` (32x32, isteğe bağlı +16x16 — SADECE eski tarayıcı/bookmark/RSS okuyucu uyumluluğu için tutulur), `apple-touch-icon.png` (180x180, iOS ana ekran kısayolu için). Google'ın kendisi `.ico` formatını ZORUNLU KILMIYOR (herhangi bir geçerli format kabul eder) — ama fiili tarayıcı/OS konvansiyonu nedeniyle `.ico` eksikliği hâlâ pratik bir UX/uyumluluk boşluğu sayılır, doğrudan Google sıralama kaybı değildir.
- Sınıflama: yalnız tek favicon.ico var, manifest/sizes yok = 🟡 düşük öncelik (çoğunlukla WP tema/eklenti otomatik halleder); tamamen yok = 🟡 (marka/UX sinyali, doğrudan sıralama etkisi yok)

### 18. Eski / Deprecated HTML Taraması — ⚪ DÜŞÜK SEO-DEĞERİ (hızlı sanity-check, modern WP'de neredeyse hep temiz çıkar)
- [ ] Flash kalıntısı yok: `curl -s https://SITE/ | grep -ciE '<embed[^>]*\.swf|application/x-shockwave-flash'`
- [ ] Deprecated etiket yok: `curl -s https://SITE/ | grep -oiE '<(marquee|blink|center|font)[^>]*>'`
- [ ] `<iframe>` sayısı makul (aşırı gömme = performans + erişilebilirlik riski): `curl -s https://SITE/ | grep -c '<iframe'`
- [ ] **Charset/doctype çakışması:** aynı sayfada hem eski `<meta http-equiv="Content-Type" content="text/html; charset=...">` hem modern `<meta charset="...">` birlikte var mı: `curl -s https://SITE/ | grep -ciE '<meta[^>]*http-equiv=["\x27]?content-type|<meta[^>]*charset='` — ikisi birden fazlalık/artık kod sayılır (zararsız ama temizlenebilir); ayrıca `<!DOCTYPE html>` eksikliği (quirks mode riski) ayrı kontrol edilir: `curl -s https://SITE/ | head -1 | grep -ciE '<!DOCTYPE html>'`
- Sınıflama: bulgu varsa hepsi düşük-öncelik 🟡 — modern WP sitelerinde nadiren rastlanır (bu etiketler HTML Living Standard'da "obsolete/non-conforming features" olarak işaretli; tarayıcılar hâlâ render eder ama yeni içerikte kullanılmamalı).

## Skorlama
Toplam 100 puan. Kategori içi puan = geçen madde oranı x kategori ağırlığı.

| Kategori | Puan |
|---|---|
| JS-Rendering / SSR | 18 |
| robots.txt + Sitemap (taranabilirlik) | 15 |
| Canonical / duplicate + iç-link yönü | 15 |
| HTTP durum / redirect hijyeni | 15 |
| Güvenlik header'ları (HTTPS dahil) | 10 |
| Hreflang (çok dilli değilse puanı taranabilirlik+canonical'a eşit dağıt) | 8 |
| Meta description (örneklem kapsamı) | 6 |
| Mobil sinyaller | 5 |
| URL yapısı | 5 |
| IndexNow | 3 |

Otomatik kesintiler (kategori puanından bağımsız, toplamdan düş):
- HTTPS yok veya http→https redirect yok: -30 (kritik)
- robots.txt tüm siteyi engelliyor / önemli sayfada kazara noindex: -25
- Body ham HTML'de boş (tam CSR): -20
- Duplicate kümede kanonik aday yetim (tüm iç linkler yanlış sürümde): -10
- Domain expiry <30 gün (Bölüm 13): -15 (kritik risk — site kapanma tehlikesi)

Yorum: 90-100 mükemmel · 70-89 iyi · 50-69 çalışma gerek · 30-49 zayıf · 0-29 kritik.

Not: Bölüm 12, 14-18 (DNS/e-posta güvenliği, dış link güvenliği/sağlığı, URL parametre riski, favicon, deprecated HTML) kategori ağırlıklarına dahil değildir — bilgi/güvenlik notu olarak raporlanır, ayrı bir kesinti üretmez (istisna: Bölüm 13 domain expiry, yukarıdaki otomatik kesinti listesinde).

## Kanıt Kuralı
Her bulgu için ham çıktı kaydet — "eksik görünüyor" değil, komut + çıktı:
- Redirect bulguları: her hop için `HTTP/...` durum satırı + `location:` header'ı (tam zincir)
- Header bulguları: ilgili header satırının kendisi (`curl -sI` çıktısından kes)
- robots.txt/sitemap: ilgili satırların birebir alıntısı + fetch status kodu
- Canonical/hreflang/meta description: HTML'den etiketlerin birebir kopyası + hangi URL'den alındığı
- İç-link yönü: grep sayıları + hangi dosyada arandığı
- SSR: ham HTML'de aranan metnin grep sonucu (bulundu/bulunamadı, satır örneği)
- DNS/WHOIS bulguları: sorgu ham çıktısı (`dns.google`/RDAP JSON veya `whois` çıktısı) + sorgu tarihi
- Dış link/favicon/deprecated HTML bulguları: grep çıktısı + kontrol edilen tam URL
- Her kanıtta test edilen tam URL ve tarih yer almalı. Kanıtsız bulgu rapora girmez; doğrulanamayan madde "kontrol edilemedi" olarak işaretlenir, "başarısız" değil.

## Tuzaklar
- **Cache katmanları redirect'i maskeler**: CDN/sayfa cache'i, sunucu-seviyesi redirect'i cache'lenmiş 200 ile gizleyebilir. `curl` çıktısında `x-cache`, `cf-cache-status`, `age` header'larına bak; şüphede `-H 'Cache-Control: no-cache'` ve farklı varyantlarla tekrar test et. Düzeltme sonrası doğrulama, cache purge edilmeden anlamsızdır.
- **Sadece ana sayfa kontrolü yanıltır**: header'lar, canonical, meta description, SSR ve redirect davranışı sayfa tipine göre değişebilir. Zorunlu Örneklem Kuralı'ndaki çeşitliliği uygula — sayfa-oluşturucu şablonlu yardımcı sayfalardaki çift-H1 ve Page şablonlarındaki meta-description boşlukları tipik olarak örneklem dışı kaldıkları için kaçırılır (yaşanmış vakalar site profilindeki Tuzaklar bölümünde tutulur).
- **WebFetch içeriği işler/soyar**: WebFetch markdown'a çevirir, header'ları ve ham HTML'i gizler — SSR, header ve redirect kontrolü SADECE `curl` ile yapılır.
- **`curl -L` zinciri gizler**: `-L` nihai sayfayı gösterir ama ara hop'ları yutar. Zincir analizi için hop hop `-I` (follow olmadan) ilerle; `-w '%{num_redirects}'` ile hop sayısını doğrula.
- **User-agent farkı**: bazı sunucular curl'e farklı yanıt verir (bot koruması, 403). `-A "Mozilla/5.0..."` ile tekrar dene; iki çıktı farklıysa bunu ayrıca raporla (cloaking riski).
- **Sitemap'e körü körüne güven**: sitemap'teki URL'ler canlı site davranışını garanti etmez — örneklem URL'leri mutlaka fetch et.
- **Lab verisi ≠ saha verisi**: HTML kaynak analizi CWV/mobil için sadece "risk göstergesi"dir; kesin ölçüm PSI/CrUX ister. Raporda tahmini bulguları ölçümden ayır.
- **Tek self-referencing hreflang hatası tüm seti geçersiz kılar**: bir dil versiyonundaki eksik, diğerlerinin de sinyalini bozar; seti bütün olarak doğrula.
- **FID artık yok**: etkileşim metriği INP'dir (Mart 2024'ten beri); FID'e hiçbir yerde referans verme.
- **302'nin "geçici" mazereti**: yıllardır duran 302, niyet ne olursa olsun 301'e çevrilmelidir; raporda süresine değil davranışına göre değerlendir.
- **Duplicate tespiti yarım analiz**: iki sürümün varlığını raporlayıp iç-link yönünü atlamak, en kritik boyutu (link equity'nin hangi sürümde toplandığını) kaçırmaktır — Bölüm 3'teki iç-link adımı atlanamaz.
