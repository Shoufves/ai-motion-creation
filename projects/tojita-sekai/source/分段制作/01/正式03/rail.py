"""Painted electric local, gantries, wire and pylons. Coordinates: X across, Y forward, Z up."""
from math import sin,cos,pi
import numpy as np
COLORS=['152851','fcfdfb','347ccd','bdd7f2','213e79','839fcb','ffb5ad','f6f4ec','5ba1d9','386198','6bbdad']
N,W,B,I,D,S,R,P,T,H,G=range(11)
def norm(v):
    return np.array(v)/max(np.linalg.norm(v),1e-6)
def ease(a,b,f):
    t=min(1,max(0,(f-a)/(b-a)))
    return t*t*(3-2*t)
class Mesh:
    def __init__(self,name):
        self.name=name
        self.v=[];self.faces=[];self.ink=[]
    def face(self,c,*pts):
        self.faces.append(tuple(range(len(self.v),len(self.v)+4)))
        self.v.extend(pts)
        self.ink.append(c)
    def bar(self,c,p,q,w,h=None):
        p,q=np.array(p),np.array(q)
        axis=norm(q-p)
        t=norm(np.cross(axis,[0,0,1] if abs(axis[2])<.95 else [0,1,0]))*w/2
        z=norm(np.cross(t,axis))*(h or w)/2
        ends=[[a+t+z,a-t+z,a-t-z,a+t-z] for a in (p,q)]
        self.face(c,*ends[0][::-1]);self.face(c,*ends[1])
        for j in range(4):self.face(c,ends[0][j-1],ends[0][j],ends[1][j],ends[1][j-1])
    def box(self,c,x,y,z,w,d,h):
        self.bar(c,(x-w/2,y,z),(x+w/2,y,z),d,h)

# Metres, arclength coordinate s. Build the spiral once, never in screen space.
def smooth(t):
    t=np.clip(t,0,1)
    return t*t*(3.-2.*t)
A=np.arange(-9600,8001)/64.
YAW=.24+.65*smooth((A+19)/48)-.89*smooth((A-29)/43)
XY=np.stack([np.cos(YAW),np.sin(YAW)],axis=1)
XY=np.vstack(([0.,0.],np.cumsum((XY[1:]+XY[:-1])/128.,axis=0)))
XY-=XY[9600].copy()
def angle(s):return float(np.interp(s,A,YAW))
def axis(a):return np.array([cos(a),sin(a),0.])
def point(s,w=0,z=0):
    a=angle(s)
    return np.array([np.interp(s,A,XY[:,0])-w*sin(a),np.interp(s,A,XY[:,1])+w*cos(a),z])
def rot(a):
    return np.array([[cos(a),-sin(a),0.],[sin(a),cos(a),0.],[0.,0.,1.]])
def run(f):
    # 12 m/s at the first exterior view, then continuous acceleration through a raised cosine stop.
    u=min(1,max(0,(f-350)/166.))
    return .40*(min(f,350)-246+83.*(u+sin(pi*u)/pi))
STOP=run(516)+1.25
def rigid(a,length):
    hit=point(a);b=a-length
    for _ in range(3):b-=length-np.linalg.norm(point(b)-hit)
    return b
def between(a,b):
    d=b-a
    return (a+b)*.5,np.arctan2(d[1],d[0])
def poses(f):
    tip=run(f)-1.61
    poses={}
    connectors=[]
    for i in range(3):
        tail=rigid(tip,7.6)
        p,a=between(point(tail),point(tip))
        poses['Saloon %d'%i]=(p,a)
        if i:
            front=p+axis(a)*5.32
            mid,ang=between(front,back)
            poses['Link %d'%i]=(mid,ang)
            connectors.append(np.linalg.norm(front-back))
        back=p-axis(a)*5.32
        for j,s in enumerate((tip,tail)):
            poses['Truck %d%d'%(i,j)]=(point(s),angle(s))
        tip=tail-4.06
    return poses,connectors

def sleeper():
    m=Mesh("Viaduct")
    def band(c,a,b,u,v,z,t):
        p,q=[(point(k,u,z),point(k,v,z),point(k,v,t),point(k,u,t)) for k in [a,b]]
        for i in range(4):m.face(c,p[i-1],p[i],q[i],q[i-1])
    for s in np.arange(-110,STOP,.62):
        t=min(s+.62,STOP)
        band(D,s,t,-1.97,1.97,-1.20,-.48)
        band(W,s,t,-2.10,2.10,-.57,-.34)
        band(S,s,t,-1.67,1.67,-.336,-.237)
        m.bar(H,point(s,-1.17,-.195),point(s,1.17,-.195),.17,.091)
        for k in (-1,1):
            band(N,s,t,.764*k-.068,.764*k+.068,-.157,0.)
            band(P,s,t,.764*k-.044,.764*k+.044,0.,.008)
            band(B,s,t,1.89*k-.055,1.89*k+.055,-.337,-.174)
            band(I,s,t,1.79*k-.18,1.79*k+.18,-1.32,-1.19)
    for s in np.arange(STOP,-109,-15.5):
        x=s-.72
        m.bar(S,point(x,0,-64),point(x,0,-1.15),1.51,1.46)
        m.bar(I,point(x,-.74,-64),point(x,-.74,-1.26),1.15,.15)
        m.box(D,*point(x,0,-62.88),3.49,3.39,2.24)
        m.box(I,*point(x,0,-61.63),3.7,3.6,.33)
        m.box(S,*point(x,0,-63.92),5.15,5.05,.16)
        m.bar(N,point(x,-1.72,-1.49),point(x,1.72,-1.49),1.98,.56)
        for side in [-1,1]:
            if x>STOP-1.5 and side==1:continue
            for w in [-1.24,1.24]:
                p=point(x,w*.35,-8.6)
                for j in range(1,19):
                    a=j*pi/36
                    q=point(x+side*7.75*(1-cos(a)),w*(.35+.65*sin(a)),-8.6+7.53*sin(a))
                    m.bar(I if w<0 else H,p,q,.58,.73)
                    p=q
        for side in [-1,1]:
            m.bar(W,point(x,side*1.99,-.63),point(x,side*1.99,.32),.19)
    for k in [-1,1]:
        m.box(N,*point(STOP-.44,.77*k,.47),.39,.32,1.47)
        m.box(H,*point(STOP-.12,.77*k,.02),.24,.38,.7)
    m.box(N,*point(STOP-.42,0,.92),.46,3.48,.49)
    m.box(R,*point(STOP-.67,0,.91),.079,3.34,.31)
    m.box(R,*point(STOP-.42,0,1.19),.52,3.47,.06)
    return m
