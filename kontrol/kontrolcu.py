from mesajlasma.veriyolu import yayinla, dinle

KAZANC = 20.0           # derece / metre
MAKS_DIREKSIYON = 30.0  # derece
HEDEF_HIZ = 10.0        # m/s

son_direksiyon = 0.0


def direksiyon_hesapla(ofset, serit_bulundu, onceki):
    """Saf fonksiyon: ofsete gore direksiyon acisini (derece, + saga) dondurur."""
    if not serit_bulundu:
        return onceki

    direksiyon = -KAZANC * ofset
    direksiyon = max(-MAKS_DIREKSIYON, min(MAKS_DIREKSIYON, direksiyon))
    return direksiyon + 0.0  # -0.0'i 0.0'a cevirir


def serit_geldi(veri):
    global son_direksiyon
    son_direksiyon = direksiyon_hesapla(
        veri["ofset"], veri["serit_bulundu"], son_direksiyon
    )
    yayinla("kontrol/komut", {"direksiyon": son_direksiyon, "hiz": HEDEF_HIZ})


if __name__ == "__main__":
    dinle("algi/serit", serit_geldi)
