import cv2
import mediapipe as mp
import numpy as np
import time, random, platform, subprocess, sys, unicodedata
from pathlib import Path
from datetime import datetime

ANA = Path.home() / 'GoruntuIsleme'
DOLAP, FOTO = ANA/'SanalDolap', ANA/'Kombinler'
KAT = ['SAPKA','GOZLUK','TISORT']
BOY = {'SAPKA':(400,220),'GOZLUK':(400,160),'TISORT':(400,440)}
for k in KAT: (DOLAP/k).mkdir(parents=True,exist_ok=True)
FOTO.mkdir(parents=True,exist_ok=True)
yuz_model = ANA/'face_landmarker.task'
poz_model = ANA/'pose_landmarker_lite.task'
for p in (yuz_model,poz_model):
    if not p.is_file(): raise FileNotFoundError(f'Model bulunamadi: {p}')
vision = mp.tasks.vision
ya = vision.FaceLandmarkerOptions(
    base_options=mp.tasks.BaseOptions(model_asset_buffer=yuz_model.read_bytes()),
    running_mode=vision.RunningMode.VIDEO,num_faces=1)
pa = vision.PoseLandmarkerOptions(
    base_options=mp.tasks.BaseOptions(model_asset_buffer=poz_model.read_bytes()),
    running_mode=vision.RunningMode.VIDEO,num_poses=1)
W,H,PANEL = 960,680,320
PENCERE = 'AI VIRTUAL DRESSING ROOM'
dolap = {k:[] for k in KAT}
secim = {k:0 for k in KAT}
olcek = {k:1. for k in KAT}
konum = {k:0. for k in KAT}
aktif = 'TISORT'
butonlar,komutlar = [],[]
takip = {}
mesaj = ''; mesaj_bitis = 0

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

def ascii_yazi(s):
    s = str(s).replace('ı','i').replace('İ','I')
    return unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode()

def yazi(img,s,x,y,b=.55,renk=(255,255,255),t=1):
    cv2.putText(img,ascii_yazi(s),(int(x),int(y)),cv2.FONT_HERSHEY_SIMPLEX,
                b,renk,t,cv2.LINE_AA)

def bildir(s):
    global mesaj,mesaj_bitis
    mesaj,mesaj_bitis = s,time.monotonic()+4

def bos(w,h): return np.zeros((h,w,4),np.uint8)
def r4(r): return tuple(r)+(255,)
def poly(img,pts,r):
    cv2.fillPoly(img,[np.array(pts,np.int32)],r,cv2.LINE_AA)

def ekle(k,isim,img):
    veri = img.astype(np.float32)/255
    veri[:,:,:3] *= veri[:,:,3:4]
    dolap[k].append((isim,veri))

# Hazir, seffaf aksesuarlar; dis dosya gerektirmez.
def sapka(r,tur):
    img = bos(400,220)
    if tur == 'fotr':
        poly(img,[(90,155),(110,42),(155,25),(245,25),(290,42),(310,155)],r4(r))
        cv2.rectangle(img,(95,115),(305,155),(25,25,25,255),-1)
        cv2.ellipse(img,(200,164),(195,34),0,0,360,r4(r),-1,cv2.LINE_AA)
    else:
        cv2.ellipse(img,(200,153),(147,118),0,180,360,r4(r),-1,cv2.LINE_AA)
        cv2.rectangle(img,(53,120),(347,161 if tur=='spor' else 180),r4(r),-1)
        if tur == 'spor':
            cv2.ellipse(img,(245,166),(150,25),0,0,360,(35,35,35,255),-1)
            cv2.putText(img,'AI',(155,120),cv2.FONT_HERSHEY_SIMPLEX,
                        1.6,(255,255,255,255),3,cv2.LINE_AA)
        else:
            for x in range(60,345,15):
                cv2.line(img,(x,125),(x,175),(180,180,180,255),2)
    return img

