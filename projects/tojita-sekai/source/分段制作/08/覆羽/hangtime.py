"""Extension for the sung ma. Original Plica project and films stay unchanged."""
from plica import Chase as Original
from backlight import read, drive

class Chase(Original):
    def __init__(self,w):
        super().__init__(w)
        original=read('parabola.glsl')
        assert self.end.count(original)==1
        self.end=self.end.replace(original,read('hangtime.glsl'))

if __name__=='__main__':drive(Chase)
