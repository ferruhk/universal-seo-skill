# GEO Denetimi — AI Crawler, llms.txt, Platform Hazırlığı, Entity Otoritesi

## Amaç

Sitenin AI arama motorlarında (Google AI Overviews, ChatGPT, Perplexity, Gemini, Bing Copilot, Claude) görünür ve alıntılanabilir olmasını denetlemek. Dört katman: (1) AI crawler'lar siteye GERÇEKTEN erişebiliyor mu (CDN/WAF katmanı dahil), (2) llms.txt var ve geçerli mi, (3) her platformun kendine özgü sinyalleri karşılanıyor mu, (4) marka AI'ların güvendiği platformlarda (Wikipedia, Reddit, YouTube, LinkedIn) bir entity olarak tanınıyor mu. Not: Ahrefs (Aralık 2025, 75K marka) — marka mention'ları AI görünürlüğüyle backlink'lerden ~3x daha güçlü korelasyon gösteriyor; YouTube ~0.737, Domain Rating ~0.266.

## AI Crawler Erişimi

### Crawler/UA Tablosu (2026-08 durumu)

| User-Agent | Operatör | Amaç | Öneri |
|---|---|---|---|
| GPTBot | OpenAI | ChatGPT browse + training | ALLOW (kritik) |
| OAI-SearchBot | OpenAI | ChatGPT Search (training YOK) | ALLOW (kritik) |
| ChatGPT-User | OpenAI | Kullanıcı isteğiyle URL ziyareti | ALLOW (kritik) |
| ClaudeBot | Anthropic | Claude web search/fetch (ana crawler) | ALLOW (kritik) |
| Claude-SearchBot | Anthropic | Claude arama indeksi | ALLOW (kritik) |
| Claude-User | Anthropic | Kullanıcı isteğiyle ziyaret (claude-code token'ı da taşıyabilir) | ALLOW |
| anthropic-ai / claude-web | Anthropic | **DEPRECATED** — güncel set: ClaudeBot + Claude-User + Claude-SearchBot | robots.txt'te eski adlara kural varsa güncelle |
| PerplexityBot | Perplexity | Perplexity index | ALLOW (kritik) |
| Perplexity-User | Perplexity | Kullanıcı isteğiyle ziyaret (robots.txt'i yok sayabilir; uyum tutarsızlıkları dokümante — Cloudflare, Ağu 2025) | ALLOW |
| Google-Extended | Google | Gemini training/AIO iyileştirme (Search sıralamasını ETKİLEMEZ) | ALLOW |
| Googlebot | Google | Search + AI Overviews kaynağı | ALLOW (zorunlu) |
| GoogleOther | Google | Google AI/araştırma | ALLOW |
| Google-CloudVertexBot | Google | Vertex AI site-arama/grounding | ALLOW |
| Bingbot | Microsoft | Bing index → Copilot + ChatGPT Search temeli | ALLOW (zorunlu) |
| MistralAI-User | Mistral | Le Chat kullanıcı istekleri | ALLOW |
| DuckAssistBot | DuckDuckGo | DuckAssist AI cevapları | ALLOW |
| Applebot-Extended | Apple | Apple Intelligence training | ALLOW |
| Amazonbot | Amazon | Alexa/Amazon AI | ALLOW |
| FacebookBot / meta-externalagent | Meta | Meta AI toplu eğitim/indeksleme (batch) | ALLOW |
| Meta-ExternalFetcher | Meta | Kullanıcı-tetiklemeli gerçek-zamanlı getirme (Meta AI/WhatsApp/Instagram/Messenger'da "şu sayfayı getir") — meta-externalagent'tan AYRI bot, Cloudflare AI Crawl Control resmi referansında ayrı satır (2026-09 araştırma) | ALLOW |
| CCBot | Common Crawl | Training dataset (canlı aramayı etkilemez) | Tercihe bağlı |
| Bytespider | ByteDance | Doubao/TikTok AI; agresif crawler | Batı pazarı için BLOCK uygun |
| cohere-ai | Cohere | Model training | Tercihe bağlı |

Ek notlar:
- **Google user-triggered fetcher'ları (Google-Agent / Project Mariner) robots.txt'i YOK SAYAR** — kontrol ancak IP bazlı yapılabilir: `https://developers.google.com/crawling/ipranges/user-triggered-agents.json`. robots.txt denetiminde bu botlar için kural aramak anlamsızdır; raporda bilgi notu olarak geç.
- xAI/Grok bildirimsiz ve spoofed UA ile gezebilir — UA testi ile tespit edilemez; davranışsal/log analizi gerekir (skor dışı bilgi notu).
- Ayrım: search/cite botlarını (OAI-SearchBot, PerplexityBot, ClaudeBot, Claude-SearchBot...) engellemek = o platformda görünmezlik. Training-only botları (CCBot, Bytespider) engellemek görünürlüğü etkilemez — orta yol budur.

### Kontrol Katmanları (hepsi bakılır)

1. **robots.txt**: her UA için özel blok var mı, `User-agent: *` wildcard'ı ne diyor, `Crawl-delay` ve `Sitemap:` satırları. Efektif durum: Allowed / Blocked / Not Mentioned (wildcard'ı devralır). Deprecated UA adlarına (anthropic-ai, claude-web) yazılmış kurallar varsa güncelleme öner.
2. **Meta robots**: 5-10 anahtar sayfada `noindex`, `nofollow`, `noai`, `noimageai`, bot-özel meta (`<meta name="GPTBot" content="noindex">`).
3. **X-Robots-Tag** (HTTP header): `curl -sI URL | grep -i x-robots-tag` — meta'yı override eder, HTML dışı kaynaklara da uygulanır.
4. **CDN/Cloudflare katmanı**: aşağıdaki ayrı alt bölüm — Cloudflare arkasındaki sitelerde ZORUNLU adım.
5. Ek dosyalar: `/llms.txt` (aşağıda), robots.txt içinde `Content-Signal:` satırları (aşağıda).

### Cloudflare AI Crawl Control / Content Signals — Cloudflare arkasında ZORUNLU adım

Cloudflare, managed robots.txt'i 3.8M+ domain'e Content Signals Policy ile dağıttı ve origin'in robots.txt'ini SESSİZCE değiştirebilir/AI botlarını bloklayabilir (dokümante vaka sınıfı: origin robots.txt "allow" görünürken managed katman AI botlara sitewide Disallow/403 uygular — yaşanmış örnek için site profilindeki Tuzaklar bölümüne bak). **15 Eylül 2026 itibarıyla yeni domain'lerde Training + Agent botları varsayılan BLOKLU** ve "mixed-use" crawler'lar (search+training aynı bot) da bloklanma riskinde — "hiçbir şey değiştirmedim ama AI trafiği kesildi" senaryosunun baş adayı.

Kontrol adımları:
- [ ] Site Cloudflare arkasında mı: `curl -sI https://SITE/ | grep -iE 'server: cloudflare|cf-ray'` — eşleşme varsa bu alt bölümün TAMAMI zorunlu.
- [ ] Canlı robots.txt origin'dekiyle aynı mı: `curl -s https://SITE/robots.txt` çıktısında Cloudflare managed-block imzaları ara (`# Cloudflare Managed robots.txt`, `Content-Signal:` satırları, origin'de olmayan `Disallow` blokları). Origin dosyasına erişim varsa (Katman 2) diff al.
- [ ] `Content-Signal:` satırlarını parse et ve değerleri raporla — anahtarlar: `search`, `ai-train`, `ai-input` (varsayılan dağıtım: search=yes, ai-train=no, ai-input nötr). `ai-input=no` = AI cevaplarında kullanım reddi → GEO hedefiyle ÇELİŞKİ olarak 🔴 işaretle.
- [ ] robots.txt'te 4. parametre `use:` (immediate/reference/full) varsa değerini raporla (yeni Cloudflare sözdizimi).
- [ ] Katman 1 (tarayıcı oturumu) varsa: Cloudflare dash → Security → **AI Crawl Control** (eski adı: Bots) ekranının screenshot'lı teyidi — hangi botlar Allow/Block, managed robots.txt açık mı, pay-per-crawl (HTTP 402) aktif mi.
- [ ] Sınıflama: managed katman search/cite botlarını blokluyor = 🔴 KRİTİK (crawler erişimi bileşeninden kesinti); yalnız training botları bloklu ve bu site sahibinin bilinçli kararı = 🟢 bilgi notu; teyit edilemedi = "kontrol edilemedi" yaz, temiz sayma.
- [ ] Her denetimde tekrar bak — Cloudflare varsayılanları tek taraflı değiştirebiliyor; önceki denetimde temizdi diye atlanamaz.

### GERÇEK HTTP TESTİ — ZORUNLU ADIM

**robots.txt'te "Allow" olması bot'un erişebildiği anlamına GELMEZ.** WAF/CDN katmanı (Cloudflare AI Crawl Control/bot fight mode, hosting/Varnish cache kuralları, güvenlik eklentileri, rate limiter) botu UA bazında 403/429 ile kesebilir — robots.txt tertemiz görünürken site AI'lara fiilen kapalı olabilir. Bu, dokümante edilmiş 1 numaralı yanlış-pozitif kaynağıdır. Her denetimde botların gerçek UA string'leriyle canlı HTTP testi yapılır:

```bash
SITE="https://example.com/"
while IFS='|' read -r name ua; do
  code=$(curl -s -A "$ua" -o /dev/null -w "%{http_code}" --max-time 15 "$SITE")
  echo "$code  $name"
done <<'EOF'
GPTBot|Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; GPTBot/1.2; +https://openai.com/gptbot)
OAI-SearchBot|Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; OAI-SearchBot/1.0; +https://openai.com/searchbot)
ChatGPT-User|Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; ChatGPT-User/1.0; +https://openai.com/bot)
ClaudeBot|Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; ClaudeBot/1.0; +claudebot@anthropic.com)
Claude-User|Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Claude-User/1.0; +Claude-User@anthropic.com)
Claude-SearchBot|Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Claude-SearchBot/1.0; +Claude-SearchBot@anthropic.com)
PerplexityBot|Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; PerplexityBot/1.0; +https://perplexity.ai/perplexitybot)
Perplexity-User|Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Perplexity-User/1.0; +https://perplexity.ai/perplexity-user)
MistralAI-User|Mozilla/5.0 (compatible; MistralAI-User/1.0; +https://docs.mistral.ai/robots)
DuckAssistBot|Mozilla/5.0 (compatible; DuckAssistBot/1.0; +http://duckduckgo.com/duckassistbot.html)
Google-Extended|Mozilla/5.0 (compatible; Google-Extended)
Bingbot|Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)
CCBot|CCBot/2.0 (https://commoncrawl.org/faq/)
Bytespider|Mozilla/5.0 (compatible; Bytespider; spider-feedback@bytedance.com)
Meta-ExternalFetcher|Mozilla/5.0 (compatible; Meta-ExternalFetcher/1.1; +https://developers.facebook.com/docs/sharing/webmasters/crawler)
Kontrol-normal|Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36
EOF
```

Yorumlama: 200 = erişim var. 403/429 = WAF/CDN engeli (robots.txt ne derse desin) → CRITICAL bulgu. 301/302 → hedefi izle. Kontrol-normal UA 200 dönerken bot UA 403 dönüyorsa engel kesin UA bazlıdır. Testi ana sayfa + 1-2 önemli içerik sayfasında tekrarla. Ayrıca JS bağımlılığı: AI crawler'lar JavaScript ÇALIŞTIRMAZ — `curl` çıktısında ana içerik yoksa (SSR eksikse) 200 dönse bile içerik görünmezdir.

**403 bulgusunun ÖNERİ formatı (2026):** düzeltme önerisini "UA allowlist yaz" diye DEĞİL, "Cloudflare **Verified Bots** kategorisine izin ver / Web Bot Auth destekli botları aç" diye yaz. Web Bot Auth (IETF taslağı; RFC 9421 HTTP Message Signatures + Ed25519, `Signature-Agent` header + `/.well-known/http-message-signatures-directory`) Cloudflare edge'de Mart 2026'dan beri üretimde; Anthropic/OpenAI/Perplexity destekli. Kriptografik doğrulama UA-string allowlist'inden sağlamdır (UA spoof edilir, imza edilmez). Katman 1 varsa panelde Verified Bots kuralının durumunu kontrol et.

## llms.txt

- Konum: `https://SITE/llms.txt` (kök, redirect'siz 200). Opsiyonel: `/llms-full.txt`.
- Zorunlu format: ilk satır `# Site Adı` (H1) → hemen ardından `> tek cümlelik açıklama` (<200 karakter, pazarlama dili yok) → en az bir `## Bölüm` → girdiler `- [Başlık](mutlak URL): 10-30 kelimelik açıklama`. Toplam 10-30 girdi, 30-200 satır.
- Önerilen bölümler: `## Key Facts` (kuruluş yılı, kurucu, konum, temel ürün/hizmetler) + `## Contact`.
- Doğrulama: H1 var mı (Critical), blockquote açıklama (High), tüm URL'ler mutlak ve 200 dönüyor mu (High/Medium), her girdinin açıklaması var mı, önemli sayfalar (navigasyondan/sitemap'ten) eksik mi.
- **llms-full.txt derinlik kontrolü:** sadece "200 dönüyor" YETMEZ — içerik tipini ölç: `curl -s https://SITE/llms-full.txt | wc -c` + içeriğe bak. Spec'e göre llms-full.txt sayfa GÖVDELERİNİ (markdown metin) içermeli; <~10 KB ve yalnız link listesi ise "sığ — genişletilmiş dizin, spec'e uygun tam içerik değil" olarak raporla (🟡).
- Skor kalibrasyonu: 0 yok / 30 var ama bozuk format / 50 geçerli ama zayıf / 70 geçerli + ana içerik kapsanmış / 90-100 kapsamlı + spec'e uygun (tam içerikli) llms-full.txt.
- Yoksa: site yapısından üretim öner (ana sayfa + about + temel hizmet/içerik sayfaları + en güçlü 5-10 yazı; thin/tag/login sayfaları hariç). robots.txt ile çelişki kontrolü: llms.txt'te listelenen sayfa AI botlara kapalı olmamalı.
- **Beklenti kalibrasyonu (2026):** Google'ın resmi rehberi ("Optimizing your website for generative AI features", 15 Mayıs 2026, 15 Haziran 2026'da güncellendi — aynı duruş tekrarlandı) net — AIO/AI Mode için llms.txt, content chunking, AI'ya özel şema veya yeniden yazım GEREKMEZ; "AEO=SEO" pozisyonu resmileşti. Benimseme ~%10 (SE Ranking, ~300K domain, Mayıs 2026) ama top-1000 trafik sitesinde %0 ve hiçbir büyük AI platformu resmen tükettiğini doğrulamadı. Doğrulanmış tüketiciler: IDE/agent araçları (Cursor, Claude Code, Copilot) + Chrome Lighthouse v13.3 format denetimi. Raporda çerçeve: "Google için gereksiz; agent/IDE erişimi ve diğer platformlar için düşük maliyetli opsiyonel sigorta" — llms.txt eksikliğini asla 🔴 yapma, ağırlığı %10'da tut.

