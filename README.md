# Canlı Kamera Atölyesi

Python, OpenCV ve NumPy ile video üzerinde çalışan görüntü işleme programları: filtreler, hareket dedektörü ve görünmezlik pelerini. *Python ile Programlama* dersinin son atölyesi için yapıldı.

**Kamera gerekmez.** Programlar bilgisayarın kamerasını açmaz; görüntüyü atölye föyüyle verilen 20 saniyelik örnek videodan (`ornek/oda.mp4`) okur. Videodaki kişi çizimdir.

![Programların çıktıları](docs/ozet.png)

## Kurulum

Python 3.14 ile denendi.

```
python -m pip install -r gereksinimler.txt
```

## Çalıştırma

Komutları proje klasöründe çalıştırın. Her pencere `q` ile kapanır.

| Komut | Ne yapar? | Tuşlar |
|---|---|---|
| `python adim1_kamera.py` | Videoyu olduğu gibi gösterir | |
| `python adim2_filtreler.py` | Normal, gri, negatif, sepya, kenar ve eşik filtreleri; köşede FPS | `0`–`5` filtre seçer |
| `python adim3_hareket.py` | Hareketi çerçeveler, alarm çalınca kareyi `cekilenler/` klasörüne kaydeder | |
| `python adim4_pelerin.py` | Yeşil kumaşın yerine boş odayı koyar | `b` arka planı bırakır / yeniden alır, `r` ortadaki rengi seçer |
| `python adim5_efektim.py` | Pop-art ve "Yeşil kalsın" efektleri | boşluk sıradaki efekte geçer |

## Nasıl çalışır?

- **Hareket dedektörü:** Art arda gelen iki kare griye çevrilip bulanıklaştırılır ve birbirinden çıkarılır. Farkı 15'ten büyük olan noktalar hareket sayılır. Noktaların en az %1'i değişince alarm çalar, sonra 2 saniye susar.
- **Görünmezlik pelerini:** Videonun ilk karesinde oda boştur ve arka plan oradan alınır. Sonraki karelerde HSV renk tonu yeşile yakın noktaların yerine arka planın aynı noktaları konur.
- **Yeşil kalsın:** Aynı renk maskesiyle yeşil noktalar renkli bırakılır, gerisi griye döner.

## Klasörler

```
adim1_kamera.py … adim5_efektim.py   pencere döngüleri
kontrol.py                           fonksiyonları tek tek denetler
src/core/islemler.py                 filtreler
src/core/efektler.py                 hareket, alarm ve pelerin
src/core/benim_efektim.py            Adım 5'in efektleri
src/gui/kaynak.py                    videoyu okur, pencerede gösterir
ornek/oda.mp4                        örnek video
tests/test_video.py                  sonuçları föydeki değerlerle karşılaştırır
```

`src/core` pencereyi ve videoyu bilmez: NumPy dizisi alır, NumPy dizisi ya da sayı döndürür.

## Test

```
python kontrol.py
python -m pytest
```

## Kaynak

Başlangıç dosyaları, örnek video ve adımlar dersin atölye paketinden alınmıştır.
