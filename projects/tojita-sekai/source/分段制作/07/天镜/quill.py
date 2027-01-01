"""First pass with the three membranes in the same depth buffer."""
from mantle import *
import mantle
def begin(o):
    t=Mason()
    surge.sprint(t)
    for a in t.blocks:
        j=a[0,5]
        if j in (63.,64.):continue
        if j in (31.,32.,33.,34.):
            a=a.reshape(-1,3,9)
            a=a[a[:,0,3]<4160].reshape(-1,9)
            if not len(a):continue
        if j in (43.,44.,45.) and a[0,6]>4000:continue
        o.blocks.append(a)
    pull(o)
    press(o,33,38)
    redraft(o)
def build():
    o=Mason()
    begin(o);arrest(o)
    return o.get()
class Race(mantle.Race):
    make=staticmethod(build)
if __name__=='__main__':test(Race)
