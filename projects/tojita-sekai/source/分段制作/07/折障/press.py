"""The back of the sky. F means the absolute frame in the master, Y is up."""
from pathlib import Path
import sys
from math import sin,cos,pi,sqrt,atan2,exp
import numpy as np
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(HERE.parents[1]/'06/天折'))
from fold import Press,at,T,S,X,Y,Z,rad,cut,roll,soft,out,disk,orbit,spark,sky,veil
from fold import INK,WHITE,CREAM,SURF,RED,OPAL,LACE,SKY,CAP,NAVY,NEG,ULTRA,COLD,MINT,ROSE
import moderngl as gl

DEST=Path('production/07/Prism/Break')
PROD=DEST.parents[2]
DEST.mkdir(exist_ok=True,parents=True)
MIX=ROOT/'PV/edit/Tojita_Sekai.wav'
F0,F1=8845,9420
B=tuple(round((294.859+i*60/205)*30) for i in range(67))
ECRU='d0d7ff d7fafa f8fcfa fffdff'
FIZ='021333 07337f 177af4 c8efff'
SAKURA='140c3e e51e58 ff8e99 fff3ea'
ROUGE='fa2361'
TEAL='21e9cf'
ROYAL='1241bf'
MORNING='071239 2c69ce 91d6ff fff6fa'
PAPER='6076bd 95cbff e6f9ff fffce9'
DUSK='060d30 0b1a62 144aba 529cf3'
SLATE='061030 122655 345590 95d3ff'
GHOST='fff9ec c8f6ff 068de1 001452'
PALE='f1f8fa'
COAST='0b1534 00839e 6ae6f7 fffff3'
MELT='0c0b25 252565 c73a7d ff929c'
W=16/9
SEAM=(.2488888889,.1)
def u(f,i,n):return cut(f,B[i],B[i+n])
def run(f,i,n):
    # The path keeps ground speed through a short shuttered pickup each beat.
    return .52*u(f,i,n)+.48*sum(out(f,b-.43,b+5.8,2.35) for b in B[i:i+n])/n
def hit(f,lo=0,hi=56,h=5):
    return max((max(0,1.-(f-b)/h)**1.5 for b in B[lo:hi] if 0<=f-b<h),default=0)

class Paper(Press):
    def plate_source(self,name):
        base=super().plate_source(name)
        return base.replace('vec4 I=texture(ink,uv);','''vec4 I=texture(ink,uv);
        if(mode==41){
            if(I.a<.38)discard;
            color=vec4(mix(I.rgb,tri(dot(I.rgb,vec3(.32,.57,.11))),prop.x),1.);return;
        }''')
    def __init__(self,w):
        super().__init__(w)
        self.custom={}
        self.flying=(0,0,0,0)
        self.pivot=(0,0)
        self.detune=0.
    def tex(self,name):
        if name in ('Carriage','Press','Beam') and name not in self.texture:
            self.texture[name]=self.loadplate(name,at.read(PROD/'01/Final04/art'/(name+'.png')))
        if name in ['stem','petal01','impact'] and name not in self.texture:
            paths={'stem':PROD/'01/Final04/art/Stem.png','petal01':PROD/'01/Final03/Film/art/petal1.png',
                   'impact':DEST.parent/'Rise/Impact_F8844.png'}
            a=at.read(paths[name])
            if name=='stem':
                q=a[:,:,:3].astype('f')
                k=np.clip((245-np.minimum(q[:,:,0],q[:,:,2])+q[:,:,1])/203.,0.,1.)
                a[:,:,:3]=np.clip((q-(1.-k[:,:,None])*np.array([255,0,255]))/np.maximum(.03,k[:,:,None]),0,255)
                a[:,:,3]=np.uint8(255*k)
            elif name=='petal01' and a[:,:,3].min()>100:
                a[:,:,3]=np.uint8(255*np.clip((a[:,:,0].astype('f')-42)/102.,0,1))
            self.texture[name]=self.loadplate(name,a)
        if name.startswith('~') and name not in self.texture:
            f=DEST/(name[1:]+'.png')
            if not f.is_file():raise FileNotFoundError(f)
            self.texture[name]=self.loadplate(name,at.read(f))
        return super().tex(name)
    def print(self,label,samplers,**values):
        if label not in self.custom:
            vs='#version 330\nout vec2 st;void main(){st=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(2.*st-1.,0.,1.);}'
            fs=(HERE/'ink.glsl').read_text(encoding='utf8')+'\n'+(HERE/(label+'.frag')).read_text(encoding='utf8')
            p=self.c.program(vertex_shader=vs,fragment_shader=fs)
            self.custom[label]=(p,self.c.vertex_array(p,[]))
        p,va=self.custom[label]
        self.sheet(False)
        for j,(key,name) in enumerate(samplers.items()):
            p[key]=j
            self.tex(name).use(j)
        for k,v in dict(f=float(self.frame),**values).items():
            if k in p:p[k]=v
        va.render(vertices=3)
    def render(self,f):
        self.frame=f
        self.flying=(0,0,0,0)
        self.pivot=(0,0)
        self.detune=0.
        if f<B[16]:
            from stamp import route
        elif f<B[32]:
            from frieze import route
        else:
            from crown import route
        route(self,f)
        self.pull()
        self.print('varnish',dict(pic='proof'),drag=self.flying,focus=self.pivot,split=self.detune)
        return self.finish()

