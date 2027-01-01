"""05 Variation. Frame arguments are absolute, including optional 04 preroll."""
from pathlib import Path
import sys
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ascent05 import AscentPress, at, BASE05, av, cv
from upwell05 import cut, soft, out, roll, sin, cos, pi, hits, cast

HOME = BASE05/'Variation'
ART, LOOK, WORK, FILM = (HOME/n for n in ('Art','Review','Work','Film'))
for folder in (ART, LOOK, WORK, FILM):
    folder.mkdir(parents=True,exist_ok=True)
WAV = at.BASE/'PV/edit/Tojita_Sekai.wav'

class Variation(AscentPress):
    def clear_relief(self):
        self.fbo.color_mask=(False,False,False,False)
        self.fbo.clear(depth=1.)
        self.fbo.color_mask=(True,True,True,True)
        self.fbo.use()
        self.sheet(True)

    def tex(self,name):
        if name.startswith('^') and name not in self.texture:
            # Keep the plates for at most two adjacent pages, even on a long render.
            if sum(k.startswith('^') for k in self.texture)>=13:
                old=next(k for k in self.texture if k.startswith('^'))
                self.texture.pop(old).release()
            a=at.read(ART/(name[1:]+'.png'))
            h,w=a.shape[:2]
            tex=self.c.texture((w,h),4,a.tobytes())
            tex.repeat_x=tex.repeat_y=False
            tex.build_mipmaps()
            self.texture[name]=tex
        return super().tex(name)

    def prelude(self,f):
        if not 5430<=f<5490:raise ValueError(f)
        if self.previous is None:
            self.previous=av.open(str(BASE05.parent/'04/Tide/Film/TS04_Tide.mp4'))
            self.stream=self.previous.streams.video[0]
        if self.last!=f-1:
            self.previous.seek(round((f-4320)/30/self.stream.time_base),stream=self.stream)
            self.frames=self.previous.decode(self.stream)
        for pic in self.frames:
            n=4320+round(pic.pts*pic.time_base*30)
            if n<f:continue
            if n!=f:raise ValueError((n,f))
            self.sample=pic.to_ndarray(format='rgb24')
            if self.dims[0]!=self.sample.shape[1]:
                self.sample=cv.resize(self.sample,self.dims,interpolation=cv.INTER_AREA)
            self.last=f
            return
        raise EOFError(f)

    def finish(self):
        if getattr(self,'in_wave',False):
            self.in_wave=False
            return at.Stage.finish(self)
        return super().finish()

    def custom(self,program,nx=1,ny=1,uniforms=None,strips=False,**images):
        if program not in self.passes and (HERE/(program+'.frag')).is_file():
            def read(name):
                p=HERE/name
                return (p if p.exists() else HERE.parent/name).read_text(encoding='utf8')
            def stage(suffix):
                path=program+'.'+suffix
                if suffix=='vert' and not (HERE/path).exists():
                    path={'ledge':'zen_ridge05.vert','fountain':'borealis05.vert',
                          'cambium':'veins05.vert','sleet':'drift05.vert',
                          'summit':'corolla05.vert'}.get(program,'plane05.vert')
                text=read(path).replace('//sky05',read('sky05.glsl'))
                if '//paper' in text:text=text.replace('//paper',read('paper.glsl'))
                if '//fold' in text:text=text.replace('//fold',read('fold.glsl'))
                return text
            self.passes[program]=self.c.program(vertex_shader=stage('vert'),fragment_shader=stage('frag'))
        super().custom(program,nx,ny,uniforms,strips,**images)

def tide(s,f):
    # 04 may draw this pass directly before 5490 using the same lens.
    s.in_wave=True
    t=f-5490
    low=hits(f,(5496,5509,5518,5527,5535,5544,5553,5562,5570,5579,5588,5596,5605),5.5,2.21)
    rise=.51*t+.005*max(0,t)**2+low*2.16
    shift=soft(f,5495,5538)
    reach=soft(f,5512,5544)
    cam=(.13*sin(.071*t)*shift+.26*reach,.24+.11*sin(.070*t)+.13*reach,-.033+.074*sin(.067*t),1.47)
    params=dict(cam=cam,jet=(rise,shift,low,reach))
    s.start('125bbb')
    cast(s,'inlet',params)
    s.sheet(True)
    if f>=5513:
        ledges(s,cam,rise-36.,f,0)
    for side in (-1.,1.):
        for layer,n,ny in [(0,1,130),(1,32,5),(2,470,1)]:
            cast(s,'breaker',dict(params,side=side,layer=layer,num=float(n)),
                 (338,262,13)[layer],ny*n*(2 if layer else 1),(ny,) if layer else False)
    s.sheet()

def ledges(s,cam,z,f,band):
    c=hits(f,(5535,5544,5553,5562,5570,5579,5588,5597,5605),4.2,2.1)
    u=dict(cam=cam,ride=(z,soft(f,5512,5544),c,soft(f,5588,5619)),phase=band)
    for i,n,nx,ny in [(0,13,197,18),(1,104,115,1),(2,19,36,34)]:
        cast(s,'isobars',dict(u,layer=i,num=float(n)),nx,n*ny*2,(ny,),frost='~FrostA')

def ladder(s,f):
    from upwell05 import streaks
    a=out(f,5534.84,5543,2.38)
    j=soft(f,5541,5578)
    k=soft(f,5577,5611)
    end=roll(f,5597,5614,2.1)
    t=cut(f,5535,5614)
    notes=hits(f,(5535,5544,5553,5562,5570,5579,5588,5597,5605),4.2,2.1)
    z=5.64+35.12*t+3.09*notes+13.6*end
    cam=(.24+.29*a-.91*j+.49*k,.37-.18*a+.14*j-.28*k,-.03+.18*j-.38*k,1.47)
    u=dict(cam=cam,ride=(z,t,notes,k),page=0)
    s.start('0c4dc2')
    cast(s,'inlet',dict(cam=cam,jet=(z+36.,1.,notes,1.)))
    streaks(s,u,440,0)
    s.sheet(True)
    ledges(s,cam,z,f,1)
    s.sheet()
    streaks(s,u,144,1)

def scene(s,f):
    if 5430<=f<5490:s.prelude(f)
    elif 5490<=f<5535:tide(s,f)
    elif 5535<=f<5614:ladder(s,f)
    elif 5614<=f<5755:
        from hoar import hoar
        hoar(s,f)
    elif 5755<=f<6036:
        from samara import samara
        samara(s,f)
    elif 6036<=f<6317:
        from sidereal05 import expose
        expose(s,f)
    elif 6317<=f<6598:
        from facets import facets
        facets(s,f)
    elif 6598<=f<6870:
        from noon import noon
        noon(s,f)
    else:raise ValueError(f)

def route(s,f):
    from impress import expose
    expose(s,f,scene)

if __name__=='__main__':
    at.LOOK=LOOK
    at.run(route,stage_type=Variation)
