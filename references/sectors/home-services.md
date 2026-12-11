# Yerel ev hizmetleri (tesisat, iklimlendirme, elektrik, çatı, boya, temizlik, renovasyon) — sektör paketi
doğrulama: 2026-12-11 · durum: taslak (web teyidi yapılmadı; iddialar VARSAYIM) · kapsam güveni: yüksek

> BAŞLANGIÇ HİPOTEZİ (`../sector-engine.md` §1). Zemin/banyo renovasyonu için daha spesifik: `flooring-renovation.md`.

## 1. Kapsam
- Girer: müşterinin evine/işyerine giden hizmet işletmeleri (SAB), çoğu zaman B2C, bazen küçük B2B.
- Girmez: yalnız online ürün satışı (→ `ecommerce.md`), sağlık hizmeti (→ `health-pharmacy.md`).

## 2. Arama davranışı
- Baskın niyet **yerel-ticari + acil**: "<hizmet> near me", "<hizmet> <şehir>", "emergency <hizmet>".
  Acil işler (tesisat kaçağı, klima arızası) telefon-öncelikli, mobil, karar dakikalar içinde. Planlı işler
  (boya, çatı, renovasyon) araştırma + 2-3 teklif karşılaştırması. [VARSAYIM]
- Sonuçlar Maps paketi + reklam + agregatör (Yelp/HomeStars/Angi türü) ağırlıklı; organik hizmet sayfaları 3. katman.
- Mevsimsellik güçlü (klima yaz, kombi/kazan kış, çatı fırtına sonrası) — GSC ile teyit et.

## 3. Sorgu kümesi şablonu
| Küme | Kalıp | Niyet | Format |
|---|---|---|---|
| Hizmet+şehir | `<service> <city>` | yerel-ticari | hizmet sayfası + GBP |
| Acil | `emergency <service> <city>`, `24 hour <service>` | acil-ticari | hızlı arama CTA'lı sayfa |
| Maliyet | `<service> cost <city>` | maliyet-bilgi | aralık + faktör rehberi |
| Problem/teşhis | `why is my <x> <symptom>` | bilgi → ticari | teşhis rehberi + CTA |
| Marka/model | `<brand> <x> repair` | ticari | marka-hizmet sayfası (gerçekse) |

## 4. Sayfa mimarisi şablonu
| Sayfa | URL | Zorunlu bölümler | Şema |
|---|---|---|---|
| Hizmet (her biri) | `/services/<service>/` | ne/nasıl, süreç, süre, fiyat faktörleri, SSS, yakın proje, yorum, CTA | `Service`, `FAQPage` (görünür) |
| Hizmet bölgesi | `/areas/<area>/` | YALNIZ gerçek yerel iş/kanıtla (swap testi) | `Service`+`areaServed` |
| Rehber | `/guides/<konu>/` | teşhis/karar yardımı, ustanın deneyimi | `Article` |
| Proje/vaka | `/projects/<slug>/` | önce/sonra, kapsam, süre | `Article` |
| Güven | about, reviews, warranty, licensing | lisans/sigorta/garanti [DOLDUR] | `Organization` |

## 5. Şema tipleri
- Alt tip seç (schema.org'da doğrula): `Plumber`, `Electrician`, `HVACBusiness`, `RoofingContractor`,
  `HousePainter`, `GeneralContractor`, `HomeAndConstructionBusiness` (genel). Adres göstermeyen SAB: `areaServed`.
- `Service`, `BreadcrumbList`; `AggregateRating` yalnız görünür/gerçek; deprecated/kısıtlı tiplerden kaçın.

## 6. Güven / E-E-A-T
- Lisans/izin numarası, sigorta, iş güvenliği kaydı (bölgeye göre) [DOLDUR]; teknisyen isim+foto; garanti; gerçek iş fotoğrafı;
  fiyat şeffaflığı; yorum sayısı+yanıt oranı.

## 7. Yerel ve dizin ekosistemi
- GBP birincil kategori = ana hizmet (en büyük yerel faktör), 2-4 ikincil; hizmet bölgesi (adres gizli SAB ise); hizmet listesi.
- Citation: Google, Bing Places, Apple Business Connect, Yelp, BBB, bölgesel ev-hizmeti dizinleri, ticaret odası, üretici
  "yetkili servis" sayfaları. Dizin adlarını pazar için doğrula.

## 8. Dönüşüm kalıpları
- Mobil sabit "Ara" butonu, 24/7 ibaresi (gerçekse), 4 alanlı form, SMS/WhatsApp seçeneği, randevu penceresi, "ücretsiz teklif" netliği.
- Telefon izleme (call tracking) NAP tutarlılığını bozmayacak şekilde (dinamik numara değişimi + ana numara şemada).

## 9. Sık hatalar
- Şehir değiştirilebilir bölge sayfaları (doorway). Tek sayfada 10 hizmet. Sahte/stok ekip fotoğrafı. Yorum gating.
- GBP'de yanlış birincil kategori, SAB adresini ifşa etme/yanlış adres. Sayfada telefon görsel içinde (tıklanamaz).

## 10. Uyum / YMYL
- YMYL değil; lisanslı meslekler için bölge gereksinimlerini kullanıcıdan teyit et; "garanti" iddiası belgeli olsun.

## 11. Interview soruları
| # | Soru | Seçenekler | Karar |
|---|---|---|---|
| H1 | Acil/7-24 hizmet veriyor musunuz? | evet · mesai içi · randevulu | Acil sayfa + CTA tasarımı |
| H2 | Adres müşteriye gösterilir mi (dükkân) yoksa gizli SAB mı? | dükkân · SAB · ikisi | GBP türü, NAP, şema |
| H3 | En kârlı iş türü: acil tamir mi, planlı proje mi, bakım sözleşmesi mi? | … | P1 sayfaları |
| H4 | Hangi marka/model/ekipmanlarda uzmansınız (yetkili servis)? | metin | Marka sayfaları |
| H5 | Lisans/sigorta/garanti belgeleri gösterilebilir mi? | evet · kısmen · hayır | Güven katmanı |
| H6 | Telefon izleme/çağrı kaydı kullanıyor musunuz? | evet · hayır | NAP/ölçüm |
| H7 | Reklam (Google Ads/LSA) de çalışıyor mu? | evet · hayır | Organik/ücretli ayrımı, kanibalizasyon |

## 12. Denetim profili
- Modüller: technical, schema, content, performance, images, local, backlinks, geo, keyword-strategy, gsc (varsa).
- Ağırlık: technical 20 · local 25 · content 15 · schema 10 · performance 10 · images 5 · geo 5 · backlinks 10.
- Ek kontroller: (1) her hizmet ayrı sayfa; (2) tel: linkleri + mobil CTA; (3) NAP ↔ GBP ↔ şema; (4) bölge sayfası swap testi;
  (5) lisans/sigorta görünür; (6) call-tracking numarasının şemada/NAP'ta yarattığı tutarsızlık; (7) acil-hizmet sayfası.

## 13. Çözüm varsayılanları
- Sayfa ağacı: Ana → Services(her hizmet) → Emergency → Areas(kanıtlıysa) → Guides(maliyet, teşhis) → Projects → Reviews → Contact.
- CTA: "Call now / Free quote". SSS tohumları: süre, maliyet faktörü, garanti, acil geliş süresi.

## 14. Kaynaklar
- Web teyidi yapılmadı: schema.org alt tipleri, GBP kategorileri, Google yerel rehberleri — ilk kullanımda doğrula (`VARSAYIM`).