def petal(s,x,y,w,a,turn=0.,printink=0.,lip=False):
    m=T(x,y)@Z(a)@X(turn)@S(w*.5,w*.273,1)
    if lip:
        s.draw('petal01',T(.012,-.021)@m,INK)
        s.draw('petal01',m@S(1.038,1.075,1),WHITE)
    s.draw('petal01',m,'440a33 de2655 ff6f8c fff5c4',mode=41,prop=(printink,))

def star(s,x,y,r,spin=0,stretch=1.,im=WHITE,lip=ROUGE):
    spark(s,x,y,r*1.52,lip,spin,stretch)
    spark(s,x,y,r*1.19,INK,spin,stretch)
    spark(s,x,y,r,im,spin,stretch)
    spark(s,x,y,r*.51,im,spin+45,stretch*.92)

def blade(s,M,xy,span,width,angle,pal,slot=0):
    A=M@T(xy[0],xy[1])@Z(angle)@S(span*.5,width*.5,1.)
    s.draw('@Glaze' if slot else 'spill',A,pal,mode=5,prop=(.51,),second='morning')

def bloom(s,M,scale,openness,tones=None,rot=0.,layers=2,tear=0.,burst=0.):
    # A bent and pleated perianth. The mouth of each petal travels independently.
    if tones is None:tones=[SAKURA,ROSE,ROSE,SAKURA,ROSE]
    N=5
    base=M@S(scale)
    for row in reversed(range(layers)):
        for j in range(N):
            v=j+row*5
            d=(1.+.072*sin(v*2.4))*(1.-.21*row)
            theta=rot+j*72.+row*36+4.*sin(v*4.)+burst*17*sin(v*4.3)
            angle=.13+1.30*(1.-openness)-.088*row+.13*cos(v*3.1)
            offset=tear*(.73+.27*cos(v*7.08))
            m=base@Z(theta)@T(.16*tear*sin(v*2.4),offset,offset*.53*cos(v*1.16))@Y(8.+13*sin(v*.744)+burst*54)
            s.draw('petal'+str(v%3),m,tones[(j+row)%len(tones)],1,
                   (d,.49-.09*row,angle,1.49*v),(.16+.24*sin(v*3.)-.48*openness,.06*row),fx=(.015,1.1))
    for j in range(21):
        m=base@Z(rot+j*(360./21)+12.*sin(j*.17))
        s.draw('anther',m,[OPAL,ROSE,MINT][j%3],2,(.14+.04*cos(j),.1+.076*sin(j*2.77),.086,j),(.076,.39))
def scatter(s,f,x,y,theta,size,count,opening,colors=(MINT,SAKURA,OPAL),seed=82):
    rng=np.random.default_rng(seed)
    for j in range(count):
        a=theta+360*j/count+rng.uniform(-16,16)
        r=rng.uniform(.7,1.4)*size*(1+.16*cos(a*.21))
        m=T(x,y)@Z(a)@T(0,r)@Z(-17+opening*57*sin(j*2.4))@Y(46+29*cos(j*2.7)+42*opening)
        w=(.6+.4*opening)*rng.uniform(.087,.35)
        s.draw('petal'+str(j%3),m,colors[j%len(colors)],1,(w,.33*w,.22+.52*opening,2.35*j),(.11,.012))

def haze(s,f,x,y,rotation=0,bright=True):
    col=PAPER if bright else DUSK
    s.start(WHITE if bright else INK)
    s.bg('Azure',col,rotation,x=x*.18,y=y*.09,size=1.04,fx=(.005,1.3))
    for j in range(2):
        a=rotation-6+189*j
        m=Z(a)@T(-.75-.145*cos(f*.02)+x*.27, -1.11+.14*y)
        s.draw('crest',m@S(2.57,1.44,1.),MORNING if bright else FIZ)
