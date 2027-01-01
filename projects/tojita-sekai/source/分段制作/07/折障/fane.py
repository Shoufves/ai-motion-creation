"""The bell of a flower seen lengthwise, then petiolated sculptures in mid-air."""
from press import *
from city import Canopy,Garden,view

class Citron(Canopy):
    def gable(self,m,col,alpha):
        # Bent architectural plates grow on a chord between each stalk and the next.
        u,t=np.meshgrid(np.linspace(-1.,1.,21),np.linspace(.0,1.,54))
        width=(.08+1.31*np.sin(t*2.87)**.77)*(1.-.28*t**5)
        x=u*width
        z=.76*t*t+.32*x*x+.23*x*t*np.sin(7*t+alpha)
        y=.8*t+4.3*t-.33*x*x*t*t
        self.surface(m,np.stack([x,y,z],axis=-1),4,col,True)
        for i in (3,10,17):
            pts=np.stack([x[:,i],y[:,i],z[:,i]],-1)
            self.duct(m,pts,.04*(1.-.8*t[:,i]),2,col,depth=.88)
    def stave(self,m,r,h,c,baseAngle):
        # A tapering tower with one fluted bell and five architectural petals.
        m=m@S(r)
        self.palace(m@Y(20),.76,4.,c)
        self.lathe(m,[(.071,3.8),(.14,4.3),(.36,4.75),(.31,5.03),(.04,5.44)],1,c,22,flute=.1)
        for j in range(5):
            g=m@Y(72*j+baseAngle)@T(0,4.05,.12)@X(h+13*cos(j*3.91))
            self.gable(g,c,baseAngle)
        for j in range(7):
            g=m@Y(49*j+baseAngle)@T(0,4.05,.17)@X(.51*h)
            self.lathe(g,[(.015,0),(.045,2.31),(.17,2.45),(.08,2.89),(.012,3.03)],2,j*.15,7)
    def branch(self,m,side,height,reach,bend,angle,c,i):
        n=37
        t=np.linspace(0.,1.,n)
        pts=np.stack([t*reach*side,height*(.92*t+.26*t*t)-.29*height*np.sin(t*pi),
                      bend*np.sin(t*3.11)+reach*.41*t],-1)
        self.duct(m,pts,.42*(1.-.88*t),0,c,.6)
        self.duct(m,pts+[.14,.22,.0],.056*(1.-.53*t),2,c,.88)
        for j in (14,24,31):
            mi=m@T(*pts[j])@Z(-side*(19+2*j))@X(52+77*sin(j*2.6))
            self.gable(mi@S(reach*.078),.58+c*.4,j)
        self.stave(m@T(*pts[-1])@Z(angle)@Y(i*31.),.38+reach*.042,42.+19*cos(i),c,i*27.)
    def build(self):
        u=self.r.uniform
        root=T(0,-36,0)
        self.lathe(root,[(.92,-8.),(1.1,6),(1.64,8),(1.26,11),(.83,21),(1.39,25),(1.56,32),(.31,45)],0,.21,56,flute=.12)
        for j in range(7):
            m=root@Y(j*360/7)
            self.box(m@T(1.36,18,0),.13,51.,.137,3,.2)
            self.box(m@T(1.62,21,0),.05,47.,.061,2,.38+j*.041)
            for i in range(3):
                g=m@T(1.42,7+8.71*i,.0)
                self.surface(g,np.array([[[0,0,-.55],[0,0,.55]],[[0,7,-.55],[0,7,.55]]]),0,.37,False)
        for i in range(11):
            m=root@T(0,5.+3.35*i,0.)@Y(i*136.)
            self.branch(m,(-1 if i%2 else 1),u(3.,8.1),u(5.7,9.6),u(-2.1,2.4),-28+57*sin(i*1.44),u(.0,.88),i)
            if i%2==0:
                self.lathe(m,[(1.5,-.15),(2.33,-.07),(2.51,0),(1.47,.38)],1,.58,36)
                self.lathe(m,[(2.47,.14),(2.46,.22)],2,.42,36)
        for i in range(7):
            m=T(0,-.3,0)@Y(360*i/7.)@T(0,0,1.9)@Z(26.)
            self.stave(m@X(49+21*cos(i*5.2)),1.26,24.+22*cos(i*2.),i*.14,i*4.)
        self.stave(T(0,-.7,0),2.7,69.,.62,15.)
        for j in range(3):
            # Open an atrium above the capital. Negative space in the arches carries the flowers.
            m=T(0,j*10-12.,0)@Y(19+j*23.)@Z(13-j*27.)@X(15-j*10)
            for d in range(2):
                r=11.7+j*2.5+.73*d
                theta=np.linspace(1.9+j*.8,6.6-j*.51,101)
                q=np.stack((np.sin(theta)*r,1.2*np.cos(theta*3.),r*np.cos(theta)),axis=-1)
                self.duct(m,q,.19+.16*d,3,.35,1.3)
                self.duct(m,q+[0,-.69,0],.051,2,.59)
                if d:
                    d0=np.stack([q-[0,.67,0],q])
                    self.surface(m,d0,0,.38,True)
                    for k in range(0,len(q),6):
                        self.box(m@T(*q[k])@T(0,-.4,0.),.17,.99,.15,0,.43)
        return np.vstack(self.xyz),np.concatenate(self.ind)

class Temple(Garden):
    def __init__(self,s):
        self.g=s.c.program(vertex_shader=(at.HERE/'foundry.vert').read_text(),
                           fragment_shader=(HERE/'garden.frag').read_text())
        verts,indices=Citron().build()
        self.va=s.c.vertex_array(self.g,[(s.c.buffer(verts),'3f 3f 2f 2f','xyz','surface','st','material')],s.c.buffer(indices))
        self.textures=['district','@Glaze','pipes','petal2','citadel']
        for i,key in enumerate(['district','grain','gallery','veil','facade']):self.g[key]=i

def lift(s,f,with_shards=True):
    if not hasattr(s,'temple'):s.temple=Temple(s)
    a=run(f,36,4)
    b=run(f,40,4)
    c=run(f,44,4)
    theta=.87-.55*a-.91*b+.47*c
    radius=4.91+5.39*a+19.8*b-10.6*c
    y=-31.+27*a+8*b+29*c
    base=np.array([radius*sin(theta),y,radius*cos(theta)])
    goal=np.array([-.13,-22+26*a+1.09*b+1*c,.11])
    bank=-17+49*a-37*b-29*c
    zoom=.96+.28*a+.31*b-.55*c
    haze(s,f,.54,-.32*a-.41*b,bank*.37,True)
    for side in (-1,1):
        m=Z(bank*.39+180*(side<0))@T(.41*side,-.97-.18*cos(y*.32))
        s.draw('citadel',m@S(2.86,.97,1.),MORNING if side>0 else PAPER)
    s.temple.shoot(s,view(base,goal,bank),10.,zoom,hit(f))
    s.pivot=.14*(1-b),.13*(1-b)
    s.flying=(.011,.121*(1.-b)+.07*c,.013+.04*hit(f),.008*hit(f))
    s.detune=.89*hit(f)
    if f>=B[46] and with_shards:
        from wind import shear
        shear(s,f)
