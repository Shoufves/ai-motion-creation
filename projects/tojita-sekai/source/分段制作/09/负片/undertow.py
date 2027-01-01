"""Undertow: a single advancing coordinate for the opening, the press and the type."""
from mantle import *
from roman import master as latin

class Undertow(Mantle):
    release = False

    def setup(self):
        if hasattr(self,'cut'):return
        super().setup()
        self.cut=(self.folio.split('// The printed landscape')[0]+
                  'uniform sampler2D Watershed,Butte,Port;\n'+fresh('fault.glsl'))
        if self.release:
            self.cut='#define RELEASE_EDGES\n'+self.cut
        self.interior=self.shore+self.cut+shader('hinge.glsl')+shader('dogear.glsl')+shader('origin.frag').replace('Enamel,Watershed;', 'Enamel;')
        self.upload('Names',typeset()[0])
        self.upload('English',latin(punch))
        self.tbase=read('field.glsl')+self.cut
        self.label=(page().split('float seed(')[0].replace('Names,English,Watershed,Pliocene','Names,English')+
                    fresh('transit.glsl'))
        self.surface='void main(){vec2 p=(uv-.5)*sz; pixel=vec4(voidfield(p,vec3(p,1.)),1.);}'
        self.printed=self.tbase+self.label

    def sample(self,f):
        if not 10931<=f<=10990:return super().sample(f)
        self.setup()
        dt=.121 if f<10949 else .166
        n=5 if f<10949 else 17 if self.w>=1200 else 8
        return np.rint(np.mean([self.shoot(f+t) for t in np.linspace(-dt,dt,n)],axis=0,dtype='f4')).astype('u1')

    def title(self,f):
        self.target.use()
        self.run('transit',self.printed,f=float(f),W=float(self.w))
        return self.read()

    def render(self,f):
        if f>=11071:raise ValueError('Last review frame is 11070')
        if f<10991:return super().render(f)
        self.setup()
        if f>=11008:return self.title(f)
        views=[]
        self.target.use()
        for dt in np.linspace(-.158,.158,15 if self.w>=1200 else 6):
            self.run('undertow',self.tbase+self.surface,f=f+float(dt),W=float(self.w))
            views.append(self.read())
        return np.rint(np.mean(views,axis=0,dtype='f4')).astype('u1')

class UndertowB(Undertow):
    release = True

if __name__=='__main__':
    run(UndertowB if sys.argv[2].startswith('UndertowB') else Undertow)
