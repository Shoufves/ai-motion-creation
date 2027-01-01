"""Surface registration. Render on the existing world, preserving its shutter."""
from site07 import *
from refraction import HandOff
from breath import replace1

class Afterwind(HandOff):
    def sources(self):
        v,g,a,h=super().sources()
        return v,g,a,replace1(h,read('dislocation.glsl'),source('fault.glsl'))

if __name__=='__main__':sample(Afterwind)
