# İçerik Kalitesi: E-E-A-T + Citability Modülü

## Amaç
SITE'ın sayfalarını iki mercekten değerlendirmek: (1) **E-E-A-T** — içerik gerçek deneyim, uzmanlık, otorite ve güven sinyali taşıyor mu (Aralık 2025 QRG: E-E-A-T artık sadece YMYL değil, TÜM rekabetçi sorgular için geçerli); (2) **AI citability** — ChatGPT, Perplexity, Gemini, AI Overviews gibi answer engine'ler pasajları extract edip cite edebiliyor mu. Site YMYL kapsamında içerik barındırıyorsa (sağlık, finans, hukuk vb.) Trust sinyalleri ekstra ağırlıklı.

## Zorunlu Örneklem Çeşitliliği
Tek şablon türüyle "temiz" hükmü VERİLEMEZ. Örneklem en az şunları içermeli:
- 1 blog yazısı (post şablonu)
- 1 Page post-type sayfası
- 1 iletişim/yardımcı sayfa (Elementor vb. sayfa-oluşturucu şablonlu — şablon farkı heading/meta davranışını değiştirir)
- Yazar sayfası (`/author/...` veya bio sayfası)
- Ana sayfa

## Kontrol Listesi

### A. E-E-A-T Sinyalleri (sayfa + site geneli)
Her madde için: hedef sayfayı + about/author/contact sayfalarını fetch et, sinyali METİNDE göster.

**Experience (deneyim):**
- [ ] Birinci elden anlatım var mı? ("test ettim", "uyguladık", "kendi işimde/vakamda gördüm") — sayfada ara, genel özet mi yoksa yaşanmış mı ayır
- [ ] Orijinal veri/vaka: sayı, tarih, süre, ölçülebilir sonuç içeren case study veya kendi verisi var mı?
- [ ] Kendi ekran görüntüsü/fotoğrafı var mı, yoksa stok görsel mi? (img src + alt incele)
- [ ] Süreç anlatımı: sadece sonuç değil, "nasıl yaptım" adımları var mı? Başarısızlık/zorluk anlatımı bonus (otantiklik sinyali)
- Zayıf sinyal: "reportedly", "bazılarına göre", "duruma göre değişir" tarzı hedging; başka kaynakların özeti olup yeni perspektif eklememe

**Expertise (uzmanlık):**
- [ ] Yazar byline'ı görünür mü? İsimsiz içerik = 0 puan başlangıcı
- [ ] Yazar kimlik bilgileri: unvan, diploma, sertifika, meslek (ör. "Eczacı") sayfada veya bağlı author page'de var mı?
- [ ] Ayrı author page + Person schema (credentials ile) var mı? (`/author/` veya bio linkini fetch et, JSON-LD kontrol et)
- [ ] Teknik derinlik: konunun edge case'leri, sınırlamaları, metodolojisi anlatılıyor mu, yoksa yüzeysel mi?
- [ ] Yazarın harici varlığı: LinkedIn, konferans, yayın — sameAs linkleri kontrol et

