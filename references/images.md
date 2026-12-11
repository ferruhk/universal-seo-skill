# Görsel SEO Referansı

## Amaç
SITE'deki görsellerin SEO ve performans sağlığını ölçmek: alt text kapsamı, CLS önleme, modern format teslimi, lazy-loading doğruluğu, sosyal/OG görsel varlığı ve dosya boyutu bütçesi.

## Modül Sınırı (koordinasyon kuralı)
LCP/hero görselinin MARKUP denetimi (boyut varyantı, `loading`, `fetchpriority`, format) BU modülün sahasıdır; performance modülü yalnız ölçüm (LCP alt-parçaları) raporlar ve hero markup şüphelerini bu modülün bulgusuna referansla birleştirir. İki modül aynı oturumda koşuyorsa nihai özet TEK bulgu üretir — aynı hero iki modülde iki farklı kesinlik düzeyiyle raporlanmaz.

## Kontrol Listesi

1. **Alt text kapsamı** — sayfa HTML'ini indir ve say:
   ```bash
   curl -sL https://SITE/SAYFA -o page.html
   grep -o '<img[^>]*>' page.html | wc -l                       # toplam img
   grep -o '<img[^>]*>' page.html | grep -c -v 'alt='            # alt attribute yok
   grep -o '<img[^>]*>' page.html | grep -c 'alt=""'             # boş alt
   ```
   - Dekoratif görsellerde boş alt + `role="presentation"` kabul edilir; içerik görsellerinde 10-125 karakter, açıklayıcı, keyword-stuffing yok.
   - Hedef: içerik görsellerinde %100 dolu alt.
   - Sayım tabanını kanıta yaz (noscript/lazy varyantları dahil mi?) — farklı sayım tabanları modüller arası çelişkili alt-sayıları üretir (bilinen vaka).
2. **width/height (CLS önleme)** — her `<img>`'de `width` ve `height` attribute'u (veya CSS `aspect-ratio`). `grep -o '<img[^>]*>' page.html | grep -c -v 'width='` ile eksikleri say. Boyutsuz görsel = CLS riski.
3. **Modern format TESLİMİ** — kritik ayrım: diskte .webp dosyası olması yetmez; `src`/`srcset`/`<source>` içinde gerçekten referanslanmalı:
   ```bash
   grep -oE '(src|srcset)="[^"]*"' page.html | grep -c -E '\.(webp|avif)'
   grep -oE '(src|srcset)="[^"]*"' page.html | grep -c -E '\.(jpe?g|png)'
   ```
   Tercih sırası: `<picture>` içinde AVIF > WebP > JPEG/PNG fallback. `srcset` + `sizes` ile responsive varyantlar (400w/800w/1200w).
4. **Lazy-loading akıl sağlığı**:
   - LCP/hero (above-the-fold) görseli **ASLA** `loading="lazy"` olmamalı — doğrudan LCP'yi kötüleştirir. `fetchpriority="high"` ile aynı elemanda `loading="lazy"` = çelişkili sinyal, 🔴.
   - Tam olarak **BİR** gerçek LCP adayında `fetchpriority="high"`; birden fazlaysa öncelik anlamsızlaşır.
   - Below-the-fold görsellerde `loading="lazy"` + `decoding="async"`.
   - JS tabanlı lazy-loader tespiti (`data-src`, `data-lazy-src`, class `lazyload`, Perfmatters `data-perfmatters-src`, EWWW `data-ewww-src`): native `loading="lazy"` yokluğu bu durumda regresyon DEĞİLDİR — raporda lazy yöntemini belirt.
   - Hero'nun servis edilen boyut varyantını kontrol et: `src`/`srcset` URL'sindeki boyut eki (`-768x768` vb.) beklenen varyant mı, yoksa full-size orijinal mi? Boyut-yeniden-yazan snippet/eklenti zincirleri (URL'yi `.jpg.webp` yapan filtre, sonraki regex'i bozabilir — ob_start LIFO) regresyonun bilinen kök nedenidir; site profilindeki Tuzaklar bölümüne bak.
