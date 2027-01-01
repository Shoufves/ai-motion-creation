"""Reversible sea stage: same timing and near passes as Riptide, one curved datum under the harps."""
from press import ROOT, at, out
from lee04 import LeePress

class SwellPress(LeePress):
    def custom(self,program,nx=1,ny=1,uniforms=None,strips=False,**images):
        f=self.frame
        if program=='loom' and 5053<=f<5123:
            program='loom_on_tide'
            self.armature(program)
            uniforms=dict(uniforms,**field(f))
        if program=='scape':
            self.armature(program)
            uniforms=dict(uniforms,**estuary(f))
        super().custom(program,nx,ny,uniforms,strips,**images)
        if program=='shale' and 4517<=f<4631:
            self.shoal(uniforms,images)
        if program=='shale' and (4912<=f<4960 or 5053<=f<5123):
            self.banks(uniforms,images)

    def armature(self,name):
        if name in self.passes:return
        def source(n):
            return (ROOT/n).read_text(encoding='utf8')
        common=source('shale.glsl')
        hinge=common+source('coastline.glsl')
        if name=='scape':
            hinge=common+source('estuary.glsl')+'\n#define WINDWARD\n'
            frag=source('scape.frag').replace('//common',hinge)
        elif name in ('coastline','shoal'):
            base=source('shale.frag').replace('//common',common+'\n#define main paintWater')
            frag=base+'\n#undef main\n'+source(name+'.frag')
            if name=='shoal':hinge=common
        else:
            original=name.removesuffix('_on_tide')
            frag=source(original+'.frag').replace('//common',common)
            hinge+='\n#define project(w) project(curlBase(w,1.))\n'
        vert=source(name.removesuffix('_on_tide')+'.vert').replace('//common',hinge)
        self.passes[name]=self.c.program(vertex_shader=vert,fragment_shader=frag)

    def banks(self,u,tex):
        self.armature('coastline')
        params=field(self.frame)
        tex=dict(tex,bay='BayRaw',litho='morning',cliff='Chasm',paint='citadel',baseplate='plinth',haze='crest')
        self.sheet(True)
        for sign in (-1.,1.):
            layers=((1,465,125),(2,371,36),(3,375,28))
            if self.frame<4960:layers=layers[:1]
            for layer,nx,ny in layers:
                super().custom('coastline',nx,ny,dict(u,**params,side=sign,slab=layer),**tex)
        self.sheet()

    def shoal(self,u,tex):
        self.armature('shoal')
        wave=soundings(self.frame)
        self.sheet(True)
        for layer in (1,2):
            super().custom('shoal',544,98 if layer==1 else 52,dict(u,**wave,slab=layer),
                           **tex,masonry='Depth',rim='plinth',quay='citadel')
        self.sheet()

def soundings(f):
    if f<4561:
        a=out(f,4516.75,4522,2.5)
        b=out(f,4525.27,4529,3)
        c=out(f,4534.31,4538,3)
        d=out(f,4538.71,4544,2)
        e=out(f,4547.36,4552,3)
        g=out(f,4551.81,4556,3)
        L=.22+.43*a+.23*b-.24*c+.36*d+.16*e-.13*g
        R=.36+.35*a+.044*b+.35*c-.48*d+.29*e+.22*g
        drift=.035*(f-4517)+.35*a+.34*b+.37*c+.70*d+.23*e+.39*g
        return dict(comb=(L,R,drift,1.),crossing=(28.,26.,57.,.0))
    a=out(f,4560.7,4566,3)
    b=out(f,4573.77,4577,3)
    c=out(f,4586.6,4591,3)
    d=out(f,4604.71,4609,3)
    e=out(f,4612.66,4616,3)
    g=out(f,4618.94,4622,2)
    h=out(f,4623.62,4627,3)
    j=out(f,4627.35,4631,3)
    return dict(comb=(.74+.37*a-.34*b-.26*c+.31*d+.45*e-.31*g+.45*h,
                      .91-.38*a+.29*b+.38*c-.52*d+.49*g+.22*h,
                      3.7+.021*(f-4561)+.41*a+.62*b+.97*c+.17*d+.47*e+.44*g+.49*h+.39*j,.46),
                crossing=(.0,13.,16.,j))

def field(f):
    if f<4960:
        a=out(f,4911.7,4917,3)
        b=out(f,4920.4,4925)
        c=out(f,4929.33,4934,3)
        d=out(f,4938,4941)
        e=out(f,4947,4951)
        g=out(f,4955,4959)
        return dict(camber=(.71+.43*a+.51*b-.21*c+.42*d+.36*e-.42*g,
                            .47+.65*a+.18*b+.44*c-.72*d+.71*e+.35*g,38.,12.),
                    veer=(.61*(f-4912)+3.5*a+2.8*c+1.51*e,.38*a+.73*b+.51*c+.63*d+.41*e+.48*g,0.,1.))
    a=out(f,5052.65,5059,3)
    b=out(f,5069.8,5074,2.5)
    c=out(f,5078.58,5084,3)
    d=out(f,5087.44,5091,2)
    e=out(f,5091.56,5096,3)
    g=out(f,5100.5,5104,3)
    h=out(f,5104.6,5109,3)
    return dict(camber=(1.42+.74*a-.49*b+.27*c-.16*d+.34*e+.24*g,
               1.48-.41*a+.13*b+.74*c+.41*d-.29*e+.22*g-.61*h,41.,7.),
              veer=(.34*(f-5053)+2.1*a+1.1*c+2.61*e,.71*a+.29*b+.54*c+.4*e+.71*g,0.,0.))

def estuary(f):
    a=out(f,5192.81,5198,3)
    b=out(f,5201.5,5205,2)
    c=out(f,5210.3,5215,3)
    d=out(f,5218.87,5223,2.3)
    e=out(f,5225.,5229,3)
    g=out(f,5228.11,5232,3)
    h=out(f,5234.23,5239,3)
    j=out(f,5241.,5245,2)
    m=out(f,5245.28,5249,3)
    p=out(f,5251.58,5255,3)
    return dict(tip=(.31+.29*a+.22*b-.36*c+.63*d+.74*e-.81*g+.19*h+.33*j+.36*m-.19*p,
                     .013+.011*b+.093*g+.153*h+.068*j+.31*m+.053*p,
                     .44*(f-5193)+4.*c+5.2*d-.74*h+3.*j, .3*g+.7*h))

def render(draw):
    at.run(draw,stage_type=SwellPress)