**Authoritativeness (otorite):**
- [ ] Site konuyu kaç sayfada işliyor? (sitemap/iç linklerden say: 20+ sayfa+cluster = otorite, <5 = thin)
- [ ] Dış doğrulama: medya bahsi, ödül, konuşmacılık, kurumsal bağ sayfada belirtilmiş mi?
- [ ] Organization schema'da sameAs → Wikipedia/LinkedIn/otoriter profiller var mı?
- [ ] Kapsamlı About sayfası: tarihçe, ekip, misyon, kimlik bilgileri
- [ ] **Sağlık/meslek profesyoneli siteleri için — meslek odası/resmi lisans sicili entity-doğrulaması (araştırma 2026-09):** YMYL sağlık içeriğinde "credentials" sinyali İDEAL OLARAK sitenin KENDİSİ DIŞINDA bir kaynakça doğrulanır (E-E-A-T Trust'ın en ağır bileşeni). Doğrulama: footer + about + Person schema `sameAs` dizisinde meslek odası/resmi sicil linki (ör. eczacı için Türk Eczacılar Birliği/ilgili oda, hekim için tabip odası) var mı? `curl -s https://SITE/ https://SITE/about-sayfasi/ | grep -oiE 'href="[^"]*(eczacilarbirligi|tabip-odasi|saglik\.gov\.tr)[^"]*"'` (siteye göre ilgili resmi kurum adayını uyarla). Yok ise 🟡 (zorunlu değil, ama kaçırılmış güçlü bir 3.taraf-doğrulama fırsatı) — Person schema'ya `hasCredential` (schema.org `EducationalOccupationalCredential`) alanı + sameAs'a oda profili eklenmesi önerilir. Bu iddianın "AI answer engine'ler gerçekten meslek odası sicilini kullanıyor" kısmı doğrudan kanıtlanmamış (orta güven, mantıksal çıkarım) — bulguyu ⚪ değil normal 🟡 olarak raporla ama "kanıt-güveni orta" notuyla.

**Trust (güven) — en ağır boyut:**
- [ ] HTTPS geçerli mi (curl ile sertifika kontrol)
- [ ] İletişim: adres/telefon/e-posta görünür mü? Site sahipliği net mi?
- [ ] Privacy policy + terms linkli ve erişilebilir mi?
- [ ] **Politika sayfası kapsamı (YMYL standardı):** KVKK/veri-koruma sayfası TEK BAŞINA yetmez — ayrı gizlilik/çerez politikası VE editoryal ilkeler/düzeltme politikası sayfası aranır. Doğrulama: footer + sitemap taraması: `curl -s https://SITE/ | grep -oiE 'href="[^"]*(gizlilik|privacy|cerez|cookie|kvkk|editoryal|editorial)[^"]*"'`. Sınıflama: hiçbiri yok = 🔴 (YMYL'de); yalnız KVKK var = 🟡; gizlilik + editoryal ikisi de var = 🟢.
- [ ] **Beklenmeyen ticari/reklam linki taraması:** gövdede denetlenmemiş üçüncü-taraf/eklenti banner linki var mı? Bilinen desenler: eklenti/tema kaynaklı beklenmeyen üçüncü-taraf ticari link (ör. bir cache/optimizasyon eklentisinin free-tier banner'ı, izleme parametreli `utm_campaign=` linkleri), eklenti "powered by" linkleri, tema kredisi linkleri. Doğrulama: `curl -s URL | grep -oE 'href="https?://[^"]*"' | grep -vE 'SITE|bilinen-sosyal-platformlar' | sort -u`. Sınıflama: içerik gövdesinde eklenti reklam linki = 🟡 (trust sinyali düşürür + eklentinin free-tier olduğunu ifşa eder); footer'da tema kredisi = bilgi notu.
- [ ] **Gizli AI-yönlendirme metni / prompt injection taraması (araştırma 2026-09, hem GEO-trust hem güvenlik-nüks sinyali):** ham HTML'de AI ajanlarını/crawler'ları yönlendirmeye çalışan gizli talimat var mı? Bu, "beklenmeyen reklam linki" maddesiyle aynı aile (3.taraf/hacklenmiş-kaynaklı manipülasyon) ama FARKLI vektör — ikisi birbirinin yerine geçmez, ikisi de çalıştırılır. Doğrulama:
  ```bash
  curl -s https://SITE/SAYFA -A "Mozilla/5.0" -o /tmp/page.html
  # display:none / visibility:hidden içinde anlamlı-uzunlukta metin
  grep -oE '<[a-z]+[^>]*style="[^"]*display:\s*none[^"]*"[^>]*>[^<]{20,}' /tmp/page.html
  # aria-hidden içinde anlamlı-uzunlukta metin (kısa ikon-metni normal, 40+ karakter şüpheli)
  grep -oE 'aria-hidden="true"[^>]*>[^<]{40,}' /tmp/page.html
  # HTML yorumlarına gömülü AI-talimat kalıpları
  grep -oiE '<!--.*?(ignore (all|previous|the) instructions|you are an ai|system prompt|as an ai language model).*?-->' /tmp/page.html
  # sıfır-genişlik/görünmez Unicode karakter yoğunluğu
  python3 -c "h=open('/tmp/page.html',encoding='utf-8',errors='ignore').read(); print('zero-width:', sum(h.count(c) for c in ['​','‌','‍','﻿']))"
  ```
  Sınıflama: herhangi bir kalıp eşleşirse 🔴 KRİTİK (hem site-reputation-abuse/manipülasyon riski hem — özellikle daha önce güvenlik olayı yaşamış bir site için — olası nüks sinyali; site profilindeki (Bilinen durum / Çözüm kaydı) güvenlik olayı kaydıyla çapraz-referans ver); temizse normal madde olarak "Kontrol edildi — temiz"e gir (⚪ SEO-dışı DEĞİL, doğrudan GEO/trust maddesi).
- [ ] Kaynak gösterimi: iddialar inline link/atıfla destekleniyor mu? İsimsiz "araştırmalar gösteriyor ki" SAYILMAZ
- [ ] Affiliate/sponsor açıklaması var mı (varsa)?
- [ ] Bariz olgusal hata var mı? (sağlık iddialarını özellikle kontrol et)
- [ ] datePublished + dateModified hem görünür metinde hem schema'da mı? Spesifik tarih ("15 Ocak 2026"), "yakın zamanda" değil

### B. İçerik Derinliği ve Okunabilirlik
- [ ] Kelime sayısı (sadece body, nav/footer hariç — fetch edip say; sayım tabanı podcast modülüyle AYNI HTMLParser yöntemi olsun, modüller arası çelişki üretme) sayfa tipi tabanının üstünde mi:

| Sayfa tipi | Taban | İdeal aralık |
|---|---|---|
| Homepage | 500 | 500-1.500 |
| Blog yazısı | 1.500 | 1.500-3.000 |
| Pillar/rehber | 2.000 | 2.500-5.000 |
| Servis sayfası | 800 | 800-2.000 |
| Ürün sayfası | 300 | 500-1.500 |
| About | 300 | 500-1.000 |
| FAQ sayfası | 500 | 1.000-2.500 |

- [ ] <300 kelime = thin content olarak işaretle (istisna: araç/utility sayfaları)
- [ ] **Code-to-text oranı — ⚪ DÜŞÜK SEO-DEĞERİ (kaba/yaklaşık metrik, DOĞRUDAN ranking faktörü DEĞİL, araştırma 2026-08):** Google'ın Search Advocate'i John Mueller açıkça doğruladı: "the code to text ratio is not, and never has been, a factor in SEO" — bu metrik 2000'ler-2010'lar dönemi SEO araçlarından (eski masaüstü/masaüstü-tabanlı denetçiler) kalma bir kalıntıdır, Google resmi olarak KULLANMADIĞINI belirtti. Bu maddeyi bir "puan kırıcı" veya doğrudan SEO bulgusu gibi SUNMA — yalnız DOLAYLI bir sinyal olabilir: aşırı düşük oran genelde ağır/şişkin markup'a işaret eder ve bu da sayfa hızını (gerçek ranking faktörü) etkileyebilir. Render edilmiş HTML boyutunun ne kadarının görünür metin, ne kadarının markup/kod olduğunu ölçer. Doğrulama:
```bash
python3 -c "
import re,urllib.request
html = urllib.request.urlopen('https://SITE/SAYFA', timeout=15).read().decode('utf-8','ignore')
no_script = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', html, flags=re.S)
text = re.sub(r'<[^>]+>', ' ', no_script)
text = re.sub(r'\s+', ' ', text).strip()
print(f'HTML: {len(html)} byte, metin: {len(text)} byte, oran: %{len(text)/len(html)*100:.2f}')
"
```
Sınıflama: yaygın referans eşiği ~%10+; altında kalması "düşük" olarak not edilir. **DİKKAT — kaba/yaklaşık bir metriktir, tek başına içerik-kalite kapısı olarak KULLANILMAZ ve Google ranking faktörü DEĞİLDİR (Mueller doğrulaması, yukarı bakınız):** Elementor gibi ağır page-builder'lar iyi/derin içerikte bile doğal olarak düşük oran üretir (widget/section wrapper markup'ı metne oranla şişer) — düşük oranı otomatik "zayıf içerik" hükmüne çevirme. Yine de çok düşük oran (~%1-5) markup-bloat/performans riskiyle korelelidir: performance.md'deki DOM-boyutu bulgusuyla (>1.500 element INP riski) çapraz kontrol et — ikisi birlikte düşükse gerçek bir teknik bulgu (dolaylı yoldan hız/INP üzerinden), tek başına code-to-text düşüklüğü ise **bilgi amaçlı gözlem notu** olarak raporla, puan kırma ve öncelik listesine madde olarak ekleme — bu kriter DÜŞÜK ÖNCELİK/yalnızca-bilgi statüsündedir, "SEO bulgusu" başlığı altında sunulmamalı.
- [ ] Cümle uzunluğu: ortalama 15-20 kelime (3-5 temsili paragraf örnekle, say)
- [ ] Paragraf: 2-4 cümle / 40-80 kelime; 150+ kelimelik paragrafı "wall of text" olarak işaretle
- [ ] Jargon ilk kullanımda tanımlanıyor mu; passive voice < %15
- [ ] TR okunabilirlik (opsiyonel): Türkçe içerikte Ateşman formülü kullanılabilir — `OP = 198,825 − 40,175×(hece/kelime) − 2,610×(kelime/cümle)`. YAKLAŞIKTIR; skoru rapora "yaklaşık, yön gösterici" notuyla yaz, tek başına bulgu üretme. İngilizce formülleri (Flesch) TR'ye ASLA uygulama.
- [ ] İç link: 1.000 kelimede 3-5 ilgili iç link, açıklayıcı anchor ("buraya tıklayın" değil); orphan sayfa AI tarafından neredeyse hiç cite edilmez

### B2. Başlık Hiyerarşisi (yapısal hijyen — "tek H1" YETMEZ)
Döküm komutu (örneklemdeki her sayfa için):
```bash
curl -s https://SITE/SAYFA | grep -oE '<h[1-6][^>]*>[^<]*' | head -40
```
Dört ayrı kontrol:
1. [ ] **Tek H1**: sayfada tam olarak 1 adet `<h1>` (0 = 🔴, 2+ = 🔴; Elementor şablonlu sayfalarda tema `entry-title` + widget heading çakışması tipik neden)
2. [ ] **H1 belgedeki İLK başlık mı**: dökümde H1'den ÖNCE H2/H3 geliyorsa 🟡 (sidebar/header widget başlıkları ana içerikten önce basılıyor olabilir)
3. [ ] **Seviye atlaması yok**: H2→H4 veya H2→H6 sıçraması = 🟡 (tema yazar-kutusu/İçindekiler widget'ları tipik suçlu)
4. [ ] **Dekoratif başlık yok**: heading etiketi içinde salt sayı/rozet metni ("15+", "500+", "%97") = 🟡 — istatistik rozetleri `<p>`/`<span>` olmalı, heading outline'ı kirletmemeli
- Genel sınıflama: 4/4 temiz = 🟢; 1 ihlal = 🟡; H1 sorunu veya 2+ ihlal = 🔴. ~200-300 kelimede bir H2/H3 beklenir.

### C. Passage-Level Citability (AI answer engine'ler için)
Her H2/H3 bloğunu ayrı değerlendir:
- [ ] **Answer-first:** Her bölüm ilk 1-2 cümlede doğrudan cevap veriyor mu? "X, ...dır" / "X şu anlama gelir" tanım kalıpları (tanım kalıbı citation oranını ~2,1x artırır — Georgia Tech 2024)
- [ ] **Optimal pasaj uzunluğu:** extract edilebilir bloklar **134-167 kelime** civarında mı (Bortolato 2025); ilk 40-60 kelime tek başına cevap olarak durabiliyor mu (AI Overviews tercihi)
- [ ] **Self-containment:** Pasaj özneyi açıkça adlandırıyor mu ("bu", "o" ile önceki bölüme bağımlı değil); "Ama", "Ancak" ile başlamıyor mu; tek başına okununca anlamlı mı? Hedef: blokların %80+'ı bağımsız
- [ ] **İstatistik yoğunluğu:** 500 kelimede 3-5+ spesifik veri (yüzde, tutar, süre, adlandırılmış çalışma). "Birçok", "çoğu" gibi belirsiz niceleyiciler sayılmaz. Pasaja istatistik eklemek citation'ı ~%40, otorite alıntısı ~%115'e kadar artırır (Princeton/IIT Delhi 2024)
- [ ] **Soru formunda başlıklar:** "X nedir?", "X nasıl çalışır?" — AI sorgularıyla doğrudan eşleşir
- [ ] **Yapı:** 3+ öğeli karşılaştırmalar tablo; sıralı süreçler ordered list; özellikler unordered list; önemli terimlerin ilk kullanımı bold
- [ ] **FAQ bölümü:** uzun içerikte soru-cevap bloğu var mı; cevaplar tek cümlelik değil, öz-yeterli mi?
- [ ] **Özgünlük:** başka yerde bulunmayan veri/framework/analiz var mı ("X kişiyle anket yaptık", özgün grafik)? Tamamen türetilmiş içerik AI için gereksiz kaynak demektir

### D. AI-İçerik Kalite Sinyalleri (düşük kaliteli AI üretimi tespiti)
AI içerik cezalandırılmaz; E-E-A-T'siz düşük eforlu AI içerik cezalandırılır. Şu kırmızı bayrakları ara:
- [ ] Jenerik kalıplar: "günümüzün hızlı dünyasında", "belirtmek önemli ki", "in today's digital landscape", "delve into"
- [ ] Spesifiklik yokluğu: isim, tarih, sayı içermeyen, her siteye uyabilecek cümleler
- [ ] Mükemmel yapı + boş içerik: düzgün başlıklar ama her bölüm çok az şey söylüyor
- [ ] Hedging aşırılığı: sürekli "olabilir", "duruma göre" — hangi durum, hiç belirtilmiyor
- [ ] Yazar sesi yok: hiç görüş, tercih, mesleki yargı ifade edilmiyor
- [ ] Aynı tezin bölümler arası tekrarı; silinse bilgi kaybettirmeyen dolgu paragraflar
- [ ] **Site reputation abuse taraması (araştırma 2026-08):** üçüncü tarafça üretilmiş/sponsorlu konuk içerik ana site otoritesinden faydalanıyor mu? Misafir yazı + agresif harici link kombinasyonunu işaretle. (Bağlam: 2025-26 spam güncellemeleri YENİ politika kategorisi eklemedi — üçlü hâlâ expired domain / scaled content / site reputation abuse, Mar 2024 — ama uygulama sıkılaştı.)
Sonuç 4 kademede raporla: Muhtemelen İnsan / İnsan-editli AI / Hafif editli AI / Editsiz AI. Kesin hüküm verme — sinyalleri listele, olasılık belirt.

### E. Tazelik
- [ ] ≤3 ay güncel: mükemmel; ≤12 ay: kabul edilebilir; 12-24 ay: gözden geçir; 24+ ay veya tarihsiz: kritik (AI platformları depriorize eder)
- [ ] Evergreen istisnası: zamana bağlı iddia içermeyen temel kavram içeriği yaşlansa da geçerli — ama "en yeni", "şu anda", "2024'te" gibi ifadeler varsa evergreen sayılmaz
- [ ] YMYL/sağlık konularında tazelik ağırlığını artır

## Skorlama (0-100)

| Bileşen | Ağırlık | Ne ölçer |
|---|---|---|
| Experience | 10 | Birinci elden sinyaller, orijinal veri, vaka |
| Expertise | 10 | Yazar kimliği, derinlik, author page |
| Authoritativeness | 8 | Dış doğrulama, topical kapsam, sameAs |
| Trust | 12 | İletişim, kaynak gösterimi, tarihler, politika sayfaları, reklam-linki hijyeni, gizli AI-yönlendirme metni taraması, meslek-odası entity-doğrulaması (YMYL'de en ağır) |
| Citability: answer-first + tanım kalıpları | 10 | Bölüm açılışları doğrudan cevap mı |
| Citability: self-containment | 8 | Blokların bağımsız anlaşılırlığı |
| Citability: yapısal (tablo/liste/soru başlığı) | 7 | AI parse edilebilirlik |
| Citability: istatistik yoğunluğu + özgün veri | 5 | Spesifik, kaynaklı veri noktaları |
| Derinlik + okunabilirlik | 9 | Kelime tabanı, paragraf/cümle yapısı, iç link |
| Başlık hiyerarşisi (B2) | 3 | Tek H1 + ilk-başlık + seviye + dekoratif kullanım (4 alt kontrol) |
| AI-içerik kalitesi | 8 | Kırmızı bayrak yokluğu, yazar sesi |
| Topical authority | 5 | Cluster yapısı, kapsam genişliği |
| Tazelik | 5 | Tarihler, güncelleme sinyalleri |

Topical authority modifier: 20+ sayfalık güçlü cluster +5 bonus; <5 sayfa izole içerik -5 ceza (100'de kapla).

**Yorumlama:** 85-100 istisnai (güçlü citation adayı) · 70-84 iyi · 55-69 ortalama (E-E-A-T boşlukları var) · 40-54 zayıf · <40 baştan kurgu gerekli.

## İyi Neye Benzer (referans)
- Her bölüm şöyle açılır: "[Ana kavram], [tanım]. [Spesifik veri içeren destek cümlesi]." — 134-167 kelimelik, özneyi adlandıran, en az 1 istatistik içeren blok.
- Yazar: isimli byline → credentials'lı author page → Person schema → sameAs ile LinkedIn. Sayfada görünür datePublished + dateModified.
- İddia → inline atıf: "2025 X raporuna göre %73..." (adlandırılmış kaynak + link). Asla "uzmanlar der ki".
- Deneyim: "20 hastada denedim, 6 haftada şu sonucu aldım" + kendi ekran görüntüsü. Jenerik özet değil.
- Yapı: soru formunda H2'ler, karşılaştırmalar tabloda, süreçler numaralı listede, sonda FAQ bloğu, pillar↔cluster iç linkleri; H1 ilk başlık, seviye atlamasız outline.

## Kanıt Kuralı
Her bulgu için: **URL + gözlemlenen metin/öğe (kısa alıntı veya sayım) + hangi kritere aykırı/uygun**. "Yazar bilgisi zayıf" yazma; "SITE/blog/x sayfasında byline yok, /author/ dizini 404" yaz. Sayısal iddialar (kelime sayısı, istatistik yoğunluğu, iç link sayısı) fetch edilen içerikten gerçekten sayılmış olmalı — tahmin etme. Heading bulgularında dökümün ilgili satırlarını birebir yapıştır. Fetch edilemeyen sayfayı (403/paywall/JS-render) tahminle skorlama; sınırlamayı raporda belirt ve o kriteri N/A bırak. E-E-A-T bir kalite çerçevesidir, doğrudan ranking faktörü değildir — gözlemlenebilir sinyale puan ver, Google'ın iç değerlendirmesi hakkında varsayıma değil.

## Tuzaklar
- **Kelime sayısı ≠ kalite.** Tablolar taban (floor), hedef değil; Google kelime sayısının ranking faktörü olmadığını doğruladı. Sorguyu tam cevaplayan 500 kelimelik sayfa, cevaplamayan 2.000 kelimelik sayfayı geçer. 3.000+ kelime kötü yapılandırılmışsa "bloat" olarak da işaretlenebilir.
- **Flesch Reading Ease İngilizce için kalibredir; Türkçe (eklemeli dil, uzun kelimeler) için formül güvenilmez.** Türkçe sayfalarda Flesch raporlama; Ateşman'ı yalnız "yaklaşık" notuyla kullan, esas olarak cümle uzunluğu (15-20 kelime), paragraf uzunluğu ve jargon tanımı gibi dil-bağımsız proxy'lere dayan. Readability zaten doğrudan ranking faktörü değil (Mueller onayı, Yoast v19.3'te depriorize etti) — citability proxy'si olarak değerlendir.
- **AI-içerik tespiti kesin değildir.** "Bu AI yazmış" deme; sinyal listele. AI üretimi kendi başına sorun değil — QRG kriteri değer katıp katmadığıdır.
- **Keyword density'yi optimize etme.** Doğal kullanım (title, H1, ilk 100 kelime) yeter; stuffing hem SEO hem citability'ye zarar.
- **Tek sayfadan topical authority hükmü verme** — tam değerlendirme site taraması gerektirir; tek sayfa analizinde bunu sınırlılık olarak not et.
- **Tarih varlığı ≠ tazelik.** dateModified'ı içerik değişmeden güncellemek güven sinyalini zedeler; görünür tarih ile schema tarihi tutarlı olmalı.
- **Citability rakamları (134-167 kelime, %40, 2,1x) araştırma bulgusudur, garanti değil** — yön gösterici olarak kullan, mekanik hedefe çevirme.
- **SVG `<title>` parser artefaktı**: heading/başlık dökümünde SVG içindeki `<title>` etiketleri sayfa başlığı sanılabilir — döküm komutunun çıktısını yorumlarken inline SVG bloklarını ayıkla (bilinen yanlış-alarm kaynağı).
- **"Temiz örneklem" yanılgısı**: dar örneklemle verilen 🟢, örneklem dışı şablonlardaki ihlalleri (çift H1, eksik description) maskeler — Zorunlu Örneklem Çeşitliliği kuralı atlanamaz.
