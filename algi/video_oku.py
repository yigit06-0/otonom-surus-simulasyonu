import cv2

video = cv2.VideoCapture("videolar/duz_yol.mp4")   # videoyu aç

if not video.isOpened():
    print("Video açılamadı, dosya yolunu kontrol et")   

while True:
    okundu, kare = video.read()        # sıradaki kareyi al
    if not okundu:                     # video bitti
        break

    cv2.imshow("Surus videosu", kare)  # kareyi ekranda göster

    if cv2.waitKey(40) == ord("q"):    # 40 ms bekle, q'ya basılırsa çık
        break

video.release()                        # videoyu kapat
cv2.destroyAllWindows()                # pencereyi kapat