# ADIM 1 — Videoyu aç, kareleri göster. Kapatmak için pencerede q'ya bas.
import cv2

from src.gui.kaynak import ORNEK_VIDEO

video = cv2.VideoCapture(str(ORNEK_VIDEO))
while True:
    tamam, kare = video.read()
    if not tamam:                              # video bitti
        break
    cv2.imshow("Kamera", kare)
    if cv2.waitKey(33) & 0xFF == ord("q"):     # 33 ms bekle: yaklaşık 30 FPS
        break
video.release()
cv2.destroyAllWindows()
