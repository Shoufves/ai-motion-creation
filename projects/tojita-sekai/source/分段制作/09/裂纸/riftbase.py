"""Rift: scoped output, and the accepted plates up to the last frame of A2."""
import os,sys
from pathlib import Path
srcdir=Path(__file__).resolve().parent
outdir=Path('production/09/Rift')
sys.path.insert(0,str(srcdir.parent/'天弧'))
import frame
frame.home=outdir
frame.work,frame.review,frame.film=(outdir/d for d in ('Work','Review','Film'))
frame.reset()
from headlong import *
def src(n):return (srcdir/n).read_text(encoding='utf-8')
class Verse(FallPass,Trace):
    def __init__(self,w):
        super().__init__(w)
        assert 'c=words(c,p);' in self.screen and 'c=chorus(c,p,h);' in self.ink
        self.screen=self.screen.replace('c=words(c,p);','')
        self.ink=self.ink.replace('c=chorus(c,p,h);','')
        self.voices=read('field.glsl')+src('breath.frag')
        self.cant=read('field.glsl')+read('cantus.frag').replace(
            'float w=min(size*.027,.004);','float w=min(size*.032,.0044);')
    def caption(self,f,rgb):
        if not (10121<=f<10383 or 10406<=f<10925):return rgb
        self.texture.write(np.dstack((rgb,np.full(rgb.shape[:2],255,'u1'))).tobytes())
        self.texture.build_mipmaps(max_level=6)
        self.target.use()
        if f<10714:
            self.run('reading',self.voices,f=float(f),W=float(self.w))
        else:self.run('cantus2',self.cant,f=float(f),W=float(self.w))
        return self.read()
    def render(self,f):
        assert f<10531
        return self.caption(f,super().render(f))

if __name__=='__main__':run(Verse)
