# Çok-ajanlı boru hattı (Faz 4 `full` denetim + Faz 5/6)

Orijinal farmosfer-seo parite testinde doğrulanan desenin site-agnostik hâli.
Her ajan skill'i GÖREMEZ → prompt'a gömülecekler: hedef site, `profile.md` yolu, ilgili modül
referans dosyasının TAM yolu (önce onu okusun), kanıt kuralı, salt-okunur kuralı, sektör
paketinin ilgili ek kontrol satırları, çıktı yolu (`<scratch>/audit/<modül>.md`) + 2 satır
özet dönüşü.

## Yürütme modu
Çağıran belirtmediyse: subagent dispatch imkanı varsa **paralel**, yoksa **sıralı**.

### Paralel (hız öncelikli; kullanıcı canlı bekliyorsa)
- **Faz 4-1:** profile'ın seçtiği TÜM modüller aynı mesajda ayrı ajanlarla. `gsc` modülü
  tarayıcı gerektirebilir → ana oturumda, eşzamanlı. Büyük örneklemde modül-içi bölme serbest.
- **Faz 4-2 Doğrulama ajanı:** `verify.md`; tüm 🔴/🟡 bulguları bağımsız yeniden test eder,
  profil süzgecinden geçirir, modüller arası çelişkiyi çözer. Yeni bulgu aramaz.
- **Faz 5 Çözüm ajanları (paralel, bağımsız çıktılar):** (a) sorgu/niyet haritası + sayfa mimarisi,
  (b) sayfa brief'leri + şema paketi, (c) yerel/GBP/GEO planı, (d) dönüşüm/güven + yol haritası.
  (d) diğerlerinin çıktısına bağlıdır → sona kalır.
- **Faz 6 Sentez (paralel):** (a) rapor ajanı (`templates.md` §3), (b) dashboard ajanı
  (`templates.md` §4, tek dosya HTML, self-contained). Faz 3 hafıza güncellemesi (history/todo)
  dashboard'dan ÖNCE biter.
- Bedel: her ajan paylaşılan bağlamı yeniden okur → token maliyeti sıralıdan yüksek. Kullanıcıya
  baştan söyle.

### Sıralı (token-tasarruflu; ajan yoksa veya kimse canlı beklemiyorsa)
Tek oturumda: profili bir kez oku → her modül için yalnız o modülün referansını oku-uygula →
bulguları biriktir → doğrula → çözümleri üret → rapor. Aynı fazlar, ayrı ajan yok.

## Faz sırası bağımlılığı
Keşif → Interview → Profil → (Denetim ∥) → Doğrulama → Çözüm → Sentez → Hafıza.
Fazlar arası sıra korunur; yalnız aynı faz içi paralelleştirilir.

## Geçmiş kıyası ve hafıza (Faz 3 görevi — Doğrulamadan sonra)
`drift.md` eşikleriyle modül bazında delta + REGRESYON tablosu; `history.json` APPEND;
`todo.json` mutabakat (templates.md §6c). İlk koşuda baseline: "ilk tarama".

## Rubrik sürümü
Referans kontrol listeleri anlamlı değişince `history.json`'daki `rubric_version`'ı artır
(güncel: `universal-seo-1.0`). Farklı sürümlerin skorları doğrudan kıyaslanmaz.
