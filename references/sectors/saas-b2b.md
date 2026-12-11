# B2B yazılım / SaaS — sektör paketi
doğrulama: 2026-12-11 · durum: taslak (web teyidi yapılmadı; iddialar VARSAYIM) · kapsam güveni: yüksek

> BAŞLANGIÇ HİPOTEZİ (`../sector-engine.md` §1).

## 1. Kapsam
- Girer: abonelik yazılımı, B2B araçlar, API/geliştirici ürünleri, PLG ve sales-led modeller.
- Girmez: tüketici uygulamaları (ASO ayrı konu), yerel hizmet.

## 2. Arama davranışı
- Niyet merdiveni: problem-bilinci ("how to <job>") → çözüm kategorisi ("<category> software") → karşılaştırma ("X vs Y",
  "X alternatives") → marka/fiyat/demo. Dönüşüm en çok alt huni sorgularında (alternatif/karşılaştırma/fiyat/entegrasyon).
- AI cevap motorları kategori önerilerinde sık kullanılır: marka tanımı, entity netliği, karşılaştırma sayfaları ve üçüncü taraf
  incelemeler alıntı olasılığını etkiler [VARSAYIM; geo.md ile ölç].
- Uzun satış döngüsü; içerik çoklu karar vericiye hitap eder (kullanıcı, yönetici, BT/güvenlik).

## 3. Sorgu kümesi şablonu
| Küme | Kalıp | Niyet | Format |
|---|---|---|---|
| Kategori | `<category> software`, `best <category> tools` | araştırma-ticari | kategori/çözüm sayfası |
| Kullanım senaryosu | `<job> software for <role/industry>` | ticari | use-case/industry sayfası |
| Alternatif/karşılaştırma | `<competitor> alternative`, `<a> vs <b>` | alt huni | dürüst karşılaştırma sayfası |
| Entegrasyon | `<product> <tool> integration` | ticari-teknik | entegrasyon sayfası |
| Fiyat | `<product> pricing` | işlem | fiyat sayfası |
| Bilgi | `how to <job>`, şablon, hesaplayıcı | bilgi | rehber/araç/şablon |
| Geliştirici | API/doküman sorguları | teknik | docs |

## 4. Sayfa mimarisi şablonu
| Sayfa | URL | Zorunlu | Şema |
|---|---|---|---|
| Ana/ürün | `/`, `/product/` | net tek cümle değer önerisi, kime, kanıt, CTA | `Organization`, `SoftwareApplication` |
| Çözüm/use-case | `/solutions/<x>/` | problem, nasıl çözer, ekran görüntüsü, vaka | `WebPage` |
| Entegrasyon | `/integrations/<tool>/` | gerçek entegrasyon detayı (kurulum, veri akışı) | `WebPage` |
| Karşılaştırma | `/compare/<rakip>/` | adil tablo, kime uygun/uygun değil, güncel tarih | `WebPage` |
| Fiyat | `/pricing/` | planlar, SSS, faturalama | `SoftwareApplication`+`Offer` (görünür fiyatla) |
| Vaka/müşteri | `/customers/<x>/` | ölçülebilir sonuç, alıntı | `Article` |
| Doküman/yardım | `/docs/` | taranabilir, sürümlü | `TechArticle` |
| Blog/rehber | `/blog/` | konu kümeleri | `Article` |

## 5. Şema tipleri
- `Organization` (+`sameAs`), `SoftwareApplication` (applicationCategory, operatingSystem, offers), `FAQPage` yalnız görünür SSS,
  `BreadcrumbList`, `Article`/`TechArticle`. Fiyat şeması sayfadaki fiyatla birebir olmalı. `Review` yalnız gerçek/üçüncü taraf.

## 6. Güven / E-E-A-T
- Müşteri logoları (izinli), vaka çalışmaları, güvenlik/uyum sayfaları (SOC2/ISO/GDPR — yalnız gerçekse), G2/Capterra gibi inceleme
  platformları, ekip/kurucu, değişiklik günlüğü, durum sayfası.

