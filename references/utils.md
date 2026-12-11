# Ortak Yardımcılar

## Kelime sayımı (content + podcast modülleri AYNI komutu kullanır)
Modüller arası sayı çelişkisini önlemek için tek kanonik yöntem.
Kullanım: sayfayı önce indir (`curl -s https://SITE/SAYFA -o sayfa.html`), sonra:

```bash
python3 - sayfa.html <<'PY'
import re, sys, html as H
from html.parser import HTMLParser
class T(HTMLParser):
    def __init__(self):
        super().__init__(); self.buf=[]; self.skip=0
        self.skiptags={'script','style','nav','footer','header','iframe','noscript','svg'}
    def handle_starttag(self,t,a):
        if t in self.skiptags: self.skip+=1
    def handle_endtag(self,t):
        if t in self.skiptags and self.skip>0: self.skip-=1
    def handle_data(self,d):
        if not self.skip: self.buf.append(d)
p=T(); p.feed(open(sys.argv[1], encoding='utf-8', errors='ignore').read())
text=H.unescape(' '.join(p.buf))
words=[w for w in re.split(r'\s+', text) if re.search(r'\w', w)]
print(len(words))
PY
```

Kurallar: `<main>`/içerik kapsayıcısı ayrıştırılabiliyorsa önce onu izole et; player
iframe'leri zaten skip listesinde; sayıyı raporlarken "utils.md yöntemi" diye işaretle.
Yaklaşık ±%5 tolerans — modüller arası bu bandın dışındaki fark = yöntem hatası, araştır.

## Doğrulama kaydı
2026-08-04 test edildi:
```
$ curl -s https://example.com -o t.html && python3 - t.html <<'PY' ... PY
21
```
(example.com gövde metni 21 kelime — snippet çalışır durumda; `self.buf` kalıntısı temizlendi.)
