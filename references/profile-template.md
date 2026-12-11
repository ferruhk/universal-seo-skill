# profile.md şablonu (her site için `<çıktı kökü>/<site>/profile.md`)

Etiketler: `[K]` kullanıcı cevabı · `[R]` recon (kanıt yolu) · `[V]` varsayım (doğrulanmalı).
Profil, denetim modüllerinin "site profili" girdisidir: Stack / Bilinen durum / Çözüm kaydı /
Tuzaklar / Yanlış alarm geçmişi / Bilinçli kapatılan konular bölümlerini modüller okur ve
doğrulama (verify.md) bunlara karşı süzgeç yapar.

```markdown
# <site> — site profili
- **Oluşturma/son güncelleme:** YYYY-MM-DD / YYYY-MM-DD
- **Çalışma alanı (kullanıcı sözü):** "<aynen>"
- **Rapor dili:** <tr|en|…> · **Site dili(leri):** <…>

## İş
- **Ne yapıyor:** <1-2 cümle> [K/R]
- **İş modeli:** <hizmet | e-ticaret | SaaS | yayıncı | …> · **Tür:** <storefront | SAB | online | hibrit>
- **Birincil hedef / KPI:** <arama | form | satış | …> [K]
- **Müşteri:** <B2C | B2B | ikisi> — öncelik: <…> [K]
- **Coğrafya:** <şehirler/bölgeler> [K]
- **Öncelikli hizmetler (kâr/talep sırası):** 1. … 2. … 3. … [K]
- **Farklılaştırıcı:** <…> [K]
- **Kısıtlar:** <CMS erişimi, bütçe, yasal/marka yasakları, ton> [K]
- **Zaman ufku / sezonsallık:** <…> [K]

## Sektör paketi
- **Birincil:** `sectors/<ad>.md` (güven: yüksek|orta|düşük) · **İkincil:** <ad|yok>
- **Paket dışı eklenen kontroller:** <…>
- **YMYL/uyum bayrakları:** <yok | sağlık | hukuk | finans | yapı-yönetmeliği | …>

## Denetim profili
- **Koşacak modüller + ağırlıklar:** <paketten + özelleştirme>
- **Veri katmanları:** Katman 0 [+1a|1b|2] (neden/neden değil)

## Hedef sorgu kümeleri
| Küme | Öncelik | Niyet | Örnek sorgular | Hedef sayfa | Durum (var/yok/zayıf) | Kaynak |
|---|---|---|---|---|---|---|

## Rakipler
| Rakip | Tür (doğrudan/agregatör) | Güçlü yanı | Zayıf yanı / boşluk |
|---|---|---|---|

## Stack
- (CMS, tema/sayfa oluşturucu, eklentiler, hosting, CDN/cache, DNS — kanıt yolu ile)

## Bilinen durum
- (ilk denetim baseline'ı; tarihli)

## Çözüm kaydı
- (uygulanan düzeltmeler, tarihli — regresyon kontrolünde kullanılır)

## Tuzaklar
- (bu sitede denetim yaparken dikkat: cache katmanları, JS-render, eklenti kaynaklı çıktılar…)

## Yanlış alarm geçmişi (TEKRAR ÜRETME)
- (elenen bulgular + neden)

## Bilinçli kapatılan konular (yeniden açma — kullanıcı kararları)
- (tarihli, kullanıcı sözüyle)

## Varsayımlar ve doğrulanacaklar
| # | Varsayım | Nasıl doğrulanır | Durum |
|---|---|---|---|
```
