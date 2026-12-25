# ADIM 5 — kendi efektin. Tek kural: kare alır, AYNI BOYUTTA kare döndürür (uint8).
# t = program başlayalı geçen saniye; zamanla değişen efektler için.
from __future__ import annotations

import numpy as np

from src.core import efektler as E
from src.core import islemler as F


def popart(kare: np.ndarray, t: float) -> np.ndarray:
    """Örnek: kareyi küçült, dört köşeye farklı renk sırasıyla koy."""
    k = kare[::2, ::2]
    ust = np.hstack([k, 255 - k])
    alt = np.hstack([k[:, :, [1, 2, 0]], k[:, :, [2, 0, 1]]])
    return np.vstack([ust, alt])


def yesil_kalsin(kare: np.ndarray, t: float) -> np.ndarray:
    """Yeşil olan her şey (kumaş, kaktüs) renkli kalır, gerisi griye döner."""
    maske = E.temizle(E.renk_maskesi(kare, ton=60))
    return np.where(maske[:, :, None], kare, F.gri(kare))


# Yeni efektini yazınca buraya ekle: "isim": fonksiyon
EFEKTLER = {"Pop-art": popart, "Yeşil kalsın": yesil_kalsin}
