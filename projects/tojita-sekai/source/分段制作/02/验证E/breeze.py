"""Only the free portion of the original hair and hem move. Locked 01 is untouched."""
from blue import *
import figure

def ease(a,b,v):
    q=np.clip((v-a)/(b-a),0,1)
    return q*q*(3.-2.*q)

class Breeze(figure.Cel):
    def __init__(self):
        super().__init__('A')
        self.y,self.x=np.indices((800,560),dtype=np.float32)
    def draw(self,f):
        src=super().draw(f)
        if f<=1020:return src
        image=np.frombuffer(src,'u1').reshape(800,560,4)
        t=f-1020
        x,y=self.x,self.y
        gust=float(ease(0,14,t))
        phase=.097*t+(x-312)*.012
        hair=ease(333,119,x)*ease(302,244,y)
        hem=ease(307,248,x)*ease(320,420,y)*ease(497,442,y)
        wave=28*np.sin(phase+.65)+14*np.sin(phase*.66+.046*y)+16
        fold=12+13*np.sin(.106*t-.017*x)
        dx=gust*(hair*(.4*wave+7*np.sin(phase))+hem*fold*.71)
        dy=gust*(hair*wave+hem*fold)
        return cv.remap(image,np.float32(x+dx),np.float32(y+dy),cv.INTER_LINEAR).tobytes()
