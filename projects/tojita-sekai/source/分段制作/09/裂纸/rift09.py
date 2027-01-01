from flight09 import *
from cadenza import typeset

class Rift(Paper):
    def title(self,f):
        if not hasattr(self,'typeface'):
            jp,rom=typeset()
            self.upload('Names',jp)
            self.upload('English',rom)
            self.typeface=read('field.glsl')+src('jet.glsl')+src('signature.frag')
        self.target.use()
        self.run('heading',self.typeface,f=float(f),W=float(self.w))
        return self.read()
    def render(self,f):
        if f<10991:return super().render(f)
        self.setup()
        n=14 if 11081<=f<=11088 else 5 if f<11025 or f>11080 else 2
        batch=[self.title(f+t) for t in np.linspace(-.109,.109,n)]
        return np.rint(np.mean(batch,axis=0,dtype='f4')).astype('u1')
if __name__=='__main__':run(Rift)
