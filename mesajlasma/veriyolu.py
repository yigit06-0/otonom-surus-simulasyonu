import json
import time
import zmq

PORTLAR = {
    "algi": 5551,
    "kontrol": 5552,
    "arac": 5553,
    "arayuz": 5554,
    "guvenlik": 5555,
}

_baglam = zmq.Context.instance()
_yollayanlar = {}


def yayinla(konu, veri, kare_zamani=None):
    modul = konu.split("/")[0]

    if modul not in _yollayanlar:
        soket = _baglam.socket(zmq.PUB)
        soket.bind("tcp://127.0.0.1:" + str(PORTLAR[modul]))
        _yollayanlar[modul] = soket
        time.sleep(0.3)

    zarf = {
        "konu": konu,
        "kaynak": modul,
        "kare_zamani": time.time() if kare_zamani is None else kare_zamani,
        "surum": 1,
        "veri": veri,
    }

    _yollayanlar[modul].send_string(konu + "|" + json.dumps(zarf))


def dinle(konu, geri_cagirim):
    modul = konu.split("/")[0]

    alici = _baglam.socket(zmq.SUB)
    alici.connect("tcp://127.0.0.1:" + str(PORTLAR[modul]))
    alici.setsockopt_string(zmq.SUBSCRIBE, konu)

    while True:
        ham = alici.recv_string()
        zarf = json.loads(ham.split("|", 1)[1])
        geri_cagirim(zarf["veri"])