# Zemin kaplama + banyo/mutfak renovasyonu — sektör paketi
doğrulama: 2026-12-11 · durum: taslak (ilk gerçek denetimle `doğrulandı` yapılacak) · kapsam güveni: yüksek

> BAŞLANGIÇ HİPOTEZİ — bkz. `../sector-engine.md` §1. Sektör bilgisi genel meslek bilgisidir;
> pazar/şehir iddiaları SERP gözlemiyle teyit edilmeden `VARSAYIM`dır. Üst paket: `home-services.md`
> (yerel hizmet genel kuralları orada; burada yalnız zemin/renovasyon farkları).

## 1. Kapsam
- Girer: zemin kaplama satış+montaj (sert yüzey, laminat/LVP, halı, karo-taş, parke), zemin
  yenileme (zımpara-cila), banyo/mutfak/bodrum renovasyonu içinde zemin odaklı işler,
  müteahhit/inşaatçı (B2B) zemin taşeronluğu, showroom'lu veya showroom'suz.
- Girmez: yalnız ürün satan e-ticaret (→ `ecommerce.md`), genel müteahhit (→ `home-services.md`),
  halı/zemin üreticisi.
- **İkili kitle:** B2B (inşaatçı/geliştirici/yönetim şirketi — portfolyo, kapasite, referans)
  ve B2C (ev sahibi — oda/proje bazlı, fiyat çerçevesi, süreç). Aynı sitede iki ayrı yol kur.

## 2. Arama davranışı
- Niyet türleri: (a) **yerel-ticari** ("flooring installer <city>", "tile contractor near me",
  "bathroom renovation <city>"); (b) **malzeme karşılaştırma** ("LVP vs tile for bathroom");
  (c) **maliyet** ("bathroom flooring cost", "tile installation cost per sq ft <city>");
  (d) **nasıl/problem** ("best flooring for basement bathroom", "waterproof flooring options");
  (e) **marka/ürün** (belirli üretici) — çoğu zaman perakendeciler kazanır, kapsama.
- Yerel pack ağırlığı yüksek: "near me"/şehir sorguları Google Maps paketi + hizmet sayfası ile
  çözülür. Malzeme/maliyet sorguları ulusal bilgi içeriği (rehber/galeri/Houzz-tarzı) ile.
- Karar döngüsü: proje bazlı, uzun (hafta-ay); içerik "ilham → karşılaştırma → teklif" yolu ister.
- Mevsimsellik: iç mekân renovasyonu için kış planlaması/ilkbahar talebi gibi yerel kalıplar —
  `VARSAYIM`; hedef şehir için ilk 12 ay GSC verisiyle teyit et.
- Görsel ağırlıklı: galeri, öncesi-sonrası, Pinterest/Instagram/Houzz keşfi.

## 3. Sorgu kümesi şablonu
(`<şehir>` = hizmet bölgesi; sitenin diline çevir)
| Küme | Kalıp | Niyet | Tipik kazanan format |
|---|---|---|---|
| Hizmet+şehir | `<malzeme/hizmet> installation <city>` | yerel-ticari | hizmet sayfası + GBP/local pack |
| Oda/proje | `bathroom flooring <city>`, `basement flooring installation` | yerel-ticari / karşılaştırma | oda-odaklı hizmet sayfası + galeri |
| Maliyet | `<hizmet> cost <city>` | maliyet-bilgi | fiyat rehberi (aralık + faktörler) |
| Malzeme karşılaştırma | `tile vs LVP bathroom`, `best flooring for <oda>` | bilgi-karşılaştırma | karar rehberi + karşılaştırma tablosu |
| Problem/teknik | `waterproofing bathroom floor`, `heated floor tile` | bilgi | teknik rehber, SSS |
| B2B/inşaatçı | `commercial flooring contractor <city>`, `flooring subcontractor builders` | yerel-ticari B2B | kurumsal hizmet sayfası + referans/portfolyo |
| Portfolyo/ilham | `<oda> floor ideas` | ilham | galeri (alt-metinli, kategorili) |

