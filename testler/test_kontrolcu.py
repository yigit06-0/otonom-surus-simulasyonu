from kontrol.kontrolcu import direksiyon_hesapla

print(direksiyon_hesapla(-0.12, True, 0.0))
print(direksiyon_hesapla(0.12, True, 0.0))
print(direksiyon_hesapla(0.0, True, 0.0))
print(direksiyon_hesapla(-5.0, True, 0.0))
print(direksiyon_hesapla(0.3, False, 7.5))
