"""04: the stationary tidal reeds give the camera something finite to overtake."""
from press import *

class Ribs:
    def __init__(self):
        self.parts=[]
        self.tris=[]
        self.n=0
        self.origin=(0,0,0)
        self.scale=1.
        self.angle=0.
    def band(self,path,width,depth,mark=0,twist=0.,shape=.81,marks=24,rings=22):
        c=np.array(path,dtype='f')
        size=np.broadcast_to(np.float32(width),(4,))
        wide=np.broadcast_to(np.float32(depth),(4,))
        t=np.linspace(0,1,marks+1)
        u=1-t
        M=np.stack([u**3,3*t*u*u,3*u*t*t,t**3],1)
        centers=M@c
        def norm(b):
            return b/np.maximum(1e-8,np.linalg.norm(b,axis=-1,keepdims=True))
        tangent=norm(np.gradient(centers,axis=0))
        a=norm(np.cross(tangent,[0,0,1]))
        b=norm(np.cross(a,tangent))
        theta=t[:,None]*rad(twist)
        a,b=a*np.cos(theta)+b*np.sin(theta),b*np.cos(theta)-a*np.sin(theta)
        v=np.linspace(0,1,rings+1)
        def bulge(q):return np.sign(q)*np.abs(q)**shape
        dx=bulge(np.cos(v*pi*2))[None,:,None]
        dz=bulge(np.sin(v*pi*2))[None,:,None]
        x=centers[:,None,:]+(a*(M@size)[:,None])[:,None,:]*dx+(b*(M@wide)[:,None])[:,None,:]*dz
        rot=Y(self.angle)[:3,:3]
        x=x@rot.T*self.scale+self.origin
        norm0=norm(np.cross(np.gradient(x,axis=1),np.gradient(x,axis=0)))
        uv=np.zeros((marks+1,rings+1,4))
        uv[...,0]=t[:,None]
        uv[...,1]=v[None,:]
        uv[...,2]=mark
        uv[...,3]=self.origin[2]*.086
        chunk=np.concatenate((x,norm0,uv),axis=2)
        inds=np.arange(self.n,self.n+uv[:,:,0].size).reshape(uv.shape[:2])[:-1,:-1].ravel()
        self.tris.append(inds[:,None]+np.array((0,1,rings+1,1,rings+2,rings+1)))
        self.n+=uv[:,:,0].size
        self.parts.append(chunk.reshape((-1,10)))
    def stem(self,ab,w,d,t,**kw):
        self.band(np.linspace(ab[0],ab[1],4),w,d,t,**kw)
    def vane(self,x,z,scale,angle,variant):
        self.scale,self.angle,self.origin=scale,angle,(x,0.,z)
        # The breakwater is divided: a large windward ceramic blade, silver lip and open heel.
        self.band([(-.4,-2,.0),(-.26,3.95,0),(.5,5.38,0),(3.28,6.11,.2)],(.64,.57,.88,0.),(.44,.72,.36,0.),0,32,.38,50,32)
        self.band([(-.96,-.72,.12),(-.96,4.13,.14),(-.35,5.72,.01),(3.24,6.09,.2)],(.143,.11,.195,.005),(.16,.11,.185,.005),1,16)
        self.band([(.12,-.51,-.07),(1.3,3.35,-.43),(1.17,4.97,0),(3.27,6.1,.21)],(.27,.46,.11,.005),(.3,.24,.13,.03),5,-35,.41)
        self.band([(.02,.18,0),(1.86,1.86,0),(-.13,3.84,0),(1.53,4.79,0)],(.3,.117,.087,.108),.14,1,18)
        for j in range(5):
            u=j/5.
            self.stem([(-.16,1.15+u*3.,-.18),(.77+u*.42,1.29+u*3.,-.2)],.055,.078,2,rings=9,marks=4)
        self.stem([(-.25,-1.,0),(-.23,.68,0)],(.92,.95,1.12,.68),(.84,.91,.94,.61),5,shape=.37,marks=9)
        self.stem([(-.32,.43,0),(-.32,.68,0)],(.93,1.08,.96,.51),(.88,.94,.96,.52),1,shape=.33,marks=13)
        if variant:
            self.band([(-.26,.26,.01),(-.26,2.77,.11),(-1.56,3.42,.21),(-3.38,3.92,.31)],(.55,.39,.26,.006),(.39,.23,.21,.01),0,-39,.44)
            self.band([(-.54,.33,.28),(-.6,1.76,.16),(-.11,3.7,.21),(-3.38,3.92,.31)],(.255,.2,.13,.014),(.11,.143,.16,.01),1,-39)
        self.stem([(-.46,1.03,-.45),(-.326,3.8,-.5)],.09,.17,2,shape=.5,marks=8)
        self.band([(-.38,2.92,-.52),(-.36,4.34,-.53),(.08,5.08,-.46),(1.58,5.75,-.03)],(.05,.18,.13,0),(.09,.15,.09,.001),3,47)
        for i in range(4):
            d=.043*i
            self.band([(-.7+d,.18,-.55),(-.9+d,3.22,-.46),(-.25+d,5.22,-.34),(1.47+d,5.74,-.07)],.015,.021,1,marks=28,rings=7)
        self.stem([(-.3,-1,0),(-.3,.06,0)],(1.35,1.27,1.37,.42),(1.4,1.33,1.3,.41),2,marks=10)

    def sluice(self):
        self.scale=1.;self.angle=0.;self.origin=(0.,0.,0.)
        # One long, asymmetric tide collector. It crosses the direction of travel only once.
        for i in range(6):
            z=29.15+.52*i
            h=6.8-.29*i
            a=2.54-.27*i
            self.band([(-14.,.11,z-8),(-7.,h,z-6),(-3.,h,z),(6.,a,z+1.5)],(.45,.21,.106,.31),.21,0 if i in (0,5) else 1,-4,.55,56,12)
            if i==0 or i==5:
                self.band([(-14.,.1,z-8),(-6.,2.8,z-6),(-1.,5.6,z),(6.,a-.34,z+1.5)],.13,.11,2,marks=32,rings=9)
        for j in range(5):
            h=4.+.58*j
            x=3.65+j*2.45
            z=30.6+j*4.3
            self.stem([(x,-1.,z),(x+.1,h,z)],(.61,.43,.27,.12),(.93,.44,.36,.06),5,shape=.41)
            self.band([(x,-.31,z),(x-2.,6.2,z+2.),(x-3.,11.75,z+6.),(-3.,10.+j*1.72,59.4)],(.19,.17,.107,.0),(.26,.19,.094,.0),1,12,.43)
        for j in range(4):
            self.stem([(-3.1,1.4+j*.71,39.),(-14.,3.+j*1.56,89.)],.053,.23,1,shape=.43,marks=17,rings=8)
        self.stem([(-14.,-2.,89.),(-14.,8.2,89.)],(.88,.67,.42,.04),.51,2)
        self.stem([(-3.1,-2.,39.),(-3.1,4.8,39.)],(.74,.45,.24,.03),.36,2)
        self.stem([(-3.1,.28,39.),(-3.1,4.8,39.)],(.48,.36,.16,.02),(.55,.43,.34,.035),1)
        for i in range(3):
            x=24.-i*4.
            self.stem([(x,-1.,76.),(3.24,13.71,60.3)],(2.,1.5,.72,.14),(.76,.74,.54,.07),0,shape=.39)
            self.band([(x,-1.,76.),(x,19.,80.),(-.45,18.-i,65.),(3.24,13.71,60.3)],(.64,.56,.22,.074),(.5,.41,.26,.04),1,shape=.44)
    def vao(self,s,key):
        if key in s.cache:return s.cache[key]
        data=np.vstack(self.parts).astype('f')
        ind=np.vstack(self.tris).astype('i')
        g=s.c
        text=lambda name:(ROOT/name).read_text(encoding='utf8')
        source=lambda n:text(n).replace('//common',text('shale.glsl'))
        P=g.program(vertex_shader=source('tooth.vert'),fragment_shader=source('shale.frag'))
        vao=g.vertex_array(P,[(g.buffer(data),'3f 3f 4f','pos','dir','detailIn')],g.buffer(ind))
        s.cache[key]=(P,vao)
        return P,vao

