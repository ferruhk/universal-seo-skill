# Sektöre özel çözüm üretimi (Faz 5)

Denetim "ne bozuk" der; bu faz "ne kurulmalı" der. Girdi: `profile.md` + Keşif Özeti +
doğrulanmış bulgular + sektör paketi. Hepsi `<site>/solutions/` altına dosya olarak yazılır;
siteye hiçbir şey uygulanmaz.

## Genel ilkeler
- **Önceliklendirme:** profile'daki öncelikli hizmetler (C4) ve birincil hedef (C1) her şeyi
  sıralar. Kâr sırasında 4. hizmet için sayfa üretmeden önce 1-3'ün mimarisi tamamlanır.
- **Her öneri 4 alanlı:** *Ne* · *Neden* (kanıt: SERP gözlemi / bulgu / kullanıcı cevabı /
  `VARSAYIM`) · *Nasıl* (somut — başlık, bölüm, alan) · *Başarı ölçüsü* (hangi metrik/neye bakılır).
- **Format SERP'ten gelir:** hedef sorguda kazanan sayfa tipi (Keşif B) neyse mimari onu
  üretir. Sektör paketi başlangıç hipotezidir; SERP çelişirse SERP kazanır.
- **Doorway/thin koruması — swap testi:** lokasyon/hizmet sayfasındaki şehir veya hizmet adını
  değiştirince metin hâlâ anlamlıysa sayfa şablon çöpüdür. Her sayfaya en az: yerel/hizmete
  özgü kanıt (proje, mahalle, malzeme, fiyat aralığı, SSS) koy ya da sayfayı ÜRETME.
- **Yer tutucu disiplini:** gerçek veri yoksa `[DOLDUR: <ne>]`. Telefon, fiyat, yıl, yorum,
  sertifika numarası, proje adı UYDURMA.
- **Dil:** sitenin dilinde yaz (EN site → EN taslak); rapor kullanıcının dilinde.
- **Mevcutla çakışma:** olan sayfayı yeniden yazmak mı yeni sayfa mı? Kanibalizasyon riskini
  yaz (aynı sorguya iki sayfa).

## Çıktı 1 — `solutions/01-query-map.md` Sorgu/niyet haritası
| Küme | Örnek sorgular | Niyet (bilgi/karşılaştırma/yerel-ticari/işlem) | SERP'te kazanan format | Mevcut sayfa | Boşluk | Öncelik | Kanıt |
Kurallar: 3-6 küme; her küme için SERP'ten gözlenen en az 2 gerçek sorgu; marka-dışı;
GSC varsa gerçek sorgu/pozisyon verisi önce gelir (`keyword-strategy.md` adım 1).
Hacim bilinmiyorsa "yön: yüksek/orta/düşük (SERP yoğunluğuna göre, ölçülmedi)" de.

## Çıktı 2 — `solutions/02-site-architecture.md` Sayfa mimarisi
- Hedef sayfa ağacı (ASCII ağaç): hizmet merkezleri → alt hizmet → (varsa) lokasyon → rehber/blog
  → portfolyo/vaka → güven sayfaları (hakkımızda, sertifikalar, yorumlar, SSS) → iletişim/teklif.
- URL şeması (kısa, küçük harf, tire, tekrar eden dizin yok) + eski→yeni **301 haritası**
  (taşıma varsa; `draft-review.md`).
- İç link planı: hub→spoke, spoke→hub, hizmet↔lokasyon↔portfolyo çapraz linkleri; ana sayfa
  hangi 5 sayfaya link verir.
- Her sayfa için: mevcut/yeni · hedef küme · sayfa tipi · öncelik · efor (S/M/L).
- "Üretme" listesi: yapma dediğin sayfalar + nedeni (doorway, kanibalizasyon, talep yok).

