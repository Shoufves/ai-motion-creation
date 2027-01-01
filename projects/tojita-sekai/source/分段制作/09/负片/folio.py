"""Folio | start square to the page; let the printed horizon become the type baseline."""
from afterglow import *
from roman import master

class Folio(Afterglow):
    def setup(self):
        if hasattr(self,'folio'):return
        super().setup()
        # The same shore crosses the 10990 / 10991 shader boundary.
        self.folio=fresh('streak.glsl').split('vec3 voidfield(')[0]+fresh('expose.glsl')
        self.interior=self.shore+'uniform sampler2D Watershed;\n'+self.folio+shader('hinge.glsl')+shader('dogear.glsl')+shader('origin.frag').replace('Enamel,Watershed;', 'Enamel;')

    def sample(self,f):
        if not 10953<=f<=10990:return super().sample(f)
        self.setup()
        # Keep the surface of the ink legible on the dense strokes.
        dt=.079 if 10961<=f<=10985 else .125
        taps=6 if self.w<=1280 else 9
        return np.rint(np.mean([self.shoot(f+o) for o in np.linspace(-dt,dt,taps)],axis=0,dtype='f4')).astype('u1')

    def title(self,f):
        if not hasattr(self,'typeface'):
            jp,_=typeset()
            self.upload('Names',jp)
            self.upload('English',master(punch))
            tag=page()
            tag=tag[:tag.index('vec3 entrance(')]+fresh('register.glsl')+'\n'+tag[tag.index('    if(f>=11069.5)'):]
            self.typeface=read('field.glsl')+'uniform sampler2D Watershed;\n'+self.folio+tag.replace('Names,English,Watershed,Pliocene','Names,English,Pliocene')
        self.target.use()
        self.run('folio',self.typeface,f=float(f),W=float(self.w))
        return self.read()

if __name__=='__main__':run(Folio)
