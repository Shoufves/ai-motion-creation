"""A banked run through a folded set of resonator pipes, trusses and spillways."""
from atelier import *

def unit(a):return a/np.maximum(1e-9,np.linalg.norm(a,axis=-1,keepdims=True))
def path(d):
    return np.array([4.65*sin(d*.082-.78)+1.1*sin(.166*d+.4),2.89*sin(d*.107+.23)+1.08*sin(.169*d-2.),-d])
def basis(d):
    pos=path(d); v=unit(path(d+.1)-path(d-.1));r=unit(np.cross(v,[0,1,0]))
    M=np.eye(4)
    M[:3,:3]=np.stack([r,np.cross(r,v),-v],1)
    M[:3,3]=pos
    return M
def view(eye,target,bank):
    v=unit(eye-target);r=unit(np.cross([0.,1.,0.],v))
    M=np.eye(4);M[:3,:3]=np.stack([r,np.cross(v,r),v])
    return Z(bank)@M@T(*(-eye))

class Shop:
    def __init__(self):
        self.xyz=[];self.ind=[];self.off=0
        self.r=np.random.default_rng(8411)
    def surface(self,m,verts,mat,tone,sm=False):
        h,w=verts.shape[:2]
        a=verts@m[:3,:3].T+m[:3,3]
        if sm:
            n=unit(np.cross(np.gradient(a,axis=1),np.gradient(a,axis=0)))
        else:
            n=unit(np.cross(a[0,1]-a[0,0],a[1,0]-a[0,0]))*np.ones_like(a)
        u,v=np.meshgrid(np.linspace(0,1,w),np.linspace(0,1,h))
        data=np.concatenate([a,n,np.stack([u,1-v,mat+u*0,tone+u*0],2)],2)
        i=np.arange(h*w).reshape(h,w)[:-1,:-1].reshape(-1)+self.off
        self.ind.append(np.stack([i,i+1,i+w,i+1,i+w+1,i+w],1).astype('i').flatten())
        self.xyz.append(data.reshape(-1,10).astype('f'))
        self.off+=w*h
    def lathe(self,m,profile,mat,hue,N=20,A=0,B=2*pi,bend=0,flute=0):
        r,y=np.array(profile).T
        t=np.linspace(A,B,N+1)
        bend=bend*np.sin(np.pi*np.linspace(0,1,len(y)))[:,None]
        radius=r[:,None]*(1.+flute*np.cos(9*t))
        coords=np.stack([np.sin(t)*radius,y[:,None]+0*t,bend+np.cos(t)*radius],-1)
        self.surface(m,coords,mat,hue,True)
    def box(self,m,x,y,z,mat,hue):
        for d,l in [(0,Y(90)),(1,X(-90)),(2,Z(0))]:
            a,b,c=[(z,y,x),(x,z,y),(x,y,z)][d]
            for sign in [1,-1]:
                q=np.array([[[-a,-b,c],[a,-b,c]],[[-a,b,c],[a,b,c]]])*.5
                self.surface(m@l@Y(90*(1-sign)),q,mat,hue)
    def beam(self,a,b,w,mat,hue):
        u=b-a
        v=unit(u)
        r=unit(np.cross([0,0,1.] if abs(v[2])<.9 else [1,0,0],v))
        m=T(*((a+b)*.5))
        m[:3,:3]=np.stack((r,v,np.cross(r,v)),1)
        self.box(m,w,np.linalg.norm(u),w*.76,mat,hue)
    def organ(self,m,H,width,hue,detail):
        W=width
        self.lathe(m,[(.31*W,-.69*H),(.74*W,-.39*H),(.855*W,0),(.84*W,H*.52),(.95*W,H*.96),(1.13*W,H)],0,hue,25)
        self.lathe(m,[(.48*W,-.1*H),(.41*W,H*1.14)],1,hue,15)
        self.lathe(m,[(0,H*.24),(.61*W,H*.42),(.81*W,H*.91),(1.21*W,H*.97),(1.24*W,H*1.03),(1.12*W,H*1.09),(.14*W,H*1.21)],4,hue,27,0,2*pi,flute=.039)
        self.lathe(m,[(.011,H*1.38),(.053*W,H*1.31),(.041*W,H*1.06)],2,hue,7)
        for idx,q in enumerate((.495,.548,.9,1.015)):
            r=(.798 if idx<2 else 1.13 if idx==2 else 1.21)*W
            self.lathe(m,[(r*.96,H*q-W*.045),(r*1.08,H*q),(r*1.07,H*q+.131*W),(r*.9,H*q+.168*W)],1 if idx==1 else 2,hue,22)
        if not detail:return
        for i in range(6):
            c=m@Y(60*i+10)@T(.88*W,0,0)
            self.lathe(c,[(.021,H*.014),(.085*W,H*.49),(.035*W,H*.844)],3,hue,6)
            self.box(c@T(.085*W,H*.71,0),.126*W,.28*H,.081*W,1,hue)
    def build(self):
        u=self.r.uniform
        for j in range(22):
            d=5.5*j+u(-1.4,1.4)
            m=basis(d)@Z(23*cos(j*1.17)+13*sin(j*.3))
            for side in [-1,1]:
                h=side*(1 if j%4!=0 else -1)
                hue=(j*.308+.07*side)%1
                x=side*(u(5.2,9.9))
                root=m@T(x,0,0)@Z(180 if h<0 else 0)
                self.organ(root@T(0,-7,0),u(6,10),u(1.02,2.7),hue,True)
                self.organ(root@T(side*h*u(3.8,8.8),-11.,0),u(8,19),u(1.1,3.61),hue,False)
                for i in range(3):
                    self.organ(root@T(side*h*u(6,18),-17,u(-4,4)),u(12,28),u(1.,2.6),u(0,1),False)
                if h>0:
                    # Counterweights hang from a different corner of every arch.
                    face=m@T(side*u(2.05,4.6),u(4.41,6.9),u(-1.2,1.2))
                    self.lathe(face,[(.6,1.1),(.7,-.42),(.89,-1.06),(.18,-1.96),(.014,-2.35)],0,hue,23)
                    self.lathe(face,[(.9,-1.08),(.92,-.93),(.72,-.88)],2,hue)
                    self.box(face@T(0,3.8,0),.25,6.,.26,2,hue)
            if j%3!=0:
                h=(1 if j%2 else -1)*u(3.08,4.68)
                m1=m@T(0,h,0)@Z(u(-9,9))
                self.box(m1,18,.51,2.18,3,hue)
                self.box(m1@T(0,-.25,1.01),21,.16,.13,2,hue)
                for i in range(-5,5):
                    self.beam((m1@np.array([1.19*i,.16,.91,1.]))[:3],(m1@np.array([1.19*i+1.23,1.21 if h>0 else -1.21,.91,1.]))[:3],.12,0,hue)
                self.box(m1@T(0,1.2 if h>0 else -1.2,.91),17,.17,.19,1,hue)
            if j%4==2:
                for i in range(2):
                    p=m@Z(41+157*i)@T(0,4.1,0)@Z(-28)
                    self.box(p,17,.19,1.19,3,hue)
                    self.box(p@T(0,.12,.52),17,.13,.07,2,.4)
            # Carved gallery spandrels around the final turn.
            if j in (3,8,16):
                # Half of the roof is missing. The intact side hangs from the tall register.
                turn=(9,-111,136)[(3,8,16).index(j)]
                p=m@Z(turn)@S(1.27,.89,1)@X(90)
                for i in (0,1):
                    w=p@T(0,-i*1.02,0)
                    self.lathe(w,[(3.21,-.29),(3.22,-.42),(3.48,-.51),(4.16,-.48),(4.3,.37),(3.44,.39),(3.21,.31),(3.21,-.29)],3,.21,54,2.53,5.04)
                    self.lathe(w,[(3.42,.41),(3.52,.43)],2,.36,54,2.53,5.04)
                for i in np.linspace(2.58,4.97,12):
                    v=3.93*np.array([sin(i),0,cos(i)])
                    self.beam((p@np.r_[v,.0+1])[:3],(p@np.r_[v+[0,-1.45,0],1])[:3],.17,2,.09)
                for a0 in (2.54,5.03):
                    v=np.array([sin(a0),0.,cos(a0)])
                    self.beam((p@np.r_[v*3.77,1])[:3],(p@np.r_[v*13.,1])[:3],1.38,4,.71)
            if j in (1,6,10,14,18):
                # A speaking facade appears in profile before it turns edge-on.
                for side in [-1,1]:
                    v=m@T(side*5.7,3.72*(-1 if j%2 else 1),0)@Y(-50*side)
                    self.surface(v,np.array([[[-5.,-3,0],[5,-3,0]],[[-5,3,0],[5,3,0]]]),5,.64)
        return np.vstack(self.xyz),np.concatenate(self.ind)
