"""First person at four historical distances. Never animate the offered bouquet."""
from site07 import *
import memento
import memory
import force

class Vessel(memory.Return):
    meadow="Evergold"
    def __init__(self,w,ctx):
        Plate.__init__(self,w,ctx)
        self.upload('mitt',memory.glove())
        self.upload('lyric',memory.letters())
        self.upload('petal',rgba(memory.FIRST/'art/petal0.png'))
        bare,drop=memento.cannon()
        self.upload('snow',bare)
        self.upload('droplet',drop,mip=False)
        self.upload('remains',memento.last_watch())
        self.upload('token',rgb(ART/(self.meadow+'.png')))
        self.upload('sky',np.zeros((self.h,w,3),'uint8'),mip=False)
        old=read('receipt.frag')
        lines='vec3 poem('+old.split('vec3 poem(')[1].split('void main()')[0]

        lines=lines.replace('vec3 color=f<9432.?paper:ink;','vec3 color=ink;')
        self.frag=source('salver.frag').replace('// POEM',lines)

class Chime(force.Flight):
    def __init__(self,w):
        super().__init__(w)
        self.mix=Vessel(w,self.c)
if __name__=='__main__':sample(Chime)
