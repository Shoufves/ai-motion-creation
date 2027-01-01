"""Three simpler register marks, followed by the unmodified approved six."""
from site07 import *
from fault import Afterwind

class Plates(Afterwind):
    def sources(self):
        v,g,a,h=super().sources()
        old=source('fault.glsl')
        start=old.index('        float age=f-8968.')
        stop=old.index('    }else{\n        float age=f-9126.')
        assert h.count(old)==1
        new=old[:start]+source('trill.glsl')+'\n'+old[stop:]
        return v,g,a,h.replace(old,new)

if __name__=='__main__':sample(Plates)
