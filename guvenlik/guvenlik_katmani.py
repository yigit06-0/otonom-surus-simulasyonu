import time
from mesajlasma.veriyolu import dinle, yayinla

son_komut_no = 0
YETKILI_ROLLER = {"operator"}


def komut_isle(veri: dict):
    global son_komut_no

    tip = veri.get("tip")
    rol = veri.get("rol")
    komut_no = veri.get("komut_no", 0)
    deger = veri.get("deger", 0.0)
    imza = veri.get("imza", "")

    # 1. Yetki kontrolü (basit iskelet)
    if rol not in YETKILI_ROLLER:
        print(f"[REDDEDİLDİ - YETKİ] Rol: {rol}, Komut: {tip} (#{komut_no})")
        return

    # 2. Replay koruması (komut_no artmalı)
    if komut_no <= son_komut_no:
        print(f"[REDDEDİLDİ - REPLAY] Eski komut_no: {komut_no} (son: {son_komut_no})")
        return

    # 3. İmza kontrolü (2-3. haftada HMAC-SHA256 eklenecek)
    # şimdilik mimari.md gereği boş string kabul ediliyor

    son_komut_no = komut_no
    onayli_veri = {
        "tip": tip,
        "deger": deger,
        "rol": rol,
        "komut_no": komut_no,
        "imza": imza,
    }
    yayinla("guvenlik/onayli_komut", onayli_veri)
    print(f"[ONAYLANDI] {tip} (deger={deger}, rol={rol}, no={komut_no})")


if __name__ == "__main__":
    print("Güvenlik katmanı başlatıldı, 'arayuz/komut' dinleniyor...")
    dinle("arayuz/komut", komut_isle)