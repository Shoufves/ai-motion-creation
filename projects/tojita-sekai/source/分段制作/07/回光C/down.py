"""Same nod and star as Slipveil. The tips follow in smaller families."""
from site07 import *
import shear
from breath import First,Spark
from shear import ease

def handcomb(f):
    a=shear.locks(f)
    if f<8234:return a
    # Each rig has continuous material coordinates. Split its outer third
    # into the unequal lengths of an actual taper; no new roots are added.
    i=np.arange(62)
    g=i%12
    j=i//12
    u=np.linspace(0,1,137)[None,:]
    def guides(v):return np.asarray(v)[g,None]
    def members(v):return np.asarray(v)[j,None]
    swing=ease(8234.,8248.,f)
    slip=ease(8243.,8256.,f)
    low=guides([.08,.07,.12,.025,.07,.04,.0,.14,.14,.08,.03,.085])
    sliptime=(f-8252.)*.19
    rake=members([.04,.08,.02,-.015,.11,.2])+np.sin(g*.93+j*1.72)[:,None]*.034
    shorten=(low+rake)*swing*(u**2.25)
    src=np.clip(u-shorten,0.,1.)*136.
    k=np.minimum(135,src.astype(int))
    b=a[i[:,None],k,:2]+(a[i[:,None],k+1,:2]-a[i[:,None],k,:2])*(src-k)[:,:,None]
    # The free end travels in a broad arc behind her. Moderate changes of
    # heading propagate down different locks a fraction of a beat apart.
    z=guides([.33,.05,-.25,.12,.16,.39,-.068,.27,-.43,-.03,-.26,.41])
    wave=np.sin(u*4.9-sliptime+z*1.8)
    bend=guides([60.,2.,-42.,-61.,-66.,65.,69.,52.,19.,-38.,28.,-12.])
    b[:,:,0]+=slip*(bend*u**2.9+67.*u*wave)
    b[:,:,0]+=swing*(u**2.36)*members([0,31,-47,88,-69,77])*(.35+np.cos(z*5.4+sliptime*.72))
    b[:,:,1]+=slip*u**2*guides([22,-11,11,23,9,16,-37,8,1,-7,17,10])
    # Two loose locks are caught for another instant; no change to the
    # head nor to the central aperture where the blue star lights.
    loose=((j>=2)&np.isin(g,[3,6,2,10]))[:,None]
    b[:,:,1]-=loose*ease(8244.,8258.,f)*u**1.78*(64.+37.*np.sin(g*5.2+j*2.7)[:,None])
    b[:,:,0]+=loose*slip*u**2*(14.+39.*np.cos(u*3.18+sliptime*.53))
    temple=np.isin(g,[4,7])[:,None]*ease(8238.,8243.,f)*(1.-ease(8243.,8249.,f))
    b[:,:,0]+=temple*97.*np.sin(2.53*u)
    b[:,:,1]-=temple*38.*u
    a[:,:,:2]=b
    # When the head turns, the left side is behind the crown, not
    # sticking out of the water like a wedge.
    a[:,:,2]*=1.-.72*ease(8237.,8243.,f)*(1.-ease(8244.,8251.,f))*np.isin(g,[2,4,7,11])[:,None]
    return a

class Down(shear.Veil):
    def __init__(self,w):
        super().__init__(w)
        self.sweep.release();self.plumes.release()
        self.plumes=self.c.program(vertex_shader=source('silk.vert'),fragment_shader=source('comb.frag'))
        self.plumes['knots']=1
        self.sweep=self.c.vertex_array(self.plumes,[])
    def draw(self,f):
        if 8140<=f<=8279:
            self.guide.write(handcomb(f).tobytes())
            self.guide.use(1)
        shear.Breath.draw(self,f)

class Stream(First):
    def render(self,f):
        cls=Down if f<8283 else Spark
        if cls!=self.mode:
            if self.mode:self.c.release()
            self.cam=cls(self.w)
            self.c=self.cam.c
            self.mode=cls
        return self.cam.render(f)

if __name__=='__main__':sample(Stream)
