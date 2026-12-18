import time
from mesajlasma.veriyolu import yayinla

while True:                       
    veri = {
        "ofset": 0.0,              # şerit ortasından uzaklık (metre)
        "aci": 0.0,                # şeridin açısı (derece)
        "serit_bulundu": True,     # şerit görüldü mü görülmedi mi
        "nesneler": [],            # görülen araçlar 
    }
    yayinla("algi/serit", veri)   
    print("gönderildi:", veri)     
    time.sleep(0.1)                