def park(s,dense):
    key=('reef',dense)
    if key in s.cache:return s.cache[key]
    v=Ribs()
    if dense==0:
        v.vane(-3.76,9,1.81,13.,True)
        v.vane(5.02,31.7,1.71,121.,False)
        v.vane(-13.,20.6,2.43,-73.,False)
        v.sluice()
        v.vane(-3.96,59.4,2.55,5.,True)
    else:
        v.vane(0.,0.,1.,-17,True)
        for i in range(7):
            k=(i+1)*.125
            v.band([(-.46,-1.,0.),(-.52-1.72*k,4.6,-.1),(.12+k,5.31+1.52*k,.14),(3.28,6.11,.2)],
                   (.066,.027,.092,.001),(.088,.019,.038,.001),1,24,marks=37,rings=9)
    return v.vao(s,key)

def lines(s,f,loc,view,offset=(0,0),phase=0,wind=0,solo=0):
    s.start('e4f7ff')
    tex=dict(bay='BayRaw',foil='@Foil',city='Chasm',litho='morning')
    u=dict(optic=view,place=(*loc,0.),aim=(*offset,0.,0.),action=(wind,0.,0.,0.),phase=phase,slab=0)
    s.custom('shale',uniforms=u,**tex)
    s.sheet(True)
    P,vao=park(s,solo)
    for k,v in dict(f=f,**u).items():
        if k in P:P[k].value=v
    for i,(k,n) in enumerate(tex.items()):
        if k in P:s.tex(n).use(i);P[k].value=i
    for slab in (2,1):
        P['slab'].value=slab
        vao.render()
    s.sheet()

