# Templates — Standart Çıktı Sözleşmesi

Tüm modül raporları, nihai rapor ve dashboard bu dosyadaki formatlara uyar.
Amaç: koşudan koşuya parse edilebilir, kıyaslanabilir çıktı — serbest biçim yasak.

## §1 Modül raporu şablonu

```markdown
# <site> — <modül> denetimi
- **Tarih:** <YYYY-MM-DD>
- **Veri katmanı:** Katman 0 [+1] [+2] (neyin kullanılamadığını açıkça yaz)
- **Örneklem:** <denetlenen URL listesi>

## Skor
SKOR: <modül>=<0-100 | N/A>
(kısa gerekçe: rubrik satırları + puan dağılımı)

## Bulgular
### [🔴|🟡|🟢] <kısa başlık>
- **Modül/Kategori:** <modül> / <kategori>
- **Kanıt:** `<komut>` → <ham çıktı özeti>
- **Etki:** <neden önemli, 1-2 cümle>
- **Öneri:** <ne yapılmalı — uygulama ayrı oturumun işi>
- **Profil notu:** <site profilinde ilgili kayıt/yanlış-alarm kaydı varsa>

## Kontrol edildi — temiz
- <bakılan ve sorunsuz çıkan kontroller; komut referanslı kısa liste>

## N/A / kontrol edilemedi
- <veri yokluğu / erişim engeli nedeniyle atlanan kontroller + neden>
```

Kural: bulgu şablonu SKILL.md'deki bulgu şablonuyla birebir aynıdır. "Temiz" ve "N/A"
listeleri zorunludur — neyin bakıldığını kanıtlamayan rapor eksiktir.

## §2 Doğrulama karar tablosu (verify.md ile uyumlu)

Faz 2 çıktısı; her 🔴/🟡 bulgu için bir satır:

| Bulgu | Modül | Karar | Gerekçe (1 cümle) |
|---|---|---|---|
| <başlık> | <modül> | CONFIRMED / PLAUSIBLE / FALSE-ALARM / REGRESYON | <yeniden-test sonucu / profil eşleşmesi> |

Sonda özet satırı: `CONFIRMED n · PLAUSIBLE n · FALSE-ALARM n · REGRESYON n`.
Yalnız CONFIRMED (ve REGRESYON) skoru etkiler; FALSE-ALARM raporda "elendi" listesinde
şeffafça görünür (bkz. `references/verify.md`).

## §3 Nihai rapor iskeleti (full mod)

Sıra sabittir:
1. **Başlık bloğu:** site, mod, tarih, veri katmanı tespiti, kullanılan profil
2. **Bileşik skor + delta tablosu:** her modül için `SKOR: <modül>=<sayı>` satırı
   (parse edilebilir sabit format — dashboard bu satırları okur), bileşik skor
   `SKOR: bilesik=<sayı>`, önceki denetimle delta sütunu
3. **REGRESYON bloğu** (varsa — rapor tepesine yakın; drift.md eşiklerine göre)
4. **Modül bölümleri:** §1 formatındaki bulgular (yalnız CONFIRMED + REGRESYON)
5. **PLAUSIBLE bölümü:** doğrulanamayan bulgular — skor dışı, aksiyonsuz
6. **İzlemede tablosu:** drift eşik-altı değişimler (bulgu değil, takip)
7. **Temiz-ek:** modüllerin "kontrol edildi — temiz" listelerinin birleşimi
8. **Ek — SEO-dışı/düşük-değerli kontroller:** referans dosyalarında `⚪ SEO-DIŞI` /
   `⚪ DÜŞÜK SEO-DEĞERİ` etiketli maddelerin bulguları — 🔴/🟡/🟢 ana bulgu listesiyle
   ASLA karıştırılmaz, rapor en altında ayrı başlık altında toplanır (bkz. SKILL.md
   "⚪ işareti" notu). Bu bölümdeki bulgular skoru etkilemez, öncelik listesine girmez.

## §4 Dashboard veri sözleşmesi

- Tek dosyalık, tamamen self-contained HTML (`<çıktı kökü>/<site>/dashboard.html`);
  HARİCİ kaynak yok (CDN script/font/görsel yasak — inline/data-URI).
- Açık/koyu tema: `prefers-color-scheme` ile ikisi de düzgün render olmalı.
- Skor zaman serisinin TEK kaynağı: `<site>/history.json` (bkz. §6). Raporlardaki
  `SKOR: <modül>=<sayı>` satırları ZORUNLU kalır — history.json'a append edilen veriler
  bu satırlardan üretilir; bu satırlar olmadan yazılmış rapor sözleşme ihlalidir.
