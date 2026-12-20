from arac.arac import Arac
from mesajlasma.veriyolu import yayinla, dinle
DT=0.1

arac=Arac()


def komut_geldi(veri):
    arac.hiz=veri["hiz"]
    arac.adim(veri["direksiyon"],DT)

    yayinla("arac/telemetri", {
        "x": arac.x,
        "y": arac.y,
        "yon": arac.yon,
        "hiz": arac.hiz,
        "direksiyon": veri["direksiyon"],
        "durum": "gidiyor" if arac.hiz > 0 else "duruyor",
    })

dinle("kontrol/komut",komut_geldi)