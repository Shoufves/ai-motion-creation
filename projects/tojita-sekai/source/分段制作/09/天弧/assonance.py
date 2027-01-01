"""B1 / Leaps between places. The shutter only sees the scenery; the eyelash is exposed once."""
from suspension import *
points=[10250,10268,10285,10303,10321,10338,10356,10373,10391]
class Mirror(Float):
    def __init__(self,w):
        super().__init__(w)
        self.scene=self.common+read('negative.frag')
        self.hold=self.common+read('fixed.frag')
    def vista(self,i,t,f):
        self.surface.use()
        self.run('vista',self.scene,station=i,t=float(t),f=float(f),W=float(self.w))
    def expose(self,i,f):
        self.texture.build_mipmaps(max_level=6)
        self.target.use()
        self.run('pin',self.hold,station=i,f=float(f),W=float(self.w))
        return self.read()
    def render(self,f):
        if f<10250:return super().render(f)
        i=int(np.searchsorted(points,f,side='right'))-1
        t0=points[i]
        n=points[i+1]-t0
        p=(f-t0)/n
        if p<.41:
            self.vista(i,p,f)
        else:
            amount=.126+.173*smooth(.43,.71,p)*smooth(1.01,.823,p)
            steps=26 if p<.9 else 9
            if self.w<900:steps=4
            buffer=np.zeros((self.h,self.w,4),'f4')
            for dt in np.linspace(-amount*.5,amount*.5,steps):
                self.vista(i,p+dt/n,f+dt)
                buffer+=np.frombuffer(self.surface.read(components=4,alignment=1),np.uint8).reshape(buffer.shape)
            self.texture.write(np.rint(buffer/steps).astype('uint8').tobytes())
        return self.expose(i,f)
if __name__=='__main__':run(Mirror)
