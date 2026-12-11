# Backlink Profili Referansı

## Amaç
SITE'nin backlink profilini mevcut veri kaynaklarının el verdiği en yüksek katmanda analiz etmek: referring domain sayısı, anchor dağılımı, toksik link sinyalleri — ve hangi katmanın çalıştığını her zaman açıkça raporlamak.

## Katmanlı Kaynaklar (tercih sırası + güven ağırlığı)

| Katman | Kaynak | Erişim | Güven | Veri |
|--------|--------|--------|-------|------|
| 1 | DataForSEO MCP | Ücretli, sadece MCP bağlıysa (`backlinks_summary` tool var mı bak) | 1.00 | Tam profil, spam score, link velocity, yeni/kayıp linkler |
| 2 | Moz API | Ücretsiz kayıt (2.500 satır/ay, 1 istek/10s) | 0.85 | DA/PA, Spam Score (1-17%, >11% yüksek risk), anchors, referring domains |
| 3 | Bing Webmaster | Ücretsiz kayıt, yalnızca doğrulanmış siteler | 0.70 | Inbound links + anchor, benzersiz özellik: rakip karşılaştırma |
| 4 | Common Crawl | Her zaman ücretsiz, auth yok | 0.50 | Domain seviyesi: in-degree (referring domain sayısı), PageRank, harmonic centrality. `s3://commoncrawl/projects/hyperlinkgraph/` üç aylık graph dump'ları; CDX/Index API ile domain sorgusu |
| 5 | Doğrulama crawler'ı | Her zaman (curl ile bilinen linkleri kontrol) | 0.95 | Binary: link duruyor mu, anchor, rel attribute |

Analize başlamadan önce hangi kaynakların mevcut olduğunu tespit et ve kullanıcıya bildir.

## Kontrol Listesi

1. **Profil özeti**: toplam referring domain (>100 iyi, 20-100 uyarı, <20 kritik), follow oranı (>%60 iyi, <%40 kritik), domain çeşitliliği (tek domain >%25 = kritik).
2. **Anchor dağılımı** (sağlıklı aralıklar): Branded %30-50, URL/naked %15-25, Generic %10-20, Exact match %3-10, Partial %5-15. **Exact match >%15 = Penguin risk sinyali, hemen işaretle.**
3. **Referring domain kalitesi**: TLD dağılımı (.edu/.gov/.org yüksek; aşırı .xyz/.info düşük), ülke dağılımı (hedef pazarla uyumsuz %80+ = PBN sinyali), authority katmanlarına dağılım.
4. **Toksik link sinyalleri** (yüksek risk — hemen işaretle): PBN domainleri, tek domainden %100 exact-match anchor, deindexed/cezalı domainlerden linkler, toplu directory (50+), link farm (sayfa başı 10K+ outbound), site geneli footer/sidebar paralı link kalıpları. Orta risk (manuel incele): alakasız nişler, reciprocal kalıplar, thin content (<100 kelime) sayfalar, tek domainden >50 link.
5. **Disavow kararı**: yalnızca manuel ceza, açık negative SEO veya toksik oran >%10 durumunda öner. Nofollow ve önemsiz az sayıda spam linki (<%2) disavow ETME — Google zaten yok sayar.
6. **Rakip gap** (kaynak varsa): rakibe link verip SITE'ye vermeyen domainler = fırsat listesi. Bing `compare` bunun tek ücretsiz yolu.
7. **Yeni/kayıp linkler**: yalnızca DataForSEO. Yoksa açıkça yaz: "Link velocity takibi ücretsiz kaynaklarla yapılamaz; anlık görüntü sunulmuştur."

## Skorlama (0-100, güven ağırlıklı)

| Faktör | Ağırlık | Kaynaklar (tercih sırası) |
|--------|---------|---------------------------|
| Referring domain sayısı | 20 | DataForSEO > Moz > CC |
| Domain kalite dağılımı | 20 | DataForSEO > Moz DA |
| Anchor doğallığı | 15 | DataForSEO > Moz > Bing |
| Toksik link oranı | 20 | DataForSEO > Moz Spam Score |
| Link velocity | 10 | Yalnızca DataForSEO |
| Follow/nofollow oranı | 5 | DataForSEO > Bing |
| Coğrafi uygunluk | 10 | DataForSEO > Bing |

- Formül: `Σ(skor × güven × ağırlık) / Σ(güven × ağırlık)`; eksik faktör ağırlıkları orantılı yeniden dağıtılır.
- **Yeterlilik kapısı**: 7 faktörden en az 4'ünde veri yoksa sayısal skor VERME — "INSUFFICIENT DATA (X/7 faktör)" yaz. Az veriyle düşük skor göstermek yanıltıcıdır.
- Yalnızca Common Crawl varsa skor tavanı **70/100** + "domain seviyesi metriklerle sınırlı" notu.

## Kanıt Kuralı
- Rapordaki HER metriğin yanında kaynak + güven etiketi: örn. `Moz (0.85)`, `CC (0.50)`.
- "Link kaldırılmış" demeden önce sayfanın JS-render olup olmadığını kontrol et — JS sayfaları `unverifiable_js` olarak işaretle, asla "kayıp link" olarak raporlama.
- "Bulunamadı" sonuçlarında ayrım yap: taranmadı / eşik altı / hata.
- Kaynağı olmayan hiçbir iddia rapora girmez; çıkarımı gerçek gibi sunma.

## Tuzaklar
- **Kademeli düşüş raporu zorunlu**: hangi katman(lar)ın çalıştığını ve neyin ölçüleMEdiğini her raporda açıkça söyle — sessizce alt katmana düşme.
- Common Crawl domain seviyesidir: hangi SAYFAnın link verdiğini bilemezsin; sayfa iddiası üretme.
- Moz rate limit 1 istek/10s — betiklerde bekleme koy; 429'da üstel geri çekilme.
- Küçük/yeni sitelerde <10 backlink normaldir; "felaket" diliyle sunma.
- Referring domain sayısı ham backlink sayısından önemlidir; toplam link sayısıyla şişirilmiş özet verme.
- DataForSEO bağlı değilken "yeni/kayıp link" veya velocity yorumu yapma.