## 7. Yerel ve dizin ekosistemi
- Yerel değil (ofisli ise GBP ikincil). Dizin: G2, Capterra, Product Hunt, GetApp, sektörel pazar yerleri, entegrasyon marketplace'leri
  (ortak tarafından backlink), GitHub (geliştirici ürünü).

## 8. Dönüşüm kalıpları
- Tek ana CTA (demo/deneme), kısa form, fiyat şeffaflığı, kullanım senaryosuna özgü CTA, ürün turu, ROI/kanıt, canlı sohbet.

## 9. Sık hatalar
- Programatik "X alternatif / şehir / sektör" sayfalarını ince şablonla toplu üretmek (ölçekli içerik istismarı riski).
- Karşılaştırma sayfalarında yalan/güncel olmayan rakip bilgisi. Entegrasyon sayfalarının gerçek içeriksiz olması.
- Docs'un JS ile render olup taranamaması; uygulama (app.) alt alanının indekslenmesi/indekslenmemesi kararsızlığı.
- Blog trafiği ≠ ürün ilgisi (alakasız jenerik konular); marka-dışı bilgi içeriğinin ürüne bağlanmaması.

## 10. Uyum / YMYL
- Finans/sağlık/hukuk SaaS'ı ise o dikeyin uyarılarını ekle; güvenlik/uyum iddiaları belgeli olmalı; GDPR/çerez onayı.

## 11. Interview soruları
| # | Soru | Seçenekler | Karar |
|---|---|---|---|
| S1 | Satış modeli: self-serve (PLG) mi, demo/sales-led mi? | … | CTA + huni sayfaları |
| S2 | İdeal müşteri (rol, şirket büyüklüğü, sektör)? | metin | Use-case/industry sayfaları |
| S3 | En büyük 3-5 rakip ve neden sizi seçiyorlar? | metin | Karşılaştırma sayfaları |
| S4 | Hangi entegrasyonlar mevcut/öncelikli? | liste | Entegrasyon sayfaları |
| S5 | Fiyat herkese açık mı? | evet/hayır/kısmen | Fiyat sayfası stratejisi |
| S6 | Müşteri vakası/logosu paylaşılabilir mi? | … | Güven katmanı |
| S7 | Doküman/yardım merkezi nerede (alt dizin/alt alan)? | … | Teknik mimari |
| S8 | Kategori adı pazarda nasıl anılıyor (kendi tanımınız vs aranan terim)? | metin | Sorgu haritası |

## 12. Denetim profili
- Modüller: technical, schema, content, geo, performance, backlinks, keyword-strategy, gsc; images düşük, local yok.
- Ağırlık: technical 20 · content 25 · geo 15 · schema 10 · performance 10 · backlinks 15 · images 5.
- Ek kontroller: (1) app/docs/marketing alt alan-dizin ayrımı + indeksleme; (2) karşılaştırma sayfası dürüstlük/tarih; (3) entegrasyon
  sayfası derinliği; (4) fiyat şeması ↔ görünür fiyat; (5) kategori/entity netliği (ilk ekranda ne olduğu); (6) programatik sayfa kalitesi;
  (7) docs JS-render; (8) AI-alıntı: marka tanımı ve üçüncü taraf varlık.

## 13. Çözüm varsayılanları
- Sayfa ağacı: Ürün · Çözümler(rol/sektör) · Entegrasyonlar · Karşılaştırma · Fiyat · Müşteriler · Docs · Blog(kümeler).
- Önce alt huni (alternatif/karşılaştırma/entegrasyon), sonra kategori, sonra bilgi kümeleri.

## 14. Kaynaklar
- Web teyidi yapılmadı: schema.org SoftwareApplication, Google'ın ölçekli içerik/site itibarı politikaları — ilk kullanımda doğrula (`VARSAYIM`).
