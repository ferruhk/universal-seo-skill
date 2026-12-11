# Taslak / yeni tasarım SEO incelemesi (`draft` modu)

Canlıya çıkmamış bir tasarım (Claude artifact, Figma, staging URL, ekran görüntüsü, PDF)
SEO açısından yayına girmeden denetlenir — düzeltmesi en ucuz an budur.

## Girdi
Kullanıcı taslak bağlantısı/dosyası verir. Okuma denemesi sırası: dosya → herkese açık URL
(WebFetch/tarayıcı) → ekran görüntüsü (Read ile görsel). Giriş isteyen bağlantıyı AŞMAYA
çalışma; kullanıcıdan ekran görüntüsü/başlık dökümü iste. Tasarım görselden okunduysa
metinleri "görselden okundu, imla doğrulanmalı" diye işaretle.

## Kontrol listesi (hepsi uygulanır; bulgu / temiz / N/A)
1. **Mesaj ↔ sorgu uyumu:** H1/hero metni hedef kümenin ana sorgusuyla (hizmet + yer + fayda)
   örtüşüyor mu? Slogan-ağırlıklı H1 ("Elevate your space") yerine anlaşılır hizmet cümlesi?
2. **Bilgi mimarisi:** menü/bölümler profile'daki P1 hizmetlere ayrı sayfa veriyor mu yoksa
   hepsi tek sayfaya mı sıkışmış? "Oda seç / hizmet seç" gibi seçiciler gerçek, taranabilir,
   ayrı URL'li sayfalara mı bağlanıyor (JS-only filtre değil)?
3. **Başlık hiyerarşisi:** tek H1; bölüm başlıkları H2; görsel amaçlı büyük tipografi başlık
   etiketi olarak yanlış kullanılmış mı (div'in görünüşü ↔ anlamsal etiket)?
4. **İçerik yoğunluğu:** bölümler görsel+tek satır mı? Her P1 sayfa için ≥ paketin minimum
   içerik şablonu (SSS, süreç, malzeme/seçenek, fiyat çerçevesi, kanıt) sığacak alan var mı?
5. **Yerel sinyaller:** şehir/hizmet bölgesi başlıkta/ilk ekranda, NAP footer'da metin olarak,
   tıklanabilir telefon, harita/yön, çalışma saatleri, lisans/sigorta.
6. **Güven/E-E-A-T:** gerçek proje fotoğrafları, öncesi-sonrası, yorumlar, ekip, sertifikalar,
   garanti — taslakta yer ayrılmış mı?
7. **Dönüşüm:** tek net ana CTA, her ekranda erişilebilir; teklif formu kısa; mobil sabit çağrı.
8. **Mobil:** taslak mobil durumu hazır mı (yoksa "mobil henüz yok" bulgusu); dokunma hedefleri,
   metin boyutu, sabit öğelerin içeriği örtmesi. Mobil-first indeksleme: mobil gerçek sayfadır.
9. **Performans riski (tasarımdan):** tam ekran video/slider/büyük animasyon, çok font ağırlığı,
   ağır hero — LCP/CLS riski; görseller için boyut/format planı.
10. **Erişilebilirlik:** kontrast (koyu tema + turuncu vurgu gibi), metin-üstü-görsel okunabilirlik,
    odak durumları, alt metin stratejisi.
11. **Metin vs görsel:** önemli metin görsel/canvas içinde mi (taranamaz)? Sayfa JS-render ise
    HTML kaynağında içerik var mı?
12. **Geçiş/taşıma riski (canlı site varsa):** eski URL → yeni URL 301 haritası, silinen
    sayfaların kaybı, başlık/meta kayıpları, canonical/hreflang, sitemap/robots değişimi,
    staging'in noindex'i canlıya çıkarken kalkıyor mu, analytics/GSC sürekliliği,
    yayın sonrası 14 gün izleme planı.
13. **Şema yeri:** hangi bileşenler hangi şemayı üretecek (Organization/LocalBusiness alt tipi,
    Service, FAQ, Breadcrumb, Review) — taslak bunu besleyecek görünür veriyi içeriyor mu?
14. **Altyapı notu:** taslağın uygulanacağı platform (WordPress/Elementor/özel) SEO çıktısını
    (title/meta/şema/canonical alanları) yönetebiliyor mu?

## Çıktı
`<site>/draft-review-<YYYY-MM-DD>.md`: bulgu şablonu (`templates.md` §1) + "yayın öncesi
zorunlu 10 madde" kontrol listesi + sayfa başı brief önerileri (`solutions.md` Çıktı 3).
Skor: `SKOR: draft=<0-100|N/A>` (yalnız taslak modunda; bileşik skora katılmaz).
