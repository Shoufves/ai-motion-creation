"""Draw the engraved crests, eyelid and milled pupil at print resolution."""
from inks import *
from math import sin, cos, pi, atan2
def bez(p,steps=96):
    p=np.array(p,dtype='d').reshape(-1,2)
    ts=np.linspace(0,1,steps)[:,None]
    def seg(a,b,c,d):
        return a*(1-ts)**3+3*b*(1-ts)**2*ts+3*c*(1-ts)*ts**2+d*ts**3
    return np.concatenate([seg(*p[j:j+4])[:-1] for j in range(0,len(p)-3,3)]+[p[-1:]])
def along(p,u):
    d=(p[1:]-p[:-1])
    z=np.r_[0,np.cumsum(np.linalg.norm(d,axis=1))]
    return np.stack([np.interp(u*z[-1],z,q) for q in p.T],-1)

class Paper:
    def __init__(self,w,h,key,scale=2):
        self.rng=np.random.default_rng(key)
        self.k=scale
        self.w=w;self.h=h
        self.plate=np.zeros((h*scale,w*scale,4),np.uint8)
    def paint(self,path,tint,weight=0):
        t=np.uint8(np.clip(tint,0,255))
        col=(int(t),)*3+(255,)
        a=np.rint(path*self.k).astype('i')
        if weight==0:cv.fillPoly(self.plate,[a],col,cv.LINE_AA)
        else:cv.polylines(self.plate,[a],False,col,max(int(self.k*weight),1),cv.LINE_AA)
    def trace(self,path,start,end,tint,belly=1.):
        delta=np.gradient(path,axis=0)
        d=np.stack((-delta[:,1],delta[:,0]),1)/np.maximum(1.e-4,np.linalg.norm(delta,axis=1)[:,None])
        t=np.linspace(0,1,len(path))[:,None]
        d*=(start+(end-start)*t)*.5*(.12+.88*np.sin(np.pi*t)**belly)
        self.paint(np.vstack((path+d,(path-d)[::-1])),tint)
    def arc(self,p,k,start,end):
        self.trace(bez(p),start,end,k,.77)
    def finish(self,filename):
        y,x=np.indices(self.plate.shape[:2],np.float32)
        h,w=y.shape
        l=self.plate[:,:,0]/np.float32(255)
        v=field(h,w,h//4,w//4,self.rng)
        ll=l+.018*v+.024*field(h,w,35,120,self.rng)
        dot=stipple(ll,x,y,8.1,.64)
        self.plate[:,:,0]=np.clip(255*(ll*.80+dot*.2),0,255)
        self.plate[:,:,1]=np.clip(255*ll,0,255)
        self.plate[:,:,2]=255*dot
        stow(filename,self.plate)

def curl(key=0):
    g=Paper(1800,900,299+key)
    rand=g.rng.uniform
    top=bez([1850,610,1514,681,1324,614,1120,386,866,107,729,28,443,110,286,154,198,339,289,389],140)
    root=bez([1850,1035,1482,993,1126,1030,690,916,267,795,123,612,165,510,200,403,252,414,289,389],140)
    lip=bez([1850,840,1211,924,1041,701,793,522,589,346,520,238,406,257,322,271,254,354,289,389],140)
    def strand(y):
        t=np.linspace(0,1,len(root))[:,None]
        curve=(1-y)**2*top+2*y*(1-y)*lip+y**2*root
        curve[:,1]+=np.ravel(np.sin(10*t+.67*y*8+key)*np.sin(pi*t)*10)
        return curve
    last=top
    for y in np.linspace(.0,1,44):
        path=strand(y)
        k=86+31*sin(y*51)+54*cos(y*9)+18*sin(17*y+1)
        g.paint(np.vstack((last,path[::-1])),k)
        last=path
    for i in range(450):
        y=rand(.0,.98)
        a=rand(0.,.87);b=min(.992,a+rand(.026,.52))
        path=along(strand(y),np.linspace(a,b,80))
        k=rand(166,250) if i%4 in [0,1] else rand(3,68)
        g.trace(path,rand(.5,8),rand(.2,4.7),k)
    for i in range(19):
        y=(i+.22)/19
        p=strand(y)
        g.paint(p,12,2.6)
        d=rand(.005,.09)
        g.trace(p[4:-9],5,1,200)
        for j in range(12):
            a=rand(.03,.86)
            g.trace(along(strand(y-d*.091),np.linspace(a,a+.024,11)),3.5,1,246)
    g.paint(top,238,9)
    # Undercut of the great breaker. Irregular crest branches carry the ink outward.
    shade=bez([290,390,272,346,340,298,424,338,615,428,575,706,135,801,-6,828,-40,765,-100,718])
    foot=bez([-100,718,251,963,493,918,982,1030,1465,1070,764,419,540,348,437,316,346,329,290,390])
    g.paint(np.vstack((shade,foot)),25)
    for i in range(200):
        y=rand(.0,1)
        p=shade.copy()
        p[:,0]+=y*np.linspace(0,119,len(p))
        p[:,1]+=y*np.linspace(2,180,len(p))
        j=int(rand(0,len(p)-20));k=int(rand(j+12,len(p)))
        g.trace(p[j:k],rand(.5,6),.9,rand(40,159))
    def hook(pos,angle,L,width,n):
        v=np.array([cos(angle),sin(angle)])
        d=np.array([-v[1],v[0]])
        path=bez([0,0,.33,.01,.33,-.19,.58,-.12,.93,-.06,1.07,.36,.857,.44,.73,.47,.77,.27,.75,.26,.66,.178,.44,.32,.35,.36])
        outer=pos+v*L*path[:,0,None]+d*width*path[:,1,None]
        g.paint(outer,rand(175,253))
        g.paint(outer,12,max(1.,L*.023))
        g.trace(outer[:105]+d*width*.036,3,1,149)
        if n:
            for _ in range(2):
                a=rand(.18,.68)
                hook(pos+v*L*a+d*width*.05,angle+rand(-.57,-.14),L*rand(.3,.56),width*.6,n-1)
    top=top[:375]
    for a in np.sort(np.r_[rand(.17,.34,7),rand(.39,.55,9),rand(.64,.73,5),rand(.75,.86,6),rand(.921,.99,8)]):
        u=along(top,np.array([a-.01,a,a+.01]))
        v=u[2]-u[0];ang=atan2(v[1],v[0])
        k=rand(18,80)*(1+.74*a)*(.7+.5*abs(sin(14*a)))
        hook(u[1],ang+rand(.2,.76),k,k*rand(.65,1.24),1+int(a>.75))
    for a in [.28,.55,.682,.845,.981]:
        u=along(top,np.array([a-.01,a,a+.01]))
        v=u[2]-u[0];ang=atan2(v[1],v[0])
        hook(u[1],ang+rand(.38,.83),rand(102,140),rand(92,181),2)
    for a in np.sort(rand(.02,.94,32)):
        u=along(shade,np.array([a-.01,a,a+.01]))
        v=u[2]-u[0];ang=atan2(v[1],v[0]);k=rand(16,84)
        hook(u[1],ang-.27,k,-k*.81,1)
    for j in range(260):
        t=rand(.08,.96)
        p=along(top,np.array([t]))[0]
        u=p+np.array([-1,-.53])*rand(4,118)
        r=rand(1,4.4)
        cv.ellipse(g.plate,tuple(np.int32(u*g.k)),(int(2*r*g.k),int(r*g.k)),float(22+rand(-21,16)),0,360,(245,255,255,255),-1,cv.LINE_AA)
    g.finish('breakwater')

def gaze():
    # No imported face. The cut is made by an asymmetric upper lid and a pale lower reflection.
    g=Paper(1800,900,2045)
    rand=g.rng.uniform
    a=bez([117,513,439,438,493,154,921,148,1310,143,1463,443,1655,483],180)
    b=bez([117,513,406,486,570,698,881,695,1216,693,1323,607,1655,483],180)
    g.paint(np.vstack([a,b[::-1]]),232)
    for i in range(87):
        h=rand(.003,.56)
        p=(1-h)*a+h*b
        j=int(rand(0,260))
        g.trace(p[j:j+int(rand(6,140))],rand(.6,3.7),.7,rand(144,234))
    g.finish('eyeWhite')
    g=Paper(1800,900,9001)
    inner=bez([96,506,403,484,558,193,915,193,1294,194,1486,452,1656,489],180)
    outer=bez([30,491,465,478,389,103,919,109,1289,114,1413,411,1728,490],180)
    g.paint(np.vstack((inner,outer[::-1])),6)
    g.trace(outer+np.array([8,-13]),18,5,14,.55)
    g.trace(b,32,9,12,.42)
    g.trace(b+np.array([8,15]),5,2,42)
    g.trace(a+np.array([0,-87]),12,1,32)
    for i in range(96):
        u=.004+.51*(i/96.)**2
        p=along(a,np.array([u]))[0]
        k=(1-u*1.68)*rand(.29,1.)*1.14
        v=rand(.27,1.04)
        lash=bez([0,5,-44,-12,-128,-21,-235,-215*v])*k+p
        g.trace(lash,rand(7,44),.1,rand(0,47))
    for i in range(64):
        u=rand(.14,.69)
        p=along(b,np.array([u]))[0]
        k=(1.05-u)*rand(.17,.84)
        lash=bez([0,0,-28,4,-77,56,-117,67])*k+p
        g.trace(lash,rand(3,14),.6,rand(5,40))
    for i in range(36):
        left=rand(130,480)
        g.arc([left,-75,left-6,165,left-126,371,left-348,699],rand(6,123),rand(2,23),1.)
    for i in range(13):
        right=rand(1450,1912)
        g.arc([right,-38,right,211,right+24,252,right+296,488],rand(7,83),rand(4,9),1)
    g.finish('lids')
    g=Paper(850,850,4321)
    u=np.array([425,425])
    cv.circle(g.plate,(850,850),839,(4,4,4,255),-1,cv.LINE_AA)
    cv.circle(g.plate,(850,850),792,(85,85,85,255),-1,cv.LINE_AA)
    for i in range(1250):
        a=rand(0,pi*2)
        c=np.array([cos(a),sin(a)])
        r=rand(99,343)
        end=rand(max(r+13,296),413)
        t=np.linspace(0,1,28)
        d=np.stack((c,c[::-1]*[-1,1]))
        p=np.stack((r+(end-r)*t,rand(-16,26)*np.sin(4*t)+rand(2,7)*np.sin(19*t)),1)@d+u
        g.trace(p,rand(.5,16),rand(.5,6),rand(5,248)*(.79-.22*sin(a)))
    cv.circle(g.plate,(850,850),391,(4,4,4,255),-1,cv.LINE_AA)
    g.finish('iris')

if __name__=='__main__':
    curl()
    if not (ART/'iris.png').exists():gaze()