def sight(p,q,lens,roll):
    dx,dy,dz=np.subtract(q,p)
    return (lens, np.degrees(np.arctan2(dx,dz)),np.degrees(np.arctan2(dy,np.hypot(dx,dz))),roll)

def rush(s,scale,pivot=(-.35,-.06),pan=(0.,0.),roll=0.):
    s.pull()
    s.sheet()
    s.custom('shutter',uniforms=dict(slope=(*pan,scale,roll),
                                    focus=(pivot[0]*.5/(16/9)+.5,pivot[1]*.5+.5,.86,0)),hold='proof')

def archipelago(s,f):
    from imprint import coda
    if f<4508:
        r=cut(f,4490,4508)
        g=out(f,4495,4500,2)
        h=out(f,4499.9,4503,3)
        view=(2.35-.83*g,-14+31*g+8*h,13*g+2.,36-28*g-33*h)
        lines(s,f,(-5.73+3.*g+1.2*h,.91+2.4*h,6.7-1.21*g-3*h),view,
               phase=3 if f<4500 else 2,wind=.82,solo=0)
        if f<4499:coda(s,f)
        if f in [4493,4494,4495,4496,4497]:rush(s,.034,pan=(-.57,-.21))
        if f in [4500,4501]:rush(s,.17,roll=.19)
    elif f<4517:
        n=f-4508
        lines(s,f,(.015*n,.85+.009*n,-7.5+.058*n),(1.86,-12.,14.5,24.-n*.16),(-.34,-.19),phase=1,wind=.74,solo=1)
    elif f<4561:
        t=cut(f,4517,4561)
        p=out(f,4516.9,4521,2)
        q=out(f,4538.9,4543,2)
        r=out(f,4551.8,4555,2)
        z=-1.2+.984*(f-4517)+7.35*p+6.9*q+2.64*r
        x=-1.26+1.*sin(t*7.42-1.15)+1.33*q
        height=.51+.67*sin(7.*t)**2
        view=(1.41+.34*cos(t*11.),21-28*p+10*sin(t*10.)+21*q-11*r,
             9.+3.1*sin(t*18.),-18+44*p-54*soft(t,.14,.46)+21*q+36*r)
        phase=1 if 4539<=f<4542 else 0
        lines(s,f,(x,height,z),view,phase=phase,wind=1.4)
        if f in [4517,4518,4520,4539,4540,4552,4553]:rush(s,-.24,roll=-.09)
    elif f<4605:
        if f<4574:
            t=cut(f,4561,4574)
            a=out(f,4560.65,4565)
            p=roll(t,.44,1.,3)
            lines(s,f,(-.9+.81*t,.37,-2.5-4*a+3*p),(1.53,-23.+18*t,37-13*a+16*p,49.-11*a+9*t),(-.53,.19),phase=1,wind=.61,solo=1)
            if f in [4561,4562,4573]:rush(s,.23,pan=(-.21,.26))
        elif f<4587:
            t=cut(f,4574,4587)
            a=out(f,4573.72,4578)
            h=roll(t,.48,1.,3)
            loc=(-2.7+4.42*t,13.-3.*a-1.3*h,-1.27-1.46*a+.63*t)
            lines(s,f,loc,sight(loc,(.14,3.86,.08),2.35,42.-54*a-33*t),(.06,-.12),phase=2,wind=.33,solo=1)
            if f in [4574,4575,4586]:rush(s,-.25,roll=.28)
        else:
            t=cut(f,4587,4605)
            a=out(f,4586.6,4591)
            h=roll(t,.36,1.,2.5)
            lines(s,f,(2.55-2.*a,.83+4.1*t,-4.91+3*a+.34*t),
                  (1.78,-31.+22*a+32*h,31.-18*a-12*h,-11+42*a-70*h),(.41-.75*t,-.05),phase=3,wind=.76,solo=1)
            if f in [4587,4588,4603,4604]:rush(s,-.34,roll=-.17)
    else:
        t=cut(f,4605,4631)
        b=sum(out(f,k-.1,k+3.5,2) for k in [4605,4613,4619.5,4623.7,4628.4])
        h=(t+b)/6
        end=soft(f,4621,4630)
        loc=(1.88+1.21*sin(5*t)+1.43*end,6.12-6.035*h,-2.68-.82*sin(5*t))
        q=(-.17+.7*end,3.94-3.94*h,.21+2.4*h)
        lines(s,f,loc,sight(loc,q,1.58,59.-76*h),(-.16+.25*h,-.25+.26*t),phase=int(f in [4613,4614,4619]),wind=.93,solo=1)
        if f in [4606,4607,4614,4620,4624,4628,4629]:rush(s,-.17,pan=(.08,-.31),roll=-.066)
if __name__=='__main__':run(archipelago)