## 4. Sayfa mimarisi şablonu
| Sayfa tipi | URL kalıbı | Zorunlu bölümler | Şema |
|---|---|---|---|
| Hizmet merkezi | `/services/` | hizmet listesi, her hizmete link, kısa süreç, ana CTA | `Organization` + `ItemList` |
| Malzeme/hizmet sayfası | `/services/tile-installation/` | ne yapıyoruz, uygun yerler, süreç, malzeme seçenekleri, fiyat çerçevesi, SSS, yakın proje, CTA | `Service`, `FAQPage`(görünür SSS ile), `BreadcrumbList` |
| **Oda/proje sayfası** | `/bathroom-flooring/` | odaya özgü sorunlar (su, kayma, ısı), malzeme önerisi, alt-zemin hazırlığı, süre, öncesi-sonrası, SSS | `Service`, `FAQPage`, `BreadcrumbList` |
| Hizmet bölgesi (yalnız gerçek yerel kanıtla) | `/areas/<mahalle>/` | o bölgede yapılmış gerçek proje, bölgeye özgü not (bina yaşı/tipi vb.), yorum | `Service` + `areaServed` |
| Maliyet rehberi | `/guides/bathroom-flooring-cost/` | aralıklar KAYNAKLI/kendi projelerinden, maliyeti etkileyen faktörler, örnek senaryolar | `Article`, `BreadcrumbList` |
| Karşılaştırma rehberi | `/guides/tile-vs-lvp-bathroom/` | tablo (su dayanımı, bakım, ömür, kayma), kime uygun, kendi montaj deneyimi | `Article` |
| Portfolyo (proje) | `/projects/<slug>/` | proje tipi, konum (mahalle düzeyi), malzeme, kapsam, süre, öncesi-sonrası, müşteri/inşaatçı alıntısı | `CreativeWork`/`Article` (veya sade `WebPage`) |
| B2B/inşaatçılar | `/builders/` | kapasite (ünite/yıl), tamamlanan geliştirmeler, malzeme tedariki, teslim takvimi, referanslar, teklif talebi | `Service` |
| Güven | `/about/`, `/reviews/`, `/warranty/` | ekip, lisans/sigorta/WCB-benzeri kayıtlar [DOLDUR], garanti koşulları, yorumlar | `Organization`/`LocalBusiness`, `Review` yalnız gerçek |
| İletişim/teklif | `/contact/`, `/free-estimate/` | NAP metin olarak, tıklanabilir telefon, kısa form, harita, saatler | `ContactPage` |

