# Drift / Delta Eşikleri (anlık görüntüler arası kıyas)

> İlk kalibrasyon 2026-08-04 (tek denetimlik veriyle — GEÇİCİ). 2-3 denetim birikince
> gözden geçir; değişiklikler tarihli not düşülerek yapılır.

| Sinyal | 🟡 eşiği | 🔴 eşiği | Not |
|---|---|---|---|
| Modül skoru değişimi | −5 puan | −10 puan | N/A→skor geçişleri delta sayılmaz |
| Bileşik skor | −3 | −7 | |
| GSC gösterim (28g) | −%30 | −%50 | mevsimsellik notu düşülür |
| GSC tıklama (28g) | −%30 | −%50 | gösterim sabitken tıklama düşüşü = ayrıca CTR incelemesi |
| AI-gösterim oranı (Gen-AI raporu) | −%30 göreli | — | impression-only sınırı unutulmasın |
| TTFB p50 (aynı yöntemle) | 1.5x | 2x | soğuk/sıcak cache ayrımı yazılmalı |
| LCP (lab medyan) | +%20 | +%50 veya >4s'ye geçiş | 2+ koşu medyanı |
| Crawler HTTP testi | — | 200→403/robots-block geçişi ANINDA 🔴 | tek bot bile olsa |
| İndeksteki sayfa sayısı | −%10 | −%25 | GSC "bayat rapor" tuzağı: URL denetimiyle teyit |
| Sitemap son okuma | >45 gün | >90 gün | eski 🔴 eşiği (9 ay) çok gevşekti, sıkılaştırıldı |

Kurallar:
- Delta bulgusu da kanıt ister: iki anlık görüntünün dosya yolu + değerleri yan yana.
- REGRESYON bloğu (rapor tepesi): yalnız 🔴 delta'lar + site profilindeki Çözüm kaydında "çözüldü→bozuldu" vakaları.
- Eşik altı değişimler rapora "izlemede" tablosu olarak girer, bulgu sayılmaz.
