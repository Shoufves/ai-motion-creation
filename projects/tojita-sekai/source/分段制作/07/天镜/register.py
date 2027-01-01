"""Final pass over the three near-side vanes. Keep the A route reproducible."""
import recoil
from studio import here
from stride import test

class Chase(recoil.Race):
    def sources(self):
        v,g,a,h=super().sources()
        tip=(here/'bevel.frag').read_text(encoding='utf8')
        g=g.replace('float edge=sin(u*3.14159);',tip+'\nfloat edge=sin(u*3.14159);',1)
        return v,g,a,h

if __name__=='__main__':test(Chase)
