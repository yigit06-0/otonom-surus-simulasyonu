from arac.arac import Arac


def duz_gidis():
    arac = Arac()
    arac.hiz = 10.0
    arac.adim(0.0, 0.1)
    print("duz gidis :", round(arac.x, 3), round(arac.y, 3), round(arac.yon, 3))


def direksiyonlu():
    arac = Arac()
    arac.hiz = 10.0

    arac.adim(5.0, 0.1)
    print("1. adim   :", round(arac.x, 3), round(arac.y, 3), round(arac.yon, 3))

    arac.adim(5.0, 0.1)
    print("2. adim   :", round(arac.x, 3), round(arac.y, 3), round(arac.yon, 3))


duz_gidis()
direksiyonlu()