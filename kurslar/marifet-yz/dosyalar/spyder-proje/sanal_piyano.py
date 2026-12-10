import cv2
import mediapipe as mp
import numpy as np
import pygame
import time
import platform
from pathlib import Path

model = Path.home() / 'GoruntuIsleme/gesture_recognizer.task'
if not model.is_file(): raise FileNotFoundError(str(model))
vision = mp.tasks.vision
ayar = vision.GestureRecognizerOptions(
    base_options=mp.tasks.BaseOptions(model_asset_buffer=model.read_bytes()),num_hands=2)

def kamera_ac():
    sistem = platform.system()
    if sistem == 'Darwin': arka = [cv2.CAP_AVFOUNDATION,cv2.CAP_ANY]
    elif sistem == 'Windows': arka = [cv2.CAP_DSHOW,cv2.CAP_MSMF,cv2.CAP_ANY]
    else: arka = [cv2.CAP_ANY]
    for a in arka:
        k = cv2.VideoCapture(0,a)
        if k.isOpened(): return k
        k.release()
    raise RuntimeError('Kamera acilamadi.')

ORNEKLEME = 44100

def nota_uret(frekans):
    sure = 1.6
    t = np.arange(int(ORNEKLEME*sure))/ORNEKLEME
    ses = (np.sin(2*np.pi*frekans*t)
           + .35*np.sin(4*np.pi*frekans*t)
           + .18*np.sin(6*np.pi*frekans*t)
           + .08*np.sin(8*np.pi*frekans*t))
    zarf = np.minimum(t/.008,1)*np.exp(-3*t)*np.clip((sure-t)/.08,0,1)
    ses = ses*zarf
    ses = (ses/max(np.max(np.abs(ses)),.001)*15000).astype(np.int16)
    return pygame.sndarray.make_sound(np.ascontiguousarray(
        np.column_stack((ses,ses))))

frekans = dict(zip(
    ['C4','C#4','D4','D#4','E4','F4','F#4','G4','G#4','A4','A#4','B4','C5'],
    [261.63,277.18,293.66,311.13,329.63,349.23,369.99,
     392.,415.30,440.,466.16,493.88,523.25]))
isim = dict(zip(frekans,['DO','DO#','RE','RE#','MI','FA','FA#',
                         'SOL','SOL#','LA','LA#','SI',"DO'" ]))
W,H = 1040,700
BEKLEME_SURESI = .10
beyaz = []
siyah = []
for i,n in enumerate(['C4','D4','E4','F4','G4','A4','B4','C5']):
    x = 40+i*120
    beyaz.append((n,x,390,x+120,650))
for i,n in [(0,'C#4'),(1,'D#4'),(3,'F#4'),(4,'G#4'),(5,'A#4')]:
    x = 40+(i+1)*120
    siyah.append((n,x-34,390,x+34,540))
baglantilar = [(0,1),(1,2),(2,3),(3,4),(0,5),(5,6),(6,7),(7,8),
               (5,9),(9,10),(10,11),(11,12),(9,13),(13,14),(14,15),
               (15,16),(13,17),(17,18),(18,19),(19,20),(0,17)]

def yazi(img,metin,x,y,boyut=.6,renk=(255,255,255),kalinlik=1):
    cv2.putText(img,metin,(x,y),cv2.FONT_HERSHEY_SIMPLEX,
                boyut,renk,kalinlik,cv2.LINE_AA)

def tus_bul(x,y):
    for n,x1,y1,x2,y2 in siyah+beyaz:
        if x1 <= x < x2 and y1 <= y < y2: return n
    return None

aktif = set(); bekleme = {}

