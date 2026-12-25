# Örnek videoda ölçülen değerler, atölye föyündeki sayılarla aynı mı?
# Çalıştırma: python -m pytest     (pencere açılmaz, kamera gerekmez)
from itertools import islice

import numpy as np
import pytest

import kontrol
from src.core import efektler as E
from src.gui.kaynak import kareler


@pytest.fixture(scope="module")
def video():
    return list(islice(kareler(gercek_hiz=False), 600))


@pytest.mark.parametrize("ad", kontrol.ISLER)
def test_kontrol(ad):
    kontrol.ISLER[ad]()


def test_140_ve_141_arasindaki_hareket(video):
    maske = E.hareket_maskesi(E.hazirla(video[140]), E.hazirla(video[141]))
    assert E.hareket_orani(maske) == pytest.approx(3.23, abs=0.05)


def test_alarm_yedi_kez_calar(video):
    alarm = E.Alarm(esik_orani=1.0, bekleme=2.0)
    once, anlar = None, []
    for no, kare in enumerate(video):
        simdi = E.hazirla(kare)
        if once is not None:
            oran = E.hareket_orani(E.hareket_maskesi(once, simdi))
            if alarm.guncelle(oran, no / 30):
                anlar.append(no / 30)
        once = simdi
    assert anlar == pytest.approx([3.3, 5.3, 8.0, 10.0, 13.2, 17.0, 19.0], abs=0.1)


def test_pelerin_kumasi_yok_eder(video):
    kare = video[420]
    sonuc = E.pelerin(kare, video[0], E.temizle(E.renk_maskesi(kare, 60)))
    kumas_once = E.renk_maskesi(kare, 67).sum() - E.renk_maskesi(video[0], 67).sum()
    kumas_sonra = E.renk_maskesi(sonuc, 67).sum() - E.renk_maskesi(video[0], 67).sum()
    assert kumas_once > 10_000
    assert abs(kumas_sonra) < 0.01 * kumas_once


def test_video_bitince_basa_sarar(video):
    ilk_tekrar = next(islice(kareler(gercek_hiz=False), 600, None))
    assert np.array_equal(ilk_tekrar, video[0])