def train():
    for i in range(3):
        m=Mesh('Saloon %d'%i)
        box=m.box
        box(N,0,0,.86,10.74,2.51,.42)
        box(B,0,0,1.21,10.83,2.78,.38)
        box(P,0,0,1.93,10.73,2.76,1.15)
        box(I,0,0,2.69,10.68,2.66,.47)
        box(W,0,0,2.95,10.40,2.42,.13)
        box(B,0,0,3.03,9.63,.54,.06)
        for d in [-1,1]:
            box(N,0,1.387*d,2.13,10.48,.049,.97)
            box(T,0,1.416*d,1.74,10.43,.018,.084)
            box(W,0,1.344*d,2.74,10.65,.137,.23)
            for x in [-4.63,-2.32,-1.17,0,1.17,2.32,4.63]:
                box(H,x,1.416*d,2.18,.96,.022,.65)
                box(I,x+.515,1.43*d,2.12,.055,.043,.96)
                m.bar(T,(x-.46,d*1.44,1.92),(x-.19,d*1.44,2.49),.043)
            for x in [-3.48,3.48]:
                box(W,x,1.441*d,1.87,1.18,.065,1.97)
                box(N,x,1.476*d,2.14,.84,.029,.76)
                box(B,x,1.479*d,1.21,1.17,.035,.38)
                box(H,x,1.501*d,1.87,.039,.024,1.93)
        for x in [-3.26,3.26]:
            box(S,x,0,3.087,2.35,1.82,.14)
            box(P,x,0,3.16,2.22,1.70,.071)
            for j in range(6):box(H,x+j*.253-.635,0,3.21,.109,1.05,.029)
        if i!=1:
            k=1 if i==0 else -1
            box(N,k*5.33,0,2.06,.18,2.64,1.52)
            box(H,k*5.43,0,2.2,.042,2.39,.71)
            box(B,k*5.41,0,1.38,.07,2.69,.28)
            box(R if i==2 else B,k*4.98,0,3.026,.28,2.27,.056)
            for y in [-.91,.91]:box(W if i==0 else R,k*5.45,y,1.52,.055,.48,.17)
        yield m
        if i:
            m=Mesh("Link %d"%i)
            m.box(N,0,0,1.66,1.47,1.71,1.98)
            for x in [-.38,-.19,0,.19,.38]:m.box(H,x,0,1.67,.058,1.81,2.04)
            yield m
        for j in (0,1):
            m=Mesh("Truck %d%d"%(i,j))
            m.box(N,0,0,.49,2.03,1.67,.43)
            for x in [-.71,.71]:
                m.box(H,x,0,.337,.16,2.05,.16)
                for y in [-.764,.764]:
                    for k in range(14):
                        a=k*pi/7;b=(k+1)*pi/7
                        def p(t,sg):return (x+.33*sin(t),y+sg*.104,.338-.33*cos(t))
                        m.face(N,p(a,-1),p(a,1),p(b,1),p(b,-1))
                        for sg in [-1,1]:
                            cen=(x,y+.104*sg,.338)
                            m.face(D,cen,p(a,sg),p(b,sg),cen)
            yield m
def camera(f):
    rise=ease(387,463,f)
    glide=ease(246,412,f)
    ts=run(f)
    center=point(ts+14.-24*glide)
    end=point(STOP)-np.array([14.3,0,0])
    center=center*(1-rise)+end*rise
    pitch=.37+.175*glide+(pi/2-.545)*rise
    heading=(-.49+.69*glide)*(1-rise)
    right=axis(heading);along=axis(heading+pi/2)
    fw=cos(pitch)*along-np.array([0.,0.,sin(pitch)])
    up=np.cross(right,fw)
    width=84.+24*ease(249,337,f)-40*ease(361,425,f)+14*rise-9*ease(495,530,f)
    lens=1.04+.58*rise
    return center-fw*lens*width,np.array([right,up,fw]),lens
def project(f,p):
    eye,b,l=camera(f)
    q=b@(p-eye)
    return np.array([.5+l*q[0]/q[2],.5-l*16/9*q[1]/q[2]])
