"""天折 / 失重. Frame arguments are absolute, layout in screen heights from top left."""
import sys
from pathlib import Path
from math import sin, cos, pi, exp

HERE=Path(__file__).resolve().parent
BASE=HERE.parents[2]
V=HERE.parents[1]/'05'/'变奏'
sys.dont_write_bytecode=True
sys.path.insert(0,str(V))
from variation import Variation, at, cut,soft,out,roll,cast
from noon import paint as noon_paint
from upwell05 import PAPER
import numpy as np
import cv2 as cv

ROOT=Path('production/06/Reverse')
ART,LOOK,WORK=(ROOT/p for p in ('Art','Review','Work'))
OLD=ROOT.parents[1]/'Polish/Film/Variation.mp4'
WAV=BASE/'PV/edit/Tojita_Sekai.wav'
START,END=6870,7440

def bell(f,c,w):
    return exp(-((f-c)/w)**2)

class Reverse(Variation):
    """A private ModernGL context. Keep a single owner on the creating thread."""
    def __init__(self,width=1920,height=1080):
        self.size=(width,height)
        super().__init__(width)
        self.materials={}

    def tex(self,name):
        if name.startswith('!') and name not in self.texture:
            img=at.read(self.materials.get(name,ART/(name[1:]+'.png')))
            img[:,:,:3]=np.uint8((img[:,:,:3].astype(np.uint16)*img[:,:,3:]+127)//255)
            t=self.c.texture((img.shape[1],img.shape[0]),4,img.tobytes())
            t.repeat_x=t.repeat_y=False
            t.build_mipmaps()
            t.anisotropy=8
            self.texture[name]=t
        return super().tex(name)

    def custom(self,program,nx=1,ny=1,uniforms=None,strips=False,**images):
        if program not in self.passes and (HERE/(program+'.frag')).is_file():
            def read(file):
                return file.read_text(encoding='utf8')
            def stage(ext):
                path=HERE/(program+'.'+ext)
                src=read(path if path.exists() else V.parent/'plane05.vert')
                src=src.replace('//sky05',read(V.parent/'sky05.glsl'))
                src=src.replace('//paper',read(V/'paper.glsl'))
                return src
            self.passes[program]=self.c.program(vertex_shader=stage('vert'),fragment_shader=stage('frag'))
        super().custom(program,nx,ny,uniforms,strips,**images)

    def render(self,f):
        if not START<=f<END:raise ValueError(f)
        self.frame=int(f)
        if f<6879:
            # Extend the page-11 camera through the bass pickup. The dust field retains its depth.
            dt=f-6870
            noon_paint(self,dict(cam=(-.079,.074,.03,1.6),
                ride=(20.79+.01*dt-.00029*dt**2,1.+dt/62.,1.,11.),wave=(1.,1.,1.,1.),page=11),f)
            if dt>0:
                self.pull()
                caesura(self,f)
        elif f<7160:
            caesura(self,f)
        else:
            from fold06 import inside
            inside(self,f)
        img=self.finish()
        return img if self.dims==self.size else cv.resize(img,self.size,interpolation=cv.INTER_AREA)

def portrait(s,foot,zoom):
    s.sheet()
    s.c.enable(at.gl.BLEND)
    s.c.blend_func=at.gl.ONE,at.gl.ONE_MINUS_SRC_ALPHA
    try:
        for i,n in ((1,'Far'),(0,'Torso'),(2,'Cap'),(3,'Curl'),(4,'Near'),(5,'Rim')):
            s.custom('alba',130,96,dict(stand=(*foot,zoom,0.),cel=i),
                     portrait='!Leeward'+n,paint='~Glaze',filament='~Filament')
    finally:
        s.c.disable(at.gl.BLEND)
        s.c.blend_func=at.gl.SRC_ALPHA,at.gl.ONE_MINUS_SRC_ALPHA

def caesura(s,f):
    a=out(f,6878.65,6896,2.96)
    b=soft(f,6884,6964)
    c=soft(f,6941,7050)
    d=soft(f,7014,7049)
    slip=.104*out(f,6878.63,6883,2.37)-.047*soft(f,6884,6901)+.051*c
    rise=.314*a+.032*b-.134*c
    travel=.12*b+.15*c+.006*max(0.,f-6878)**.55
    dark=.482*a+.146*b+.19*c
    pitch=.03-.066*b+.087*c
    seam=out(f,6878.8,6887,2.4)*(1.-.79*soft(f,6885,6912))+.15*b+.65*c
    split=soft(f,6964,7054)
    u=out(f,7049.63,7064,2.59)
    v=soft(f,7052,7165)
    w=roll(f,7113,7160,2.34)
    if f>=7050:
        rise=.084+.16*u+.185*v
        pitch=.136+.064*v
        travel+=.21+.174*u+.63*v
        slip+=.073*u
        dark=.85+.12*v
    if f>=6879:s.start('f5ffff')
    cast(s,'rift',dict(force=(slip,seam,travel,split),lens=(rise,pitch,dark,a),
                       turn=(float(f>=7050),u,v,w)),city='citadel',mist='crest',high='Azure',lead='proof')
    if f<6879:return
    if f<7050:
        # The dolly clears the first plane, then rests. No pose keys or hair deformation.
        lift=out(f,6878.75,6901,2.76)
        z=.582+.205*roll(1.-lift,0.,1.,2.8)
        portrait(s,(956.,1083.+(1.-lift)*727.),z)
    else:
        zoom=1.11+.123*u+.23*v
        portrait(s,(71.-103.*u-415.*v-479.*w,566.+zoom*(564.-106.*v)),zoom)