def tus_ciz(img,tus,koyu=False):
    n,x1,y1,x2,y2 = tus
    renk = ((80,220,100) if n in aktif else (0,210,255) if n in bekleme
            else (25,25,30) if koyu else (245,245,245))
    cv2.rectangle(img,(x1+2,y1),(x2-2,y2),renk,-1)
    cv2.rectangle(img,(x1+2,y1),(x2-2,y2),(60,60,70),2)
    b = .48 if koyu else .75
    tw = cv2.getTextSize(isim[n],cv2.FONT_HERSHEY_SIMPLEX,b,2)[0][0]
    fg = (255,255,255) if koyu and n not in bekleme else (30,30,30)
    yazi(img,isim[n],x1+(x2-x1-tw)//2,y2-25,b,fg,2)

kamera = None
son_nota = '-'; toplam = 0
iskelet = True; ses_acik = True
try:
    pygame.mixer.init(frequency=ORNEKLEME,size=-16,channels=2,
                      buffer=512,allowedchanges=0)
    pygame.mixer.set_num_channels(24)
    sesler = {n:nota_uret(f) for n,f in frekans.items()}
    with vision.GestureRecognizer.create_from_options(ayar) as tanima:
        kamera = kamera_ac()
        while True:
            ok,kare = kamera.read()
            if not ok: print('Kamera goruntusu alinamadi'); break
            kare = cv2.resize(cv2.flip(kare,1),(W,H))
            rgb = cv2.cvtColor(kare,cv2.COLOR_BGR2RGB)
            sonuc = tanima.recognize(mp.Image(
                image_format=mp.ImageFormat.SRGB,data=rgb))
            simdi = time.monotonic()
            eller,imlecler = [],[]
            bulunan = set()
            for el in sonuc.hand_landmarks:
                pts = [(int(n.x*W),int(n.y*H)) for n in el]
                eller.append(pts); imlecler.append(pts[8])
                n = tus_bul(*pts[8])
                if n is not None: bulunan.add(n)
            for n in list(bekleme):
                if n not in bulunan: del bekleme[n]
            aktif.intersection_update(bulunan)
            for n in frekans:
                if n not in bulunan: continue
                bekleme.setdefault(n,simdi)
                if simdi-bekleme[n] >= BEKLEME_SURESI and n not in aktif:
                    if ses_acik: sesler[n].play()
                    aktif.add(n); son_nota = isim[n]; toplam += 1
            katman = kare.copy()
            for tus in beyaz: tus_ciz(katman,tus)
            for tus in siyah: tus_ciz(katman,tus,True)
            ekran = cv2.addWeighted(katman,.8,kare,.2,0)
            if iskelet:
                for pts in eller:
                    for a,b in baglantilar:
                        cv2.line(ekran,pts[a],pts[b],(255,255,255),2,cv2.LINE_AA)
                    for p in pts: cv2.circle(ekran,p,4,(0,255,150),-1)
            for p in imlecler:
                renk = (0,255,0) if tus_bul(*p) in aktif else (0,220,255)
                cv2.circle(ekran,p,14,renk,3,cv2.LINE_AA)
                cv2.circle(ekran,p,4,(255,255,255),-1)
            cv2.rectangle(ekran,(0,0),(W,95),(25,20,25),-1)
            yazi(ekran,'AI VIRTUAL PIANO PRO',25,38,1.,(0,230,255),2)
            yazi(ekran,'El hareketleriyle muzik',25,70,.55)
            yazi(ekran,f'SON NOTA: {son_nota}',680,35,.8,(0,255,100),2)
            yazi(ekran,f'Calinan nota: {toplam}',680,65)
            yazi(ekran,f'Algilanan el: {len(eller)}',25,125,.65,(0,255,150),2)
            yazi(ekran,', '.join(isim[n] for n in frekans if n in aktif),
                 25,350,1.4,(0,255,150),3)
            cv2.rectangle(ekran,(0,660),(W,H),(25,20,25),-1)
            yazi(ekran,'M: Iskelet | S: Ses | R: Sifirla | Q: Cikis',25,685,.55)
            yazi(ekran,'SES: ACIK' if ses_acik else 'SES: KAPALI',850,685,.55,
                 (0,255,150) if ses_acik else (0,0,255))
            cv2.imshow('AI VIRTUAL PIANO PRO',ekran)
            tus = cv2.waitKey(1)&0xff
            if tus in (ord('q'),27): break
            elif tus == ord('m'): iskelet = not iskelet
            elif tus == ord('s'):
                ses_acik = not ses_acik
                if not ses_acik: pygame.mixer.stop()
            elif tus == ord('r'): toplam = 0; son_nota = '-'
finally:
    if kamera is not None: kamera.release()
    pygame.mixer.quit()
    cv2.destroyAllWindows()
