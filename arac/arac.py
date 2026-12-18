import math 

class Arac:
    def __init__(self,dingil=2.5):
        self.x=0.0
        self.y=0.0 
        self.yon=0.0  #derece cinsinden
        self.hiz=0.0  # m/s
        self.dingil=dingil  # metre


    def adim(self,direksiyon,dt): 
        direksiyon_rad=math.radians(direksiyon)
        yön_rad=math.radians(self.yon)
        mesafe =self.hiz*dt
        self.x+=mesafe*math.cos(yön_rad)
        self.y+=mesafe*math.sin(yön_rad)
        yon_degisim_rad=(self.hiz/self.dingil)*math.tan(direksiyon_rad)*dt
        self.yon+=math.degrees(yon_degisim_rad)



