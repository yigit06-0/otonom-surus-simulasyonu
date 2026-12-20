import cv2
import numpy as np
import time
from mesajlasma.veriyolu import yayinla

# Şeridin dört köşesi: ekrandaki yeri ve kuş bakışındaki yeri
RESIM_NOKTALARI = np.float32([(203, 720), (585, 460), (695, 460), (1127, 720)])
KUS_NOKTALARI = np.float32([(200, 600), (200, 0), (400, 0), (400, 600)])
KUSA_CEVIR = cv2.getPerspectiveTransform(RESIM_NOKTALARI, KUS_NOKTALARI)
GERI_CEVIR = cv2.getPerspectiveTransform(KUS_NOKTALARI, RESIM_NOKTALARI)

METRE_X = 3.7 / 200    # yana doğru 1 piksel kaç metre
METRE_Y = 28 / 600     # ileri doğru 1 piksel kaç metre
ARAC_X = 295           # aracın ortası, kuş bakışında


# Sarı ve beyaz yerleri bırakır, gerisini siyah yapar
def serit_rengini_sec(kus):
    hls = cv2.cvtColor(kus, cv2.COLOR_BGR2HLS)
    beyaz = cv2.inRange(hls, (0, 200, 0), (180, 255, 255))
    sari = cv2.inRange(hls, (15, 80, 90), (35, 255, 255))
    return cv2.bitwise_or(beyaz, sari)


# Önceki eğrinin yakınındaki noktalardan yeni eğriyi bulur
def egri_bul(maske, eski_egri):
    y, x = np.nonzero(maske)
    yakin = abs(x - np.polyval(eski_egri, y)) < 40
    if yakin.sum() < 200:
        return None
    return np.polyfit(y[yakin], x[yakin], 2)


# Ofseti metre, açıyı derece olarak hesaplar (+ sağ, - sol)
def ofset_ve_aci(sol, sag):
    yakin_orta = (np.polyval(sol, 600) + np.polyval(sag, 600)) / 2
    uzak_orta = (np.polyval(sol, 0) + np.polyval(sag, 0)) / 2
    ofset = (ARAC_X - yakin_orta) * METRE_X
    saga = (uzak_orta - yakin_orta) * METRE_X
    ileri = 600 * METRE_Y
    aci = np.degrees(np.arctan2(saga, ileri))
    return float(ofset), float(aci)


# İki şeridin arasını yeşile boyar
def koridor_ciz(kare, sol, sag):
    y = np.arange(0, 600, 10)
    sol_kenar = np.column_stack([np.polyval(sol, y), y])
    sag_kenar = np.column_stack([np.polyval(sag, y), y])
    koridor = np.vstack([sol_kenar, sag_kenar[::-1]])
    ekranda = cv2.perspectiveTransform(np.float32([koridor]), GERI_CEVIR)
    boya = np.zeros_like(kare)
    cv2.fillPoly(boya, np.int32(ekranda), (0, 255, 0))
    return cv2.addWeighted(kare, 1, boya, 0.3, 0)


video = cv2.VideoCapture("videolar/virajli_yol.mp4")

if not video.isOpened():
    print("Video açılamadı, dosya yolunu kontrol et")

# İlk kare için başlangıç tahmini: iki dik çizgi
sol = np.array([0, 0, 200])
sag = np.array([0, 0, 400])

while True:
    okundu, kare = video.read()
    if not okundu:
        break
    kare_zamani = time.time()

    kus = cv2.warpPerspective(kare, KUSA_CEVIR, (600, 600))
    maske = serit_rengini_sec(kus)
    yeni_sol = egri_bul(maske, sol)
    yeni_sag = egri_bul(maske, sag)

    bulundu = yeni_sol is not None and yeni_sag is not None
    ofset, aci = 0.0, 0.0
    if bulundu:
        sol, sag = yeni_sol, yeni_sag
        ofset, aci = ofset_ve_aci(sol, sag)
        kare = koridor_ciz(kare, sol, sag)
        yazi = f"Ofset: {ofset:+.2f} m  Aci: {aci:+.2f} derece"
        cv2.putText(kare, yazi, (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)

    veri = {
        "ofset": ofset,
        "aci": aci,
        "serit_bulundu": bulundu,
        "nesneler": [],
    }
    yayinla("algi/serit", veri, kare_zamani)

    cv2.imshow("Surus videosu", kare)
    cv2.imshow("Kus bakisi", kus)
    cv2.imshow("Serit rengi", maske)

    if cv2.waitKey(20) == ord("q"):
        break

video.release()
cv2.destroyAllWindows()