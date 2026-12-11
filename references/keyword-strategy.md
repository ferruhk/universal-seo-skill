# Kelime/Konu Stratejisi Denetimi (keyword-strategy)

## Kapsam ve sınır
Diğer modüller **mevcut** sayfaların sağlığını denetler (teknik, şema, içerik derinliği).
Bu modül farklıdır: **ileriye dönük** — "hangi yeni kelimelere/konulara çalışılmalı" sorusuna
cevap üretir. `research.md`'nin site DEĞİL alana baktığı gibi, bu modül de her zaman siteye
bakar ama var olanı değil, **eksik olanı** arar.

**v1 kasıtlı sınırı (SKILL.md'deki "strateji modları v2'ye ertelendi" notuyla tutarlı):**
bu modül sadece kelime/konu FIRSATI tespiti yapar — tam içerik brief'i, SXO optimizasyonu
veya programatik sayfa üretimi bu modülün işi değil (o v2 kapsamı).

## Kapasite dürüstlüğü (kritik ilke)
Ücretli hacim/rekabet API'si (Ahrefs/SEMrush/DataForSEO Keywords) bu ortamda **kurulu
değil** (bkz. `research.md`'nin izleme yöntemi notu ve site için tanımlı hedef-takip skill'inin SKILL.md'si).
Bu modül üç veri kaynağıyla çalışır — **hiçbiri gerçek arama hacmi vermez**, raporda
bu sınırlama her zaman açıkça belirtilir:
1. **GSC gerçek sorgu verisi** (varsa, Katman 1) — tek GERÇEK sinyal kaynağı: hangi
   sorgular zaten gösterim/tıklama üretiyor, hangi pozisyonda.
2. **WebSearch tabanlı SERP anlık görüntüsü** — Google'ın gerçek sıralamasının birebir
   aynısı değil, yön/rakip tespiti için kullanılır.
3. **Rakip/boşluk analizi** — bir konuda TR/EN kaynak var mı, varsa ne kalitede/formatta.
DataForSEO MCP kurulursa (Katman 2), gerçek hacim/zorluk verisiyle bu plan yeniden
doğrulanmalı — raporda bunu bir sonraki adım olarak not düş.

## Adımlar

### 1. GSC fırsat madenciliği (Katman 1 varsa, öncelikli — en güvenilir sinyal)
`gsc.md`'nin Sorgular sekmesinden ayrı, şu iki spesifik örüntüyü ara:
- **"Neredeyse sayfa 1" fırsatları:** pozisyon 8-20 arası, gösterim ≥10, tıklama düşük/sıfır.
  Bu sorgular zaten iz bırakıyor — küçük bir başlık/H1/ilk-paragraf güçlendirmesi sayfa 1'e
  taşıyabilir. **En yüksek etki/en düşük efor kategorisi.**
- **"Yüksek gösterim, sıfır tıklama" anomalisi:** bir sorgu tek başına toplam gösterimin
  önemli bir yüzdesini oluşturuyorsa ama TO %0'sa, bu ya başlık/meta description sorunu
  ya da o sorguyu karşılayan sayfanın niyeti tam karşılamadığının işaretidir. Bu sorguyu
  karşılayan gerçek sayfayı URL denetimiyle bul, bulguyu somutla.
- **Marka-dışı yeni sorgu kümeleri:** GOALS.md/site profilindeki tanımlı hedef terimlerin
  DIŞINDA, tekrarlayan/yüksek-gösterimli yeni bir sorgu öbeği ortaya çıktıysa (marka
  yazım hatası değilse) bu, kullanıcının fark etmediği bir organik talep sinyalidir —
  raporda ayrı vurgulanır, GOALS.md'ye yeni aday olarak önerilir (otomatik eklenmez,
  kullanıcı onayı gerekir).

### 2. Hedef kelime kümesi SERP anlık görüntüsü (varsa, site için tanımlı goal skill'ine delege et)
Site profilinde (`<çıktı kökü>/<site>/profile.md`) site için bir hedef-takip skill'i tanımlıysa,
Tier yapısını ORADAN al, tekrar üretme. Tanımlı değilse: kullanıcıdan 3-5 çekirdek hedef
terim iste veya mevcut en çok trafik alan sayfaların ana temalarından çıkar.

### 3. Rakip/boşluk analizi
Her hedef terim/küme için WebSearch: gerçek sonuçlarda kim var, hangi formatta (akademik/
haber/ürün-sayfası/editoryal), TR ve EN ayrı değerlendirilir. **Boşluk = arananın niyetini
karşılayan sistematik bir kaynak yok** (tek bir köşe yazısı veya haber boşluk SAYILMAZ).
Rakip varsa, sitenin **farklılaşma açısını** (format, pazar, ses/perspektif) belirle —
"bir tane daha X olmak" tavsiye edilmez.

### 4. Küme/içerik fikri üretimi
Bulunan her gerçek boşluk için: pillar konu + 5-8 alt-konu makale fikri. Her fikir somut
olmalı (başlık taslağı), jenerik "X hakkında yaz" değil. Tier 2 EN hedefleri varsa (GOALS.md
örneğinde olduğu gibi) uygun alt-konularda TR+EN başlık varyantı öner.

### 5. Dürüstlük filtresi (kötü-uyum tespiti)
Her küme için açıkça **neden kazanılabilir** gerekçesi zorunlu (zayıf rekabet / format
avantajı / mevcut içerik derinliği zaten başlangıç noktası). Aşağıdaki örüntüler
"kötü uyum" olarak ayrı işaretlenir, kümeye dahil edilmez:
- Jenerik/bağlamsız geniş terimler (büyük kurumlar/sözlüklerle rekabet — bkz. Tier 3
  dürüstlük ilkesi, site için tanımlı hedef-takip skill'inin SKILL.md'si).
- Ürün/yazılım karşılaştırma listeleri satıcıların zaten domine ettiği formatta.
- YMYL riski taşıyan derin klinik/hukuki/düzenleyici içerik (o alan zaten resmi/akademik
  kaynaklarla dolu, otorite açığı yüksek).

## Çıktı
Rapor iki parçalı olmalı:
1. **Fırsat listesi** (GSC-temelli, varsa) — somut sorgu + pozisyon + önerilen aksiyon.
2. **Küme planı** (varsa yeni/güncellenmiş) — kalıcı bir dosyaya yazılır (ör. proje
   kökünde `content-cluster-plan.md` — genel `templates.md` §3 rapor iskeletinden
   ayrı, çünkü bu bir denetim raporu değil, ileriye dönük bir plan).
Kelime kümesi planı **kalıcıdır** (audit klasöründeki tarihli raporların aksine) — her
çalıştırmada üzerine tam yazılmaz, mevcut plan okunup GÜNCELLENİR (yeni bulunan boşluklar
eklenir, SERP'e girmiş/kazanılmış kümeler işaretlenir, artık geçersiz kalan fikirler
kaldırılır gerekçesiyle).

## Diğer modüllerle ilişki
- `gsc.md` — ham sorgu verisi kaynağı (adım 1 buradan besleniyor, tekrar etme).
- `content.md` — bir küme yayına alındıktan SONRA o sayfaların E-E-A-T/derinlik/citability
  standardını denetleyen modül budur, bu dosya değil.
- `research.md` — alana bakar (algoritma/platform değişimi); bu dosya siteye bakar.
- Site için tanımlı hedef-takip skill'i — Tier tanımı ve periyodik
  SERP/AI-görünürlük izleme mantığı ORADA yaşar, burada tekrar edilmez.
