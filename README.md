# Qadam — kaynak dosyalar

Bu dal (`kaynak`) uygulamanın düzenlenebilir kaynaklarını tutar. Yayındaki site `main` dalından sunulur.

- `uygulama/parts_head.html` + `uygulama/parts_script.html`: uygulamanın kendisi (HTML, CSS, JS).
- `uygulama/*.js`, `*.json`: dil dosyaları, dualar, şehirler, anlamlar.
- `uygulama/q/`, `uygulama/poses/`: dua sesleri ve hareket görselleri.
- Kur'an ses dosyaları (`k/s001.mp4` …) büyük olduğu için burada yok; `main` dalındaki `k/` klasöründe duruyor.
- `pwa/build.py`: yayın sürümünü üretir (manifest, service worker, kurulum yönlendirmesi ekler).
- `logo/`, `acilis/`: logo ve açılış animasyonu çalışmaları.

## Yayın sürümü nasıl üretilir
1. `uygulama/` içeriğini bir klasöre koy, `main` dalındaki `k/*.mp4` dosyalarını `k/` altına ekle.
2. `pwa/build.py` içindeki `SRC`, `OUT`, `P` yollarını ayarla ve çalıştır.
3. Çıkan klasörü `main` dalına gönder.

## Diller
- `diller/<kod>.json`: 2026-12 eklenen 16 dilin çevirileri (arayüz, dua anlamları, rehberler, kurulum metinleri).
- `diller/gen_lang.js` bunlardan `uygulama/lang_extra.js` dosyasını üretir (load.js mevcut dil dosyalarını yükler).
- `diller/mk_tr.py` Tanzil meallerinden `k/t-<kod>.json` dosyalarını üretir (bu dosyalar `main` dalında).
