# Sağlık: eczane, klinik, diş, muayenehane — sektör paketi (YMYL)
doğrulama: 2026-12-11 · durum: taslak (web teyidi yapılmadı; iddialar VARSAYIM) · kapsam güveni: yüksek

> BAŞLANGIÇ HİPOTEZİ (`../sector-engine.md` §1). **YMYL: tıbbi tavsiye üretme; yalnız SEO/yapı önerisi.**

## 1. Kapsam
- Girer: eczane, poliklinik/klinik, diş hekimi, fizyoterapi, estetik/sağlık merkezi, bireysel hekim sitesi, sağlık içerik siteleri.
- Girmez: ilaç/ürün satışı yapan geniş e-ticaret (→ `ecommerce.md`, ek olarak buradaki uyum kuralları).

## 2. Arama davranışı
- Yerel-ticari ("pharmacy near me", "<uzmanlık> <şehir>", "nöbetçi eczane"), semptom/ilaç bilgisi, "doktor/klinik yorumları".
- Güven kritik: arama yapan kişi sağlık kaygısıyla gelir; E-E-A-T (kimlik, yetki, kaynak) ranking ve AI alıntısı için ağırlıklıdır.
- Mevsimsel/olay güdümlü (grip, alerji, nöbet günleri) — [VARSAYIM] GSC ile teyit.

## 3. Sorgu kümesi şablonu
| Küme | Kalıp | Niyet | Format |
|---|---|---|---|
| Yerel kurum | `<kurum> <şehir/semt>`, `open now`, `nöbetçi` | yerel | GBP + konum/hizmet sayfası |
| Uzmanlık/hizmet | `<tedavi/hizmet> <şehir>` | yerel-ticari | hizmet sayfası, hekim bilgisi |
| Bilgi | semptom/tedavi/ilaç sorguları | bilgi (YMYL) | uzman-onaylı rehber |
| Güven | `<hekim> yorum`, `<klinik> reviews` | araştırma | hekim profili + yorumlar |

## 4. Sayfa mimarisi şablonu
| Sayfa | URL | Zorunlu | Şema |
|---|---|---|---|
| Kurum/iletişim | `/contact/` | NAP, saatler, harita, nöbet/randevu | `Pharmacy`/`MedicalClinic`/`Dentist` |
| Hizmet | `/services/<x>/` | kapsam, süreç, kime uygun, **sorumlu hekim/eczacı**, SSS | `MedicalProcedure`? (doğrula) / `Service` |
| Hekim/eczacı profili | `/team/<ad>/` | unvan, diploma/sicil, uzmanlık, deneyim | `Person` (+`hasCredential`, `sameAs`) |
| Sağlık içeriği | `/health/<konu>/` | yazar+gözden geçiren (**reviewedBy**), tarih, kaynaklar | `MedicalWebPage`/`Article` |
| Politika | gizlilik/KVKK/aydınlatma | veri işleme beyanı | – |

