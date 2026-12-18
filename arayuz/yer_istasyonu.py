import threading
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from mesajlasma.veriyolu import dinle, yayinla

app = FastAPI()

son_telemetri = {
    "x": 0.0,
    "y": 0.0,
    "yon": 0.0,
    "hiz": 0.0,
    "direksiyon": 0.0,
    "durum": "duruyor",
}
komut_sayaci = 0


class KomutIstegi(BaseModel):
    tip: str          # "baslat", "dur", "hiz_degistir"
    deger: float = 0.0
    rol: str = "operator"


def telemetri_guncelle(veri: dict):
    global son_telemetri
    son_telemetri = veri


@app.on_event("startup")
def baslat_dinleyici():
    t = threading.Thread(
        target=dinle, args=("arac/telemetri", telemetri_guncelle), daemon=True
    )
    t.start()


@app.get("/", response_class=HTMLResponse)
def ana_sayfa():
    return """
    <!DOCTYPE html>
    <html lang="tr">
    <head>
        <meta charset="UTF-8">
        <title>Yer İstasyonu</title>
    </head>
    <body style="font-family: sans-serif; padding: 20px;">
        <h2>Otonom Sürüş Yer İstasyonu (İskelet)</h2>
        <div id="telemetri" style="margin-bottom: 20px; padding: 10px; border: 1px solid #ccc;">
            Telemetri bekleniyor...
        </div>

        <label>Rol:
            <select id="rol">
                <option value="operator">operator</option>
                <option value="gozlemci">gozlemci</option>
            </select>
        </label><br><br>

        <button onclick="komutGonder('baslat', 0)">Başlat</button>
        <button onclick="komutGonder('dur', 0)">Dur</button>
        <input id="hiz" type="number" value="2.5" step="0.5" style="width: 70px;">
        <button onclick="komutGonder('hiz_degistir', Number(document.getElementById('hiz').value))">
            Hız Değiştir
        </button>

        <p id="durum"></p>

        <script>
            async function telemetriAl() {
                const res = await fetch('/telemetri');
                const veri = await res.json();
                document.getElementById('telemetri').innerText = JSON.stringify(veri, null, 2);
            }
            async function komutGonder(tip, deger) {
                const rol = document.getElementById('rol').value;
                const res = await fetch('/komut', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({tip, deger, rol})
                });
                const sonuc = await res.json();
                document.getElementById('durum').innerText = 'Gönderildi: ' + JSON.stringify(sonuc);
            }
            setInterval(telemetriAl, 500);
        </script>
    </body>
    </html>
    """


@app.get("/telemetri")
def telemetri_getir():
    return son_telemetri


@app.post("/komut")
def komut_gonder(istek: KomutIstegi):
    global komut_sayaci
    komut_sayaci += 1
    veri = {
        "tip": istek.tip,
        "deger": istek.deger,
        "rol": istek.rol,
        "komut_no": komut_sayaci,
        "imza": "",
    }
    yayinla("arayuz/komut", veri)
    return {"durum": "yayinlandi", "veri": veri}