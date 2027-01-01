"""Three absences and a single contact. The same view, four sound cuts."""
from site07 import *
import velluto, memory, force, reprise

class Hand(memory.Return):
    def __init__(self,w,ctx):
        Plate.__init__(self,w,ctx)
        self.upload('mitt',memory.glove())
        self.upload('lyric',memory.letters())
        self.upload('petal',rgba(memory.FIRST/'art/petal0.png'))
        self.upload('sky',np.zeros((self.h,w,3),'uint8'),mip=False)
        lines='vec3 poem('+read('receipt.frag').split('vec3 poem(')[1].split('void main()')[0]
        lines=lines.replace('vec3 color=f<9432.?paper:ink;','vec3 color=ink;')
        self.frag=source('reach.frag').replace('// POEM',lines)
    def content(self,f):
        if f<9432:return rgb(TEMP/'Rime'/f'{f}.png')
        if f<9469:return rgb(TEMP/'Evergreen'/f'{f}.png')
        return velluto.Emulsion('Covenant',frame=f).print(f)
    def compose(self,f,im,controls=0):
        if 9399<=f<9503 and controls!=1:
            im=self.content(f)
            if self.w!=1920:im=cv.resize(im,(self.w,self.h),interpolation=cv.INTER_AREA)
        if im is None:im=np.zeros((self.h,self.w,3),'uint8')
        return super().compose(f,im,controls)

class HandOff(velluto.Quartet):
    def __init__(self,w):
        force.Flight.__init__(self,w)
        self.mix=Hand(w,self.c)
        self.held_sky=None

if __name__=='__main__':sample(HandOff)
