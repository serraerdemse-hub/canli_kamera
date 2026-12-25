# ADIM 4 — Görünmezlik pelerini.
# Videonun ilk karesinde oda boştur; arka plan oradan alınır, yeşil kumaş kaybolur.
# b: pelerini kapat / o anki kareyi yeni arka plan yap   r: ortadaki rengi seç   q: çık
from src.core import efektler as E
from src.gui.kaynak import ORNEK_VIDEO, goster, kareler

KAYNAK = ORNEK_VIDEO

ton = 60                       # 60 = yeşil
arka_plan = next(kareler(KAYNAK))
for kare in kareler(KAYNAK):
    if arka_plan is None:
        y, x = kare.shape[0] // 2, kare.shape[1] // 2
        ekran = E.cerceve_ciz(kare, (x - 20, y - 20, x + 20, y + 20))
        ekran = E.yaz(ekran, f"r: renk seç (ton {ton})   b: arka plan al")
    else:
        maske = E.temizle(E.renk_maskesi(kare, ton))
        ekran = E.pelerin(kare, arka_plan, maske)
    tus = goster("Pelerin", ekran)
    if tus == "b":
        arka_plan = kare.copy() if arka_plan is None else None
    elif tus == "r":
        ton = E.ton_sec(kare)
    elif tus == "q":
        break
