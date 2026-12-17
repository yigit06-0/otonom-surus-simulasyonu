# otonom-surus-simulasyonu

Laptop üzerinde çalışan modüler bir otonom sürüş simülasyonu. Sistem algı,
kontrol, araç modeli, arayüz ve güvenlik katmanlarından oluşur. Gerçek donanım
kullanılmaz; her şey yazılım içinde simüle edilir.

## Klasör yapısı

```
otonom-surus-simulasyonu/
├── algi/          # Algı: kameradan şerit ve nesne tespiti
├── kontrol/       # Kontrolcü: şerit durumuna göre direksiyon ve hız kararı
├── mesajlasma/    # Modüller arası mesajlaşma katmanı (pyzmq), zarfı ekler
├── arac/          # Araç modeli: hareketi simüle eder, telemetri yayınlar
├── arayuz/        # Operatör arayüzü: telemetriyi gösterir, komut gönderir
├── guvenlik/      # Güvenlik: komutları doğrular, onaylı komutu yayınlar
├── testler/       # Testler
├── dokumanlar/    # Mimari (mesaj sözleşmesi) ve tehdit modeli dokümanları
└── requirements.txt
```

Mesaj formatları için bkz. [dokumanlar/mimari.md](dokumanlar/mimari.md).

## Kurulum

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