## Agent-Readiness (opsiyonel, skor dışı)

İleriye dönük hazırlık kontrolleri — bulgu değil bilgi notu üretir:
- [ ] Markdown content-negotiation: `curl -s -H 'Accept: text/markdown' https://SITE/SAYFA -o /dev/null -w '%{content_type}'` — `text/markdown` dönüyorsa agent-dostu (nadir; yokluğu normal).
- [ ] RFC 8288 `Link:` header ile servis keşfi: `curl -sI https://SITE/ | grep -i '^link:'` — alternatif temsil/API ilanı var mı.

## Platform Hazırlığı

Kritik gerçek: aynı sorgu için domain'lerin yalnızca ~%11'i hem ChatGPT hem AIO tarafından alıntılanıyor — platform bazlı optimizasyon şart. Her platformu 0-100 ayrı skorla (Strong ≥70, Moderate 40-69, Weak <40).

**Google AI Overviews / AI Mode** — kaynakların ~%92'si top-10'dan (klasik SEO ön koşul), ama %47'si 5. sıranın altından: net yapı sırayı yener. AI Mode artık varsayılan arama deneyimi (1 milyar+ aylık kullanıcı). Kontrol: soru formatında H2/H3 (People Also Ask eşleşmesi), başlık sonrası 40-60 kelimelik doğrudan cevap, karşılaştırma tabloları, sıralı listeler, 5+ soruluk FAQ bloğu, kaynaklı istatistik, görünür yayın+güncelleme tarihi, kimlik bilgili yazar byline'ı, temiz H1>H2>H3. Google'ın resmi duruşu (Mayıs 2026 rehberi): özel dosya/markup gerekmez, "insan için yaz" — AI-bait parçalama scaled content abuse riski. GSC Gen-AI gösterim raporuyla (bkz. `references/gsc.md` §3b) izle.

