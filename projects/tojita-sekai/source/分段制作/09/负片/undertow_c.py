"""Alternate exposure of the inner passage only. The press and type remain B."""
from undertow import *

BEGIN, END = 10965, 11008

class UndertowC(UndertowB):
    def setup(self):
        if hasattr(self,'sprint'): return
        super().setup()
        # Keep both title and approach on the original programs, including their shutter.
        old = 'for(int i=5;i>=0;i--)c=leaf09(c,q,i);'
        gate = 'vec3 voidfield(vec2 p,vec3 ray){'
        patch = fresh('slipstream.glsl')
        assert self.tbase.count(old)==self.tbase.count(gate)==1
        self.sprint = self.tbase.replace(gate,patch+'\n'+gate).replace(old,'c=passage09(c,q);')+self.surface

    def render(self,f):
        if not BEGIN<=f<END: return super().render(f)
        self.setup()
        self.target.use()
        # A short dense exposure for the print with a taper back along its own ray.
        n=23 if self.w>=1200 else 13
        summed=np.zeros((self.h,self.w,3),'f4')
        mass=0.
        for u in (np.arange(n)+.5)/n:
            weight=.10+.19*u+3.4*smooth(.51,.80,u)*smooth(1.,.86,u)
            self.run('rush',self.sprint,f=float(f+(u-.797)*.122),W=float(self.w))
            summed+=self.read().astype('f4')*weight
            mass+=weight
        return np.rint(summed/mass).astype('u1')

if __name__=='__main__': run(UndertowC)
