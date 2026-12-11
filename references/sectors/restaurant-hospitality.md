# Restoran, kafe, otel, mekân (konaklama/yeme-içme) — sektör paketi
doğrulama: 2026-12-11 · durum: taslak (web teyidi yapılmadı; iddialar VARSAYIM) · kapsam güveni: yüksek

> BAŞLANGIÇ HİPOTEZİ (`../sector-engine.md` §1).

## 1. Kapsam
- Girer: restoran, kafe, bar, fırın, otel/pansiyon, etkinlik mekânı, catering.
- Girmez: gıda e-ticareti (→ `ecommerce.md`), tur operatörü (→ `home-services.md` benzeri yerel kalıplar + ek).

## 2. Arama davranışı
- Neredeyse tamamen yerel + mobil: "<mutfak> near me", "restaurant <semt>", "open now", "<yemek> <şehir>", "hotel <şehir>".
  Sonuçlar GBP/Maps + inceleme platformları + rezervasyon/teslimat uygulamaları ağırlıklı; organik site 2. katman.
- Karar hızlı (saatler/günler); fotoğraf, yorum puanı, menü, saat, konum belirleyici. Otelde OTA'lar (Booking/Expedia) baskın.

## 3. Sorgu kümesi şablonu
| Küme | Kalıp | Niyet | Format |
|---|---|---|---|
| Yakınımda | `<cuisine> near me/<semt>` | yerel | GBP + konum sayfası |
| Menü/yemek | `<restoran> menu`, `<yemek> <şehir>` | ticari | menü sayfası (HTML) |
| Rezervasyon | `<restoran> reservations` | işlem | rezervasyon CTA |
| Etkinlik | `private dining <şehir>`, `wedding venue <şehir>` | ticari | etkinlik sayfası + galeri |
| Otel | `hotel near <landmark>` | ticari | oda/konum sayfaları |

## 4. Sayfa mimarisi şablonu
| Sayfa | URL | Zorunlu | Şema |
|---|---|---|---|
| Ana | `/` | tür/şehir, saat, adres, rezervasyon, fotoğraf | `Restaurant`/`Hotel` |
| Menü | `/menu/` | **HTML metin** (PDF/görsel değil), fiyat, diyet etiketleri | `Menu`/`MenuItem` (doğrula), `hasMenu` |
| Rezervasyon/sipariş | `/reserve/` | gerçek rezervasyon akışı, politikalar | `ReserveAction` (doğrula) |
| Etkinlik/özel | `/events/` | kapasite, paketler, galeri, form | `Service`/`EventVenue` |
| Şube | `/locations/<x>/` | her şube benzersiz NAP/saat/foto | tip + `branchOf` |
| Hakkımızda/şef | `/about/` | hikâye, kaynak, basın | `Organization` |
| Otel odası | `/rooms/<x>/` | olanaklar, fotoğraf, fiyat çerçevesi | `HotelRoom`/`Hotel` |

## 5. Şema tipleri
- `Restaurant`/`FoodEstablishment`/`CafeOrCoffeeShop`/`BarOrPub`/`Hotel`/`LodgingBusiness`: `servesCuisine`, `priceRange`,
  `openingHoursSpecification` (özel gün/tatil dahil), `hasMenu`, `acceptsReservations`, `address`, `geo`, `image`, `sameAs`.
- `AggregateRating` yalnız gerçek ve görünür; şema ↔ GBP saat/adres tutarlı.

## 6. Güven / E-E-A-T
- Gerçek yemek/mekân fotoğrafları, güncel menü, hijyen/alerjen bilgisi, basın/ödül (gerçekse), şef/ekip, yorum puanı ve yanıtları.

## 7. Yerel ve dizin ekosistemi
- GBP en kritik (saat, menü, foto, gönderi, rezervasyon bağlantısı, özellik etiketleri); Yelp/TripAdvisor/OpenTable ve yerel rehberler,
  teslimat uygulamaları (komisyon bağımlılığı), Bing/Apple; otelde OTA + doğrudan rezervasyon stratejisi.

## 8. Dönüşüm kalıpları
- Mobil üstte: Rezervasyon/Sipariş + Ara + Yol tarifi + Saatler; menüye tek tık; doğrudan sipariş (komisyon karşıtı) seçeneği.

## 9. Sık hatalar
- Menü PDF/görsel olarak (taranamaz, mobil kötü); saatlerin GBP/site/şemada farklı olması; tatil saatleri güncellenmemesi.
- Tek sayfalık site, mobil yavaş (ağır video/slider). Şube sayfalarının kopya içeriği. Yorum gating. Teslimat uygulamasına tam bağımlılık.

## 10. Uyum / YMYL
- Alerjen/gıda güvenliği bilgisi yasal gereklilik olabilir (bölgeye göre doğrula); alkol reklamı kuralları; fiyat/promosyon doğruluğu.

## 11. Interview soruları
| # | Soru | Seçenekler | Karar |
|---|---|---|---|
| R1 | Tür: restoran/kafe/bar/otel/mekân? Kaç şube? | … | Şema tipi, mimari |
| R2 | Rezervasyon/sipariş hangi sistemden (kendi/OpenTable/uygulama)? | … | Dönüşüm bağlantıları |
| R3 | Menü şu an hangi formatta ve ne sıklıkla değişiyor? | PDF/görsel/HTML | Menü sayfası kararı |
| R4 | Özel etkinlik/catering geliri önemli mi? | evet/hayır | Etkinlik sayfası |
| R5 | Teslimat uygulamalarına bağımlılık ve doğrudan sipariş hedefi? | … | Strateji |
| R6 | Fotoğraf/video arşivi ve izinleri? | … | Görsel plan |
| R7 | Alerjen/diyet etiketleri sunuluyor mu? | … | Menü yapısı + uyum |

## 12. Denetim profili
- Modüller: local, technical, schema, images, performance, content, geo, backlinks; keyword-strategy (hafif), gsc.
- Ağırlık: local 30 · images 15 · technical 15 · schema 10 · performance 15 · content 10 · geo 5.
- Ek kontroller: (1) menü HTML mi; (2) saat/adres/telefon üçlü tutarlılık (site/şema/GBP); (3) rezervasyon CTA ilk ekranda;
  (4) mobil hız; (5) özel gün saatleri; (6) şube başına benzersiz sayfa; (7) alerjen bilgisi.

## 13. Çözüm varsayılanları
- Mimari: Ana · Menü · Rezervasyon · Etkinlik · Konum/Şubeler · Hakkımızda/Basın · Galeri. GBP rutini: haftalık foto/gönderi, yorum yanıtı.

## 14. Kaynaklar
- Web teyidi yapılmadı: schema.org Restaurant/Menu/Hotel, GBP yeme-içme özellikleri — ilk kullanımda doğrula (`VARSAYIM`).
