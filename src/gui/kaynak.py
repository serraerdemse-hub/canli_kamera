# Görüntü kaynağı — video dosyasından kareleri sırayla verir. Kamera hiç açılmaz.
# Dışarıya hep RGB kare çıkar; OpenCV'nin BGR sırası bu dosyanın dışına sızmaz.
from __future__ import annotations

import time
from collections.abc import Iterator
from pathlib import Path

import cv2
import numpy as np


# Atölye föyündeki 20 saniyelik hazır video (640x480, 30 FPS)
ORNEK_VIDEO = Path(__file__).resolve().parents[2] / "ornek" / "oda.mp4"


def kareler(kaynak: str | Path = ORNEK_VIDEO, gercek_hiz: bool = True) -> Iterator[np.ndarray]:
    """Video dosyasının karelerini RGB olarak sırayla verir; video bitince başa sarar.
    str(...) sayesinde kaynak hep dosya yoludur, kamera numarası olamaz."""
    video = cv2.VideoCapture(str(kaynak))
    if not video.isOpened():
        raise RuntimeError(f"Video açılamadı: {kaynak}")
    aralik = 1 / (video.get(cv2.CAP_PROP_FPS) or 30)
    siradaki = time.perf_counter()
    okunan = 0
    try:
        while True:
            tamam, bgr = video.read()
            if tamam:
                okunan += 1
                if gercek_hiz:                              # yoksa video hızlı oynar
                    time.sleep(max(0, siradaki - time.perf_counter()))
                    siradaki = max(siradaki, time.perf_counter() - aralik) + aralik
                yield cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
            elif okunan:
                video.set(cv2.CAP_PROP_POS_FRAMES, 0)       # video bitti: başa sar
                okunan = 0
            else:
                break
    finally:
        video.release()


def goster(baslik: str, kare: np.ndarray) -> str:
    """RGB kareyi pencerede göster, basılan tuşu döndür (basılmadıysa "")."""
    cv2.imshow(baslik, cv2.cvtColor(kare, cv2.COLOR_RGB2BGR))
    kod = cv2.waitKey(1) & 0xFF
    if cv2.getWindowProperty(baslik, cv2.WND_PROP_VISIBLE) < 1:
        return "q"                                          # pencere X ile kapatıldı
    return "" if kod == 255 else chr(kod)