def gozluk(r,tur):
    img = bos(400,160)
    cam = (220,240,255,35) if tur=='seffaf' else (25,25,35,190)
    for x in (108,292):
        if tur=='yuvarlak':
            cv2.ellipse(img,(x,80),(77,65),0,0,360,cam,-1,cv2.LINE_AA)
            cv2.ellipse(img,(x,80),(77,65),0,0,360,r4(r),9,cv2.LINE_AA)
        else:
            cv2.rectangle(img,(x-80,33),(x+80,127),cam,-1)
            cv2.rectangle(img,(x-80,33),(x+80,127),r4(r),9)
    for a,b in [((185,75),(215,75)),((0,65),(28,65)),((372,65),(399,65))]:
        cv2.line(img,a,b,r4(r),10,cv2.LINE_AA)
    return img

def tisort(r,desen):
    img = bos(400,440)
    pts = [(105,18),(155,5),(175,35),(225,35),(245,5),(295,18),
           (395,115),(340,200),(310,175),(310,430),(90,430),
           (90,175),(60,200),(5,115)]
    poly(img,pts,r4(r))
    cv2.polylines(img,[np.array(pts,np.int32)],True,(40,40,40,255),2)
    cv2.ellipse(img,(200,15),(48,35),0,0,360,(0,0,0,0),-1)
    if desen=='AI':
        cv2.putText(img,'AI',(155,180),cv2.FONT_HERSHEY_SIMPLEX,
                    2,(255,255,255,255),4)
        cv2.putText(img,'FASHION',(128,215),cv2.FONT_HERSHEY_SIMPLEX,
                    .8,(255,255,255,255),2)
    elif desen=='cizgili':
        for y in range(100,420,45):
            cv2.rectangle(img,(92,y),(308,y+15),(245,245,245,255),-1)
    else: cv2.rectangle(img,(230,105),(285,165),(50,50,50,255),2)
    return img

for n,r,t in [('Siyah spor',(35,35,40),'spor'),
              ('Kirmizi spor',(35,35,210),'spor'),
              ('Kahverengi fotr',(55,95,145),'fotr'),
              ('Mavi bere',(210,100,30),'bere')]: ekle('SAPKA',n,sapka(r,t))
for n,r,t in [('Siyah gunes',(20,20,20),'gunes'),
              ('Altin yuvarlak',(30,185,230),'yuvarlak'),
              ('Klasik cerceve',(30,30,35),'seffaf'),
              ('Pembe gozluk',(180,40,240),'yuvarlak')]: ekle('GOZLUK',n,gozluk(r,t))
for n,r,t in [('Mavi AI',(210,100,30),'AI'),('Kirmizi',(45,45,210),'cep'),
              ('Yesil cizgili',(65,150,30),'cizgili'),('Siyah',(30,30,30),'AI'),
              ('Beyaz',(245,245,245),'cep')]: ekle('TISORT',n,tisort(r,t))

# Disaridan gorsel secme: Mac yerel pencere, Windows Tkinter.
def dosya_sec():
    if platform.system()=='Darwin':
        cmd = ['osascript','-e','POSIX path of (choose file with prompt "Resim secin")']
    else:
        kod = ('import tkinter as t;from tkinter import filedialog as f;'
               'r=t.Tk();r.withdraw();r.attributes("-topmost",True);'
               'print(f.askopenfilename(filetypes=[("Resimler",'
               '"*.png *.jpg *.jpeg *.webp") ]));r.destroy()')
        cmd = [sys.executable,'-c',kod]
    s = subprocess.run(cmd,capture_output=True,text=True)
    if s.returncode != 0 and s.stderr: print(s.stderr)
    return s.stdout.strip() if s.returncode==0 else ''

