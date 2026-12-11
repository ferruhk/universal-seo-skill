# Sektör motoru — paket seçimi ve yeni paket üretimi

Sektör bilgisi çekirdeğe gömülmez; `references/sectors/<ad>.md` paketlerinde yaşar.
Bu dosya paketlerin nasıl seçildiğini, nasıl üretildiğini ve nasıl bakım gördüğünü tanımlar.

## §1 Paket nedir
Bir sektörün SEO/GEO'ya özgü bilgisini tek dosyada toplar. Zorunlu bölümler (sırayla):
1. **Kapsam** — hangi iş tipleri bu pakete girer / girmez
2. **Arama davranışı** — niyet türleri, tipik sorgu kalıpları, mevsimsellik, yerel/ulusal ağırlık
3. **Sorgu kümesi şablonu** — `<hizmet> × <lokasyon> × <niyet>` kalıpları (sitenin diline göre uyarlanır)
4. **Sayfa mimarisi şablonu** — olması gereken sayfa tipleri, URL şeması, her tipin zorunlu bölümleri
5. **Şema tipleri** — sektöre özgü schema.org tipleri ve zorunlu/önerilen alanlar
6. **Güven/E-E-A-T sinyalleri** — lisans, sigorta, sertifika, portfolyo, yorum platformları
7. **Yerel ve dizin ekosistemi** — GBP kategorileri, sektör dizinleri/agregatörleri, citation kaynakları
8. **Dönüşüm kalıpları** — sektörde işe yarayan CTA/form/teklif akışı
9. **Sık hatalar / tuzaklar** — sektöre özgü SEO hataları, doorway riski, yanlış alarm kaynakları
10. **Uyum/YMYL notları** — yasal/etik sınırlar (sağlık, hukuk, finans, yapı yönetmeliği…)
11. **Interview soruları** — çekirdek sorulara EK, bu sektöre özgü karar-bağlı sorular
12. **Denetim profili** — koşacak modüller + ağırlık değişiklikleri + pakete özgü ek kontroller
13. **Çözüm varsayılanları** — `solutions.md` çıktıları için bu sektörde başlangıç taslakları
14. **Kaynaklar/doğrulama tarihi** — paketin dayandığı kaynaklar ve son doğrulama tarihi

Paket "başlangıç hipotezi"dir; kanıt rolü oynamaz. Siteye uygulanırken her iddia SERP/rakip
gözlemiyle teyit edilir, aksi halde `VARSAYIM` etiketi taşır.

## §2 Seçim (Faz 1-C)
1. İşi 1 cümleyle sınıflandır: `<kim> <kime> <neyi> <nerede>` (ör. "zemin kaplama
   müteahhidi, ev sahibi + inşaatçıya, banyo/mutfak dahil, Calgary").
2. `ls references/sectors/` + her dosyanın "Kapsam" bölümünü oku; **en spesifik** eşleşmeyi seç
   (örn. `flooring-renovation` > `home-services`). Birden çok paket kesişiyorsa birincil +
   ikincil seç; ikincil paketin yalnız ek kontrol/soru satırlarını al.
3. Eşleşme güveni:
   - **Yüksek** (kapsamda açıkça var) → paketi kullan.
   - **Orta** (komşu sektör) → üst pakette başla, kullanıcıya "şu farkları ekleyeceğim" diye
     söyle, §3'ün sadece "farklar" adımını koş.
   - **Düşük/yok** → §3'ün tamamını koş.
4. Kullanıcıya hangi paketin seçildiğini ve nedenini tek cümleyle söyle.

## §3 Yeni paket üretimi (araştırma prosedürü)
Paralel subagent'larla (≤4) yürüt; her ajana §1'deki bölüm numaralarından payını ver:
- **Ajan 1 — arama davranışı + sorgu/mimari (bölüm 2-4):** WebSearch ile sektör için gerçek
  SERP'leri oku (ulusal + hedef şehir), kazanan sayfa tiplerini ve başlık kalıplarını çıkar,
  "People also ask"/ilgili aramalardan soru kümeleri topla.
- **Ajan 2 — şema + E-E-A-T + dizin ekosistemi (bölüm 5-7):** schema.org'da sektöre en
  spesifik tipleri bul (`https://schema.org/<Tip>` doğrula), Google Search Central'ın o
  sektöre dair rehberlerini oku, GBP kategorilerini ve yaygın dizinleri listele.
- **Ajan 3 — uyum/tuzak/dönüşüm (bölüm 8-10):** düzenleyici gereklilikleri (lisans, reklam
  kuralları, YMYL), sektöre özgü SEO hatalarını ve rakip sitelerde gözlenen dönüşüm
  kalıplarını çıkar.
- **Ana oturum — interview soruları + denetim profili (bölüm 11-13):** diğer ajanların
  çıktısından, karar-bağlı soruları ve hangi modüllerin öncelikli olduğunu türet.
Ajan çıktısı kuralları: her iddia için kaynak URL; kaynaksız iddia `VARSAYIM`; arama hacmi
sayısı uydurma; kopyalanmış uzun alıntı yok.
Sonra `sectors/_template.md` iskeletine yaz, `sectors/<kebab-ad>.md` olarak kaydet,
başlığa `doğrulama: YYYY-MM-DD · durum: taslak` ekle ve kullanıcıya "yeni sektör paketi
oluşturdum, şuraya kaydettim" de. İlk gerçek denetimden sonra `durum: doğrulandı` yap ve
sahada öğrenilen düzeltmeleri geri yaz.

## §4 Bakım
- Paket tarihi > 12 ay ise kullanılırken "bayat olabilir" uyarısı ver ve `research.md` ile
  ilgili bölümleri tazele.
- Sahada yanlış çıkan paket iddiası → pakette düzelt (yalnız genel ders), siteye özgü ders
  `profile.md`'ye gider.
- Paket çekirdek denetim modüllerinin kurallarını GEVŞETEMEZ (kanıt zorunluluğu, tam kapsam);
  yalnız ağırlık ve ek kontrol ekler.
