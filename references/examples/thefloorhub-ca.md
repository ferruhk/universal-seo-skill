# Örnek akış — thefloorhub.ca · "bathroom renovation flooring"

Amaç: skill'in ilk gerçek girdisinin nasıl işleneceğini göstermek. Aşağıdaki "keşif" maddeleri
2026-12-11'de yapılan hafif, salt-okunur ön taramadan gelir (tam recon değildir; ilk koşuda
kanıtlarıyla yeniden üretilir). Telefon/NAP gibi kullanıcıya ait bilgi örnekte kasıtlı
genel tutuldu.

## Girdi
`/universal-seo thefloorhub.ca "bathroom renovation flooring"`
Ek girdi: kullanıcının hazırladığı yeni ana sayfa taslağı (Claude tasarım çıktısı; giriş
istediği için okunamadı → ekran görüntüsünden bölümler okundu: "Calgary floors & bathrooms
that last", "Pick a room", "One contact, we do everything", "Layer by layer"; mobil sürüm
henüz hazır değil) → `draft` modu da koşar.

## Faz 1 — Keşif Özeti (ön tarama)
**Site (A):**
- WordPress (+Elementor, ThemeREX/TRX tema eklentileri, Revolution Slider, Contact Form 7),
  Apache, PHP 8.2. Sitemap indeksi: sayfalar (6: ana sayfa, about-us, services,
  what-we-installing, projects, contact), `cpt_portfolio` (11 proje sayfası), **`cpt_layouts`
  (tema şablon kayıtları — 19+ URL sitemap'te)** ve **kullanıcı sitemap'i**.
- Ana sayfa metni: "Calgary's premier choice for high-quality tiles and flooring"; portfolyo
  isimleri inşaatçı/geliştirici (Vanmar Construction, Morrison Homes, Truman Homes, Remington
  Development, West Point Development, Cedarglen Living, The Rise Resort Golf Club Vernon BC…).
  Hizmetler tek listede: hard surface, resilient, carpet & carpet tiles, tile & stone.
- **Gözlenenler (doğrulanacak):** `http://` adresi 301 ile https'e gitmiyor (200 dönüyor);
  tarayıcı konsolunda mixed-content nedeniyle engellenen font stilleri; ana sayfa HTML'inde
  JSON-LD ve meta description bulunamadı (ilk grep); `llms.txt` 404; footer/iletişimde telefonun
  alan kodu Calgary'ye ait değil gibi görünüyor (403/587/825/368 beklenir — doğrula);
  ana sayfa slogan ağırlıklı ("Elevate Your Space"), H1 görünür metni net değil.
- Banyo/mutfak/oda bazlı hiçbir sayfa yok; "bathroom" sitede hizmet olarak geçmiyor.

**SERP (B) — ilk koşuda yapılacak:** hedef sorgular (taslak): `bathroom flooring Calgary`,
`bathroom tile installation Calgary`, `bathroom renovation Calgary`, `waterproof flooring
bathroom`, `bathroom flooring cost Calgary`, `LVP vs tile bathroom`, `Calgary flooring
contractor`. Okunacak: local pack, kazanan sayfa tipleri, rakip hizmet/oda sayfaları.

**Sektör (C):** birincil `flooring-renovation`, ikincil `home-services`; güven yüksek.

**Keşif-güdümlü çelişkiler:**
1. Portfolyo B2B (inşaatçı) ↔ çalışma alanı + yeni taslak B2C (oda seç, banyo) → kitle önceliği.
2. "Banyo renovasyonu" = yalnız zemin mi, komple renovasyon mu → hizmet kapsamı + GBP kategorisi.
3. Telefon alan kodu ↔ Calgary → yerel sinyal.
4. Yeni taslak canlı siteden farklı URL/yapıda → 301 haritası ve taşıma planı.

## Faz 2 — Interview (örnek tur planı)
**Tur 1 (çekirdek + sektör, 4 soru)**
1. Gelirin ağırlığı? (Z1) — *Önerilen:* "B2C'yi büyütmek, B2B'yi korumak" · B2B ağırlıklı · B2C ağırlıklı · dengeli
2. Banyo işinin kapsamı? (Z2) — *Önerilen:* "zemin + duvar karosu" · yalnız zemin · komple (kendi ekip) · komple (taşeron)
3. Öne çıkan malzemeler? (Z3, multiSelect) — karo/taş · LVP/vinil · parke/laminat · halı
4. Birincil hedef? (C1) — *Önerilen:* "teklif formu + telefon" · yalnız telefon · showroom ziyareti · online satış

**Tur 2 (keşif-güdümlü + varlık, 4 soru)** — tur 1 cevaplarına göre
5. Showroom / adres yayınlanabilir mi? (Z4)
6. Telefon/GBP durumu? (Z8, C5) — "Sitedeki numara Calgary'ye ait değil görünüyor; …"
7. Gösterilebilir kanıt? (Z6, multiSelect) — proje fotoğrafları · öncesi-sonrası · yorumlar · lisans/sigorta/garanti
8. Yeni taslak yayına alındığında eski sayfalar? (taşıma) — eski URL'ler korunsun/yönlendirilsin/silinsin

**Tur 3 (yalnız belirsizse):** fiyat paylaşımı (Z7), CMS erişimi/kim düzenliyor (C6), bilinen rakipler (C7).

## Faz 3 — Örnek profil çıktısı (cevaplar varsayımsal)
```
Çalışma alanı: "bathroom renovation flooring"  · Rapor dili: tr · Site dili: en-CA
İş: Calgary merkezli zemin kaplama + banyo renovasyonu [K], B2B portfolyo + B2C büyüme [K]
Hedef: teklif formu + telefon [K] · Coğrafya: Calgary (+ çevre) [K] · Tür: storefront? [V]
P1 hizmetler: 1) banyo zemini/karo 2) LVP/resilient 3) tile&stone genel [V]
Sektör paketi: flooring-renovation (+home-services) · Denetim: technical, local, content,
images, schema, performance, backlinks, keyword-strategy (+draft)
Sorgu kümeleri: bathroom flooring Calgary (P1), bathroom renovation Calgary (P1, kapsam
teyidine bağlı), tile vs LVP bathroom (P2), bathroom flooring cost (P2), builders/commercial (P3)
Yerel varlık: GBP durumu bilinmiyor [V]
```

## Faz 4-6 — Beklenen çıktılar (özet)
- Denetim: teknik temel (https yönlendirme, mixed-content, sitemap temizliği, başlık/meta, şema),
  içerik/mimari boşlukları, yerel sinyal (NAP/GBP), görsel/performans (slider).
- Çözüm paketi: sorgu haritası; sayfa ağacı (oda → banyo/mutfak/bodrum; malzeme sayfaları;
  Builders; içerikli Projects; 3 rehber); P1 sayfa brief'leri (`bathroom-flooring`,
  `tile-installation`, `lvp-installation`); şema paketi; GBP + citation planı; teklif akışı;
  taslak SEO incelemesi (oda seçicinin gerçek URL'lere bağlanması, H1, mobil, 301 haritası); 30-60-90 plan.
- Kapanış: en yüksek etkili 3 aksiyon + kullanıcıdan istenenler (fotoğraf/yorum/lisans/telefon) +
  "P1 sayfa brief'lerinin gövde metnini yazayım mı?"