def fon_sil(img):
    h,w = img.shape[:2]
    k = max(1,min(12,h//4,w//4))
    koseler = np.concatenate([img[:k,:k].reshape(-1,3),
        img[:k,-k:].reshape(-1,3),img[-k:,:k].reshape(-1,3),
        img[-k:,-k:].reshape(-1,3)])
    fark = np.linalg.norm(img.astype(np.float32)-np.median(koseler,axis=0),axis=2)
    aday = (fark<45).astype(np.uint8)
    kenar = np.r_[aday[0,:],aday[-1,:],aday[:,0],aday[:,-1]]
    if kenar.mean()<.65: raise ValueError('Karmasik fon: seffaf PNG kullanin')
    _,etiket = cv2.connectedComponents(aday)
    sinir = np.unique(np.r_[etiket[0,:],etiket[-1,:],etiket[:,0],etiket[:,-1]])
    alfa = np.where(np.isin(etiket,sinir[sinir!=0]),0,255).astype(np.uint8)
    return np.dstack((img,alfa))

def resim_hazirla(dosya,k):
    img = cv2.imdecode(np.fromfile(str(dosya),np.uint8),cv2.IMREAD_UNCHANGED)
    if img is None: raise ValueError('Resim acilamadi')
    if img.dtype!=np.uint8:
        img = (img.astype(np.float32)*255/np.iinfo(img.dtype).max).astype(np.uint8)
    if img.ndim==2: img = cv2.cvtColor(img,cv2.COLOR_GRAY2BGR)
    if img.shape[2]==3: img = fon_sil(img)
    elif np.all(img[:,:,3]==255): img = fon_sil(img[:,:,:3])
    ys,xs = np.where(img[:,:,3]>10)
    if not len(xs): raise ValueError('Kiyafet bulunamadi')
    img = img[ys.min():ys.max()+1,xs.min():xs.max()+1]
    tw,th = BOY[k]; h,w = img.shape[:2]
    oran = min(tw/w,th/h)
    nw,nh = max(1,int(w*oran)),max(1,int(h*oran))
    img = cv2.resize(img,(nw,nh),interpolation=cv2.INTER_AREA if oran<1 else cv2.INTER_LINEAR)
    sonuc = bos(tw,th); x,y = (tw-nw)//2,(th-nh)//2
    sonuc[y:y+nh,x:x+nw] = img
    return sonuc

def yukle(k):
    try:
        p = dosya_sec()
        if not p: return
        img = resim_hazirla(p,k)
        isim = Path(p).stem
        hedef = DOLAP/k/(datetime.now().strftime('%Y%m%d_%H%M%S_%f_')+isim+'.png')
        ok,veri = cv2.imencode('.png',img)
        if not ok: raise ValueError('PNG kaydedilemedi')
        veri.tofile(str(hedef)); ekle(k,isim,img); secim[k]=len(dolap[k])-1
        bildir('Yeni kiyafet eklendi')
    except Exception as e: print(e); bildir('Gorsel yukleme hatasi')

for k in KAT:
    for p in sorted((DOLAP/k).iterdir()):
        if p.suffix.lower() not in ('.png','.jpg','.jpeg','.webp'): continue
        try:
            # Kayitli normalize PNG yeniden boyutlandirilmaz.
            img = cv2.imdecode(np.fromfile(str(p),np.uint8),cv2.IMREAD_UNCHANGED)
            tw,th = BOY[k]
            if img is None or img.shape != (th,tw,4) or img.dtype!=np.uint8:
                img = resim_hazirla(p,k)
            ad = p.stem.split('_',3)
            isim = ad[3] if len(ad)==4 and all(x.isdigit() for x in ad[:3]) else p.stem
            ekle(k,isim,img)
        except Exception as e: print(p.name,e)

# Yuz ve vucut noktalarina gore 2B afin donusum ve alfa birlestirme.
def nokta(pts,i,ad):
    p = np.array([pts[i].x*W,pts[i].y*H],np.float32)
    takip[ad] = .55*takip.get(ad,p)+.45*p
    return takip[ad]

def aktif_img(k): return None if secim[k]<0 else dolap[k][secim[k]][1]

def karistir(ekran,img,kaynak,hedef):
    m = cv2.getAffineTransform(np.float32(kaynak),np.float32(hedef))
    d = cv2.warpAffine(img,m,(W,H),flags=cv2.INTER_LINEAR,
                       borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
    alfa = np.clip(d[:,:,3:4],0,1)
    ekran[:] = np.clip(ekran*(1-alfa)+d[:,:,:3]*255,0,255).astype(np.uint8)

def aksesuar(ekran,k,merkez,yatay,genislik,dayanak):
    img = aktif_img(k)
    if img is None: return
    h,w = img.shape[:2]; g = genislik*olcek[k]; boy = g*h/w
    dik = np.array([-yatay[1],yatay[0]])
    merkez = merkez+dik*konum[k]
    sol,sag = merkez-yatay*g/2,merkez+yatay*g/2
    karistir(ekran,img,[(0,h*dayanak),(w,h*dayanak),(0,h*(dayanak+1))],
             [sol,sag,sol+dik*boy])

def yuz_ciz(ekran,pts):
    a,b = nokta(pts,33,'goz33'),nokta(pts,263,'goz263')
    if a[0]>b[0]: a,b=b,a
    alin = nokta(pts,10,'alin'); g = np.linalg.norm(b-a)
    if g<20: return
    yat = (b-a)/g; dik = np.array([-yat[1],yat[0]])
    aksesuar(ekran,'SAPKA',alin+dik*g*.15,yat,g*1.9,.78)
    aksesuar(ekran,'GOZLUK',(a+b)/2,yat,g*1.3,.50)

def vucut_ciz(ekran,pts):
    img = aktif_img('TISORT')
    if img is None or min(pts[i].visibility or 0 for i in (11,12))<.4: return
    a,b = nokta(pts,11,'omuz11'),nokta(pts,12,'omuz12')
    if a[0]>b[0]: a,b=b,a
    merkez = (a+b)/2; g = np.linalg.norm(b-a)
    if g<30: return
    yat = (b-a)/g; dik = np.array([-yat[1],yat[0]]); boy = g*1.5
    if min(pts[i].visibility or 0 for i in (23,24))>.45:
        alt = (nokta(pts,23,'kalca23')+nokta(pts,24,'kalca24'))/2
        v = alt-merkez; u = np.linalg.norm(v)
        if u>20: dik=v/u; boy=np.clip(u,g*.8,g*2.2)
    s = olcek['TISORT']; merkez = merkez+dik*konum['TISORT']
    h,w = img.shape[:2]
    karistir(ekran,img,[(w*.2,h*.1),(w*.8,h*.1),(w*.5,h*.98)],
             [merkez-yat*g*s/2,merkez+yat*g*s/2,merkez+dik*boy*s*1.1])

# Fare ile kullanilan sanal dolap paneli.
def buton(img,s,x,y,w,h,cmd,r=(75,65,55)):
    cv2.rectangle(img,(x,y),(x+w,y+h),r,-1)
    tw,th = cv2.getTextSize(ascii_yazi(s),cv2.FONT_HERSHEY_SIMPLEX,.46,1)[0]
    yazi(img,s,x+(w-tw)//2,y+(h+th)//2,.46)
    butonlar.append((x,y,x+w,y+h,cmd))

def fare(event,x,y,flags,param):
    if event==cv2.EVENT_LBUTTONDOWN:
        for x1,y1,x2,y2,cmd in butonlar:
            if x1<=x<x2 and y1<=y<y2: komutlar.append(cmd); break

def panel(img):
    butonlar.clear(); x = W+15
    yazi(img,'SANAL DOLABIM',x,36,.8,(0,220,255),2)
    for i,k in enumerate(KAT):
        y=55+i*115
        cv2.rectangle(img,(x,y),(W+PANEL-15,y+105),(35,35,40),-1)
        buton(img,k,x+5,y+5,280,25,('kategori',k),
              (110,80,35) if k==aktif else (60,60,65))
        ad = dolap[k][secim[k]][0] if secim[k]>=0 else 'Kiyafet yok'
        yazi(img,ad[:28],x+10,y+49,.52)
        for s,dx,w,c in [('<',5,40,'onceki'),('EKLE',50,100,'ekle'),
                         ('KALDIR',155,80,'kaldir'),('>',240,40,'sonraki')]:
            buton(img,s,x+dx,y+62,w,34,(c,k))
    yazi(img,f'Boyut: {olcek[aktif]:.1f}x',x+5,430,.6)
    for s,dx,y,w,c in [('KUCU LT'.replace(' ',''),5,440,135,'kucult'),
        ('BUYUT',145,440,140,'buyut'),('YUKARI',5,478,135,'yukari'),
        ('ASAGI',145,478,140,'asagi')]:
        buton(img,s,x+dx,y,w,32,(c,aktif))
    buton(img,'RASTGELE KOMBIN',x+5,520,280,38,('rastgele',None),(130,65,120))
    buton(img,'FOTOGRAF CEK',x+5,565,280,38,('foto',None),(60,135,45))
    buton(img,'AYARLARI SIFIRLA',x+5,610,280,34,('sifirla',None))

def foto_cek(img):
    p=FOTO/('Kombin_'+datetime.now().strftime('%Y%m%d_%H%M%S_%f')+'.png')
    ok,veri=cv2.imencode('.png',img)
    if ok: veri.tofile(str(p)); bildir('Kombin kaydedildi'); print(p)
    else: bildir('Kaydetme hatasi')

kamera=None; son_ts=-1
try:
    with vision.FaceLandmarker.create_from_options(ya) as yuz_tanima:
        with vision.PoseLandmarker.create_from_options(pa) as poz_tanima:
            kamera=kamera_ac()
            cv2.namedWindow(PENCERE,cv2.WINDOW_AUTOSIZE)
            cv2.setMouseCallback(PENCERE,fare)
            while True:
                ok,kare=kamera.read()
                if not ok: print('Kamera goruntusu alinamadi'); break
                kare=cv2.resize(cv2.flip(kare,1),(W,H))
                rgb=cv2.cvtColor(cv2.resize(kare,(640,453)),cv2.COLOR_BGR2RGB)
                resim=mp.Image(image_format=mp.ImageFormat.SRGB,data=rgb)
                ts=max(son_ts+1,int(time.monotonic()*1000)); son_ts=ts
                yuz=yuz_tanima.detect_for_video(resim,ts)
                poz=poz_tanima.detect_for_video(resim,ts)
                prova=kare.copy()
                if poz.pose_landmarks: vucut_ciz(prova,poz.pose_landmarks[0])
                else:
                    for k in ('omuz11','omuz12','kalca23','kalca24'): takip.pop(k,None)
                if yuz.face_landmarks: yuz_ciz(prova,yuz.face_landmarks[0])
                else:
                    for k in ('goz33','goz263','alin'): takip.pop(k,None)
                ekran=np.full((H,W+PANEL,3),(25,25,30),np.uint8)
                ekran[:,:W]=prova
                cv2.rectangle(ekran,(0,0),(W,55),(20,20,25),-1)
                yazi(ekran,'AI VIRTUAL DRESSING ROOM',20,36,.85,(0,220,255),2)
                cv2.rectangle(ekran,(0,H-43),(W,H),(20,20,25),-1)
                durum='YUZ: '+('OK' if yuz.face_landmarks else 'YOK')
                durum+=' | VUCUT: '+('OK' if poz.pose_landmarks else 'YOK')
                yazi(ekran,durum,15,H-16,.55,(0,255,150))
                if time.monotonic()<mesaj_bitis:
                    yazi(ekran,mesaj,350,H-16,.55,(0,220,255))
                panel(ekran); cv2.imshow(PENCERE,ekran)
                tus=cv2.waitKey(1)&0xff
                if tus in (ord('q'),27): break
                if ord('1')<=tus<=ord('3'): aktif=KAT[tus-ord('1')]
                elif tus==ord('a'): komutlar.append(('onceki',aktif))
                elif tus==ord('d'): komutlar.append(('sonraki',aktif))
                elif tus==ord('i'): komutlar.append(('ekle',aktif))
                elif tus==ord('r'): komutlar.append(('rastgele',None))
                elif tus==ord('p'): komutlar.append(('foto',None))
                while komutlar:
                    c,k=komutlar.pop(0)
                    if k is not None: aktif=k
                    if c in ('onceki','sonraki'):
                        yon=-1 if c=='onceki' else 1
                        secim[k]=(secim[k]+1+yon)%(len(dolap[k])+1)-1
                    elif c=='ekle': yukle(k)
                    elif c=='kaldir': secim[k]=-1
                    elif c=='buyut': olcek[k]=min(2.,olcek[k]+.1)
                    elif c=='kucult': olcek[k]=max(.4,olcek[k]-.1)
                    elif c=='yukari': konum[k]-=10
                    elif c=='asagi': konum[k]+=10
                    elif c=='rastgele':
                        for j in KAT: secim[j]=random.randrange(len(dolap[j]))
                        bildir('Yeni kombin olusturuldu')
                    elif c=='foto': foto_cek(prova)
                    elif c=='sifirla':
                        for j in KAT: olcek[j]=1.; konum[j]=0.
                        bildir('Ayarlar sifirlandi')
finally:
    if kamera is not None: kamera.release()
    cv2.destroyAllWindows()