**ChatGPT Search** — Bing index tabanlı. En güçlü sinyaller: Wikipedia (~%47.9 domain payı) + Wikidata entity varlığı, Bing Webmaster Tools kaydı + Bing index kapsamı, entity tutarlılığı (ad/kuruluş/lider bilgisi Wikipedia-LinkedIn-site arasında aynı), kapsamlı içerik (2000+ kelime tek otoriter sayfa), .edu/.gov/basın backlink'leri. Freshness güçlü: son 30 günde güncellenen içerik ~3.2x daha çok alıntılanıyor. İçerik-cevap uyumu tek başına en büyük faktör.

**Perplexity** — topluluk doğrulaması en ağır platform: Reddit (~%46.7), forumlar (HN, Quora, Stack Overflow). Kontrol: ilgili subreddit'lerde otantik varlık, tazelik (6 aydan eski içerik agresif düşürülür), orijinal veri/araştırma, kendi başına ayakta duran alıntılanabilir paragraflar, FAQPage schema, herkese açık PDF kaynaklar (whitepaper), yayın sıklığı, PerplexityBot erişimi + SSR.

**Gemini** — Google ekosistemi: Knowledge Panel/Knowledge Graph varlığı, Google Business Profile, YouTube (Gemini YouTube'u tüm platformlardan çok alıntılar — chapter/timestamp/altyazı kullan), kapsamlı Schema.org (Organization + sameAs), görsel optimizasyonu (multimodal), E-E-A-T, Scholar/News/Maps varlığı.

**Bing Copilot** — Bing Webmaster Tools doğrulama + sitemap, IndexNow protokolü (anlık indexleme), LinkedIn şirket sayfası ve GitHub (Microsoft ekosistemi bonusu), güçlü meta description (Bing Google'dan daha çok önemser), exact-match anahtar kelime (Bing daha literal), <2s yükleme süresi.

**Claude** — Brave Search backend (ayrı index: search.brave.com'da marka görünürlüğünü doğrula), ClaudeBot + Claude-SearchBot + Claude-User erişimi (HTTP testi), en yüksek olgusal yoğunluk (sayı, kaynak, tarih) — Claude az ama seçici alıntılar.

Çapraz kazançlar (tüm platformlar): Wikipedia/Wikidata, YouTube kanalı, Organization+sameAs schema, soru başlıklı yapılı içerik, görünür tarihler, yazar sayfaları, hızlı ve SSR sayfa.

## Marka/Entity Otoritesi

Ağırlıklar (Brand Authority Score): YouTube %25, Reddit %25, Wikipedia/Wikidata %20, LinkedIn %15, diğer (Quora, GitHub, HN, basın, podcast) %15.

- **Wikipedia/Wikidata (entity temeli)**: marka/kişi makalesi var mı, Wikidata Q-number ve property zenginliği, başka makalelerde mention/referans. KRİTİK: web search ile değil, API ile doğrula —
  `curl -s "https://en.wikipedia.org/w/api.php?action=query&list=search&srsearch=MARKA&format=json"` ve
  `curl -s "https://www.wikidata.org/w/api.php?action=wbsearchentities&search=MARKA&language=en&format=json"`.
  Ayrıca `https://en.wikipedia.org/wiki/Marka_Adı` doğrudan fetch. `site:wikipedia.org` aramaları sık yanlış-negatif üretir; API "var" diyorsa vardır.
- **Reddit**: thread hacmi, hangi subreddit'ler, sentiment, öneri thread'lerinde geçiyor mu, resmi hesap/AMA. 12 aydan eski mention'ların değeri düşük. `site:` sorgusu HÜKÜM için geçersizdir — sonuç yoksa "doğrulanamadı" yaz, 0 sayma.
- **YouTube**: resmi kanal (abone, video sayısı, son yükleme), üçüncü taraf videolarda mention (açıklama + transkript — AI'lar transkriptleri indexler), YouTube aramasında görünürlük.
- **LinkedIn**: şirket/kişi sayfası tamlığı, takipçi, paylaşım sıklığı, üçüncü taraf mention.
- **sameAs grafiği**: sitedeki Organization/Person schema'nın `sameAs` dizisi Wikipedia, Wikidata, LinkedIn, YouTube, Instagram vb. profillere bağlanıyor mu; tüm platformlarda ad/bilgi tutarlı mı. Bu, AI'ların entity çözümlemesinin bel kemiğidir.
- Sentiment ve rakip kıyası: mümkünse 1-2 rakibin aynı platformlardaki varlığıyla kalibre et.
- Sorgu-bazlı görünürlük takibi (marka geçti mi, kaçıncı sırada, hangi rakipler, sentiment → Share-of-Voice) bu modülün DEĞİL, site için site profilinde tanımlıysa hedef-takip skill'inin işidir (bkz. SKILL.md `goal` modu) — oraya delege et, burada tekrarlama.

## Skorlama

GEO Modül Skoru (0-100) = Crawler Erişimi %30 + llms.txt %10 + Platform Hazırlığı ortalaması %30 + Marka/Entity Otoritesi %30.

- **Crawler Erişimi**: 100'den başla; gerçek HTTP testinde engellenen her kritik bot (GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, PerplexityBot, Googlebot, Bingbot) −15; ikincil bot (Claude-User, MistralAI-User, DuckAssistBot, Google-Extended vb.) −5; Cloudflare managed robots/Content-Signal katmanı search-cite botlarını blokluyor veya `ai-input=no` −15; sitemap referansı yoksa −10; SSR eksikse (içerik JS'siz görünmüyorsa) −20. Taban 0. robots.txt'te allow ama HTTP'de 403 = engellenmiş sayılır.
- **llms.txt**: yukarıdaki 0/30/50/70/90-100 kalibrasyonu (llms-full.txt derinliği 90+ bandının koşulu).
- **Platform**: 5-6 platformun her biri kendi kontrol listesinden 0-100; ortalaması alınır.
- **Entity**: platform bazlı 0-100 puanların ağırlıklı toplamı. Yorum: 85+ Dominant / 70-84 Strong / 50-69 Moderate / 30-49 Weak / <30 Minimal.

## Kanıt Kuralı

Skora giren her bulgu doğrulanabilir bir kanıta dayanmalı: çalıştırılan komut + çıktı (HTTP kodu, robots.txt satırı, header), fetch edilen URL, API cevabı. "Muhtemelen", "genelde" ile puan verilmez. Doğrulanamayan sinyal (ör. Bing WMT doğrulaması dışarıdan görünmez) "unverifiable" olarak işaretlenir, 0 sayılmaz. WebFetch/istek başarısız olursa hata raporlanır — sonuç UYDURULMAZ. Cloudflare panel iddiaları screenshot'a dayanmalı. Rapora her CRITICAL/HIGH bulgu için kanıt satırı eklenir.

## Tuzaklar

1. **Sadece robots.txt'e bakmak** — dokümante 1 numaralı yanlış-pozitif kaynağı. robots.txt "Allow" der, WAF/CDN (Cloudflare, güvenlik eklentisi, rate limiter) 403 döner; site "AI'lara açık" raporlanır ama fiilen kapalıdır. Gerçek bot-UA HTTP testi + Cloudflare managed robots kontrolü olmadan crawler erişimi PASS verilemez.
2. **WebSearch `site:` sorguları güvenilmez** — özellikle Wikipedia/Wikidata varlık kontrolünde sık yanlış-negatif. Daima API/doğrudan URL fetch ile doğrula; arama sonucu API'yi geçersiz kılamaz.
3. **JS-only içerik** — HTTP 200 + robots açık ama içerik client-side render: AI crawler'lar JS çalıştırmadığı için sayfa boş görünür. curl çıktısında ana metni ara.
4. **Google-Extended yanılgısı** — engellemek Google Search sıralamasını ETKİLEMEZ; tersine, açmak sıralamaya zarar vermez. İkisini karıştırma. Ayrıca Google agent fetcher'ları robots.txt okumaz — robots kuralıyla "engellendi" raporu üretme.
5. **Cache/CDN maskeleme** — test cache'lenmiş 200 dönebilir; farklı sayfa ve `Cache-Control`/`cf-cache-status` header'larıyla çapraz kontrol et.
6. **AI-bait içerik parçalama** — Google'ın açık uyarısı: AI için ayrı/parçalanmış içerik scaled content abuse spam riski. Keyword stuffing AI görünürlüğünü ~%10 DÜŞÜRÜR (Princeton GEO, KDD 2024).
7. **Citation ≠ recommendation** — alıntılanmak öneri listesine girmek değildir; öneriler web genelindeki konsensüsten (yorum, forum, basın) gelir. Self-promo "best X" listeleri rakibe yarayabilir.
8. **Bayat veri** — platform istatistikleri (citation payları, korelasyonlar) hızla eskir; rapor tarihini ve kaynağın yılını yaz, çelişkide en güncel kaynağı esas al.
9. **Deprecated UA'ya kural yazmak** — `anthropic-ai`/`claude-web` bloklarına dayalı "Claude engelli/açık" hükmü verme; güncel bot setiyle (ClaudeBot/Claude-User/Claude-SearchBot) test et.
10. **Cloudflare "bir kere temizdi" yanılgısı** — managed robots.txt ve varsayılanlar Cloudflare tarafından tek taraflı güncellenir (15 Eyl 2026 değişikliği gibi); Cloudflare kontrolü her denetimde tekrarlanır, önceki sonuç devralınmaz.
