# Intake — Keşif + Interview + Profil

Amaç: kullanıcıdan yalnız **recon'un öğrenemeyeceği** bilgiyi, en az soruyla alıp
sektöre özel karar verebilecek bir iş profili çıkarmak.

## §1 Keşif (Faz 1) — üç paralel ajan

Her ajan prompt'una GÖM: hedef URL · çalışma alanı · bu dosyanın ilgili alt-bölümünün
metni · "salt-okunur, nazik tempo (istekler arası ≥1 sn), form/login yok" · çıktı yolu
`<site>/recon/<a|b|c>.md` + 2 satır özet. Ajanlar skill'i göremez; her şeyi prompt'a göm.

### A. Site recon (hedef site)
Topla (komut + ham çıktı ile):
1. **Envanter:** sitemap(ler) → URL sayısı, sayfa tipleri (hizmet / lokasyon / blog /
   portfolyo / ürün / iletişim / yasal). Sitemap yoksa ana sayfa linklerinden BFS (≤40 sayfa).
2. **Stack:** CMS/tema/sayfa oluşturucu/eklentiler (HTML kaynağı, `/wp-json/`, header'lar),
   CDN/cache, HTTPS/www/http yönlendirme davranışı, mixed-content (tarayıcı konsolu varsa).
3. **Mimari:** menü, ana CTA'lar, her hizmetin ayrı sayfası var mı, şehir/bölge sayfası var mı,
   blog/rehber var mı, portfolyo yapısı, derinlik (tıklama mesafesi).
4. **İşletme kimliği:** NAP (ad/adres/telefon — footer, iletişim, şema), telefon alan kodu ↔
   iddia edilen şehir uyumu, çalışma saatleri, lisans/sertifika/sigorta beyanı, sosyal linkler.
5. **Mevcut şema:** JSON-LD/Microdata var mı, hangi tipler (ham HTML'den; WebFetch özetine güvenme).
6. **Sayfa başı temel:** title, meta description, canonical, H1/H2, kelime sayısı, görsel alt oranı
   (en az: ana sayfa + 2 hizmet + 1 portfolyo + iletişim).
7. **Dönüşüm öğeleri:** tel: link, form, teklif/randevu akışı, canlı sohbet, fiyat bilgisi,
   güven unsurları (yorum, rozet, öncesi/sonrası).
8. **Duman testi:** robots.txt, sitemap geçerliliği, llms.txt, 404 davranışı (gerçek 404 mü
   soft-404 mü), Lighthouse (ana sayfa, mobil).
Çıktı: "olduğu gibi" durum — yorum/öneri yok; öneri sonraki fazların işi.

### B. SERP + rakip recon
1. Çalışma alanından **5-8 hedef sorgu** türet (WebSearch ile doğrula; kullanıcıya göstermek
   üzere kaydet): `<hizmet> <şehir>`, `<hizmet> cost/price/near me` (sitenin dilinde ve pazarın
   diline göre), problem-odaklı ("how to…"), karşılaştırma ("X vs Y"), B2B/B2C ayrımına göre.
2. Her sorgu için gerçek SERP'i oku: ilk 10 organik + varsa local pack, AI özeti, "People also
   ask", reklamlar. Kayıt: sıralanan domain, sayfa TİPİ (hizmet sayfası mı, dizin mi, blog mu,
   agregatör mü), başlık kalıbı.
3. **Rakip kümesi:** 5-8 doğrudan rakip (benzer işletme) + 2-3 agregatör/dizin (Yelp, Houzz,
   HomeStars vb. — sektöre göre). Her doğrudan rakip için: hizmet/şehir sayfası var mı, portfolyo,
   yorum sayısı görünür mü, şema var mı, içerik derinliği, öne çıkardığı vaat.
4. **Format sinyali:** SERP'te hangi sayfa tipi kazanıyor? (örn. "hizmet+şehir" landing mi,
   fiyat rehberi mi, galeri mi?) — sayfa mimarisi kararının ana girdisi.
5. Dürüstlük: hacim/zorluk verisi yok → "yön", "sayı değil". DataForSEO MCP varsa gerçek
   hacim çek (önce maliyet tahmini + onay).
Çıktı: sorgu tablosu + rakip tablosu + "SERP'te kazanan format" cümlesi.

### C. Sektör çözümleme
`sector-engine.md` §2 (eşleştirme) ve gerekirse §3 (yeni paket üretimi). Çıktı: seçilen
paket adı veya yeni paket taslağı + **sektör soruları** + **sektöre özel risk/uyum notları**.

### Keşif Özeti (ana oturum birleştirir, ≤25 satır)
- Site bir bakışta (stack, boyut, ne sunuyor, ne eksik)
- Çalışma alanı ↔ site uyumu (site bunu gerçekten sunuyor/sunduğunu söylüyor mu?)
- SERP gerçeği (kim kazanıyor, hangi formatla)
- **Çelişkiler/boşluklar** → §3 keşif-güdümlü soruların hammaddesi
- Sektör paketi + denetim profili önerisi

## §2 Interview kuralları
- Araç: AskUserQuestion (tur başına ≤4 soru, soru başına 2-4 seçenek; "Other" otomatik
  vardır). Araç yoksa numaralı düz metin; kullanıcı tek mesajda cevaplayabilsin.
