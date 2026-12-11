# Local SEO Referansı

## Amaç
SITE'nin yerel arama görünürlüğünü denetlemek: Google Business Profile (GBP) sinyalleri, NAP tutarlılığı, LocalBusiness schema, yorum sinyalleri ve citation'lar. Önce ücretsiz (HTML + WebFetch) kontroller; DataForSEO Maps geo-grid yalnızca MCP bağlıysa.

## İşletme Tipi Ayrımı (kontrollerden önce tespit et)
- **Storefront (fiziksel dükkan)**: görünür sokak adresi, Maps embed, "bizi ziyaret edin". → Tam NAP + harita kontrolleri.
- **Service-Area Business (SAB)**: görünür adres yok, "X bölgesine hizmet", "yerinize geliriz". → Embed harita ve fiziksel adres tutarlılığı kontrollerini ATLA; schema'da `areaServed` (adres yerine) beklenir.
- **Hibrit**: ikisi de var. → Tam kontrol + areaServed.

## Kontrol Listesi

1. **GBP denetimi** (Whitespark 2026: GBP sinyalleri local pack ağırlığının ~%32'si):
   - Birincil kategori doğru mu? (#1 pozitif faktör; yanlış kategori #1 negatif faktör)
   - 4 ek ikincil kategori, fotoğraflar (yön tarifi isteklerini ~%45 artırır), aktif GBP post'ları
   - Çalışma saatleri görünür ve doğru (arama anında açık işletmeler üstte)
   - GBP linki en güçlü organik sayfaya YÖNLENDİRME (organik sıralamayı baskılama riski)
   - Q&A aralık 2025'te kaldırıldı — Q&A içeriğini sitede FAQ bölümü olarak yeniden kur
   - Sayfada GBP izi: Maps iframe, place ID, review widget (curl + grep ile ara)
2. **NAP tutarlılığı** — üç kaynağı karşılaştır ve fark tablosu çıkar:
   1. Görünür sayfa HTML'i (footer/iletişim), 2. LocalBusiness JSON-LD, 3. GBP verisi.
   Ek: Tier 1 dizinler (`site:yelp.com "İşletme Adı"` tarzı aramalar, yerel eşdeğer dizinler). Uyumsuzluk şiddeti: isim = Kritik, adres = Yüksek, telefon = Orta.
3. **LocalBusiness schema** — zorunlu/önerilen property kontrolü:
   - Zorunlu: `name`, `address` (PostalAddress alt alanlarıyla)
   - Önerilen: `geo` (en az 5 ondalık hane), `openingHoursSpecification`, `telephone`, `url`, `priceRange`, `image`, `aggregateRating`
   - **Sektöre özgü alt tip kullan**: generic `LocalBusiness` yerine en spesifik alt tip (ör. `Pharmacy`, `MedicalClinic`, `Dentist`, `GeneralContractor`, `HomeAndConstructionBusiness`, `Plumber`, `Electrician`, `RoofingContractor`, `Restaurant`, `LegalService`)
   - SAB: `areaServed` ile şehir adları; çoklu şube: her şube sayfasında benzersiz `@id` + `branchOf`
   - Schema doğrudan ranking faktörü değil ama rich result + AI parse için kritik
4. **Yorum sinyalleri** (~%20 ağırlık, artıyor):
   - Sihirli eşik: 10+ yorum; yıldız: 4.5+ (tüketicilerin %31'i sadece 4.5+ kullanıyor)
   - **18 gün kuralı**: 3 hafta yorumsuz kalınca sıralama düşer — hız (velocity) toplam sayıdan önemli
   - Sahip yanıt oranı (%88 yanıtlayan işletmeyi tercih ediyor); son 3 ay içi yorum görünürlüğü
   - Review gating (ön eleme) YASAK — Google fake engagement politikası + para cezası riski
   - Schema'da `aggregateRating`; kendi yorumlarını kendin markup'lama (Google yok sayar)
5. **Citation'lar**: Google + Bing Places (ChatGPT/Copilot/Alexa'yı Bing besler — kritik) + Apple Business Connect + yerel/sektörel dizinler. AI görünürlük faktörlerinin ilk 5'inin 3'ü citation kaynaklı.
6. **Yerel on-page**: title + H1'de şehir+hizmet, footer'da görünür NAP, `tel:` linki, her ana hizmete özel sayfa (#1 yerel organik faktör). Çoklu lokasyon: sayfa başı >%60 benzersiz içerik; **swap testi** — şehir adını değiştirince metin hâlâ anlamlıysa doorway page'dir.
7. **Sağlık/eczacılık dikeyi** (mevcutsa): `Pharmacy` schema; yorum yanıtlarında hastalığı/hasta olduğunu doğrulama-yalanlama YASAK (KVKK/HIPAA türü gizlilik); sağlık dizinlerinde (ülkeye göre eczacı odası, sağlık rehberleri) tutarlı kayıt; uzman kimliği için `Person` + `hasCredential` + `sameAs` (resmi sicil).
8. **DataForSEO Maps (yalnızca MCP bağlıysa)**: geo-grid rank taraması (7x7 varsayılan), SoLV = `(top3_nokta / toplam_nokta) × 100`, canlı GBP verisi, yorum velocity. **Taramadan önce maliyet tahminini göster ve onay al.** MCP yoksa bu bölümü "ölçülemedi (ücretli katman)" olarak raporla.

## Skorlama (0-100)

| Boyut | Ağırlık |
|-------|---------|
| GBP sinyalleri | 25 |
| Yorumlar & itibar | 20 |
| Yerel on-page SEO | 20 |
| NAP tutarlılığı & citation | 15 |
| Local schema | 10 |
| Yerel link/otorite sinyalleri (oda, dernek, yerel basın, "en iyi" listeleri) | 10 |

Her boyut: Tam = tam puan, Kısmi = yarım, Zayıf/yok = 0-çeyrek. Sayfadan tespit edilemeyen boyutlar (canlı GBP verisi gibi) skordan düşülmez; "Unknown — DataForSEO gerekli" işaretlenir ve skor kalan boyutlara normalize edilir.

## Kanıt Kuralı
- NAP karşılaştırması alan alan tablo halinde, her hücrenin kaynağı belirtilerek (HTML / JSON-LD / GBP).
- "Citation yok" demeden önce en az iki arama kalıbı dene; sonuca "aranan kalıp" notu ekle.
- Proximity sıralama varyansının ~%55'i — kontrol dışıdır, raporda beklenti yönetimi için belirt.
- Limitasyon bölümü zorunlu: geo-grid pozisyonu, GBP Insights, kapsamlı backlink gibi ölçülemeyenleri ve hangi ücretli araçla ölçülebileceğini listele.

## Tuzaklar
- Yanlış birincil GBP kategorisi tek başına en büyük negatif faktör — denetimde ilk bakılacak şey.
- Şehir adı değiştirilebilir şablon lokasyon sayfaları (doorway) core update'lerde %80'e varan kayıp yaratmıştır.
- Deprecated schema tipleri kullanma (`Attorney`, `VehicleListing`); sağlıkta generic `MedicalBusiness` yerine spesifik alt tip.
- `geo` koordinatlarını yuvarlama — en az 5 ondalık hane.
- ChatGPT GBP'ye doğrudan ERİŞMEZ; Bing index + Yelp/TripAdvisor/BBB/Reddit'ten beslenir — sadece Google'a optimize etmek AI görünürlüğünü kaçırır.
- Onay almadan geo-grid taraması başlatma — DataForSEO kredisi tüketir.
- Yorum ön eleme (gating) önerme; yasal ve politika riski.
