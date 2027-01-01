"""B2. The four ink strata separate under parallax; the last plate becomes the planetary limb."""
from impression import *
class Watershed(Impression):
    def setup(self):
        if self.prepared:return
        super().setup()
        self.etch=self.etch.replace('void main(){',read('anatomy.glsl')+'\nvoid main(){')
        self.etch=self.etch.replace('    pixel=vec4(paper(scene)', '    if(f>10723.5)scene=descent(scene,p,q);\n    pixel=vec4(paper(scene)')
    def entrance(self):
        if self.tongue:return
        # The final sphere takes the same optical axis as the one on the bell's pin.
        pos,b=camera(263.)
        self.surface.use()
        self.run('globe',self.atm,pos=vec(pos),viewX=vec(b[0]),viewY=vec(b[1]),viewZ=vec(b[2]),
                 axis=vec(air(263.)),age=263.,f=10794.,pin=(.5,-.39,1.),W=float(self.w))
        a=self.surface.read(components=3,alignment=1)
        self.upload('Gem',np.frombuffer(a,np.uint8).reshape(self.h,self.w,3))
        self.tongue=True
    def paint(self,f,v):
        if f>=10636:self.entrance()
        super().paint(f,v)
if __name__=='__main__':run(Watershed)