- **İlk seçenek = recon'dan türettiğin önerilen varsayılan** ("(Önerilen)" ekle). Kullanıcı
  tek tıkla geçebilsin.
- Her sorunun `question` metni **neden sorduğunu** bir yan cümleyle söylesin
  ("…çünkü hizmet sayfası mimarisini buna göre kuracağım").
- Çoklu seçim mantıklıysa `multiSelect: true` (ör. hizmetler, hedef bölgeler).
- Önceki cevaplar sonraki turun sorularını değiştirir — turları ARDIŞIK yap, hepsini baştan
  üretme. Ama bağımsız soruları aynı turda toplayıp tur sayısını düşür.
- Toplam üst sınır ~12 soru / 3 tur. Daha fazlası gerekiyorsa `VARSAYIM` yaz, rapor sonunda
  "doğrulanması gerekenler" listesine ekle.
- Kullanıcı bir adrese/dosyaya/taslağa bağlantı verdiyse (tasarım taslağı, brief, eski rapor)
  önce onu oku, soruları ona göre azalt. Okunamayan bağlantıyı (giriş ister) sakla, kullanıcıya
  "şunu okuyamadım, ana başlıklarını yapıştırır mısın?" de.

## §3 Soru bankası

### Katman 1 — Çekirdek (her iş; recon cevapladıysa ATLA)
| # | Soru | Neden / karar |
|---|---|---|
| C1 | **Birincil hedef:** telefon araması / teklif formu / online satış / randevu / bilgi-marka bilinirliği? | KPI + CTA + sayfa tipi seçimi |
| C2 | **Kim satın alıyor:** bireysel (B2C) / işletme-müteahhit (B2B) / ikisi? Hangisi öncelik? | Sorgu kümesi, ton, güven öğeleri |
| C3 | **Coğrafya:** hizmet verilen şehirler/bölgeler; fiziksel adres (storefront) mi, gidilen servis (SAB) mı? | Local SEO türü, lokasyon sayfaları |
| C4 | **En kârlı / öncelikli 3 hizmet-ürün** (kâr/talep sırasıyla) | Önceliklendirme — her şeyi eşit optimize etme |
| C5 | **Mevcut varlıklar:** Search Console, GA4, Google Business Profile, yorum sayısı, eski raporlar var mı? | Veri katmanı + yerel plan |
| C6 | **Kısıt:** siteyi kim düzenliyor/ne kadar özgürsün (CMS erişimi, bütçe, zaman), dil(ler), yasal/marka yasakları (fiyat yazamam, garanti diyemem…) | Önerilerin uygulanabilirliği |
| C7 | **Bilinen rakipler / "şunlar gibi olmak istiyorum"** siteler | Rakip kümesini doğrula |
| C8 | **Farklılaştırıcı:** neden sizi seçsinler? (hız, garanti, uzmanlık, fiyat, portfolyo…) | Mesaj + E-E-A-T kanıtı |
| C9 | **Zaman ufku:** hızlı kazanım mı (1-3 ay) uzun vadeli otorite mi? Sezonsallık? | Yol haritası sırası |

### Katman 2 — Sektör paketi soruları
Seçilen paketin `## Interview soruları` bölümünden gelir (`sectors/*.md`). Pakette olan
sorular çekirdeğin yerine geçebilir (daha spesifikse çekirdeği çıkar).

### Katman 3 — Keşif-güdümlü sorular
Recon'da bulduğun her **çelişki/boşluk** için en fazla 1 soru üret. Kalıp:
> "Sitede X görüyorum, ama çalışma alanın Y. Hangisini öne çıkaracağız?"
Örnekler:
- Site portfolyosu müteahhitler/B2B, çalışma alanı ev sahibi/B2C bir hizmet → hedef kitle öncelik sorusu.
- Telefon alan kodu iddia edilen şehirden farklı → şehir/lokal numara/GBP sorusu.
- Rakip SERP'te kazanan format sitede hiç yok (örn. fiyat rehberi, galeri) → "bu formatı üretebilir misin?"
- Taslak/yeni tasarım var, eski sayfalar farklı URL'de → taşıma (redirect) kapsamı sorusu.
- Sitede hiç yorum/lisans/sertifika görünmüyor ama sektör bunu zorunlu tutuyor → "var mı, gösterebilir miyiz?"

## §4 Tur planı (şablon)
- **Tur 1 (çekirdek, ≤4 soru):** C1, C2, C3, C4.
- **Tur 2 (sektör + keşif, ≤4 soru):** paketten en yüksek-kararlı 2-3 soru + en önemli keşif çelişkisi.
- **Tur 3 (kısıt/varlık, ≤4 soru):** C5, C6, C7/C8 — yalnız hâlâ belirsizse.
Her tur sonu: tek cümle "anladığım" + varsa "buna göre şunu değiştiriyorum".

## §5 Profile dönüştürme
Cevapları `profile-template.md` alanlarına eşle. Kurallar:
- Her alanın kaynağı: `[K]` kullanıcı · `[R]` recon (kanıtlı) · `[V]` varsayım.
- Hedef sorgu kümeleri (3-6 küme): kullanıcının öncelikli hizmetleri × lokasyon × niyet; her
  kümeye öncelik (P1/P2/P3) ve mevcut karşılığı (sayfa var/yok).
- Profili kullanıcıya göster; onay veya düzeltme al; sonra kaydet. Onaylanmadan Faz 4'e geçme
  (`quick` hariç).
