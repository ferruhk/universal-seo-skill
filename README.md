# universal-seo

Herhangi bir website için: **adres + ana çalışma alanı → keşif → interview → iş profili →
sektör paketi → SEO/GEO denetimi → sektöre özel çözüm planı**. Salt-okunur; siteye değişiklik yapmaz.

`farmosfer-seo` skill'inin site-agnostik genelleştirmesidir (denetim modülleri aynı kontrol
listeleri; site-registry yerine her site için interview'dan üretilen `profile.md`; sektör bilgisi
`references/sectors/` paketlerinde).

## Kurulum
```bash
cp -R universal-seo ~/.claude/skills/universal-seo
```

## Kullanım
```
/universal-seo thefloorhub.ca "bathroom renovation flooring"
/universal-seo example.com "B2B muhasebe yazılımı" intake      # sadece keşif+interview+profil
/universal-seo example.com "…" draft                           # taslak/staging SEO incelemesi
/universal-seo example.com "…" solutions                       # sadece çözüm planı
```

## Yapı
- `SKILL.md` — akış ve kurallar
- `references/intake.md` — keşif ajanları, soru bankası, interview kuralları
- `references/sector-engine.md` — paket seçimi + yoksa araştırıp üretme
- `references/sectors/` — sektör paketleri (`_template.md` ile yenisi eklenir)
- `references/solutions.md` — çözüm çıktıları (sorgu haritası, mimari, brief, şema, yerel/GEO, yol haritası)
- `references/draft-review.md` — canlı olmayan taslakların SEO incelemesi
- `references/pipeline.md` — paralel/sıralı çok-ajanlı yürütme
- `references/*.md` (technical, schema, content, geo, performance, gsc, images, backlinks, local,
  podcast, keyword-strategy, research, verify, drift, utils, templates) — denetim modülleri
- `references/examples/` — çalışılmış örnek (thefloorhub.ca)

## Veri çıktısı
`~/universal-seo-workspace/<site>/` (veya projede `SEO/audits/universal-seo/<site>/`):
`profile.md`, `history.json`, `todo.json`, raporlar, `solutions/`, `dashboard.html`.
