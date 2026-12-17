# Mesaj Sözleşmesi

## Genel kural

Bütün mesajlarda **artı (+) işareti sağ yönü** belirtir. Bu kural ofset, açı,
yön ve direksiyon alanlarının hepsinde geçerlidir.

## Zarf

Her mesajın ortak kısmıdır. Mesajlaşma katmanı otomatik ekler.

| Alan         | Tip    | Açıklama                                                        |
|--------------|--------|-----------------------------------------------------------------|
| `konu`       | metin  | Hangi konuya yayınlandı, örn. `"algi/serit"`                    |
| `kaynak`     | metin  | Yayınlayan modül: `algi`, `kontrol`, `arac`, `arayuz`, `guvenlik` |
| `kare_zamani`| float  | Verinin doğduğu karenin zamanı, saniye                          |
| `surum`      | int    | Format sürümü, şimdilik `1`                                     |
| `veri`       | sözlük | Asıl içerik                                                     |

## Mesaj 1 - SeritDurumu

- **Konu:** `"algi/serit"`
- **Yayınlayan:** algı
- **Okuyan:** kontrolcü

| Alan            | Tip   | Birim  | Açıklama                                   |
|-----------------|-------|--------|--------------------------------------------|
| `ofset`         | float | metre  | + sağda, - solda                           |
| `aci`           | float | derece | + şerit sağa kıvrılıyor                    |
| `serit_bulundu` | bool  |        | Bu karede şerit tespit edilebildi mi       |
| `nesneler`      | liste |        | Her eleman: `x`, `y`, `genislik`, `yukseklik` (int, piksel), `guven` (float, 0-1) |

Örnek:

```python
{
    "konu": "algi/serit",
    "kaynak": "algi",
    "kare_zamani": 12.533,
    "surum": 1,
    "veri": {
        "ofset": 0.18,
        "aci": -2.5,
        "serit_bulundu": True,
        "nesneler": [
            {"x": 312, "y": 180, "genislik": 64, "yukseklik": 48, "guven": 0.87},
        ],
    },
}
```

## Mesaj 2 - Telemetri

- **Konu:** `"arac/telemetri"`
- **Yayınlayan:** araç modeli
- **Okuyan:** arayüz

| Alan         | Tip   | Birim  | Açıklama                          |
|--------------|-------|--------|-----------------------------------|
| `x`, `y`     | float | metre  | Başlangıç noktası (0, 0)          |
| `yon`        | float | derece | 0 = ileri, + sağa dönmüş          |
| `hiz`        | float | m/s    |                                   |
| `direksiyon` | float | derece | + sağa                            |
| `durum`      | metin |        | `"duruyor"` veya `"gidiyor"`      |

Örnek:

```python
{
    "konu": "arac/telemetri",
    "kaynak": "arac",
    "kare_zamani": 12.540,
    "surum": 1,
    "veri": {
        "x": 3.42,
        "y": 15.80,
        "yon": 4.0,
        "hiz": 2.5,
        "direksiyon": -1.2,
        "durum": "gidiyor",
    },
}
```

## Mesaj 3 - Komut

- **Akış:** arayüz `"arayuz/komut"` konusuna yayınlar → güvenlik doğrular →
  `"guvenlik/onayli_komut"` konusuna yayınlar.
- **Kontrolcü sadece `"guvenlik/onayli_komut"` konusunu dinler.**

| Alan       | Tip   | Birim | Açıklama                                         |
|------------|-------|-------|--------------------------------------------------|
| `tip`      | metin |       | `"baslat"`, `"dur"`, `"hiz_degistir"`            |
| `deger`    | float | m/s   | Sadece `hiz_degistir` için anlamlı               |
| `rol`      | metin |       | `"operator"` veya `"gozlemci"`                   |
| `komut_no` | int   |       | Her komutta 1 artar, replay koruması için        |
| `imza`     | metin |       | Komutun imzası, başlangıçta boş metin            |

Örnek (arayüzün yayınladığı):

```python
{
    "konu": "arayuz/komut",
    "kaynak": "arayuz",
    "kare_zamani": 12.600,
    "surum": 1,
    "veri": {
        "tip": "hiz_degistir",
        "deger": 3.0,
        "rol": "operator",
        "komut_no": 7,
        "imza": "",
    },
}
```

Örnek (güvenliğin onaylayıp yayınladığı):

```python
{
    "konu": "guvenlik/onayli_komut",
    "kaynak": "guvenlik",
    "kare_zamani": 12.600,
    "surum": 1,
    "veri": {
        "tip": "hiz_degistir",
        "deger": 3.0,
        "rol": "operator",
        "komut_no": 7,
        "imza": "",
    },
}
```

## Sürüm kuralı

Bir alan değişirse değiştiren kişi **önce ekibe duyurur**, **sonra** `surum`
numarasını artırır.
