"""08 Plica Summit: same cameras as Plica, new type and vowel release."""
from hangtime import Chase as Hangtime
from backlight import read, drive
from shoretype import lettering

class Chase(Hangtime):
    def __init__(self,w):
        super().__init__(w)
        a=self.end.index('vec3 fracture(')
        b=self.end.index('vec3 dove(',a)
        self.end=self.end[:a]+read('ligature.glsl')+'\n'+self.end[b:]
        self.upload('cutType',lettering())

if __name__=='__main__':drive(Chase)
