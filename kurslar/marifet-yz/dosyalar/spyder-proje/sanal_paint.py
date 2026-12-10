import cv2
import mediapipe as mp
import platform
from pathlib import Path

model = Path.home() / "GoruntuIsleme/gesture_recognizer.task"
vision = mp.tasks.vision
ayarlar = vision.GestureRecognizerOptions(
    base_options=mp.tasks.BaseOptions(model_asset_buffer=model.read_bytes()),
    num_hands=1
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

import numpy as np
import time
import math
from datetime import datetime

# Ayarlar
W, H = 1170, 700
UST = 100
ALT = H - 45
SECIM_SURESI = 0.8
TEMIZLEME_SURESI = 1.5

renkler = {
    "KIRMIZI": (0,0,255), "YESIL": (0,220,0),
    "MAVI": (255,100,0), "SARI": (0,255,255),
    "MOR": (200,0,200), "SIYAH": (0,0,0)
}
araclar = ["KIRMIZI", "YESIL", "MAVI", "SARI", "MOR", "SIYAH",
           "SILGI", "-", "+", "GERI", "TEMIZLE", "KAYDET", "TUVAL"]

aktif_renk = renkler["MAVI"]
aktif_ad = "MAVI"
kalinlik = 8
silgi = False
beyaz_tuval = False
boya = np.zeros((H,W,3), np.uint8)
maske = np.zeros((H,W), np.uint8)
gecmis = []
onceki = None
yumusak = None
beklenen_arac = None
bekleme_baslangici = 0
secim_tamamlandi = False
mesaj = ""
mesaj_bitis = 0

baglantilar = [
    (0,1),(1,2),(2,3),(3,4),
    (0,5),(5,6),(6,7),(7,8),
    (5,9),(9,10),(10,11),(11,12),
    (9,13),(13,14),(14,15),(15,16),
    (13,17),(17,18),(18,19),(19,20),(0,17)
]

# Yardimci fonksiyonlar
def bildirim(yazi):
    global mesaj, mesaj_bitis
    mesaj = yazi
    mesaj_bitis = time.monotonic() + 2.5

def gecmis_kaydet():
    gecmis.append((boya.copy(), maske.copy()))
    if len(gecmis) > 20:
        gecmis.pop(0)

def parmak_acik(noktalar, a, b, c):
    p1 = np.array(noktalar[a], dtype=float)
    p2 = np.array(noktalar[b], dtype=float)
    p3 = np.array(noktalar[c], dtype=float)
    v1 = p1 - p2
    v2 = p3 - p2
    payda = np.linalg.norm(v1) * np.linalg.norm(v2)
    if payda < 0.001:
        return False
    kosinus = np.clip(np.dot(v1, v2) / payda, -1, 1)
    aci = math.degrees(math.acos(kosinus))
    return aci > 155

def kaydet():
    resim = np.full_like(boya, 255)
    secim = maske > 0
    resim[secim] = boya[secim]
    klasor = Path.home() / "GoruntuIsleme/Cizimler"
    klasor.mkdir(parents=True, exist_ok=True)
    tarih = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    dosya = klasor / f"Cizim_{tarih}.png"
    if dosya.write_bytes(cv2.imencode(".png", resim[UST:ALT])[1].tobytes()):
        bildirim("CIZIM KAYDEDILDI")
        print("Kaydedildi:", dosya)
    else:
        bildirim("KAYDETME HATASI")

def arac_sec(arac):
    global aktif_renk, aktif_ad, silgi, kalinlik, beyaz_tuval
    if arac in renkler:
        aktif_renk = renkler[arac]
        aktif_ad = arac
        silgi = False
        bildirim(arac + " SECILDI")
    elif arac == "SILGI":
        silgi = True
        bildirim("SILGI AKTIF")
    elif arac == "+":
        kalinlik = min(50, kalinlik + 4)
        bildirim(f"FIRCA: {kalinlik}")
    elif arac == "-":
        kalinlik = max(2, kalinlik - 4)
        bildirim(f"FIRCA: {kalinlik}")
    elif arac == "GERI":
        if gecmis:
            eski_boya, eski_maske = gecmis.pop()
            boya[:] = eski_boya
            maske[:] = eski_maske
            bildirim("GERI ALINDI")
        else:
            bildirim("GECMIS BOS")
    elif arac == "TEMIZLE":
        gecmis_kaydet()
        boya[:] = 0
        maske[:] = 0
        bildirim("TUVAL TEMIZLENDI")
    elif arac == "KAYDET":
        kaydet()
    elif arac == "TUVAL":
        beyaz_tuval = not beyaz_tuval
        bildirim("GORUNUM DEGISTI")

# Ana uygulama
try:
    while True:
        basarili, kare = kamera.read()
        if not basarili:
            print("Kamera goruntusu alinamadi")
            break
        kare = cv2.flip(kare, 1)
        kare = cv2.resize(kare, (W,H))
        analiz = cv2.resize(kare, (780,467))
        rgb = cv2.cvtColor(analiz, cv2.COLOR_BGR2RGB)
        resim = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        sonuc = tanima.recognize(resim)

        noktalar = []
        imlec = None
        ilerleme = 0
        mod = "EL BEKLENIYOR"
        simdi = time.monotonic()

        # El ve parmak algilama
        if sonuc.hand_landmarks:
            el = sonuc.hand_landmarks[0]
            noktalar = [(int(n.x*W), int(n.y*H)) for n in el]
            x, y = noktalar[8]
            x = max(0, min(W-1, x))
            y = max(0, min(H-1, y))
            if yumusak is None or y < UST:
                yumusak = (float(x), float(y))
            else:
                yumusak = (yumusak[0]*.35+x*.65, yumusak[1]*.35+y*.65)
            imlec = (int(yumusak[0]), int(yumusak[1]))
            isaret_acik = parmak_acik(noktalar, 5, 6, 8)
            orta_acik = parmak_acik(noktalar, 9, 10, 12)
            cizim_modu = isaret_acik and not orta_acik

            # Bekleyerek renk ve arac secimi
            if y < UST:
                onceki = None
                mod = "ARAC SECIMI"
                indeks = min(int(x*len(araclar)/W), len(araclar)-1)
                arac = araclar[indeks]
                if arac != beklenen_arac:
                    beklenen_arac = arac
                    bekleme_baslangici = simdi
                    secim_tamamlandi = False
                sure = (TEMIZLEME_SURESI if arac == "TEMIZLE"
                        else SECIM_SURESI)
                ilerleme = min(1.0, (simdi-bekleme_baslangici)/sure)
                if ilerleme >= 1 and not secim_tamamlandi:
                    arac_sec(arac)
                    secim_tamamlandi = True
            else:
                beklenen_arac = None
                secim_tamamlandi = False

                # Cizim ve silgi
                if (cizim_modu and UST+10 <= y < ALT
                        and UST <= imlec[1] < ALT):
                    mod = "SILINIYOR" if silgi else "CIZILIYOR"
                    if onceki is None:
                        gecmis_kaydet()
                        onceki = imlec
                    mesafe = math.hypot(imlec[0]-onceki[0],
                                        imlec[1]-onceki[1])
                    if mesafe > 130:
                        onceki = imlec
                    if silgi:
                        boyut = max(30, kalinlik*3)
                        cv2.line(maske, onceki, imlec, 0, boyut)
                        cv2.circle(maske, imlec, boyut//2, 0, -1)
                    else:
                        cv2.line(boya, onceki, imlec, aktif_renk, kalinlik)
                        cv2.line(maske, onceki, imlec, 255, kalinlik)
                        cv2.circle(boya, imlec, max(1,kalinlik//2),
                                   aktif_renk, -1)
                        cv2.circle(maske, imlec, max(1,kalinlik//2), 255, -1)
                    onceki = imlec
                else:
                    onceki = None
                    mod = "SERBEST HAREKET"
        else:
            onceki = None
            yumusak = None
            beklenen_arac = None
            secim_tamamlandi = False

        # Tuval ve kamera goruntusu
        ekran = np.full_like(kare,255) if beyaz_tuval else kare.copy()
        secim = maske > 0
        ekran[secim] = boya[secim]
        if noktalar and not beyaz_tuval:
            for a,b in baglantilar:
                cv2.line(ekran, noktalar[a], noktalar[b],
                         (220,220,220), 1, cv2.LINE_AA)
            for nokta in noktalar:
                cv2.circle(ekran, nokta, 3, (0,255,0), -1)

        # Ust arac cubugu
        cv2.rectangle(ekran, (0,0), (W,UST), (25,25,35), -1)
        for i, arac in enumerate(araclar):
            sol = i*W//len(araclar)
            sag = (i+1)*W//len(araclar)
            if arac in renkler:
                arka = renkler[arac]
            elif arac == "SILGI":
                arka = (225,225,225)
            elif arac == "TEMIZLE":
                arka = (50,50,160)
            elif arac == "KAYDET":
                arka = (40,140,60)
            else:
                arka = (65,65,80)
            cv2.rectangle(ekran, (sol+4,8), (sag-4,78), arka, -1)
            yazi_renk = ((0,0,0) if arac in ["SARI","YESIL","SILGI"]
                         else (255,255,255))
            boyut = cv2.getTextSize(arac, cv2.FONT_HERSHEY_SIMPLEX, .43,1)[0]
            tx = sol + (sag-sol-boyut[0])//2
            cv2.putText(ekran, arac, (tx,48), cv2.FONT_HERSHEY_SIMPLEX,
                        .43, yazi_renk, 1, cv2.LINE_AA)
            secili = ((arac == aktif_ad and not silgi)
                      or (arac == "SILGI" and silgi)
                      or (arac == "TUVAL" and beyaz_tuval))
            if secili:
                cv2.rectangle(ekran, (sol+3,7), (sag-3,79), (255,255,255), 3)
            if beklenen_arac == arac:
                cv2.rectangle(ekran, (sol+2,5), (sag-2,81), (0,255,255), 3)
                cv2.rectangle(ekran, (sol+5,85), (sag-5,94), (80,80,80), -1)
                dolum = int((sag-sol-10)*ilerleme)
                cv2.rectangle(ekran, (sol+5,85), (sol+5+dolum,94), (0,255,100), -1)

        # Firca imleci
        if imlec is not None:
            yaricap = (max(15,kalinlik*3//2) if silgi
                       else max(6,kalinlik//2))
            cv2.circle(ekran, imlec, yaricap+3, (255,255,255), 2, cv2.LINE_AA)
            cv2.circle(ekran, imlec, yaricap, (0,0,0) if silgi else aktif_renk,
                       2, cv2.LINE_AA)
            if mod in ["CIZILIYOR", "SILINIYOR"]:
                cv2.circle(ekran, imlec, 3, (0,255,0), -1)

        # Alt bilgi paneli
        cv2.rectangle(ekran, (0,ALT), (W,H), (25,25,35), -1)
        arac_adi = "SILGI" if silgi else aktif_ad
        bilgi = f"{mod} | {arac_adi} | FIRCA: {kalinlik}"
        cv2.putText(ekran, bilgi, (15,H-16), cv2.FONT_HERSHEY_SIMPLEX,
                    .55, (255,255,255), 1, cv2.LINE_AA)
        if simdi < mesaj_bitis:
            cv2.putText(ekran, mesaj, (750,H-16), cv2.FONT_HERSHEY_SIMPLEX,
                        .5, (0,255,255), 1, cv2.LINE_AA)

        cv2.imshow("AI VIRTUAL PAINT PRO V2", ekran)
        tus = cv2.waitKey(1) & 0xFF
        if tus == ord("q") or tus == 27:
            break
        elif tus == ord("z"):
            arac_sec("GERI")
            onceki = None
        elif tus == ord("s"):
            kaydet()
        elif tus == ord("c"):
            arac_sec("TEMIZLE")
            onceki = None
        elif tus == ord("b"):
            arac_sec("TUVAL")
finally:
    kamera.release()
    tanima.close()
    cv2.destroyAllWindows()
