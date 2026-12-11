# Yayıncı / blog / medya / inceleme-affiliate — sektör paketi
doğrulama: 2026-12-11 · durum: taslak (web teyidi yapılmadı; iddialar VARSAYIM) · kapsam güveni: yüksek

> BAŞLANGIÇ HİPOTEZİ (`../sector-engine.md` §1).

## 1. Kapsam
- Girer: bilgi/haber siteleri, bireysel/kurumsal bloglar, niş yayıncılar, inceleme ve affiliate siteleri, podcast/video merkezli
  içerik siteleri (podcast için ayrıca `podcast.md`).
- Girmez: içeriği ürüne hizmet eden SaaS blogu (→ `saas-b2b.md`), e-ticaret rehberleri (→ `ecommerce.md`).

## 2. Arama davranışı
- Ağırlıklı bilgi niyeti; AI özetleri ve cevap motorları tıklamayı azaltır, alıntılanabilirlik (net cevap, kaynak, özgün veri) önem kazanır
  [VARSAYIM; GSC/AI görünürlük ölçümüyle teyit]. Haber/güncel konularda tazelik, evergreen konularda derinlik ve güncelleme.
- Konu otoritesi (topical authority): geniş değil, **derin ve tutarlı** niş.

## 3. Sorgu kümesi şablonu
| Küme | Kalıp | Niyet | Format |
|---|---|---|---|
| Pillar | geniş konu | bilgi | kapsamlı rehber (hub) |
| Alt konu | uzun-kuyruk soru/problem | bilgi | odaklı makale (spoke) |
| Karşılaştırma/inceleme | `best <x>`, `<x> review`, `<a> vs <b>` | ticari-araştırma | özgün test/deneyimli inceleme |
| Güncel | haber/olay | haber | hızlı + özgün açı |
| Format | liste, şablon, araç | bilgi | özgün kaynak/araç |

## 4. Sayfa mimarisi şablonu
| Sayfa | URL | Zorunlu | Şema |
|---|---|---|---|
| Makale | `/<kategori>/<slug>/` | yazar, yayın/güncelleme tarihi, net giriş cevabı, kaynaklar, iç linkler | `Article`/`BlogPosting`/`NewsArticle` |
| Hub/kategori | `/<kategori>/` | konu özeti, en iyi içerikler, alt konu haritası | `CollectionPage`, `BreadcrumbList` |
| Yazar | `/author/<ad>/` | biyografi, uzmanlık, bağlantılar | `Person` |
| Hakkında/editoryal | `/about/`, `/editorial-policy/` | kim, nasıl test/araştırma, gelir modeli (affiliate beyanı) | `Organization` |
| İnceleme | `/reviews/<x>/` | test yöntemi, artı/eksi, kendi fotoğraflar, affiliate beyanı | `Review` (gerçek test) |

## 5. Şema tipleri
- `Article`/`NewsArticle` (headline, image, datePublished, dateModified, author→`Person`, publisher), `Organization`, `WebSite`,
  `BreadcrumbList`, `Person` (`sameAs`), inceleme için `Review` yalnız gerçek incelemeyle. `FAQPage` yalnız görünür SSS (rich sonuç kısıtları güncel doğrula).

## 6. Güven / E-E-A-T
- Gerçek yazar kimlikleri + uzmanlık kanıtı, deneyim ("first-hand") göstergeleri, özgün görsel/veri, düzeltme/güncelleme politikası, kaynak
  gösterme, editoryal/affiliate şeffaflığı, iletişim ve sahiplik bilgisi.

## 7. Yerel ve dizin ekosistemi
- Genelde yerel değil; Google Haberler/Discover uygunluğu (haber için), konu toplulukları (Reddit/forum — AI ve insan keşfi), bülten,
  sosyal dağıtım, kaynak gösterilen akademik/resmî bağlantılar, PR/alıntı edinme.

## 8. Dönüşüm kalıpları
- Dönüşüm = bülten/üyelik/affiliate tıklaması/reklam gelirli sayfa görüntüleme; içerik içi net CTA, bülten kutusu (agresif pop-up değil),
  ilgili içerik önerisi.

## 9. Sık hatalar
- Ölçekli, özgünlüksüz/AI üretimi içerik; güncel olmayan içerik (decay) ve kanibalizasyon (aynı sorguya çok makale).
- Reklam/pop-up kaynaklı CLS ve LCP; ince etiket/arşiv sayfalarının indekslenmesi; yazar bilgisi yok; affiliate beyanı yok.
- Site itibarı/üçüncü taraf içerik barındırma riski (konudan bağımsız misafir/sponsor içerik).

## 10. Uyum / YMYL
- Sağlık/finans/hukuk konuları YMYL → `health-pharmacy.md`/`professional-services.md` uyarıları; affiliate/reklam beyan zorunlulukları
  (FTC/ülke kuralları) [DOLDUR]; telif/atıf.

## 11. Interview soruları
| # | Soru | Seçenekler | Karar |
|---|---|---|---|
| B1 | Gelir modeli: reklam / affiliate / abonelik / bülten / marka? | çoklu | Sayfa tipleri, reklam-CWV dengesi |
| B2 | Konu alanı ve **sizin özgün avantajınız** (deneyim, veri, erişim)? | metin | Farklılaşma, E-E-A-T |
| B3 | Yayın kapasitesi (hafta/ay) ve kim yazıyor? | … | Küme planı ölçeği |
| B4 | Eski içerik envanteri: kaç yazı, kaçı hâlâ güncel? | … | Refresh/birleştirme/silme |
| B5 | Yazarlar gerçek kişi mi, bio/uzmanlık gösterilebilir mi? | … | Yazar sayfaları |
| B6 | Reklam/pop-up yoğunluğu ve platform? | … | Performans/CLS |
| B7 | Haber mi evergreen mi? Google Haberler hedefi? | … | Şema/Tazelik stratejisi |

## 12. Denetim profili
- Modüller: content, technical, schema, geo, performance, images, backlinks, keyword-strategy, gsc; `podcast` varsa.
- Ağırlık: content 30 · technical 15 · geo 15 · schema 10 · performance 15 · backlinks 10 · images 5.
- Ek kontroller: (1) yazar/tarih/güncelleme görünür+şema tutarlı; (2) kanibalizasyon (GSC aynı sorguda çok URL); (3) içerik çürümesi
  (düşen sayfalar); (4) ince etiket/arşiv indeksleme; (5) reklam/pop-up CLS; (6) affiliate beyanı + `rel` nitelikleri;
  (7) editoryal politika sayfası; (8) AI alıntı: net cevap blokları ve kaynak gösterme.

## 13. Çözüm varsayılanları
- Küme planı: 2-4 pillar × 5-8 spoke; her pillar için hub sayfası; tarihli yenileme takvimi; birleştirilecek/kaldırılacak içerik listesi.

## 14. Kaynaklar
- Web teyidi yapılmadı: Google Search Central Article/E-E-A-T/helpful content rehberleri, schema.org Article — ilk kullanımda doğrula (`VARSAYIM`).