class Foundry:
    def __init__(self,s):
        self.g=s.c.program(vertex_shader=(HERE/'foundry.vert').read_text(),fragment_shader=s.plate_source('foundry.frag'))
        verts,indices=Shop().build()
        self.va=s.c.vertex_array(self.g,[(s.c.buffer(verts),'3f 3f 2f 2f','xyz','surface','st','material')],s.c.buffer(indices))
        self.samplers=[('engraving','fluting'),('ornament','pipes'),('sunrise','vapor'),('city','pipes')]
        for i,(name,tex) in enumerate(self.samplers):self.g[name]=i
        s.tex('fluting').repeat_x=True
        s.tex('fluting').repeat_y=True
    def run(self,s,M,d,zoom=1.22):
        s.sheet(True)
        for i,(name,tex) in enumerate(self.samplers):s.tex(tex).use(i)
        self.g['distanceTravelled'].value=float(d)
        self.g['zoom'].value=float(zoom)
        self.g['f'].value=float(s.frame)
        self.g['view'].write(np.ascontiguousarray(M.T,dtype='f'))
        self.va.render()
        s.sheet()
def sweep(s,f):
    if not hasattr(s,'forge'):s.forge=Foundry(s)
    q=0.
    for k,end,a in [(3838,3858,19),(3858,3871,16),(3871,3884,20),(3884,3897,18),(3897,3907,20)]:
        q+=a*(.36*out(f,k,k+5,3)+.47*cut(f,k,end)+.17*roll(f,k+4,end,3))
    t=cut(f,3838,3907)
    bank=-27+34*out(f,3838,3851)+38*out(f,3858,3866)-107*soft(f,3868,3881)-107*soft(f,3881,3899)+9*roll(f,3902,3907)
    s.start('f5c765')
    s.bg('ether','c90535 fe1743 ff9229 fff6a1' if f<3884 else 'ff922f ffd645 fffac1 fffff1',angle=bank*.59,x=.09*sin(t*8))
    at=path(q+3.97)
    p=path(q)
    V=view(p,at,bank)
    s.forge.run(s,V,q,1.09+.17*sin(t*5.)+.08*soft(f,3898,3907))
if __name__=='__main__':run(sweep)
