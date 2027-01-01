"""A common, full-resolution lettering pass. Never apply a camera shutter to a voiced syllable."""
from watershed import *

class Cantus(Watershed):
    def setup(self):
        if self.prepared:return
        super().setup()
        self.voices=read('field.glsl')+read('intaglio.glsl')+read('cantus.frag')

    def render(self,f):
        if f<10714 or f>10934:return super().render(f)
        self.setup()
        if f<10795:
            # Hand off only the resolved colour of the preceding plate.
            a=self.sampled(f)
            self.texture.write(np.dstack((a,np.full(a.shape[:2],255,'u1'))).tobytes())
        else:
            self.struck(f)
        self.texture.build_mipmaps(max_level=6)
        self.target.use()
        self.run('sounding',self.voices,f=float(f),W=float(self.w))
        return self.read()
if __name__=='__main__':run(Cantus)
