import cv2
import platform

# Isletim sistemine uygun kamera arka ucu
if platform.system() == "Darwin":
    kamera = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)
elif platform.system() == "Windows":
    kamera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    if not kamera.isOpened():
        kamera.release()
        kamera = cv2.VideoCapture(0, cv2.CAP_MSMF)
else:
    kamera = cv2.VideoCapture(0)

try:
    while True:
        basarili, goruntu = kamera.read()
        if not basarili:
            print("Kamera goruntusu alinamadi")
            break
        goruntu = cv2.flip(goruntu, 1)
        cv2.imshow("Kamera Testi", goruntu)
        if cv2.waitKey(1) & 0xFF in (ord("q"), 27):
            break
finally:
    kamera.release()
    cv2.destroyAllWindows()
