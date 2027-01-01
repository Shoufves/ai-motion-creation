"""05 / Ascent. Absolute score frames at 30 fps. Preview only."""
from pathlib import Path
import sys

ROOT05=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT05.parent/'04'/'顺流'))
from current04 import CurrentPress
from press import *
from riptide import trough

BASE05=Path('production/05')
ART,LOOK,WORK,FILM=[BASE05/p for p in ('Art','Review','Work','Film')]
for folder in (ART,LOOK,WORK,FILM):
    folder.mkdir(parents=True,exist_ok=True)
PRIOR=BASE05.parent/'04/Current/Film/TS04_Current.mp4'

class AscentPress(CurrentPress):
    def prelude(self,f):
        if not 5430<=f<5490:raise ValueError(f)
        if self.previous is None:
            self.previous=av.open(str(PRIOR))
            self.stream=self.previous.streams.video[0]
        if self.last!=f-1:
            self.previous.seek(round((f-4320)/30/self.stream.time_base),stream=self.stream)
            self.frames=self.previous.decode(self.stream)
        for pic in self.frames:
            i=4320+round(pic.pts*pic.time_base*30)
            if i<f:continue
            if i!=f:raise ValueError((f,i))
            self.last=f
            self.sample=pic.to_ndarray(format='rgb24')
            if self.dims[0]!=self.sample.shape[1]:
                self.sample=cv.resize(self.sample,self.dims,interpolation=cv.INTER_AREA)
            return
        raise EOFError(f)

    def finish(self):
        return self.sample if self.frame<5490 else super().finish()

    def custom(self,program,nx=1,ny=1,uniforms=None,strips=False,**images):
        if program not in self.passes and (ROOT05/(program+'.frag')).exists():
            def src(name):
                return (ROOT05/name).read_text(encoding='utf8')
            head=src(program+'.glsl') if (ROOT05/(program+'.glsl')).exists() else ''
            def stage(ext):
                path=program+'.'+ext
                if ext=='vert' and not (ROOT05/path).exists():path='plane05.vert'
                text=src(path).replace('//common',head)
                if '//sky05' in text:text=text.replace('//sky05',src('sky05.glsl'))
                return text
            self.passes[program]=self.c.program(vertex_shader=stage('vert'),fragment_shader=stage('frag'))
        super().custom(program,nx,ny,uniforms,strips,**images)

    def tex(self,name):
        if name.startswith('~') and name not in self.texture:
            a=at.read(ART/(name[1:]+'.png'))
            h,w=a.shape[:2]
            self.asp[name]=w/h
            obj=self.c.texture((w,h),4,a.tobytes())
            obj.build_mipmaps()
            obj.anisotropy=8
            self.texture[name]=obj
        return super().tex(name)

def pickup(s,f):
    # Continue the original lens and wake down to the first kick.
    t=(f-5489)/16.
    k=roll(f,5490,5497,2.5)
    lens=(8.353125+1.07*t-.96*k,8.5375+1.64*t-5.1*k,-1.8625-.92*t-1.3*k,4.65625+.7*t-3.65*k)
    focus=(1.72,-.91625-.22*t-.68*k,-.2821875-.045*t+.12*k)
    trough(s,f,lens,focus,204.71+1.17*(f-5489)+1.3*k,.659375-.15*t+.48*k,
           bank=-1.6875-5*t,tilt=-.875-2*t+4*k,height=.424,power=1.27)

def route(s,f):
    if 5430<=f<5490:s.prelude(f)
    elif 5490<=f<5496:pickup(s,f)
    elif 5496<=f<5755:
        from upwell05 import upwell
        upwell(s,f)
    elif 5755<=f<6036:
        from cirrus05 import cirrus
        cirrus(s,f)
    elif 6036<=f<6317:
        from zenith05 import route as zen
        zen(s,f)
    elif 6317<=f<6598:
        from mantle05 import mantle
        mantle(s,f)
    elif 6598<=f<6870:
        from apogee05 import apogee
        apogee(s,f)
    else:raise ValueError(f)

if __name__=='__main__':
    at.LOOK=LOOK
    at.run(route,stage_type=AscentPress)