## 5. Şema tipleri
- İşletme: `HomeAndConstructionBusiness` (schema.org'da zemin için özel tip yok — **doğrula**:
  https://schema.org/HomeAndConstructionBusiness; renovasyon ağırlıklıysa `GeneralContractor`).
  Alanlar: `name`, `address` (storefront ise), `areaServed`, `telephone`, `url`, `image`,
  `openingHoursSpecification`, `priceRange` (yalnız gerçek), `sameAs` (GBP, sosyal, dizinler),
  `geo` (≥5 ondalık).
- `Service` sayfa başına: `serviceType`, `provider`, `areaServed`, `description`.
- `FAQPage` yalnız sayfada görünür SSS varsa. `Review/AggregateRating` yalnız üçüncü taraf/gerçek,
  sayfada görünür yorumlarla; kendi hizmetini kendin işaretleme (self-serving) uyarısına dikkat.
- `ImageObject`/galeri: alt metin + `caption`; portfolyoya `CreativeWork` zorunlu değil.
- Kaçın: `Product` ile hizmeti işaretlemek, sahte `aggregateRating`, görünmeyen SSS şeması.

## 6. Güven / E-E-A-T sinyalleri
- Gerçek proje fotoğrafları (stok değil) + öncesi-sonrası + proje künyesi (alan, malzeme, süre).
- Lisans/sigorta/iş-sağlığı kayıtları, üretici sertifikaları (ör. montaj eğitimi), garanti
  süresi ve kapsamı — hangileri geçerliyse [DOLDUR]; hiçbirini uydurma.
- Referans verilebilen B2B müşteriler (logo + izinli proje sayfası), yorum platformları
  (Google, Houzz, HomeStars — bölgeye göre doğrula), eğitim/uzmanlık içeriği (alt-zemin hazırlığı,
  su yalıtımı gibi teknik derinlik) — teknik bilgiyi **ustanın ağzından** yaz.
- Ekip/kurucu görünürlüğü, deneyim yılı (gerçekse), showroom adresi ve fotoğrafı.

## 7. Yerel ve dizin ekosistemi
- GBP birincil kategori adayları: *Flooring contractor* / *Flooring store* (showroom satışı
  ağırlıksa) / *Tile contractor* / *Bathroom remodeler* — **doğru birincil kategori tek en büyük
  yerel faktör**; GBP'nin güncel kategori listesinden `VARSAYIM` olarak teyit et; ikincil 2-4 kategori.
- Hizmet listesi + hizmet bölgesi + ürün/hizmet kalemleri + fotoğraf/post ritmi.
- Dizinler/agregatörler (bölgeye göre doğrula): Google, Bing Places, Apple Business Connect, Yelp,
  Houzz, HomeStars (Kanada), Better Business Bureau, yerel ticaret odası, inşaat/ev inşa dernekleri,
  üretici "installer locator" sayfaları (güçlü ve çoğu zaman gözden kaçan citation).
- NAP tutarlılığı; **telefon alan kodu ↔ hedef şehir** uyumu (farklı bölge kodu güven/yerel
  sinyal sorusu doğurur → interview'da sor).

## 8. Dönüşüm kalıpları
- Birincil: tıkla-ara (mobil sabit çubuk) + kısa teklif formu (isim, telefon/e-posta, hizmet/oda,
  yaklaşık m², posta kodu/mahalle, fotoğraf yükleme isteğe bağlı) + "ücretsiz ölçüm/teklif".
- Fiyat çerçevesi: kesin fiyat değil "faktörler + tipik aralık (kendi projelerinden)" — güven
  kurar, kalifiye lead getirir. Fiyat yazma kısıtı varsa faktör listesi + "nasıl teklif veriyoruz".
- Süreç şeması: ölçüm → numune → alt-zemin hazırlığı → montaj → temizlik/garanti (4-5 adım).
- Oda seçici ("banyo / mutfak / bodrum / giriş") gerçek URL'li sayfalara gitmeli — JS-only
  filtre taranmaz.
- B2B yolu ayrı: kapasite + teslim takvimi + referans + "teklif için proje planı yükle".

## 9. Sık hatalar / tuzaklar
- Tek "Services" sayfasında tüm malzemeler → her hizmet/oda için ayrı sayfa yok = sorgu kaybı.
- Şehir adı değiştirilebilir şablon bölge sayfaları (doorway). **Swap testi.** Gerçek yerel
  proje/kanıt yoksa bölge sayfası ÜRETME; hizmet sayfasında `areaServed` + GBP yeter.
- Portfolyonun yalnız logo/isim listesi olması (içeriksiz proje sayfaları = thin).
- Slogan H1'leri ("Elevate Your Space") — hizmet+şehir içermeyen başlık.
- Galeri görsellerinin boş/jenerik alt metni; ağır tam-ekran slider/video → LCP.
- Sayfa oluşturucu/tema (ör. Elementor + şablon eklentileri) kaynaklı: şablon "layouts"
  kayıtlarının sitemap'e girmesi, kullanıcı sitemap'i (yazar adı sızıntısı), boş başlık
  etiketleri, ağır eklentiler — teknik denetimde bakılır.
- HTTP→HTTPS yönlendirme eksikliği / mixed-content (font/stil engelleniyor) — render ve güven.
- B2B ve B2C mesajını aynı sayfada karıştırmak (ikisi de zayıflar).
- Maliyet rehberinde kaynaksız rakam yazmak.

## 10. Uyum / YMYL
- YMYL değil. Dikkat: (a) lisanslı meslek/izin gerektiren işler (banyo renovasyonunda tesisat/
  elektrik/izin) — bölgenin gereksinimlerini kullanıcıdan [DOLDUR] ve doğrula, "izinsiz yaparız" tipi
  ifade önerme; (b) garanti/performans iddiaları belgelenebilir olmalı; (c) yorum edinmede
  review gating yasak; (d) müşteri fotoğraf/isim kullanımı için izin.

## 11. Interview soruları (çekirdeğe EK)
| # | Soru | Seçenekler | Karar |
|---|---|---|---|
| Z1 | Gelirin ağırlığı nereden: inşaatçı/B2B mi, ev sahibi/B2C mi? Yeni sitede hangisini büyütmek istiyorsun? | B2B ağırlıklı · B2C ağırlıklı · ikisi dengeli · B2C'ye geçiş | Mimari ve mesaj önceliği |
| Z2 | Banyo/mutfak işini sadece zemin olarak mı yapıyorsunuz yoksa komple renovasyon (tesisat, duvar karosu, dolap) da mı? | yalnız zemin · zemin+duvar karo · komple renovasyon (kendi ekip) · komple (taşeron) | Hizmet sayfaları + GBP kategorisi + "bathroom renovation" sorgusuna girme kararı |
| Z3 | Hangi malzemeler önde: karo/taş, LVP/vinil, sert zemin (parke/laminat), halı? | çoklu seçim | P1 hizmet sayfaları |
| Z4 | Showroom/mağaza var mı, ziyaret kabul ediliyor mu? Adres yayınlanabilir mi? | showroom var · randevulu · yalnız servis | Storefront vs SAB, GBP türü, harita |
| Z5 | Hizmet bölgeleri: hangi şehir/mahalleler (öncelik sırası)? Bölge dışı iş alıyor musunuz? | metin | Bölge sayfası kararı (kanıta bağlı) |
| Z6 | Gösterebileceğiniz kanıt: proje fotoğrafı arşivi, öncesi-sonrası, yorumlar, lisans/sigorta/garanti? | çoklu seçim | Güven katmanı ve portfolyo üretilebilirliği |
| Z7 | Fiyat bilgisi paylaşabilir misiniz (aralık/başlangıç) yoksa yalnız teklif mi? | aralık paylaşırız · yalnız teklif · bazı işler | Maliyet rehberi stratejisi |
| Z8 | Telefon/yerel numara: sitedeki numara hizmet verdiğiniz şehre ait mi? GBP var mı? | var-uyumlu · var-farklı bölge · GBP yok | Yerel plan, NAP |

## 12. Denetim profili
- Koşacak modüller: technical, schema, content, geo, performance, images, local, backlinks,
  keyword-strategy; gsc (erişim varsa).
- Ağırlık: local ↑ (yerel pack baskın), images ↑ (görsel ağırlıklı sektör), content (E-E-A-T/
  teknik derinlik), performance (ağır slider/video riski). Önerilen bileşik: technical 20 · local 20
  · content 15 · images 15 · schema 10 · performance 10 · geo 5 · backlinks 5.
- Ek kontroller (bulgu/temiz/N/A):
  1. Her hizmet/malzeme/oda için AYRI, indekslenebilir sayfa var mı (menü ≠ sayfa).
  2. Oda/hizmet seçicilerin hedefi gerçek `<a href>` mi.
  3. Portfolyo proje sayfalarının içerik derinliği (≥ künye+görsel+kapsam) ve görsel alt metinleri.
  4. B2B ve B2C yolları ayrışmış mı.
  5. Telefon alan kodu ↔ hizmet şehri ↔ GBP NAP tutarlılığı.
  6. HTTP→HTTPS yönlendirme ve mixed-content.
  7. Sitemap'te teknik/şablon kayıtları (layouts, kullanıcı sitemap'i) var mı.
  8. Slogan-H1 / boş-başlık etiketi kontrolü.
  9. Maliyet/karşılaştırma gibi bilgi sorgularını karşılayan içerik var mı.
  10. Yorum/lisans/garanti kanıtı görünür mü.

## 13. Çözüm varsayılanları
- Başlangıç sayfa ağacı: Services → {Tile & Stone, Resilient/LVP, Hard Surface, Carpet} ×
  Rooms → {Bathroom, Kitchen, Basement, Entryway}; Builders; Projects (içerikli); Guides
  (3 rehber: bathroom flooring options, waterproofing & underlayment, cost factors); Reviews; Contact/Estimate.
- Banyo zemini için teknik içerik tohumları (ustanın doğrulayacağı): su yalıtım membranı,
  alt-zemin hazırlığı/eğim, kayma direnci (ıslak alan karoları için **DCOF** değeri — üretici
  teknik föyünden ve ilgili standarttan doğrula), derz/grout seçimi, yerden ısıtma uyumu,
  LVP vs porselen karo, sızdırmazlık detayları (duş girişi, süpürgelik).
- CTA kalıbı: "Get a free flooring quote" + telefon; oda sayfalarında "bathroom flooring estimate".
- SSS tohumları: süre, bakım, su dayanımı, fiyat faktörleri, garanti, ev sahibi hazırlığı.

## 14. Kaynaklar
- schema.org: HomeAndConstructionBusiness / GeneralContractor / Service — doğrula (https://schema.org/HomeAndConstructionBusiness) — `VARSAYIM` (okunmadı)
- Google Search Central: yerel işletme yapısal verisi, SSS/Review kuralları — doğrula
- GBP kategori listesi — doğrula (kategori adları zamanla değişir)
- Mevsimsellik/pazar iddiaları: `VARSAYIM`, GSC ile teyit
