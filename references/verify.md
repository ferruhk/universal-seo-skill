# Doğrulama Adımı (full modda Faz 2 — CONFIRMED/PLAUSIBLE ayrımı)

## Amaç
Modül ajanlarının bulgularını bağımsız yeniden test edip yanlış alarmları rapora girmeden
elemek. 2026-08-04 parite testinin dersi: disiplinli doğrulama = 0 yanlış alarm
(eski ekosistem aynı sitede 8-9 üretmişti).

## Doğrulama boru hattı (her 🔴/🟡 bulgu için sırayla)
1. **Kanıt var mı?** Bulguda komut + ham çıktı yoksa → doğrudan reddet (rapora giremez).
2. **Yeniden koş.** Bulgudaki komutu bağımsız tekrar çalıştır (cache-buster ile).
   Aynı sonuç çıkmıyorsa → PLAUSIBLE'a düşür, farkı not et.
3. **Profil süzgeci.** site profilinin (`<çıktı kökü>/<site>/profile.md`) "yanlış alarm geçmişi" + "bilinçli kapatılan
   konular" + "çözüm kaydı" bölümleriyle karşılaştır:
   - Yanlış alarm geçmişindeki kalıpla eşleşiyor → FALSE-ALARM, rapora girmez,
     ama doğrulama bölümünde "elendi: <neden>" satırıyla listelenir (şeffaflık).
   - Çözüm kaydında "çözüldü" görünüyorsa → bulgu REGRESYON'a çevrilir (🔴).
   - Bilinçli kapatılan konuysa → "kayıt amaçlı, aksiyon önerme" etiketi.
4. **Modüller arası çelişki.** Aynı gerçeklik iki modülde farklı anlatılmışsa
   (ör. hero görseli: images markup'ı, performance ölçümü) → sahiplik kuralına göre
   TEK bulguda birleştir (sahip modül raporlar, diğeri kanıt katkısı olur).
5. **Sınıflandır:**
   - **CONFIRMED** — kanıt sağlam + yeniden koşta tutarlı + site profilinde engel yok.
     Skoru etkiler, TASKS adayıdır.
   - **PLAUSIBLE** — kanıt kısmi/tekrarlanamadı/dış doğrulama gerekiyor.
     Raporda ayrı bölümde listelenir, SKORU ETKİLEMEZ, aksiyon önerilmez.
   - **FALSE-ALARM** — elendi; tekrarlayan bir kalıpsa site profilinin yanlış alarm
     geçmişine yeni satır olarak önerilir (ana oturum onayıyla yazılır).

## Doğrulama ajanı prompt'una gömülecekler
Hedef site · tüm modül rapor dosyalarının yolları · site profili (`profile.md`) yolu · bu dosyanın
yolu · SSH/WP-admin yasağı · "yalnız yeniden-test ve sınıflama yap, YENİ bulgu arama"
kısıtı · çıktı: her bulgu için tek satır karar tablosu + elenenlerin gerekçesi.

## Çıktı formatı
| Bulgu | Modül | Karar | Gerekçe (1 cümle) |
Sonda: CONFIRMED n · PLAUSIBLE n · FALSE-ALARM n · REGRESYON'a çevrilen n.
