import cv2
import numpy as np


# Karedeki kenarları bulur
def kenarlari_bul(kare):
    gri = cv2.cvtColor(kare, cv2.COLOR_BGR2GRAY)
    bulanik = cv2.GaussianBlur(gri, (5, 5), 0)
    return cv2.Canny(bulanik, 50, 150)


# Yolun dışında kalan yerleri siyah yapar
def yolu_sec(kenarlar):
    yukseklik, genislik = kenarlar.shape
    alan = np.array([[
        (int(genislik * 0.05), yukseklik),               # sol alt
        (int(genislik * 0.45), int(yukseklik * 0.6)),    # sol üst
        (int(genislik * 0.55), int(yukseklik * 0.6)),    # sağ üst
        (int(genislik * 0.98), yukseklik),               # sağ alt
    ]])
    maske = np.zeros_like(kenarlar)
    cv2.fillPoly(maske, alan, 255)
    return cv2.bitwise_and(kenarlar, maske)


def cizgi_uydur(x, y):
    if len(x) < 50:
        return None
    return np.polyfit(y, x, 1)

def seritleri_bul(yol):
    y, x = np.nonzero(yol)
    orta = yol.shape[1] // 2
    sol = x < orta
    sag = x >= orta
    return cizgi_uydur(x[sol], y[sol]), cizgi_uydur(x[sag], y[sag])

def cizgi_ciz(kare, cizgi):
    if cizgi is None:
        return
    alt = kare.shape[0]
    ust = int(alt * 0.6)
    x_alt = int(np.polyval(cizgi, alt))
    x_ust = int(np.polyval(cizgi, ust))
    cv2.line(kare, (x_alt, alt), (x_ust, ust), (0, 255, 0), 8)


video = cv2.VideoCapture("videolar/duz_yol.mp4")

if not video.isOpened():
    print("Video açılamadı, dosya yolunu kontrol et")

while True:
    okundu, kare = video.read()
    if not okundu:
        break

    kenarlar = kenarlari_bul(kare)
    yol = yolu_sec(kenarlar)
    sol_cizgi, sag_cizgi = seritleri_bul(yol)
    cizgi_ciz(kare, sol_cizgi)
    cizgi_ciz(kare, sag_cizgi)

    cv2.imshow("Surus videosu", kare)
    cv2.imshow("Kenarlar", kenarlar)
    cv2.imshow("Sadece yol", yol)

    if cv2.waitKey(40) == ord("q"):
        break

video.release()
cv2.destroyAllWindows()