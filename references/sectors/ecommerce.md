# E-ticaret (online mağaza) — sektör paketi
doğrulama: 2026-12-11 · durum: taslak (web teyidi yapılmadı; iddialar VARSAYIM) · kapsam güveni: yüksek

> BAŞLANGIÇ HİPOTEZİ (`../sector-engine.md` §1).

## 1. Kapsam
- Girer: ürün katalogu satan online mağazalar (DTC, çok satıcılı, niş), fiziksel mağazası olan e-ticaret.
- Girmez: yalnız yerel hizmet (→ `home-services.md`), SaaS (→ `saas-b2b.md`).

## 2. Arama davranışı
- Niyetler: marka/ürün (işlem), kategori (ticari-araştırma), "best X" (karşılaştırma), "X vs Y", problem-çözüm.
- Alışveriş yüzeyleri: Google Alışveriş/ücretsiz listeler (Merchant Center), görsel arama, AI alışveriş yüzeyleri — feed kalitesi görünürlüğü etkiler [VARSAYIM; güncel kuralı doğrula].
- Kategori ve ürün sayfaları ana trafik; blog destekleyici. Sezonsallık (bayram/Black Friday) ürüne göre.

## 3. Sorgu kümesi şablonu
| Küme | Kalıp | Niyet | Format |
|---|---|---|---|
| Kategori | `<ürün tipi>` + niteleyici (`for <use>`, `<material>`) | ticari | kategori sayfası (listeleme + rehber metin) |
| Ürün | marka+model | işlem | ürün sayfası |
| Karşılaştırma | `best <x> for <y>`, `<a> vs <b>` | karşılaştırma | satın alma rehberi, tablo |
| Bilgi | `how to choose/use <x>` | bilgi | rehber |

## 4. Sayfa mimarisi şablonu
| Sayfa | URL | Zorunlu | Şema |
|---|---|---|---|
| Kategori | `/<kategori>/` | benzersiz giriş metni (kısa), filtre, sayfalama, iç linkler | `CollectionPage`/`ItemList`, `BreadcrumbList` |
| Ürün | `/<kategori>/<urun>/` | benzersiz açıklama, fiyat, stok, görseller, yorumlar, SSS, teslimat/iade | `Product`+`Offer`(+`AggregateRating` gerçekse), `BreadcrumbList` |
| Marka | `/brands/<marka>/` | marka özeti, ürünler | `Brand`/`CollectionPage` |
| Rehber | `/guides/…` | karar yardımı, ilgili ürünlere link | `Article` |
| Politika | iade, kargo, iletişim | net koşullar | `MerchantReturnPolicy`/`OfferShippingDetails` (doğrula) |

## 5. Şema tipleri
- `Product` (name, image, description, sku/gtin/mpn, brand, `offers` price/priceCurrency/availability), `AggregateRating`/`Review`
  yalnız gerçek ve görünür; `Organization`, `WebSite` (+SearchAction yalnız gerçekse); iade/kargo şeması (doğrula).
- Şema ↔ görünür fiyat/stok ↔ Merchant feed **tutarlı** olmalı.

## 6. Güven / E-E-A-T
- Net iade/kargo/iletişim, güvenli ödeme, gerçek yorumlar, uzman rehberler, marka sayfası, sahiplik/adres bilgisi.

## 7. Yerel ve dizin ekosistemi
- Fiziksel mağaza varsa GBP + `local` modülü; yoksa Merchant Center, marka bilgi sayfası, pazar yeri varlığı (Amazon/Etsy vb.) ve
  karşılaştırma/yorum siteleri.

## 8. Dönüşüm kalıpları
- Hızlı ürün sayfası, net stok/teslim, güven rozetleri, misafir ödeme, kargo maliyeti erken gösterim, terk edilen sepet akışı.

## 9. Sık hatalar
- Facet/filtre kombinasyonlarının sonsuz indekslenmesi (crawl bütçesi, duplicate); sıralama/session parametreleri canonical'sız.
- Üretici metnini kopyalayan ince ürün sayfaları; kategori sayfasında metin yok/aşırı.
- Stokta olmayan ürünleri 404/soft-404 yapmak (kalıcı kaldırıldıysa 410/301, geçiciyse sayfayı tut + durum).
- Varyantların (renk/beden) ayrı yinelenen URL'leri; JS ile gelen fiyat/stok (şema/feed uyumsuzluğu).
- Sahte/kendi yazdığı yorum işaretleme; fiyat/stok şeması ile sayfanın uyuşmaması.

## 10. Uyum / YMYL
- Tüketici hakları/iade yasaları, KDV/fiyat gösterimi (ülkeye göre) [DOLDUR]; sağlık/gıda takviyesi vb. kategorilerde iddia kuralları.

## 11. Interview soruları
| # | Soru | Seçenekler | Karar |
|---|---|---|---|
| E1 | Platform (Shopify/WooCommerce/özel…) ve ürün sayısı? | metin | Teknik denetim yöntemi, facet stratejisi |
| E2 | Hangi kanallardan satış: kendi site / pazar yerleri / ikisi? | … | Kanibalizasyon, marka sorguları |
| E3 | Merchant Center feed'i aktif mi? Ücretli reklam var mı? | evet/hayır | Feed/şema tutarlılığı |
| E4 | En kârlı kategoriler/ürünler (marj sırası)? | metin | P1 kategori sayfaları |
| E5 | Ürün açıklamaları kimden: üretici metni mi, özgün mü? | … | İçerik üretim yükü |
| E6 | Stokta olmayan/sezonluk ürünlere ne yapılıyor? | … | URL yaşam döngüsü kuralı |
| E7 | Yorum toplama sistemi var mı (hangi sağlayıcı)? | … | Şema/yorum stratejisi |
| E8 | Hedef ülke/dil/para birimi sayısı? | … | hreflang/çok pazarlı yapı |

## 12. Denetim profili
- Modüller: technical, schema, content, performance, images, geo, backlinks, keyword-strategy, gsc; `local` yalnız fiziksel mağaza varsa.
- Ağırlık: technical 25 · schema 15 · content 15 · performance 15 · images 10 · geo 10 · backlinks 10.
- Ek kontroller: (1) facet/parametre indeksleme + canonical; (2) Product şeması ↔ görünür fiyat/stok; (3) kategori giriş metni;
  (4) tükenmiş ürün politikası; (5) varyant URL'leri; (6) sayfalama (rel/indekslenebilir); (7) CWV (görsel ağırlıklı);
  (8) iade/kargo sayfaları + şeması; (9) yorum işaretleme gerçekliği; (10) site içi arama sonuç sayfaları noindex.

## 13. Çözüm varsayılanları
- Mimari: Ana → Kategoriler (≤3 tık) → Alt kategoriler → Ürünler; rehberler kategoriye bağlanır. Kategori başına 100-250 kelimelik
  özgün giriş (kısa) + üstte ürünler.
- Facet kuralı: talep olan kombinasyonlar indekslenebilir statik sayfa; geri kalanı noindex/canonical.

## 14. Kaynaklar
- Web teyidi yapılmadı: Google Search Central Product/Merchant rehberleri, schema.org Product — ilk kullanımda doğrula (`VARSAYIM`).
