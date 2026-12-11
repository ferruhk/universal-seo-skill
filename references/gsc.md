# GSC Modülü (Google Search Console — tam kırılım denetimi)

## Amaç
GSC'deki gerçek Google verisiyle (indeksleme, performans, sitemap, güvenlik) siteyi
denetlemek. Bu modül **veri kaynağıdır** — kendi başına skorlanmaz; bulguları ilgili
modüllerin (technical/content/geo) skoruna işlenir ve rapora ayrı bölüm olarak girer.
**Katman 1a (GSC API, servis hesabı) VEYA Katman 1b (tarayıcı oturumu) gerektirir.**
İkisi de yoksa "GSC: erişim yok, atlandı" yaz ve geç — tahmin üretme.

## Veri katmanı: API (1a) vs tarayıcı (1b) — kapsam farkı
**Katman 1a — GSC API (2026-08-10'da eklendi, tercih edilir):** `~/.config/universal-seo-gsc/key.json`
yolunda (ya da `$GSC_SERVICE_ACCOUNT_KEY_PATH` ortam değişkeninde) bir servis hesabı
key dosyası varsa, `references/scripts/gsc_query.py` ile tarayıcı gerekmeden gerçek
veri çekilir — daha hızlı, screenshot/SPA-tuzağı riski yok, tarayıcısız otomasyon
ortamlarında da çalışır. Kurulum: `pip install google-auth google-api-python-client`.
Kullanım örnekleri script'in docstring'inde.

**Resmi Search Console API'nin KAPSAMI SINIRLI — her şeyi karşılamaz.** API ile
mümkün olan bölümler: §1 Genel Bakış, §3 Performans (TÜM alt-kırılımlar — sorgu/
sayfa/ülke/cihaz/tarih/arama görünümü dimension'ları destekleniyor), §3.7 sorgu-sayfa
eşleşmesi, §4 Site Haritaları, §2'nin **tekil URL denetimi** kısmı (kritik sayfa
kümesi). **API'de OLMAYAN, sadece Katman 1b (tarayıcı) ile mümkün olan bölümler:**
§2'nin toplu "neden dizine eklenmiyor" tablosu, §3b Gen-AI Performans Raporu,
§5 Güvenlik/Manuel İşlemler, §5b AI opt-out toggle, §6.1 Önemli Web Verileri
(saha/CrUX — ayrı bir API, CrUX History API, bu skill'de henüz entegre değil),
§6.2 HTTPS raporu. Katman 1a çalıştıktan sonra bu kalan bölümler için Katman 1b'ye
düş; o da yoksa raporda bu bölümleri "API kapsamı dışı, tarayıcı erişimi yok —
kontrol edilmedi" diye AYRICA belirt (sessizce atlama — Kural #7 tam kapsam
zorunluluğu API-dışı bölümler için de geçerli).

Derinlik ilkesi: full modda hiçbir rapor "üstünden bakıldı" ile geçilmez — her
kırılım sekmesine GİRİLİR, sayılar screenshot'tan okunur, önceki denetim anlık
görüntüsüyle delta çıkarılır.

## Ön koşul ve navigasyon
- Mülk: `https://search.google.com/search-console?resource_id=sc-domain:<SITE>`
  (domain property tercih edilir; URL-prefix mülkler AYRI veridir — hedef sitenin mülk tipleri için site profilindeki Bilinen durum bölümüne bak).
- **SPA tuzağı (site profilindeki Tuzaklar bölümünde de olabilir):** doğrudan derin URL (`.../inspect?...`) 404
  verebilir. Sol menüden tıklayarak gez veya arama kutusunu (~(560,24)) kullan:
  tıkla → URL yaz → Enter → 3-5 sn bekle.
- Her sayfada screenshot al (kanıt) ve sayıları screenshot'tan oku — tahmini değer yazma.
- **Büyük veri için DIŞA AKTAR:** listeler ekranda 10-25 satırla sınırlı ve
  ekrandan okuma hataya açık. Satır sayısı 25'i aşan her kırılımda sağ üstteki
  **"DIŞA AKTAR" (Export)** düğmesini kullan (Google E-Tablolar / Excel / CSV);
  CSV indirildiyse dosya yolunu rapora yaz ve sayıları dosyadan oku. İndirme
  yapılamıyorsa ekrandaki "Satır sayısı: 25/sayfa" seçicisini artırıp sayfalayarak oku.

## Kontrol Listesi

### 1. Genel Bakış (quick modda sadece bu)
- Toplam tıklama/gösterim (son 3 ay) — önceki denetim anlık görüntüsüyle kıyasla.
- Dizine eklenen / eklenmeyen sayfa sayıları.

### 2. Sayfa sayısı / İndeksleme (full — neden-bazlı derinlik)
- "Dizin oluşturma → Sayfa sayısı": eklenmeyen sayfaların neden dağılımını
  (404, yönlendirme, keşfedildi-taranmadı, tarandı-eklenmedi, noindex, canonical
  farkı, soft 404...) tablo olarak kaydet — screenshot + neden başına sayı.
- **Her neden satırına GİR:** tabloda görünen HER "neden dizine eklenmiyor"
  satırına tıkla → açılan etkilenen-URL listesinin **ilk 10 URL'sini** rapora
  kaydet (10'dan azsa hepsini). URL örüntüsünü yorumla (hepsi tag arşivi mi,
  hepsi eski permalink mi, tekil içerik mi?) — örüntü, kök nedeni gösterir.
  10+ URL'li nedenlerde DIŞA AKTAR kullan.
- **Bayat rapor tuzağı:** "keşfedildi/eklenmedi" listesi güncel olmayabilir (bir vakada
  22 görünüp gerçekte 3 çıkmıştı). Kritik sayfa iddialarını URL denetimiyle tek tek
  doğrulamadan "X sayfa indekste yok" raporlama.
- **Kritik sayfa URL denetimi (tek tek):** kritik sayfa kümesi = kullanıcının
  belirttiği sayfalar VEYA (belirtilmemişse) Performans raporunda en çok tıklanan
  5 sayfa + ana sayfa. Her biri için üstteki arama kutusuna URL'yi yaz → Enter →
  URL denetim ekranından 4 alanı oku ve kaydet:
  1. **"URL Google'da" durumu** (Google'da / Google'da değil / sorunlu),
  2. **Son tarama tarihi** (3+ ay eski = 🟡 not),
  3. **Mobil uygunluk / sayfa deneyimi** satırı (varsa),
  4. **Kullanıcı canonical vs Google'ın seçtiği canonical** — farklıysa 🟡 ve
     technical modülüne devir notu.
  5. **Rich results verdict (araştırma 2026-09):** Katman 1a kullanılıyorsa `gsc_query.py
     inspect` çağrısının ham JSON çıktısında `richResultsResult.verdict` +
     `richResultsResult.detectedItems` alanı zaten dönüyor — ekstra çağrı gerekmez, sadece
     script çıktısını oku. `verdict != PASS` veya beklenen bir tip (`detectedItems`'ta)
     eksikse schema modülüne devir notu ver (yapısal veri geçerliliğinin API-doğrulanmış
     çapraz kontrolü). Katman 1b'de bu bilgi ekranda ayrıca gösterilmeyebilir — o durumda
     bu maddeyi "yalnız Katman 1a'da mevcut" diye N/A işaretle.
  Her URL denetimi için screenshot al (Katman 1b) veya script çıktısını kanıt olarak
  kaydet (Katman 1a); ekran açılmazsa SPA tuzağı prosedürünü uygula.

### 3. Performans (full — TÜM kırılımlar gezilir)
Genel çerçeve: son 28 gün + son 3 ay; tıklama, gösterim, ortalama CTR, ortalama
pozisyon dört metriğin DÖRDÜ de açık (CTR ve pozisyon kutuları varsayılan kapalı —
tıklayıp aç). Her alt-kırılım için: screenshot + önceki denetim anlık görüntüsüyle delta.

#### 3.1 SORGULAR sekmesi
- İlk **20** sorgu: tıklama/gösterim/CTR/pozisyon — önceki anlık görüntüyle delta
  (yeni giren / düşen / kaybolan sorgular ayrı satır).
- **Tıklamasız yüksek-gösterimli sorgular (ayrı liste):** gösterime göre sırala,
  gösterimi yüksek (ilk 20 gösterim bandında) ama tıklaması 0-1 olan sorguları ayrı
  listele. Bunlar (a) AI Overviews makası, (b) pozisyon 8-20 fırsat sorgusu veya
  (c) niyet uyumsuzluğu adayıdır — §3.7 sorgu-sayfa eşleşmesiyle çapraz kontrol et.
- Marka vs marka-dışı ayrımı için yerleşik **"Branded queries" filtresi**ni kullan
  (Kas 2025'ten beri mevcut — manuel sorgu sınıflandırması yapma; araştırma 2026-08).
  Full modda Insights → Query groups ekranına 1 bakış (Eki 2025); haftalık/aylık
  görünümler de mevcut (Ara 2025). Goal modülüyle çakışan kelime takibi oraya ait —
  burada sadece genel trend.

#### 3.2 SAYFALAR sekmesi (zorunlu — atlanması eksik denetim sayılır)
- İlk **20** sayfa: sayfa başına tıklama/gösterim/CTR/pozisyon tablosu (DIŞA AKTAR
  önerilir). Önceki anlık görüntüyle delta: yükselen/düşen sayfalar.
- **Düşük-CTR yüksek-gösterim fırsat listesi:** gösterime göre sıralayıp CTR'si
  site medyanının belirgin altında (kabaca yarısından az) olan sayfaları ayrı
  listele → her biri için "title/meta yeniden yazımı adayı" notuyla content
  modülüne devir. Bu liste raporun aksiyon bölümüne aynen girer.
- En çok tıklanan 5 sayfa = §2'deki kritik sayfa kümesinin varsayılan kaynağı.

#### 3.3 ÜLKELER sekmesi
- İlk 10 ülke: tıklama/gösterim. Hedef pazar(lar)ın payını yüzde olarak yaz;
  önceki denetimle delta. Beklenmedik ülke yükselişi (spam gösterim / dil sürprizi)
  = 🟡 not.

#### 3.4 CİHAZLAR sekmesi
- Mobil / masaüstü / tablet: tıklama ve gösterim ORANLARI (%) — screenshot.
- Mobil payı önceki denetime göre >10 puan değiştiyse 🟡 not; mobil CTR'nin
  masaüstünün belirgin altında olması = performance modülüne çapraz not
  (mobil CWV şüphesi).

#### 3.5 ARAMA GÖRÜNÜMÜ sekmesi
- Listelenen görünüm türlerini (ör. zengin sonuçlar, video, ürün, AI-ilgili
  görünümler — mülkte hangileri varsa) tıklama/gösterimiyle kaydet. Sekme boşsa
  "görünüm verisi yok" yaz — bulgu üretme. Yapısal veri görünümlerindeki düşüş
  schema modülüne devir notu.

#### 3.6 TARİHLER sekmesi (haftalık desen)
- Günlük grafikte haftalık deseni oku: hafta içi/hafta sonu farkı, düzenli
  zirve günü. Ani tekil düşüş (%40+ tek gün) = tarih + olası neden (algoritma
  güncellemesi / teknik kesinti) notu; önceki denetimle desen karşılaştır.

#### 3.7 Sorgu-sayfa eşleşmesi (niyet uyumsuzluğu tespiti)
- İlk **5** sorgunun HER BİRİ için: sorguya tıkla (filtre olarak uygulanır) →
  SAYFALAR sekmesine geç → bu sorguda ranker olan sayfayı/sayfaları kaydet.
- Değerlendir: ranker sayfa, sorgunun niyetine uygun sayfa mı? (bilgi sorgusuna
  ana sayfa rankliyorsa, iki sayfa aynı sorguda bölüşüyorsa = keyword
  cannibalization şüphesi.) Uyumsuzluk = 🟡 + **content modülüne devir notu**
  (sorgu, mevcut ranker, olması gereken hedef sayfa üçlüsüyle).

#### 3.8 Makas yorumu ve yeni-yayın notu
- **Gösterim-tıklama makası yorum kuralı (araştırma 2026-08):** gösterim sabit/artarken
  tıklama düşüyorsa bunu önce AI Overviews/AI Mode etkisi hipotezi olarak yorumla ve
  (varsa) §3b AI performans raporu gösterimleriyle çapraz doğrula — içerik/teknik sorun
  diye yanlış teşhis etme. 2025-26 çalışmaları AIO'lu sorgularda CTR düşüşünü %15-61
  gibi geniş bir aralıkta ölçüyor — rapora tek bir "doğru" rakam yazma, makas gözlemini yaz.
- Yeni yayın sonrası kontrol senaryosu için not: son 24 saat görünümü + saatlik kırılım
  mevcut (2025'te açıldı; araştırma 2026-08) — periyodik denetimde zorunlu adım değil.

### 3b. Gen-AI Performans Raporu (full — AI Overviews / AI Mode gösterimleri)
Google, 3 Haziran 2026'da Search Console'a üretken-AI görünürlük raporlarını ekledi:
AI Overviews + AI Mode (+ Discover gen-AI) gösterimleri.
- Performans raporunda AI görünüm/filtre sekmesini aç (arayüz adı değişebilir —
  "AI Overviews", "Search Generative AI performance" veya görünüm filtresi olarak ara;
  bulunamıyorsa "rapor bu mülkte henüz görünmüyor" yaz, yok sayma).
- Oku ve kaydet: **AI gösterim sayısı (son 28 gün + 3 ay)**, sayfa/ülke/cihaz kırılımı,
  AI gösterimlerinin toplam gösterime ORANI (%).
- Önceki denetim anlık görüntüsüyle delta: AI gösterim trendi yukarı/stabil/aşağı.
  Oran belirgin düşüyorsa (>%30 göreli düşüş) 🟡 işaretle ve geo modülüne not düş.
- **Veri sınırı:** rapor SADECE impression verir — tıklama/CTR/sorgu kırılımı YOK.
  "AI'dan X tık geldi" türü iddia ÜRETME; sorgu-bazlı AI görünürlük testi
  sitenin hedef-takip skill'inin işidir (site profilinde tanımlıysa) (AI-impression zaman serisi oraya da beslenir).
- Bağlam: AI Mode artık varsayılan arama deneyimi (1 milyar+ aylık kullanıcı) —
  bu rapor, klasik tıklama düşerken görünürlüğün AI yüzeyine kayıp kaymadığını
  ayırt etmenin tek birinci-parti kaynağıdır.

### 4. Site Haritaları (full)
- Gönderilen sitemap'ler + son okuma tarihi. **9+ ay okunmamış = 🔴**; drift eşiği daha sıkı (bkz. drift.md: >45g 🟡 / >90g 🔴). Site profilindeki Çözüm kaydında "çözüldü" kayıtlıysa tekrarı regresyondur.
- Keşfedilen URL sayısı ≙ beklenen sayfa sayısı (büyük fark = araştır).

### 5. Güvenlik ve Manuel İşlemler (full — HER ZAMAN bak, 30 saniye sürer)
- `/security-issues` + `/manual-actions`: her ikisi "sorun yok" olmalı.
  **Herhangi bir kayıt = anında 🔴 + raporun en üstüne** (regresyon bloğundan da önce).

### 5b. Ayarlar — "Search generative AI" opt-out toggle (full — araştırma 2026-08)
- GSC Ayarlar'daki domain-seviyesi AI opt-out toggle'ının (17 Haz 2026'da etkin;
  sayfa-seviyesi Mar 2027'de planlı) durumunu EKRANDAN doğrula, varsayma.
- GEO hedefli sitelerde beklenen durum: toggle **KAPALI** = içerik AI
  Overviews/AI Mode/Discover-AI'ya AÇIK. Toggle açık (opt-out aktif) bulunursa =
  **🔴 anında** — görünürlük hedefiyle doğrudan çelişki; kazara açılma regresyon sayılır.
- Bağlam notları: toggle Gemini uygulamasını kapsamaz; normal sıralamaya etkisi yoktur —
  yani "açık ama sıralama iyi" gözlemi bulguyu hafifletmez.

### 6. Deneyim raporları (full — mobil/masaüstü AYRI)
#### 6.1 Önemli Web Verileri (CWV saha raporu)
- Sol menü → Deneyim → "Önemli Web Verileri": **Mobil ve Masaüstü raporlarını
  AYRI AYRI aç** — ikisi ayrı screenshot, ikisi ayrı satır. Birini diğerinin
  yerine kullanma (mobil genelde daha kötüdür ve sıralamada esas olan odur).
- Her platform için kaydet: İyi / İyileştirme gerekli / Yetersiz URL sayıları.
- "İyileştirme gerekli" veya "Yetersiz" varsa rapora GİR → **URL gruplarını**
  listele (GSC URL'leri şablon-bazlı gruplar) → her sorunlu grubun metriğini
  (hangi metrik, hangi eşik) ve **örnek URL'lerinden ilk 3'ünü** kaydet.
  Örnek URL'ler performance modülünün çok-sayfa örneklemine aday olarak devredilir.
- performance modülünün CrUX bulgusuyla çapraz doğrula — çelişiyorsa ikisini de
  raporla, GSC/CrUX'u esas al.
- Rapor hiç görünmüyorsa = trafik yetersiz (CrUX verisi yok); "veri yok" yaz,
  bulgu üretme.

#### 6.2 HTTPS raporu
- Deneyim → HTTPS: HTTPS'li / HTTPS'siz URL sayısı. HTTPS'siz URL sayısı >0 ise
  URL örneklerini kaydet (ilk 5) → 🟡 ve technical modülüne devir (karışık içerik /
  yönlendirme eksiği şüphesi). Screenshot zorunlu.

## Çıktı
Rapora "## GSC" bölümü: mülk adı, bakılan ekranlar (kırılım kırılım), sayılar
(screenshot referanslı), sekme başına delta satırı, Gen-AI gösterim satırı
(sayı + oran + delta), düşük-CTR fırsat listesi, sorgu-sayfa eşleşme tablosu,
neden-bazlı indeksleme tablosu (+ ilk-10 URL listeleri), kritik sayfa URL denetim
tablosu, CWV mobil/masaüstü ayrı satırları. 🔴/🟡 bulgular ilgili modülün bulgu
listesine şablonla eklenir (Modül/Kategori: gsc / <ekran>).

## Kanıt Kuralı
Her sayısal iddia bir screenshot'a VEYA dışa aktarılan CSV dosyasına dayanmalı
(screenshot ID'sini ya da dosya yolunu nota yaz). Delta iddiaları önceki anlık
görüntü dosyasının yol+değerini referans göstermeli. "Sekmeye bakıldı, sorun yok"
yazmak için de o sekmenin screenshot'ı gerekir.

## Tuzaklar
- Oturum başka bir Google hesabına geçmiş olabilir — mülk adını ekrandan doğrula
  (yanlış mülkte gezip yanlış veri okuma riski).
- GSC verileri 1-2 gün gecikmeli — "bugün yayınlanan sayfa neden yok" bulgusu üretme.
- Domain property ile URL-prefix property verileri farklıdır — hangisine baktığını yaz.
- Sadece 301-kaynağı olan ek mülklerde (eski/alternatif domain) trafik görünmemesi NORMAL — "ayrı site/marka" yanlış alarmı üretme (bkz. site profilindeki yanlış alarm geçmişi).
- Gen-AI raporu impression-only'dir ve arayüzde yeri/adı değişebilir — bulamayınca
  "AI görünürlüğü yok" HÜKMÜ verme; raporun görünmemesi ile gösterimin sıfır olması
  ayrı şeylerdir.
- Sorgu filtresi uygulanmışken başka sekmeye geçince filtre AKTİF kalır —
  sorgu-sayfa eşleşmesi bitince filtreyi temizlemeden genel sayıları okuma.
- CTR karşılaştırmalarında sekmeler arası tarih aralığının aynı kaldığını doğrula —
  aralık değişmişse delta anlamsızlaşır.
- Dışa aktarılan CSV'de anonim ("anonymized") sorgular toplamda görünür ama satırda
  görünmez — CSV satır toplamı ekran toplamından küçük olabilir; fark = anonim
  sorgular, veri kaybı değil.
