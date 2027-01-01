"""Afterglow | local 09 coda, absolute master frames. Reuse the shot up to the paper cut."""
from pathlib import Path
import sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'折锋'))
from shear import *
from cadenza import punch
from uncial import engraving
stage=base/'09/Afterglow'
frame.home=stage
frame.work,frame.review,frame.film=[stage/k for k in ('Work','Review','Film')]
frame.reset()
home,work,review,film=stage,frame.work,frame.review,frame.film

def fresh(n):
    return (Path(__file__).resolve().parent/n).read_text(encoding='utf8')

def page():
    parent=src('signature.frag')
    return (parent.split('float pr(')[0]+fresh('waist.frag')+'\n'+parent[parent.index('// The two paper edges'):])

class Afterglow(Shear):
    def setup(self):
        if hasattr(self,'silver'):return
        super().setup()
        self.silver=fresh('streak.glsl')
        self.interior=self.shore+self.silver+shader('hinge.glsl')+shader('dogear.glsl')+shader('origin.frag')
    def title(self,f):
        if not hasattr(self,'typeface'):
            jp,_=typeset()
            self.upload('Names',jp)
            self.upload('English',engraving(punch))
            self.typeface=read('field.glsl')+self.silver+page()
        self.target.use()
        self.run('heading',self.typeface,f=float(f),W=float(self.w))
        return self.read()

if __name__=='__main__':run(Afterglow)
