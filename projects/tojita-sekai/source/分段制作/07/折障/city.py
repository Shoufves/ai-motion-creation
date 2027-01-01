"""Longitudinal section of a plant: a viaduct, and as seen from outside, a leaf."""
from press import *
from foundry import Shop,view,unit

def road(d):
    return np.stack([4.8*np.sin(.088*d+.9),2.32*np.sin(.116*d)-.069*d,-d],axis=-1)

def spine(d):
    p=road(d)
    v=unit(road(d+1)-road(d-1))
    x=unit(np.cross(v,[0,1,0]))
    m=T(*p)
    m[:3,:3]=np.stack([x,np.cross(x,v),-v],axis=1)
    return m@Z(16*sin(.073*d))

class Canopy(Shop):
    def duct(self,m,nodes,radii,mat,hue,depth=.7,seg=12):
        n=len(nodes)
        t=unit(np.gradient(nodes,axis=0))
        u=unit(np.cross(t,[0.,1.,0.]))
        v=unit(np.cross(t,u))
        a=np.linspace(0,2*pi,seg+1)
        profile=np.cos(a)[:,None]*u[:,None,:]+depth*np.sin(a)[:,None]*v[:,None,:]
        self.surface(m,nodes[:,None,:]+profile*np.broadcast_to(radii,(n,))[:,None,None],mat,hue,True)

    def blossom(self,m,r,pal):
        m=m@S(r)
        for j in range(6):
            g=m@Z(j*60.+6.*sin(j*2.8))@Y(17*sin(j*6.)+16)
            h,t=np.meshgrid(np.linspace(-1,1,8),np.linspace(0.,1.,11))
            w=(.032+.54*np.sin(t*2.38)**.72)*(1.-.29*t**8)
            y=.083+1.11*t-.11*h*h*t-.09*np.exp(-38*h*h)*t**7
            z=.17*h*h+.041*np.sin(h*10.)*t+.33*t-.15*y*y+.38*cos(j*5.2)*t**3
            self.surface(g,np.stack((w*h,y,z),-1),4,pal+.05*j,True)
        self.lathe(m@X(90),[(.018,.071),(.195,.144),(.17,.29),(.016,.33)],2,pal,12)

    def palace(self,m,w,h,hue):
        self.lathe(m,[(.08*w,-h*.63),(.73*w,-.2*h),(.61*w,.36*h),(.82*w,.72*h),(w,h),(1.03*w,h)],0,hue,18)
        self.lathe(m,[(.91*w,.81*h),(1.71*w,.92*h),(1.86*w,h),(1.54*w,1.06*h),(.04,1.07*h)],1,hue,20,flute=.05)
        for i in (0,1,2):
            self.lathe(m,[(.87*w,(.7+.03*i)*h),(.94*w,(.72+.03*i)*h)],2,hue,20)
        for i in range(4):
            a=90*i+.17
            g=m@Y(a)@T(.85*w,.27*h,0.)
            self.box(g,.21*w,h,.13*w,3,hue)
        self.lathe(m,[(.28*w,h),(.013*w,h*1.58)],2,hue,9)
        a=m@T(.0,h*1.23,.0)@Y(36*hue)
        self.surface(a,np.array([[[-1.4*w,-.19*h,0],[1.4*w,-.19*h,0]],[[-1.4*w,.34*h,0],[1.4*w,.34*h,0]]]),5,.2,False)

    def build(self):
        u=self.r.uniform
        d=np.linspace(-14,161,300)
        basis=np.stack([spine(dd) for dd in d],0)
        sweep=lambda x,y: np.einsum('nij,nj->ni',basis,np.stack((0*d+x,0*d+y,0*d,0*d+1),axis=-1))[:,:3]
        for i,(x,y,w,mat) in enumerate([(0,-2.72,1.36,0),(0,-2.13,.55,1),(-.84,-1.95,.188,2),
                                        (.84,-1.95,.188,2),(0,-1.78,.066,2),(-1.49,-2.38,.046,3),(1.49,-2.38,.046,3)]):
            self.duct(T(),sweep(x,y),w*(1.+.21*np.sin(.099*d)),mat,(i*.41)%1)
        for i,s in enumerate(np.arange(0.,142.,2.6)):
            m=spine(s)
            parity=1 if i%2==0 else -1
            c=(i*.377)%1
            self.box(m@T(0,-2.17,0),3.46,.15,.18,3,c)
            r=u(7.,18.)
            k=u(0.,3.) if i%4 else u(-10.,-4.)
            t=np.linspace(0,1,24)
            pos=lambda t: np.stack((parity*r*t,-2.61+.48*np.sin(3.*t)+k*t*t+1.65*t,-.79*r*t-.25*r*t*t),axis=-1)
            self.duct(m,pos(t),.6*(1.-.78*t),1,c)
            self.duct(m,pos(t)+[0,.33,0],.1*(1.-.83*t),2,c)
            if i%3==2:
                self.blossom(m@T(*pos(.72))@Y(21*parity)@X(-67+19*sin(i*1.42)),u(1.47,3.7),c)
            else:
                mi=m@T(*pos(.54))@Z(-parity*(8 if i%4 else 168))
                self.palace(mi,u(.59,1.41),u(3,11),c)
            if i%5==0:
                # A vault that only meets its opposite along the stem against the sky.
                phi=np.linspace(.0,2.66,64)
                d0=8.22+.88*cos(i*.69)
                for j in (0,1):
                    arc=np.stack((parity*d0*np.cos(phi),d0*np.sin(phi)-2.0+1.08*j,
                                  -d0*(.32*np.sin(phi)+.66*phi)-.21*j),axis=-1)
                    self.duct(m,arc,.39 if not j else .07,3 if not j else 2,c)
                    if not j:
                        self.surface(m,np.stack((arc,arc+[0,.98,-.21])),0,c,True)
                        self.blossom(m@T(*arc[-1])@Z(i*61)@X(27),2.88,c)
        return np.vstack(self.xyz),np.concatenate(self.ind)

