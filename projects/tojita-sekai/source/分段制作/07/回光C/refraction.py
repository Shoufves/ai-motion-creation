"""A real glass region plus a lighting-only receiver for the locked glove."""
from site07 import *
import palm, force, velluto
from breath import replace1

def melt(f):
    a=rgb(TEMP/'Rime'/f'{f}.png')
    glass=rgb(TEMP/'Dewglass'/f'{f}.png')
    assert glass.shape==(232,112,3)
    # Both renders share the very same geometry. Only the droplet and
    # the neck are resolved at the finer path budget.
    y,x=np.mgrid[:232,:112].astype('f')
    key=np.minimum(np.clip((48-abs(x-56))*.088,0,1),np.clip((109-abs(y-116))*.071,0,1))
    roi=a[488:720,296:408]
    roi[:]=np.rint(roi+(glass.astype('f')-roi)*key[...,None]).astype('uint8')
    return a

class Hand(palm.Hand):
    def __init__(self,w,ctx):
        super().__init__(w,ctx)
        self.upload('gobo',np.zeros((540,960,3),'uint8'),mip=False)
        self.upload('bounce',np.zeros((54,96,3),'uint8'),mip=False)
        src=self.frag
        i=src.index('vec3 palmLight')
        j=src.index('void main()',i)
        src=src[:i]+source('suede.glsl')+'\n'+src[j:]
        self.frag=replace1(src,'glove.rgb=vec3(.69,.71,.85)*glove.rgb+palmLight(g,glove.a);',
                          'if(glove.a>.001)glove.rgb=suede(g,glove);')
    def content(self,f):
        im=melt(f) if f<9432 else super().content(f)
        self.light(im)
        return im
    def light(self,im):
        a=cv.resize(im,(96,54),interpolation=cv.INTER_AREA)
        self.tex['bounce'].write(cv.GaussianBlur(a,(11,11),2.1).tobytes())
    def compose(self,f,im,controls=0):
        if 9432<=f<9469 and controls!=1:
            a=rgb(TEMP/'Dapple'/f'{f}.png')
            self.tex['gobo'].write(cv.GaussianBlur(a,(5,5),.96).tobytes())
        if im is not None and not 9399<=f<9503:self.light(im)
        return super().compose(f,im,controls)

class HandOff(velluto.Quartet):
    def __init__(self,w):
        force.Flight.__init__(self,w)
        self.mix=Hand(w,self.c)
        self.held_sky=None

if __name__=='__main__':sample(HandOff)