## Çıktı 3 — `solutions/03-page-briefs/<slug>.md` Sayfa brief'leri
Her P1 sayfa için (P2 için kısaltılmış):
```
URL: …        Hedef küme/sorgular: …        Niyet: …
Title (≤60 kr): …   Meta description (≤155 kr): …
H1: …
H2/H3 iskeleti: (sektör paketinin sayfa-tipi zorunlu bölümlerinden)
Zorunlu kanıt öğeleri: [DOLDUR: proje fotoğrafı/öncesi-sonrası/yorum/sertifika…]
SSS (gerçek soru kaynağı: PAA/müşteri soruları): 4-8 soru + 40-80 kelimelik net cevap taslağı
CTA: <tek ana CTA + yeri>      İç linkler: <hedef sayfalar + anchor önerisi>
Şema: <tipler>      Görsel gereksinimleri: <adet, alt metin kalıbı>
Rakip farklılaşması: <SERP'te rakiplerin yapmadığı ne yapıyoruz>
```
Gövde metni taslağı yalnız kullanıcı isterse yaz; yazarsan yer tutucu kuralı geçerli.

## Çıktı 4 — `solutions/04-schema-pack.md` Şema paketi
Sektör paketinin şema tipleri + sitenin gerçek verisiyle JSON-LD taslakları: `Organization`/
sektör alt tipi (`LocalBusiness` türevi), `WebSite`, `BreadcrumbList`, hizmet için `Service`,
SSS için yalnız sayfada GÖRÜNEN SSS varsa `FAQPage`, `Review/AggregateRating` yalnız gerçek ve
görünür yorumlarla (kendi kendine yorum işaretleme yok). Alan eksikse `[DOLDUR]`.
Her taslağın yanında: hangi sayfaya, görünür içerikle hangi alanın eşleştiği (şema-UI tutarlılığı,
`schema.md` §6).

## Çıktı 5 — `solutions/05-local-geo.md` Yerel + GEO planı
- **Yerel (profil=storefront/SAB/hibrit ise):** GBP birincil/ikincil kategori önerisi (paketten),
  hizmet listesi, hizmet bölgesi, fotoğraf/gönderi ritmi, yorum edinme süreci (review gating YOK),
  NAP standardı, citation listesi (paketin dizin ekosistemi), Bing Places/Apple Business Connect.
  Telefon alan kodu ↔ şehir uyumsuzluğu varsa çözüm seçenekleri (lokal numara, GBP, footer).
- **GEO/AI alıntı:** AI botları erişimi (gerçek HTTP testi sonucu), `llms.txt` (düşük etki, düşük efor
  notu), alıntılanabilir pasajlar (net tanım + rakam + kaynak), marka/entity tutarlılığı
  (`sameAs`), forum/dizin/Reddit gibi AI'ın beslendiği yerlerde varlık. Kaynak: `geo.md`.

## Çıktı 6 — `solutions/06-conversion-trust.md` Dönüşüm ve güven
Sektör paketinin "Dönüşüm kalıpları" bölümünden: tıkla-ara, teklif formu alanları (en az alan),
ölçek/fiyat çerçevesi, süreç adımları, garanti dili (YMYL sınırlarında), portfolyo/öncesi-sonrası,
yorum entegrasyonu, güven rozetleri, mobil sabit CTA. Her öneri bir ölçüm olayına bağlanır
(tel tıklama, form gönderimi, WhatsApp, yön tarifi) — GA4/GTM kurulumu yoksa kurulum maddesi ekle.

## Çıktı 7 — `solutions/07-roadmap.md` 30-60-90 yol haritası
| Sıra | Aksiyon | Etki (Y/O/D) | Efor (S/M/L) | Bağımlılık | Sahip | KPI | Gün |
Kural: 1) teknik engeller (indeksleme/mixed-content/yönlendirme) önce; 2) P1 hizmet sayfaları;
3) yerel varlık (GBP/citation/yorum); 4) içerik/rehber kümeleri; 5) otorite (link/PR/ortaklık).
Her dilim sonunda "ölç": hangi rapor/hangi sorgular/hangi eşik (hacim iddiası yok; tıklama/
gösterim/arama/form gibi gözlenebilir metrikler).

## Kapanış özeti (kullanıcıya)
- En yüksek etkili 3 aksiyon (tek cümle + neden)
- Kullanıcıdan gereken 3 şey (veri/onay/materyal)
- Doğrulanması gereken varsayımlar (profile'daki tablo)
- Tek net sonraki adım sorusu ("P1 sayfa brief'lerinin gövde metnini yazayım mı?")