class Garden:
    def __init__(self,s):
        self.g=s.c.program(vertex_shader=(at.HERE/'foundry.vert').read_text(),
                           fragment_shader=(HERE/'garden.frag').read_text())
        verts,indices=Canopy().build()
        self.va=s.c.vertex_array(self.g,[(s.c.buffer(verts),'3f 3f 2f 2f','xyz','surface','st','material')],s.c.buffer(indices))
        self.textures=['district','@Glaze','pipes','petal0','citadel']
        for i,key in enumerate(['district','grain','gallery','veil','facade']):self.g[key]=i
    def shoot(self,s,m,d,zoom,k):
        s.sheet(True)
        for i,label in enumerate(self.textures):s.tex(label).use(i)
        self.g['view'].write(np.ascontiguousarray(m.T,dtype='f'))
        self.g['zoom']=zoom
        self.g['flight']=d
        self.g['light']=k
        self.va.render()
        s.sheet(False)

def xylem(s,f):
    if not hasattr(s,'garden'):s.garden=Garden(s)
    a=run(f,8,4)
    b=run(f,12,4)
    t=soft(f,B[10],B[13])
    cutaway=roll(f,B[13],B[16],1.9)
    d=3.5+55*a+62*b
    eye=road(d)
    bank=14-23*a+12*sin(a*2*pi)-42*t+23*b
    eye+=np.array([-(.32+4.5*t+10*b)*t,.54+6.82*t+12.4*b,0.])
    target=road(d+6.1+3.34*t)+np.array([.12,.35-1.26*t,0])
    m=view(eye,target,bank)
    zoom=.91+.15*t+.19*sin(4.2*a)+.5*cutaway
    haze(s,f,.3*a,b,bank*.48,True)
    for i in (1,-1):
        mm=Z(bank*.62+180*(i>0))@T(.19*i,-.83-.23*cos(d*.12))
        s.draw('citadel',mm@S(3.2,1.,1.),MORNING if i<0 else COAST)
    s.garden.shoot(s,m,d,zoom,hit(f))
    x=-.12+.33*sin(3.1*a)-.49*b
    y=-.085+.16*a+.12*sin(b*4)
    if f<B[11]:
        q=out(f,B[8],B[10],2.1)
        # Slip between the receding petals that filled the bottom of the previous shot.
        for j in range(6):
            g=T(x,y)@Z(60*j-4+17*q)@T(0,.17+1.91*q,0.)
            s.draw('petal'+str(j%3),g,[MINT,ROSE,COLD,SAKURA][j%4],1,(2.4,1.28,.21,j*4.),(.21,.14))
    if f<B[9]:
        spark(s,x-.041,y-.036,.073*(1.-u(f,8,1)),CREAM,bank,1.6)
    if b>.1:
        for side in (1,-1):
            p=T(x,y)@Z(15-62*b+180*(side>0))@T(0,-2.42+2.46*cutaway)
            s.draw('spill',p@S(3.78,.66,1.),MINT if side>0 else ROSE)
            s.draw('@Filament',p@T(0,-.42)@S(3.7,.67,1),LACE)
            s.draw('citadel',p@S(2.99,.85,1),ULTRA)
    s.flying=(.1*t,.018,.082+.14*hit(f)*(1.-t),-.034*hit(f))
    s.detune=.88*hit(f)
    s.pivot=x,y
