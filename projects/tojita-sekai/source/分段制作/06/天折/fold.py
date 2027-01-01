"""06 / Celestial fault. Frame arguments are absolute 30 fps frame numbers."""
from pathlib import Path
import sys
from math import cos, sin, pi, sqrt, radians
from carve import BASE, OUT, PROD
from chant import expose,gate

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(BASE/'分段制作/03/重构'))
import atelier as at
from atelier import T,S,Z,Y,X,cut,soft,out,roll,rad
import numpy as np

ROOT=OUT.parent
WORK=ROOT/'Work'
WORK.mkdir(parents=True,exist_ok=True)
NAVY='040b26 08194a 143889 4082bb'
ULTRA='060c36 1437a4 3372ea abf4ff'
COLD='040d2e 0951aa 51d5ee f7fcff'
MINT='031843 0786a5 74f2e5 f5ffff'
OPAL='435691 8ccaf0 d5fcfa fffffc'
SKY='1b4078 4a9eec c8f7fb fffbfc'
LACE='060b29 27388b a0d4fd f5fff5'
ROSE='1a103d b40962 ff689c ffe4e4'
CAP='151445 0f285d 2b4a98 a4d3ed'
NEG='f8ffff a6f1f6 2e86db 081f54'
GILT='221744 b15892 ffa5a8 ffffe0'
INK='060b26'
WHITE='f6fff9'
RED='ff376b'
SURF='80fff5'
CREAM='fffce9'

class Press(at.Stage):
    def plate_source(self,name):
        return (HERE/'fold.frag').read_text(encoding='utf8')
    def snapshot(self,key):
        # Do not overwrite the held F7791 print used by the fractured sky.
        if key not in self.texture:
            self.texture[key]=self.c.texture(self.dims,4)
            self.cache[key]=self.c.framebuffer([self.texture[key]])
        self.c.copy_framebuffer(self.cache[key],self.fbo)
        self.fbo.use()
    def tex(self,name):
        if name.startswith('@') and name not in self.texture:
            path=(PROD/'05/Art' if name[1:] in ['Filament','Glaze','FrostA','FrostB','Bolt'] else OUT)/(name[1:]+'.png')
            self.texture[name]=self.loadplate(name,at.read(path))
        return super().tex(name)
    def loadplate(self,name,im):
        h,w=im.shape[:2]
        self.asp[name]=w/h
        t=self.c.texture((w,h),4,im.tobytes())
        t.repeat_x=t.repeat_y=False
        t.build_mipmaps()
        t.filter=at.gl.LINEAR_MIPMAP_LINEAR,at.gl.LINEAR
        t.anisotropy=5
        return t
    def render(self,f,letters=True):
        self.frame=f
        route(self,f)
        if letters:expose(self,f)
        return self.finish()

def disk(s,x,y,r,pal,im='flat',**kw):
    s.flat(im,x,y,2*r,pal,mode=10,**kw)

def moon(s,x,y,r,angle,phase,pal,part=False):
    s.flat('@Filament',x,y,2*r,pal,mode=13 if part else 3,prop=(rad(angle),phase),second='morning',fx=(0,1,.06*cos(rad(angle)),.085))
def orbit(s,x,y,r,tilt,sw,stroke,pal,phase=0.,span=360.,depth=0.,im='@Glaze',thick=False):
    m=T(x,y,depth)@Z(tilt)@X(sw)
    s.draw(im,m,pal,3,(rad(phase),rad(span),r,stroke),(0.,0.,0.,0.),9 if thick else 0,second='morning')

def spark(s,x,y,r,col=WHITE,a=0.,stretch=1.,sharp=True):
    s.flat('@spark' if sharp else '@glint',x,y,2*r,col,a,height=r*2*stretch)

def sky(s,f,pal,x=0,y=0,phase=0,d=1.):
    s.start(INK)
    s.bg('ether',pal,angle=-6,x=x*.085,y=y*.084,size=1.015,mode=1,prop=(x,y,rad(phase),d),second='morning',fx=(-.08,1.,.068*sin(f*.012),.082))

def veil(s,f,x,y,sz,col,ang,op=1.):
    s.flat('crest',x,y,sz,col,ang,fx=(.03,op))

def heavens(s,x,y,r,angle,k,pal=SKY,back=False):
    if back:
        orbit(s,x,y,r*.97,angle,39,.018,pal,phase=14,span=302)
        orbit(s,x,y,r*1.32,angle-31,67,.01,pal,phase=140,span=205)
    s.flat('@dawn',x,y,2*r,pal,angle)
    if k>0:
        disk(s,x,y,.145*r,INK)
        spark(s,x,y,k*r,WHITE,angle,1.17)
        spark(s,x,y,.58*k*r,SURF,angle+45,1.04)

def series(s,f,t0,n,center,r,angle,a0=0,alt=False):
    rng=np.random.default_rng(126 if alt else 77)
    for i in range(n):
        theta=angle+360*i/n+a0
        phase=rad(theta)
        m=cut(f,t0+i%4,t0+9+i%4)
        d=(r+.12*cos(i*10.1))*(1.+.65*(1.-m))
        x,y=center[0]+d*cos(phase),center[1]+d*sin(phase)
        w=rng.uniform(.022,.116)
        col=[WHITE,RED,SURF,WHITE][i%4] if not alt else [INK,RED,ULTRA,INK][i%4]
        if i%3:
            spark(s,x,y,w,col,theta,w*5+.5)
        else:
            disk(s,x,y,w*.36,col)
            orbit(s,x,y,w*.56,theta,26,.003,col)

def first(s,f):
    from tension import negative
    negative(s,f)

def second(s,f):
    from tension import waterline
    waterline(s,f)

def route(s,f):
    if 7440<=f<7524:first(s,f)
    elif 7524<=f<7704:
        from astrolabe import passage
        passage(s,f)
    elif 7704<=f<7792:second(s,f)
    elif 7792<=f<8010:
        from rupture import close
        close(s,f)
    else:raise IndexError(f)

def board(fs,w,name,cols):
    press=Press(w)
    tiles=[]
    for f in fs:
        a=press.render(f)
        tile=at.cv.copyMakeBorder(a,0,20,0,0,at.cv.BORDER_CONSTANT,value=(7,12,24))
        at.cv.putText(tile,'F%d / %.3f'%(f,f/30),(4,tile.shape[0]-5),0,.46,(255,255,255),1,at.cv.LINE_AA)
        tiles.append(tile)
    while len(tiles)%cols:tiles.append(tiles[0]*0)
    at.put(WORK/(name+'.jpg'),np.vstack([np.hstack(tiles[i:i+cols]) for i in range(0,len(tiles),cols)]))

if __name__=='__main__':
    tag,w,cols,*frames=sys.argv[1:]
    board(list(map(int,frames)),int(w),tag,int(cols))