- İçerik: skor kartları (son koşu), TREND bölümü (bileşik + modül skorları koşular
  arası — history.json'dan; rubrik geçişleri kesikli çizgi + dipnotla işaretlenir),
  TODO panosu (`<site>/todo.json`'dan: open listesi önem+yaş ile, bu koşuda resolved
  olanlar, kümülatif open/resolved/wontfix sayaçları + çözüm oranı %), açık 🔴/🟡
  listesi, regresyon geçmişi. Her full koşuda üzerine yazılır. Veri HTML içine
  gömülebilir (dosya statiktir) ama üretim kaynağının JSON'lar olduğu dosya içinde
  yorum satırıyla belirtilmelidir.

## §4b Tasarım Standardı (dataviz-tabanlı, 2026-08-05)

Dashboard'ların görsel dili artık serbest değil — `dataviz` skill'inin (renk formülü,
mark spesifikasyonları, stat-tile/kart kontratı) uyarlanmış **sabit token seti**.
Kaynak: dashboard.html üretimi sırasında `dataviz` skill'i okunup uygulandı
(2026-08-06). **Kural: bundan sonra üretilen HER dashboard — hangi site için olursa olsun —
bu token setiyle üretilir; token'lar site markasına
göre yeniden renklendirilebilir ama yapı (rol adları, kontrat, kontrol listesi) aynen
korunur.**

### Yüzey hiyerarşisi (KRİTİK: koyu tema saf siyah DEĞİL)

Kullanıcı geri bildirimi "koyu zemin güzel değil" idi — kök neden saf siyah (#000)
zemindi. Çözüm: sayfa düzlemi ve kart yüzeyi arasında net, ölçülü bir hiyerarşi;
ikisi de saf siyah/beyaz değil.

| Rol | Açık | Koyu | Not |
|---|---|---|---|
| `--page` (sayfa arka planı) | `#f9f9f7` | `#0d0d0d` | kartın *arkasındaki* düzlem |
| `--surface` (kart/grafik yüzeyi) | `#fcfcfb` | `#1a1a19` | tüm `.card`/`.mod`/svg zemini |
| `--surface-2` (ikincil yüzey — chip/rozet zemini) | `#f3f2ef` | `#212120` | |
| `--border` (kıl payı çerçeve) | `rgba(11,11,11,.10)` | `rgba(255,255,255,.10)` | |
| `--gridline` (grafik gridi) | `#e1e0d9` | `#2c2c2a` | tek adım yüzeyden farklı, resesif |
| `--axis` (taban çizgisi) | `#c3c2b7` | `#383835` | |

### Metin ink'i

| Rol | Açık | Koyu |
|---|---|---|
| `--text-primary` | `#0b0b0b` | `#ffffff` |
| `--text-secondary` | `#52514e` | `#c3c2b7` |
| `--text-muted` (eksen/etiket) | `#898781` | `#898781` |

### Durum paleti (sabit — asla temalanmaz; ikon+etiketle eşleşir, tek başına renge güvenilmez)

İşaret rengi (rozet noktası/üst kenarlık) HER İKİ temada aynı hex; metin için ayrı
"ink" varyantı var çünkü işaret rengi açık zeminde düşük kontrastlı olabilir
(ör. warning 1.79:1) — WCAG metin eşiği (4.5:1) `--ink-*` ile sağlanır:

| Rol | İşaret (sabit) | Açık ink (metin) | Koyu ink (metin) |
|---|---|---|---|
| good | `#0ca30c` | `#006300` | `#0ca30c` |
| warning | `#fab219` | `#8a5a00` | `#e6b84c` |
| critical | `#d03b3b` | `#b3261e` | `#f28b82` |

Rozet kuralı: her durum rozeti ikon + kelime taşır (✓ İyi / ⚠ Dikkat / ⛔ Kritik) —
asla salt renk. Modül kartlarında büyük skor sayısı DAİMA `--text-primary`'de yazılır
(durum rengiyle boyanmaz); durum yalnız üst kenarlık + rozette taşınır (dataviz
"text never wears the data color" kuralı).

### Kategorik seri kimliği (trend grafiği — 8 sabit slot, sabit sıra)

dataviz'in doğrulanmış varsayılan paleti, `node scripts/validate_palette.js` ile
hem açık hem koyu modda tüm zorunlu kontrolleri (lightness/chroma/CVD ΔE≥8 komşu/
normal-görüş tabanı≥15) geçti. Açık modda aqua/yellow/magenta 3:1 kontrast eşiğinin
altında kalıyor (WARN) → bu üç slot kullanılırken görünür doğrudan etiket veya tablo
görünümü ZORUNLU (dashboard'da: her seri değeri legend'de `<b>` metin-tokeniyle
yazılır + `<details>` tablo eşdeğeri var).

| Slot | Açık | Koyu |
|---|---|---|
| 1 | `#2a78d6` | `#3987e5` |
| 2 | `#eb6834` | `#d95926` |
| 3 | `#1baf7a` | `#199e70` |
| 4 | `#eda100` | `#c98500` |
| 5 | `#e87ba4` | `#d55181` |
| 6 | `#008300` | `#008300` |
| 7 | `#4a3aa7` | `#9085e9` |
| 8 | `#e34948` | `#e66767` |

Slot ataması modül ağırlık sırasına göre yapılır (technical→1, geo→2, performance→3,
schema→4, content→5, podcast→6, images→7, backlinks→8) — böylece hero ağırlık
etiketleri, modül kart ızgarası ve trend legend aynı sırayı paylaşır. Bileşik skor
kategorik slot almaz; `--text-primary` renginde dolgusuz halka (annotation) olarak
çizilir. Yeni/baseline seri (ör. backlinks ilk koşu) kare işaretle (şekil farkı =
ek kimlik kanalı) ayırt edilir.

### Vurgu/bilgi rengi (kategorik değil — UI çağrıları için)

`--accent` = kategorik slot 1 (açık `#2a78d6` / koyu `#3987e5`), `--accent-bg` açık
`#e8f0fb` / koyu `#17233a`. Yalnız bilgi kutuları (rubrik notu, trend dipnotu) ve
linkler için; asla veri serisi kimliği olarak kullanılmaz.

### Tipografi ölçeği

Sistem sans stack: `system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue",
Arial, sans-serif` — harici font YASAK. Ölçek: `.68rem`(mikro rozet)/`.72–.74rem`
(küçük not/etiket)/`.78–.82rem`(gövde küçük)/`.86–.9rem`(gövde/alt başlık)/`1.02rem`
(h2)/`1.4rem`(h1)/`1.9rem`(modül kartı skor değeri)/`3.4rem`→`2.7rem` mobilde (hero
figür, tek — bileşik skor). Büyük tekil sayılar (hero, kart skoru) **orantılı rakam**
(`font-variant-numeric: proportional-nums`); yalnız tablo satırları/eksen etiketleri
`tabular-nums` alır.

### Kart / stat-tile kontratı

Her modül kartı: `label`(modül adı, küçük harf) + `value`(büyük, primary ink,
orantılı rakam) + `delta`(işaretli ok — ▲/▼/—, renk `--ink-good`/`--ink-critical`/
`--text-muted`) + `badge`(ikon+kelime durum rozeti) + `note`(secondary ink, küçük).
Üst kenarlık 3px, durum rengiyle boyalı (dekoratif ikinci kanal — rozetle birlikte,
tek başına değil). Kart yüzeyi `--surface`, çerçeve `--border`, gölge
`0 1px 3px rgba(20,20,15,.06)` açık / `rgba(0,0,0,.35)` koyu.

### Grafik/mark spesifikasyonu

Çizgi 2px yuvarlak uç; nokta işaretçi r=4 (8px) + 2px `--surface` renkli halka
(çakışmada okunabilirlik); gridline 1px düz `--gridline` (asla kesikli — kesikli
çizgi yalnız "eşik/olay" anotasyonu için ayrılmıştır, ör. rubrik geçişi dikey
çizgisi); legend ≥2 seri için DAİMA var, seri rengi yalnız işaretçi/switch'te, metin
DAİMA text-token'da. Her grafiğin `<details><summary>Tabloyu göster</summary>`
ile erişilebilir tablo eşdeğeri olur.

### Kontrol listesi (yeni dashboard üretiminde doğrulanır)

1. `grep -noE 'https?://[^"'"'"']+' dashboard.html` → yalnız `xmlns` gibi SVG ad alanı
   URL'leri dönmeli, CDN/font/script YOK.
2. Etiket dengesi (aç/kapa eşleşmeli — void elementler hariç).
3. Boyut ~60KB altı.
4. Açık VE koyu modda: yüzey hiyerarşisi (page ≠ surface, ikisi de saf siyah/beyaz
   değil), durum rengi metinde değil rozette, kategorik palet `validate_palette.js`
   ile PASS.

## §5 Dosya adlandırma

- Rapor: `<çıktı kökü>/<site>/<YYYY-MM-DD>-<mod>.md` (ör. `example.com/2026-08-04-full.md`)
- Aynı gün ikinci koşu: `-2` soneki (`2026-08-04-full-2.md`)
- Dashboard: `<çıktı kökü>/<site>/dashboard.html`
- Çıktı kökü: çalışılan projede `SEO/` klasörü varsa `<proje>/SEO/audits/universal-seo/`;
  yoksa `~/universal-seo-workspace/` (bkz. SKILL.md Çıktı sözleşmesi).
- Geçiş notu: Eski sürümlerde üretilmiş raporlar çıktı kökünde (site klasörü dışında) durabilir — geçmiş kıyas ve
  dashboard parse'ı iki konuma da bakar.

## §6 Kalıcı Veri Sözleşmesi (site başına hafıza)

Skill bir site için ürettiği veriyi UNUTMAZ. Her sitenin `<çıktı kökü>/<site>/`
klasöründe iki kalıcı JSON dosyası yaşar — her koşu bunları günceller, hiçbir koşu
geçmiş kayıtları silmez.

### 6a. `<site>/history.json` — koşu geçmişi (APPEND-ONLY)

```json
{
  "site": "...",
  "runs": [
    {
      "date": "YYYY-MM-DD",
      "mode": "full|quick",
      "rubric_version": "YYYY-MM-DD.N",
      "composite": 0,
      "scores": { "technical": 0, "geo": 0, "...": 0 },
      "counts": { "red": 0, "yellow": 0 },
      "tiers": "0+1"
    }
  ]
}
```

- Her koşu `runs` dizisine BİR kayıt APPEND eder — mevcut kayıtlar asla silinmez,
  asla yeniden yazılmaz. Skoru olmayan/koşmayan modül `null`, skorsuz veri modülü
  (gsc) `null`.
- **rubric_version kuralı:** referans kontrol listeleri (rubrikler) anlamlı biçimde
  değişince `N` artırılır (ör. `2026-08-04.1` → `2026-08-04.2`). Farklı rubrik
  sürümlerinin skorları DOĞRUDAN KIYASLANMAZ; trend grafiklerinde rubrik geçişleri
  kesikli çizgi + dipnotla işaretlenir. Delta/regresyon hükmü verirken rubrik
  geçişi ayrıştırılmadan "düşüş" ilan edilmez.

### 6b. `<site>/todo.json` — kümülatif yapılacaklar defteri

```json
{
  "items": [
    {
      "id": "<modül>-<kısa-slug>",
      "title": "...",
      "module": "...",
      "severity": "red|yellow",
      "status": "open|resolved|wontfix|known-state",
      "first_seen": "YYYY-MM-DD",
      "last_confirmed": "YYYY-MM-DD",
      "resolved_date": null,
      "note": "..."
    }
  ]
}
```

- **ID tarihsizdir ve KALICIDIR** (`geo-cloudflare-robots-ai-blokaji` gibi) — aynı
  sorun her koşuda aynı ID ile izlenir; koşudan koşuya kimlik kaybı yasak.
- Statüler: `open` (aksiyon bekliyor) · `resolved` (çözüldüğü doğrulandı, tarihli) ·
  `wontfix` (kullanıcı kararıyla bilinçli kapatıldı) · `known-state` (bilinen,
  planı olan, yeni aksiyon üretmeyen durum — ör. transkript bekleyen thin content).

### 6c. Mutabakat kuralları (her koşuda Faz 3 uygular)

1. **Yeni CONFIRMED bulgu** → yeni item (`first_seen` = koşu tarihi). ID mevcut bir
   item ile çakışıyorsa yeni item AÇILMAZ — mevcut item'ın `last_confirmed` alanı
   güncellenir.
2. **Önceki `open` item bu koşuda yeniden bulunmadıysa** VE doğrulama ajanı (Faz 2)
   çözüldüğünü bağımsız teyit ettiyse → `resolved` + `resolved_date`. Teyit YOKSA
   `open` kalır, note alanına "bu koşuda gözlenmedi (teyitsiz)" düşülür — gözlem
   eksikliği çözüm kanıtı değildir (cache yanılsaması dersi).
3. **`wontfix` (kullanıcı kararı) ve `known-state` items korunur** — silinmez,
   yeniden açılmaz (kullanıcı açıkça fikir değiştirmedikçe) ve open sayacına girmez.
4. Sayaçlar (dashboard TODO panosu): open / resolved / wontfix / known-state +
   çözüm oranı `resolved ÷ (open + resolved)`.
