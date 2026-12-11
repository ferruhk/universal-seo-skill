# Profesyonel hizmetler: hukuk, muhasebe/finans, danışmanlık, emlak — sektör paketi (YMYL-yakın)
doğrulama: 2026-12-11 · durum: taslak (web teyidi yapılmadı; iddialar VARSAYIM) · kapsam güveni: orta-yüksek

> BAŞLANGIÇ HİPOTEZİ (`../sector-engine.md` §1). Hukuki/finansal tavsiye üretme.

## 1. Kapsam
- Girer: avukat/hukuk bürosu, muhasebe/vergi, finans danışmanı, danışmanlık, emlak ofisi/acentesi, sigorta acentesi.
- Girmez: kurumsal SaaS (→ `saas-b2b.md`), sağlık (→ `health-pharmacy.md`).

## 2. Arama davranışı
- Yerel-ticari + uzmanlık: "<uzmanlık alanı> <şehir>", "<problem> lawyer/accountant", "cost of …". Karar yüksek riskli, güven ve
  yorum belirleyici; telefon/danışma talebi ana dönüşüm. Bilgi sorguları ("how to …", yasal rehberler) giriş kapısı.
- Alan başına ayrı niyet (aile hukuku ≠ ticaret hukuku); çok şehirli büroda şube başına ayrı yerel varlık.

## 3. Sorgu kümesi şablonu
| Küme | Kalıp | Niyet | Format |
|---|---|---|---|
| Uzmanlık×şehir | `<practice area> <city>` | yerel-ticari | uzmanlık sayfası (kanıtlı) |
| Problem | `what to do if <situation>` | bilgi→ticari | rehber + CTA |
| Maliyet/süreç | `<service> cost / how long` | maliyet-bilgi | şeffaf rehber |
| Kişi/marka | `<isim> <şehir>` | marka | profil/ekip |
| Emlak (varsa) | `homes for sale <semt>`, `<semt> market` | ticari/araştırma | semt rehberi, ilan sayfaları |

## 4. Sayfa mimarisi şablonu
| Sayfa | URL | Zorunlu | Şema |
|---|---|---|---|
| Uzmanlık alanı | `/practice/<alan>/` | kimlere, süreç, tipik sorular, deneyim, uyarı notu, CTA | `Service`/`LegalService`/`AccountingService` (doğrula) |
| Ekip profili | `/team/<ad>/` | unvan, ruhsat/baro/oda kaydı, eğitim, deneyim, alanlar | `Person` (+`hasCredential`,`sameAs`) |
| Rehber | `/resources/<konu>/` | yazar, tarih, mevzuat/kaynak, "bu hukuki tavsiye değildir" | `Article` |
| Vaka/referans | `/results/<x>/` | anonimleştirilmiş, yasal sorumluluk reddi | `Article` |
| Ofis/şube | `/offices/<şehir>/` | NAP, harita, saatler | tip + `branchOf` |

## 5. Şema tipleri
- İşletme: `LegalService`, `AccountingService`, `FinancialService`, `RealEstateAgent`, `ProfessionalService` (schema.org'da doğrula).
  `Attorney` türevleri bazı bağlamlarda sorunlu/eski olabilir → kullanmadan önce güncel dokümantasyonu doğrula.
- `Person`+`hasCredential`+`sameAs` (baro/oda kaydı), `Service`, `FAQPage` (görünür), `BreadcrumbList`; yorum şeması yalnız gerçek.

## 6. Güven / E-E-A-T
- Kişi düzeyinde kimlik: ruhsat/üyelik kaydı bağlantısı, eğitim, deneyim yılı (gerçekse), yayın/konuşma, medya, dernek üyelikleri,
  rehberlerde yazar+tarih+mevzuat güncelliği, net danışma süreci ve ücret modeli, gizlilik beyanı.

## 7. Yerel ve dizin ekosistemi
- GBP birincil kategori tam uzmanlık (örn. Law firm/Accountant/Real estate agency); meslek odası/baro dizinleri, Avvo/Justia/Yelp
  benzeri bölgesel dizinler, ticaret odası, emlak için MLS/portal listeleri — dizin adlarını pazar için doğrula.

## 8. Dönüşüm kalıpları
- Tıkla-ara + "ücretsiz ilk görüşme" (yasal izin varsa) + gizlilik güvencesi, kısa form, takvim rezervasyonu, yanıt süresi sözü.

## 9. Sık hatalar
- Tek "Hizmetlerimiz" sayfası; şehir değişen şablon sayfalar; kaynak/tarih yok rehber; "kazanma garantisi" dili; vaka sonuçlarında
  sorumluluk reddi yok; kişisel kayıt doğrulaması yok; yorum gating; çok şubede aynı içerik kopyası.

## 10. Uyum / YMYL
- Baro/oda reklam kuralları ülkeye/eyalete göre değişir (referans/ödül/"uzman" ünvanı, vaka sonucu paylaşma, garanti ifadesi) —
  kullanıcıdan düzenleyici bilgisini al, `VARSAYIM` etiketle. Müşteri gizliliği/vaka anonimleştirme. Finansal tavsiyede lisans bilgisi.

## 11. Interview soruları
| # | Soru | Seçenekler | Karar |
|---|---|---|---|
| P1 | Uzmanlık alanları ve hangisi en kârlı? | liste | P1 uzmanlık sayfaları |
| P2 | Ruhsat/üyelik bilgileri ve kişisel profiller yayınlanabilir mi? | evet/kısmen | E-E-A-T planı |
| P3 | Tek ofis mi, çok şube mi? Hangi şehirler? | … | Yerel mimari |
| P4 | Düzenleyici reklam kısıtları (vaka sonucu, "uzman", yorum)? | metin | İçerik sınırı |
| P5 | İlk görüşme ücretsiz mi, ücret modeli yayınlanabilir mi? | … | Dönüşüm + maliyet rehberi |
| P6 | Rehberleri kim yazar/gözden geçirir? | uzman/ajans | İçerik kapasitesi |
| P7 | Emlak ise: ilan akışı/portal entegrasyonu var mı? | … | Teknik (ilan şeması, tekrar içerik) |

## 12. Denetim profili
- Modüller: technical, schema, content, local, geo, performance, backlinks, gsc, keyword-strategy; images düşük.
- Ağırlık: content 25 · local 20 · schema 15 · technical 15 · geo 10 · backlinks 10 · performance 5.
- Ek kontroller: (1) kişi profilleri + kayıt doğrulama bağlantısı; (2) rehberlerde yazar/tarih/kaynak/sorumluluk reddi;
  (3) uzmanlık×şehir sayfa kanıtı (swap testi); (4) yasaklı iddia dili taraması; (5) NAP ↔ GBP ↔ şema; (6) çok şube kopya içerik;
  (7) iletişim/danışma akışı hızı.

## 13. Çözüm varsayılanları
- Mimari: Practice areas (P1 derin) · Team (kişi başına sayfa) · Resources (süreç/maliyet/mevzuat rehberleri) · Results · Offices · Contact.
- Her uzmanlık sayfası: kime, ne zaman avukat/muhasebeci gerekir, süreç, maliyet faktörleri, SSS, sorumlu kişi.

## 14. Kaynaklar
- Web teyidi yapılmadı: schema.org LegalService/AccountingService/Person, Google YMYL kalite rehberleri, ilgili meslek kuralları — ilk kullanımda doğrula (`VARSAYIM`).