5. **OG/sosyal görsel**:
   ```bash
   grep -oE '<meta property="og:image[^>]*>' page.html
   ```
   - `og:image` var mı, mutlak URL mi, erişilebilir mi (`curl -sI <url>` → 200)?
   - Boyut: **1200x630** (og:image:width/height meta'ları + gerçek dosya boyutu), `og:image:alt` mevcut mu, `twitter:card` = `summary_large_image` mi?
   - **og:image:type ↔ gerçek servis tutarlılığı:** meta `image/jpeg` derken URL fiilen WebP servis ediyorsa (`curl -sI <og-url> | grep -i content-type`) uyumsuzluk 🟡 — bazı scraper'lar görseli reddeder. Format-dönüştüren eklentilerin tipik yan etkisi.
   - **Twitter Card kapsamı (bilgi maddesi):** `twitter:card` dışındaki twitter meta'ları (`twitter:title`, `twitter:description`, `twitter:image`) eksikse NOT olarak raporla, bulgu değil — çoğu platform OG fallback'ini kullanır. Sadece `twitter:card` da yoksa 🟡.
6. **Dosya boyutu bütçesi** — `curl -sI <img-url> | grep -i content-length`:

   | Kategori | Hedef | Uyarı | Kritik |
   |----------|-------|-------|--------|
   | Thumbnail | <50KB | >100KB | >200KB |
   | İçerik görseli | <100KB | >200KB | >500KB |
   | Hero/banner | <200KB | >300KB | >700KB |
7. **Dosya adları**: açıklayıcı, tireli, küçük harf (`mavi-kosu-ayakkabisi.webp`), `IMG_1234.jpg` değil.

## Skorlama (0-100)

| Bileşen | Ağırlık |
|---------|---------|
| Alt text kapsamı (dolu / toplam içerik görseli) | 25 |
| width/height kapsamı | 20 |
| Modern format teslimi (WebP/AVIF referans oranı) | 18 |
| Lazy-loading doğruluğu (LCP lazy değil + fetchpriority tekil + doğru boyut varyantı) | 17 |
| OG görsel (varlık + 1200x630 + erişilebilir + type tutarlı) | 10 |
| Dosya boyutu bütçesi uyumu | 10 |

## Kanıt Kuralı
- Her sayı bir komut çıktısına dayanmalı (grep sayımı, curl header). "Yaklaşık" sayı verme.
- "Format eski" demeden önce srcset/picture fallback zincirini kontrol et — JPEG fallback'li AVIF/WebP zinciri DOĞRU kurgudur.
- JS ile yüklenen görseller (CSR) statik HTML'de görünmez — "görsel yok" yerine "statik HTML'de tespit edilemedi, JS render olabilir" yaz.
- Erişilemeyen (CDN/auth arkası) görseller için boyut iddiasında bulunma; "ölçülemedi" işaretle.

## Tuzaklar
- Diskte WebP olup HTML'de JPEG servis etmek en yaygın yanlış-pozitif: her zaman teslim edilen markup'ı ölç.
- Hero görsele `loading="lazy"` koymuş tema/eklenti tespit edilirse Kritik olarak işaretle — tek başına LCP'yi saniyeler kötüleştirebilir.
- `fetchpriority="high"` birden fazla görselde varsa etkisi kaybolur; sadece gerçek LCP adayında tut.
- Boş `alt=""`yi otomatik hata sayma — dekoratifse doğrudur; içerik görseliyse hatadır.
- OG görseli göreli URL ise çoğu platform göstermez — mutlak URL şart.
- IPTC/EXIF metadata ranking faktörü değildir (yalnızca Google Images'ta gösterim/atıf) — skora katma.
- URL-yeniden-yazan çıktı filtreleri (WebP dönüştürücü vb.) SONRAKİ regex-tabanlı filtreleri bozabilir — hero boyut regresyonu görürsen önce filtre zincirini (site profilindeki Tuzaklar) kontrol et, temayı suçlama.
