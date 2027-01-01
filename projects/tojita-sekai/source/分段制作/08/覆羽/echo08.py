"""Revoice only the lyrics. The reflection becomes its negative at F9899."""
from backlight import read,drive
from summit import Chase as Summit

class Chase(Summit):
    def __init__(self,w):
        super().__init__(w)
        txt=read('echo.glsl')
        a=self.end.index('uniform sampler2D cutType;')
        b=self.end.index('vec3 dove(',a)
        c=self.end.index('vec3 liftword(',b)
        d=self.end.index('// Double exposure',c)
        first,second=txt.split('// Lift')
        self.end=self.end[:a]+first+self.end[b:c]+second+self.end[d:]

if __name__=='__main__':drive(Chase)
