import json
import time
import zmq

_baglam = zmq.Context.instance()
_yollayan = None


def yayinla(konu, veri):
    global _yollayan
    if _yollayan is None:
        _yollayan = _baglam.socket(zmq.PUB)
        _yollayan.bind("tcp://127.0.0.1:5551")
        time.sleep(0.3)
    _yollayan.send_string(konu + "|" + json.dumps(veri))


def dinle(konu, geri_cagirim):
    alici = _baglam.socket(zmq.SUB)
    alici.connect("tcp://127.0.0.1:5551")
    alici.setsockopt_string(zmq.SUBSCRIBE, konu)
    while True:
        ham = alici.recv_string()
        geri_cagirim(json.loads(ham.split("|", 1)[1]))