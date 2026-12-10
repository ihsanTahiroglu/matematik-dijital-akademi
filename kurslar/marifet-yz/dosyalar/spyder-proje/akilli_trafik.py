import cv2
import mediapipe as mp
import platform
from pathlib import Path

model = Path.home() / "GoruntuIsleme/gesture_recognizer.task"
vision = mp.tasks.vision
ayarlar = vision.GestureRecognizerOptions(
    base_options=mp.tasks.BaseOptions(model_asset_buffer=model.read_bytes()),
    num_hands=2
)
tanima = vision.GestureRecognizer.create_from_options(ayarlar)

if platform.system() == "Darwin":
    kamera = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)
elif platform.system() == "Windows":
    kamera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    if not kamera.isOpened():
        kamera.release()
        kamera = cv2.VideoCapture(0, cv2.CAP_MSMF)
else:
    kamera = cv2.VideoCapture(0)

import time
import math
bitis = 0
hazir = True

baglantilar = [
    (0,1),(1,2),(2,3),(3,4),
    (0,5),(5,6),(6,7),(7,8),
    (5,9),(9,10),(10,11),(11,12),
    (9,13),(13,14),(14,15),(15,16),
    (13,17),(17,18),(18,19),(19,20),(0,17)
]

try:
    while True:
        durum, kare = kamera.read()
        if not durum:
            print("Kamera goruntusu alinamadi")
            break
        kare = cv2.flip(kare, 1)
        kare = cv2.resize(kare, (1000, 650))
        rgb = cv2.cvtColor(kare, cv2.COLOR_BGR2RGB)
        resim = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        sonuc = tanima.recognize(resim)
        h, w = kare.shape[:2]
        acik = False
        hareket_adi = "El algilanmadi"
        guven = 0
        for el in sonuc.hand_landmarks:
            noktalar = [(int(n.x*w), int(n.y*h)) for n in el]
            for a, b in baglantilar:
                cv2.line(kare, noktalar[a], noktalar[b], (255,255,255), 2)
            for nokta in noktalar:
                cv2.circle(kare, nokta, 5, (0,255,0), -1)
        for hareket in sonuc.gestures:
            if hareket:
                hareket_adi = hareket[0].category_name
                guven = hareket[0].score
                if hareket_adi == "Open_Palm":
                    acik = True

        simdi = time.monotonic()
        if acik and hazir and simdi >= bitis:
            bitis = simdi + 30
            hazir = False
            print("Acik avuc algilandi. Gecis basladi!")
        if not acik:
            hazir = True
        kalan = max(0, math.ceil(bitis - simdi))
        yesil = kalan > 0

        # Trafik lambasi
        cv2.rectangle(kare, (820,100), (970,400), (25,25,25), -1)
        cv2.circle(kare, (895,180), 55,
                   (0,0,50) if yesil else (0,0,255), -1)
        cv2.circle(kare, (895,320), 55,
                   (0,255,0) if yesil else (0,50,0), -1)

        # Ust bilgi paneli
        cv2.rectangle(kare, (0,0), (1000,85), (20,20,20), -1)
        mesaj = "GECIS SERBEST" if yesil else "BEKLEYIN"
        renk = (0,255,0) if yesil else (0,0,255)
        cv2.putText(kare, mesaj, (25,55), cv2.FONT_HERSHEY_SIMPLEX,
                    1.5, renk, 3)
        cv2.putText(kare, str(kalan), (850,480),
                    cv2.FONT_HERSHEY_SIMPLEX, 2, (255,255,255), 4)

        # Alt bilgi paneli
        cv2.rectangle(kare, (0,550), (1000,650), (20,20,20), -1)
        cv2.putText(kare, f"Hareket: {hareket_adi}", (20,590),
                    cv2.FONT_HERSHEY_SIMPLEX, .8, (255,255,255), 2)
        cv2.putText(kare, f"Guven: %{guven*100:.1f}", (20,625),
                    cv2.FONT_HERSHEY_SIMPLEX, .8, (0,255,255), 2)
        cv2.imshow("Yapay Zeka - Akilli Yaya Gecidi", kare)
        if cv2.waitKey(1) & 0xFF in (ord("q"), 27):
            break
finally:
    kamera.release()
    tanima.close()
    cv2.destroyAllWindows()
