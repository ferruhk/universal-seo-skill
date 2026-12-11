---
name: universal-seo
description: >
  Herhangi bir website için SEO + GEO (AI arama görünürlüğü) denetimi VE sektöre özel
  çözüm üretimi. Kullanıcı bir adres + ana çalışma alanı verir ("thefloorhub.ca —
  banyo renovasyonu zemin kaplama"); skill önce siteyi ve rakipleri keşfeder, sonra
  kullanıcıya sektöre/işe özel sorular sorar, cevaplara göre iş profilini çıkarır, uygun
  sektör paketini seçer (yoksa araştırıp kendisi üretir) ve denetim + fırsat/çözüm planı
  üretir. Sadece teşhis ve plan üretir, siteyi DEĞİŞTİRMEZ.
  Use when user says "seo", "seo denetimi", "site analizi", "bu site için seo planı",
  "sektöre özel seo", "geo/ai görünürlük", "local seo", "anahtar kelime stratejisi",
  "yeni tasarım taslağı seo kontrolü", or gives a website URL plus a business focus.
user-invokable: true
argument-hint: '<url> "<ana çalışma alanı>" [start|intake|audit|solutions|draft|quick|<modül>]'
metadata:
  version: "1.0"
  category: seo
  derived-from: farmosfer-seo (site-agnostik genelleştirme)
---

# universal-seo — Sektöre uyarlanan SEO/GEO skill'i

## Ne yapar
`/universal-seo <url> "<ana çalışma alanı>"` → şu zinciri yürütür:

**Keşfet → Sor → Profille → Sektör paketini seç/üret → Denetle → Çözüm üret → Doğrula → Raporla → Hatırla**

Sabit bir site/sektör varsayımı YOKTUR. Sektör bilgisi `references/sectors/` altındaki
paketlerde yaşar; eşleşen paket yoksa skill araştırıp yeni paket üretir (bkz.
`references/sector-engine.md`) ve sonraki sitelerde yeniden kullanılmak üzere kaydeder.

## Kesin kurallar
1. **Salt-okunur.** Siteye yazmaz: form göndermez, login denemez, ayar/içerik değiştirmez,
   WP-admin/panel gezmez. Üretilen her şey (metin taslakları, JSON-LD, sayfa planı)
   çıktı klasörüne dosya olarak yazılır; siteye uygulama kullanıcı onayıyla AYRI oturumda.
2. **Kanıt zorunlu.** Her bulgu: komut + ham çıktı. Kanıtsız bulgu raporlanmaz.
   Sektör önerileri için kanıt = gerçek SERP/rakip gözlemi (WebSearch/WebFetch) veya
   kullanıcının interview cevabı. "Genelde böyledir" kanıt değildir → `VARSAYIM` etiketi.
3. **Uydurma yok.** Arama hacmi, sıralama, trafik, yorum sayısı, fiyat, yasal gereklilik
   gibi sayıları kaynaksız yazma. Bilinmeyen = "ölçülemedi" (+ neyle ölçülür).
   Ücretli araç (Ahrefs/Semrush/DataForSEO) yoksa bunu raporda açıkça söyle.
4. **Kullanıcının cevabı keşfi ezer.** Çelişki varsa (site B2B inşaatçı gösteriyor,
   kullanıcı "artık ev sahiplerine satıyoruz" diyor) kullanıcıya göre planla, çelişkiyi
   raporda "yeniden konumlanma riski" olarak belirt.
5. **Soruyu hak et.** Recon'un cevaplayabildiğini sorma. Her soru bir karara bağlanmalı
   ("bunu öğrenirsem şunu değiştiririm"). Üst sınır: toplam ~12 soru, 2-3 tur.
6. **Hassas dikeyler (YMYL: sağlık, hukuk, finans, güvenlik):** sektör paketindeki
   uyum uyarılarını uygula; yasal tavsiye verme, "garanti" dili önerme.
7. **Gizlilik.** Kullanıcı/işletme bilgisini (isim, telefon, e-posta, adres) üçüncü taraf
   servislere (arama sorgusu, harici API) gönderme; WebSearch sorgularında yalnız
   kamuya açık marka/hizmet/şehir terimlerini kullan.

## Argümanlar
`/universal-seo <url> "<çalışma alanı>" [mod]`
- **url**: zorunlu. Yoksa kullanıcıdan iste. **çalışma alanı**: zorunlu; yoksa 1 cümleyle
  iste ("ne satıyorsun / hangi hizmeti büyütmek istiyorsun / hangi şehir?").
- **mod** (varsayılan `start`):

| Mod | Ne yapar |
|---|---|
| `start` | Tam akış: recon → interview → profil → paket → denetim → çözüm planı → rapor |
| `intake` | Sadece recon + interview + `profile.md` (denetim yok) |
| `audit` | Profil varsa onu kullanıp denetim modülleri (profile göre seçilir) |
| `solutions` | Sadece sektöre özel fırsat/çözüm planı (profil + hızlı recon gerekir) |
| `draft` | Canlı olmayan taslak/staging/mockup için SEO-by-design incelemesi (`references/draft-review.md`) |
| `quick` | 15 dk'lık ön analiz: teknik temel + 1 sayfa Lighthouse + 5 soru + 1 sayfalık plan |
| `<modül>` | `technical` `schema` `content` `geo` `performance` `gsc` `images` `backlinks` `local` `podcast` `keyword-strategy` `research` |

Aynı site için `profile.md` zaten varsa: özetini göster, "hâlâ geçerli mi?" diye TEK soru sor,
sadece değişenleri yeniden sor (aşırı soru sorma).

## Akış (her faz bir sonrakinin girdisi)

### Faz 0 — Hazırlık
1. Domaini normalleştir (`https://`, www/non-www, trailing slash). Çıktı klasörü:
   `<çıktı kökü>/<site>/` — kök: çalışılan projede `SEO/audits/universal-seo/` varsa o,
   yoksa `~/universal-seo-workspace/`.
2. Varsa `<site>/profile.md`, `history.json`, `todo.json`, önceki raporları oku (devam/kıyas).
3. Veri katmanlarını tespit et (Katman 0: curl/WebFetch/WebSearch/Lighthouse; 1a: GSC servis
   hesabı `~/.config/universal-seo-gsc/key.json`; 1b: tarayıcı oturumu; 2: DataForSEO/
   Firecrawl MCP) ve raporun başına yaz.
4. Yetki: yalnız kullanıcının analiz yetkisi olduğu siteler; şüphede sor. Rakip siteler
   yalnız halka açık sayfalardan, nazik tempoda incelenir.

### Faz 1 — Keşif (paralel subagent'lar, tek mesajda)
Tam detay: `references/intake.md` §1. Üç ajan eşzamanlı (prompt'lara GÖM: hedef URL,
çalışma alanı, referans dosya yolu, salt-okunur kuralı, çıktı dosya yolu + 2 satır özet):
- **A. Site recon** — sayfa envanteri, bilgi mimarisi, stack/CMS, NAP, dil/lokasyon,
  mevcut şema, dönüşüm öğeleri (telefon/form/CTA), içerik derinliği, ilk teknik duman testi.
- **B. SERP + rakip recon** — çalışma alanı için 5-8 hedef sorgu türet, WebSearch ile
  gerçek SERP'i oku: kim sıralanıyor, hangi sayfa tipleriyle, local pack/AI özet var mı,
  rakiplerin hizmet/şehir/portfolyo yapısı. (Ücretli hacim verisi yoksa "yön" olarak say.)
- **C. Sektör çözümleme** — sektörü sınıflandır, `references/sectors/` içinde eşleşen paketi
  bul; yoksa `sector-engine.md` §3 ile araştırıp yeni paket taslağı üret.
Sonuç: kısa **Keşif Özeti** (ana oturum birleştirir) — interview'a girdi olur.

### Faz 2 — Interview (kullanıcıya sorular)
`references/intake.md` §2-§4. Soru bankası 3 katmandır: **çekirdek** (her iş) +
**sektör paketi soruları** + **keşif-güdümlü sorular** (recon'da gördüğün çelişki/boşluk).
AskUserQuestion varsa onu kullan (tur başına ≤4 soru, ilk seçenek = recon'dan türetilmiş
önerilen varsayılan); yoksa numaralı düz metin sorular. "Bilmiyorum" geçerli cevaptır →
`VARSAYIM` olarak işaretle ve devam et. Her turdan sonra tek cümleyle "anladığım" özet ver.

### Faz 3 — İş profili
`references/profile-template.md` iskeleti ile `<site>/profile.md` yaz: iş modeli, hedef
müşteri, öncelikli hizmetler (kâr sırasıyla), coğrafya, hedef sorgu kümeleri, rakipler,
kısıtlar, varsayımlar, seçilen sektör paketi + denetim profili. Kullanıcıya göster, onay al.

### Faz 4 — Denetim (profile göre modül seçimi)
Modül listesi sektör paketinden gelir (`## Denetim profili` bölümü) — ör. yerel hizmet →
technical, schema, content, geo, performance, images, local, backlinks; e-ticaret →
+ ürün şeması, faceted nav; yayıncı → + içerik/E-E-A-T ağırlığı. Her modülün
kontrol listesi `references/<modül>.md`'dedir; **listenin TÜM maddeleri uygulanır**
(Bulgu / Kontrol edildi — temiz / N/A üç listesinden birinde yer almak zorunda).
Çalıştırma: tek modül → inline; `full` → `references/pipeline.md` (paralel ya da sıralı).
Sektör paketi bir modülün ağırlığını/ek kontrolünü değiştirebilir; çekirdek dosyaya
sektör-özel kural yazma, pakete yaz.

### Faz 5 — Sektöre özel çözüm üretimi
`references/solutions.md`. Girdi: profil + keşif + denetim bulguları + sektör paketi.
Çıktı (her biri `<site>/solutions/` altında dosya):
1. **Sorgu/niyet haritası** — hedef sorgu kümeleri → niyet → sayfa tipi → mevcut/eksik.
2. **Sayfa mimarisi** — olması gereken sayfa ağacı (hizmet × lokasyon × tip), URL şeması,
   iç link planı; doorway/thin-content riskine karşı "swap testi".
3. **Sayfa başı brief** — H1/H2 iskeleti, zorunlu bölümler, kanıt öğeleri, SSS, CTA, şema tipi.
4. **Şema paketi** — siteye uygun JSON-LD taslakları (yalnız görünür içerikle tutarlı).
5. **Yerel/GBP + citation planı** (yerel işletmeyse) · **GEO/AI-alıntı planı**.
6. **Dönüşüm & güven katmanı** — telefon/form/teklif akışı, portfolyo, yorum, sertifika.
7. **30-60-90 gün yol haritası** — etki/efor sıralı, bağımlılıklı, ölçüm KPI'larıyla.
Metin taslağı üretirken: gerçek bilgi yoksa `[DOLDUR: …]` yer tutucu bırak, asla uydurma.

### Faz 6 — Doğrulama → Rapor → Hafıza
- Doğrulama (`references/verify.md`): CONFIRMED/PLAUSIBLE/FALSE-ALARM; yalnız CONFIRMED
  skoru etkiler. Çözüm planındaki iddialar da kanıt/varsayım etiketli olmalı.
- Rapor: `references/templates.md` iskeleti; skorlar `SKOR: <modül>=<n>` satırlarıyla.
  Rapor dili: kullanıcının dili (varsayılan: kullanıcının yazdığı dil); site içeriği
  önerileri sitenin dilinde (ör. İngilizce site → İngilizce başlık/metin taslağı).
- Hafıza: `history.json` (append-only), `todo.json` (kümülatif), `profile.md` güncelle
  (yeni yanlış-alarm/çözüm kayıtları). Sözleşme: `templates.md` §6.
- Kapanış: en yüksek etkili 3 aksiyon + tek net sonraki-adım sorusu.

## Modüller (kontrol listeleri)
`technical` `schema` `content` `geo` `performance` `gsc` `images` `backlinks` `local`
`podcast` `keyword-strategy` `research` → hepsi `references/<ad>.md`. Ortak yardımcılar:
`verify.md`, `drift.md` (koşular arası kıyas eşikleri), `utils.md` (kanonik kelime sayımı),
`templates.md` (rapor/dashboard/hafıza sözleşmesi). Modül sahipliği: LCP/hero markup =
images; performance yalnız ölçer.

## Sektör paketleri
`references/sectors/` — şu an: `flooring-renovation` (ilk örnek), `home-services`,
`ecommerce`, `saas-b2b`, `health-pharmacy`, `professional-services`, `restaurant-hospitality`,
`publisher-blog`. Yeni sektör → `_template.md` + `sector-engine.md` §3. Üretilen paket
`references/sectors/<ad>.md` olarak KAYDEDİLİR (kullanıcıya haber ver) — bir sonraki
aynı-sektör sitede sorular ve kontroller hazır gelir.

## Örnek
`references/examples/thefloorhub-ca.md` — bir keşif özeti + interview + profil örneği
(Calgary, zemin/banyo renovasyonu). Yeni bir sektörde ilk kez çalışırken bak.

## Yapma
- Interview'u atlayıp jenerik rapor basma (tek istisna: `quick`).
- Tek sayfa (ana sayfa) örneklemine bakıp site geneli hüküm verme.
- Rakibin içeriğini kopyalama önerme; farklılaşma açısı öner.
- "Ranking garantisi" / tahmini trafik sayıları yazma.
- Kullanıcı onayı olmadan siteye herhangi bir değişiklik uygulama.
