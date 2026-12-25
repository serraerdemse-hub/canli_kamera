# ADIM 2 — Geçen haftanın filtreleri videoda. 0-5 filtre seçer, q çıkar.
import time

from src.core import islemler as F
from src.core.efektler import FpsSayaci, yaz
from src.gui.kaynak import ORNEK_VIDEO, goster, kareler

KAYNAK = ORNEK_VIDEO

FILTRELER = {
    "0": ("Normal", lambda k: k),
    "1": ("Gri", F.gri),
    "2": ("Negatif", F.negatif),
    "3": ("Sepya", F.sepya),
    "4": ("Kenar", F.kenar),
    "5": ("Eşik", F.esik),
}

secili = "0"
fps = FpsSayaci()
for kare in kareler(KAYNAK):
    ad, filtre = FILTRELER[secili]
    hiz = fps.tik(time.perf_counter())
    tus = goster("Filtreler", yaz(filtre(kare), f"{ad}  {hiz:.0f} FPS"))
    if tus == "q":
        break
    if tus in FILTRELER:
        secili = tus
