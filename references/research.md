# Research — Skill'in Kendini Güncelleme Adımı (Faz 0)

## Amaç
SEO/GEO alanı çeyrek bazında şekil değiştiriyor; referans dosyalarındaki eşikler ve
platform bilgileri sessizce eskiyebilir. Bu adım her `full` koşuda (veya kullanıcı
`research` modunu çağırdığında) KISA bir güncellik taraması yapar: amaç yeni bilgi
"entegre etmek" değil, ROADMAP'e işlenecek doğrulanmış değişiklikleri YAKALAMAKTIR.
Siteye değil alana bakar — çıktısı site raporuna girmez.

**Son tarama tarihi:** 2026-08-04 (ilk kalibrasyon — GEO/AI + klasik SEO araştırma
ajanlarının entegrasyonuyla). Her taramada bu satırı güncelle.

## Sorgu seti (alan başına 2-3 hazır kalıp; WebSearch ile, yıl güncel tutulur)

**Google algoritma güncellemeleri:**
- `Google algorithm update <ay> <yıl> confirmed`
- `Google search quality rater guidelines update <yıl>`
- `Google spam policy update site reputation abuse <yıl>`

**CWV / Lighthouse:**
- `Core Web Vitals new metric <yıl> Chrome`
- `Lighthouse changelog <en güncel major sürüm>`
- `INP threshold change CrUX <yıl>`

**GSC yeni raporlar:**
- `Google Search Console new report <yıl>`
- `Search Console API deprecation <yıl>`

**AI-search / GEO platform değişimleri:**
- `ChatGPT search citation sources change <yıl>`
- `Perplexity ranking signals update <yıl>`
- `Google AI Mode AI Overviews publisher guidance <yıl>`

**AI crawler UA değişimleri:**
- `new AI crawler user agent list <yıl>`
- `OpenAI Anthropic Perplexity crawler documentation change <yıl>`
- `Cloudflare AI crawl control default change <yıl>`

**Schema / rich results değişimleri:**
- `Google rich results deprecated <yıl>`
- `schema.org release notes <yıl>`

## Entegrasyon disiplini (pazarlıksız)
1. Yalnız **kaynaklı + tarihli + doğrulanmış** bulgular kayda girer (resmi doküman/
   changelog > büyük sektör yayını > tekil blog; tekil blog tek başına yetmez).
2. Bulgular ÖNCE `ROADMAP.md`'ye tarihli madde olarak yazılır. Referans dosyalarına
   entegrasyon AYRI ve kullanıcı-onaylı bir adımdır — tarama sırasında çekirdek
   dosyalara dokunulmaz.
3. "Belirsiz" bulgular (duyuruldu ama benimseme/dağıtım kanıtı yok) aşağıdaki
   watchlist bölümüne eklenir; referans dosyalarına asla doğrudan girmez.
4. Yeni bilgi hiçbir zaman kanıt/doğrulama kurallarını GEVŞETME gerekçesi olamaz
   (ör. "artık X aracı var, HTTP testi gereksiz" türü çıkarımlar reddedilir).
5. Tarama KISA tutulur: alan başına ilk 1-2 güvenilir sonuç yeter; derin araştırma
   gerekiyorsa ROADMAP'e "araştırma maddesi" olarak yazılır.

## Watchlist (belirsizler — 6 ayda bir yeniden değerlendir)
| Konu | Durum (son değerlendirme) | Ne olursa referansa girer |
|---|---|---|
| RSL (Really Simple Licensing) | 2026-08: duyuru var, üretim benimseme kanıtı yok | Büyük platform/CDN üretim dağıtımı |
| IETF aipref vocabulary | 2026-09: 31 Ağu 2026 milestone'u (vocab+attach taslaklarının IESG'ye sunumu) geçti — sunuldu mu/IESG'de ne durumda kontrol edilmeli (datatracker.ietf.org/wg/aipref) | RFC/son çağrı + crawler desteği |
| Cloudflare PACT | 2026-08: belirsiz | Ürünleşme + panel görünürlüğü |
| Engagement Reliability (metrik) | 2026-08: doğrulanmamış | Resmi Google dokümantasyonu |

**Yardımcı kaynak (referans değil, çapraz-kontrol aracı):** AI crawler UA listesinin
bayatlamasını önlemek için `github.com/ai-robots-txt/ai.robots.txt` (topluluk-bakımlı,
resmi değil) periyodik olarak geo.md'nin Crawler/UA Tablosu'yla karşılaştırılabilir —
yeni bot eklendiyse burada not edilir, tabloya entegrasyon ayrı onaylı adımdır.

**Sabit hatırlatıcı:** 15 Eylül 2026 — Cloudflare yeni domain'lerde Training + Agent
botlarını varsayılan BLOKLU yapıyor (geo.md'de işli). Bu tarihten sonraki ilk taramada
mevcut sitelerin etkilenip etkilenmediğine dair saha raporlarını özellikle ara.

## Çıktı formatı
- Değişiklik yoksa: tek satır — "research: değişiklik yok (tarih)" + son tarama
  tarihini bu dosyada güncelle.
- Değişiklik varsa: ROADMAP.md'ye madde (kaynak URL + tarih + hangi referans dosyasını
  etkiler) + bu dosyada son tarama tarihi + gerekiyorsa watchlist satırı güncellemesi.
