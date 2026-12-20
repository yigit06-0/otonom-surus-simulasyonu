import cv2
import numpy as np
import time
from mesajlasma.veriyolu import yayinla

SERIT_GENISLIGI = 3.7
RESIM_NOKTALARI = np.float32([(132, 540), (428, 340), (534, 340), (830, 540)])
YOL_NOKTALARI = np.float32([(0, 0), (0, 28), (3.7, 28), (3.7, 0)])
KUS_BAKISI = cv2.getPerspectiveTransform(RESIM_NOKTALARI, YOL_NOKTALARI)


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


def ofset_hesapla(kare, sol_cizgi, sag_cizgi):
    if sol_cizgi is None or sag_cizgi is None:
        return None
    alt = kare.shape[0]
    sol_x = np.polyval(sol_cizgi, alt)
    sag_x = np.polyval(sag_cizgi, alt)
    serit_ortasi = (sol_x + sag_x) / 2
    arac_ortasi = kare.shape[1] / 2
    metre_piksel = SERIT_GENISLIGI / (sag_x - sol_x)
    return float((arac_ortasi - serit_ortasi) * metre_piksel)

def aci_hesapla(sol_cizgi, sag_cizgi):
    if sol_cizgi is None or sag_cizgi is None:
        return None
    noktalar = np.float32([[
        (np.polyval(sol_cizgi, 540), 540),
        (np.polyval(sag_cizgi, 540), 540),
        (np.polyval(sol_cizgi, 340), 340),
        (np.polyval(sag_cizgi, 340), 340),
    ]])
    sol_yakin, sag_yakin, sol_uzak, sag_uzak = cv2.perspectiveTransform(noktalar, KUS_BAKISI)[0]
    yakin_orta = (sol_yakin + sag_yakin) / 2
    uzak_orta = (sol_uzak + sag_uzak) / 2
    saga, ileri = uzak_orta - yakin_orta
    return float(np.degrees(np.arctan2(saga, ileri)))


video = cv2.VideoCapture("videolar/duz_yol.mp4")

if not video.isOpened():
    print("Video açılamadı, dosya yolunu kontrol et")

while True:
    okundu, kare = video.read()
    if not okundu:
        break
    kare_zamani = time.time()

    kenarlar = kenarlari_bul(kare)
    yol = yolu_sec(kenarlar)
    sol_cizgi, sag_cizgi = seritleri_bul(yol)
    cizgi_ciz(kare, sol_cizgi)
    cizgi_ciz(kare, sag_cizgi)

    ofset = ofset_hesapla(kare, sol_cizgi, sag_cizgi)
    aci = aci_hesapla(sol_cizgi, sag_cizgi)
    if aci is not None:
        cv2.putText(kare, f"Aci: {aci:+.2f} derece", (30, 90), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
    if ofset is not None:
        yazi = f"Ofset: {ofset:+.2f} m"
        cv2.putText(kare, yazi, (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)

    veri = {
        "ofset": ofset if ofset is not None else 0.0,
        "aci": aci if aci is not None else 0.0,
        "serit_bulundu": ofset is not None,
        "nesneler": [],
    }
    yayinla("algi/serit", veri, kare_zamani)

    cv2.imshow("Surus videosu", kare)
    cv2.imshow("Kenarlar", kenarlar)
    cv2.imshow("Sadece yol", yol)

    if cv2.waitKey(40) == ord("q"):
        break

video.release()
cv2.destroyAllWindows()