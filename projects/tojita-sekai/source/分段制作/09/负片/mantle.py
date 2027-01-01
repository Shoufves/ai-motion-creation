"""Mantle, a coda study bounded at the first fully exposed へ."""
from folio import *

class Mantle(Folio):
    def setup(self):
        if hasattr(self,'mantle'):return
        super().setup()
        for key,name in [('Butte','Aeolian'),('Port','Underside')]:
            self.upload(key,rgba(art/(name+'.png')))
        self.folio=self.folio.split('vec3 voidfield(')[0]+fresh('mantle.glsl')
        self.interior=self.shore+'uniform sampler2D Watershed;\n'+self.folio+shader('hinge.glsl')+shader('dogear.glsl')+shader('origin.frag').replace('Enamel,Watershed;', 'Enamel;')
        self.mantle=True
    def render(self,f):
        if f>=11071:raise ValueError('The present review stops on the first complete title.')
        return super().render(f)

if __name__=='__main__':run(Mantle)