## 5. Şema tipleri
- İşletme alt tipi (schema.org'da doğrula): `Pharmacy`, `MedicalClinic`, `Dentist`, `Physician`; generic `MedicalBusiness` yerine spesifik tip.
- `MedicalWebPage` + `reviewedBy`/`lastReviewed` yalnız gerçek tıbbi gözden geçirme varsa; `Person`+`hasCredential`; `openingHoursSpecification`; `geo` ≥5 ondalık.
- Tıbbi iddia içeren sayfada sahte `Review`/`AggregateRating` YOK.

## 6. Güven / E-E-A-T
- Yazar ve gözden geçiren kimliği (unvan, sicil no — resmi kayda link), kurum bilgisi, kaynakça (birincil/resmi), güncelleme tarihi,
  net iletişim, ruhsat bilgisi; resmî meslek odası/kurum doğrulamaları `sameAs`.

## 7. Yerel ve dizin ekosistemi
- GBP: birincil kategori kuruma birebir (Pharmacy/Medical clinic/Dentist…); saat+nöbet; fotoğraf; Bing Places, Apple; ülkeye göre
  sağlık dizinleri/meslek odası kayıtları, randevu platformları. Q&A kaldırıldıysa SSS'yi sitede kur.

## 8. Dönüşüm kalıpları
- Tıkla-ara, randevu/online form, konum+yön tarifi, nöbet bilgisi, WhatsApp (veri gizliliği uyarılı); aciliyet uyarısı ("acil durumda…").

## 9. Sık hatalar
- Kaynaksız/tıbbi tavsiye içeren jenerik içerik; yazar/gözden geçiren yok. Review yanıtında hasta olduğunu doğrulama (gizlilik ihlali).
- Şablon semt sayfaları (doorway). Yanlış GBP kategorisi. Sahte yorum/gating. Önce-sonra görsellerde rıza/reklam kuralı ihlali.

## 10. Uyum / YMYL
- **Ülkeye göre reklam ve veri kuralları farklıdır — hepsi VARSAYIM, kullanıcıyla/resmi kaynaktan doğrula:** Türkiye (KVKK; Sağlık
  Bakanlığı sağlık hizmeti reklam kuralları; eczane reklam/promosyon kısıtları), Kanada (provincial regülatör reklam kuralları, PHIPA/PIPEDA
  benzeri gizlilik), ABD (HIPAA, FDA/FTC iddia kuralları). Tedavi/ilaç için "garanti/kesin" dili önerme; yorum yanıtlarında hasta
  bilgisi paylaşma. İlaç satışı varsa ek yasal kısıtlar.

## 11. Interview soruları
| # | Soru | Seçenekler | Karar |
|---|---|---|---|
| M1 | Kurum türü ve ülke/ruhsat bölgesi? | metin | Uyum kuralları, şema alt tipi |
| M2 | Sorumlu hekim/eczacı bilgileri sitede gösterilebilir mi (sicil dahil)? | evet/kısmen/hayır | E-E-A-T planı |
| M3 | Randevu/nöbet/online sipariş akışı nasıl? | … | Dönüşüm sayfası |
| M4 | Sağlık içeriğini kim yazacak/gözden geçirecek? | uzman · ajans · yok | İçerik stratejisinin kapsamı |
| M5 | Reklam/promosyon kısıtlarınız (regülatör) neler? | metin | Metin sınırları |
| M6 | Yorum toplama/yanıt politikası var mı? | … | Yerel plan, gizlilik |
| M7 | Birden fazla şube/hekim var mı? | … | Çoklu lokasyon şeması |

## 12. Denetim profili
- Modüller: technical, schema, content, local, geo, performance, images, backlinks, gsc, keyword-strategy.
- Ağırlık: local 20 · content 20 · technical 15 · schema 15 · geo 10 · performance 10 · images 5 · backlinks 5.
- Ek kontroller: (1) YMYL içerikte yazar+gözden geçiren+kaynak+tarih; (2) `hasCredential`/resmi kayıt bağlantısı; (3) NAP ↔ GBP ↔ şema;
  (4) tedavi/ilaç iddialarında yasaklı dil taraması; (5) gizlilik/aydınlatma metni + çerez; (6) form/WhatsApp veri gizliliği; (7) şablon semt sayfası swap testi.

## 13. Çözüm varsayılanları
- Mimari: Kurum/İletişim · Hizmetler (her biri hekim bilgili) · Ekip profilleri · Sağlık rehberleri (uzman-onaylı, küçük ama derin) · Randevu.
- İçerik: az sayıda, kaynaklı, gözden geçirilmiş rehber > çok sayıda jenerik yazı.

## 14. Kaynaklar
- Web teyidi yapılmadı: Google "helpful content/YMYL" kalite rehberleri, schema.org Pharmacy/MedicalClinic/Dentist/MedicalWebPage, ilgili ülke
  mevzuatı — ilk kullanımda doğrula (`VARSAYIM`).
