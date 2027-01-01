"""Draw the same locks from the first reflection to the last tip. Each
chain has fixed arc length. Curvature travels to the free end in material
coordinates, with foreshortening into depth before the line of flight."""
from site07 import *
from breath import Breath, First, Spark, replace1
import turn
import math

# Root on Nacre, sense, arc in px, onset, crest, delay, wind / bow, weight.
# The two outer temple locks are on a different plane from the nape.
GUIDES=[
 (-365,-1, 817,8229,8257, 8.,-.40, .18,23),
 ( 332, 1, 902,8228,8254, 9., .12, .24,27),
 (-276,-1,1032,8225,8254, 7., .11,-.21,22),
 ( 252, 1,1165,8230,8257, 6.,-.32, .45,28),
 (-182,-1,1201,8226,8252,10.,-.16, .12,26),
 ( 159, 1,1002,8229,8257, 7.,-.34,-.22,30),
 (  87, 1,1308,8227,8252, 8., .22, .27,30),
 ( -36,-1,1003,8228,8254, 8.,-.38, .13,31),
 ( -91,-1, 779,8231,8255,11., .21,-.43,25),
 ( 205, 1,1097,8229,8251, 8., .27,-.34,22),
 (  28, 1,1276,8227,8256, 9.,-.10, .27,23),
 (-221,-1, 892,8229,8254, 9.,-.17,-.12,18),
]
def ease(a,b,f):
    x=np.clip((f-a)/(b-a),0,1)
    return x*x*(3.-2.*x)

def locks(f):
    rand=np.random.default_rng(8197)
    ind=np.arange(62)
    group=ind%len(GUIDES)
    member=ind//len(GUIDES)
    at=lambda x:np.asarray(x)[:,None]
    x0,side,L,start,crest,delay,wind,bow,width=[at(a) for a in np.array(GUIDES)[group].T]
    off=at(np.array([.0,-.8,.57,-1.32,1.16,1.64])[member])
    x0+=off*10.
    L+=off*52.+at(rand.uniform(-36.,46.,62))
    start+=off*.98
    crest+=off*1.4
    delay+=off*.71
    wind=at(np.array([-.35,-.19,-.31,-.135,-.28,-.13,-.159,-.24,-.22,-.07,-.148,-.29])[group])+.033*off
    bow=at(np.array([-.16,.03,-.12,.04,-.21,.005,-.06,-.134,-.088,.206,-.135,.02])[group])
    width*=at(np.array([1.,.62,.36,.20,.14,.09])[member])
    # Evaluate the exact pose from profile.vert rather than estimating an
    # anchor in screen space. The root is behind the line of her fringe.
    intake=ease(8185,8205,f)*(1.-ease(8206,8227,f))
    r=ease(8229,8259,f)
    low=ease(8218,8235,f)
    d=max(0.,(f-8227.)/37.)
    pitch=-.12*intake+.126*low+.86*r
    # Bind at the nape behind the upper portion of the drawn bangs. The
    # foreground scalp hides the join, even on the last frame in the lake.
    y=-367.+abs(x0)*.16
    z=409.*np.sqrt(np.maximum(.057,1.-.79*(x0/527.)**2-.88*(y/650.)**2))+23.
    yy=y*math.cos(pitch)+z*math.sin(pitch)
    zz=z*math.cos(pitch)-y*math.sin(pitch)
    lens=(1.+.31*r)*(1.+r*np.clip((zz-160.)/2040.,-.23,.18))
    px=(x0-12.*r)*.65448*lens
    py=.65448*(yy*lens-47.+d*d*(1540.+148.*d)-3.*intake)
    # The lower scalp goes behind the forehead as she drops. Trailing
    # lengths remain in free flight, not clipped at the waterline.
    py+=ease(8235.,8251.,f)*(145.+.082*abs(x0))
    py+=(164.+.13*abs(x0))*ease(8240.,8249.,f)*(1.-ease(8249.,8257.,f))
    u=(np.arange(136)+.5)[None,:]/136.
    # Guide pitch is a wave moving from the scalp into the depth of the image.
    # Use the angle to the vertical rather than Cartesian tip interpolation.
    flow=f-delay*u**1.22
    fold=ease(start,crest,flow)
    windage=ease(8231.,8254.,flow)
    far=np.cos(u*3.2+.2*off)
    # Restore the side silhouette before the dive. Later the same outer
    # edges stream past the temples, with a short time lag at the bend.
    side_flow=side*(.66*np.exp(-u*4.3)+.08+.056*np.sin(7.6*u+.19*off))
    side_flow*=1.-.36*np.abs(x0)/370.
    sweep=np.sin(fold*math.pi)
    slope=side_flow*(1.-windage)+windage*(wind+.8*bow*far)
    slope+=sweep*(.141*side-.094+.03*off)
    slope+=windage*(.026*off*(u-.27)+.21*np.sin(3.16*u-.099*(f-8241.)+bow))
    # Vertical tip motion is ballistic, limited by the remaining chain.
    # It is never derived by spinning all the locks around the scalp.
    top=at(np.array([476.,506.,431.,351.,267.,421.,268.,165.,236.,477.,214.,445.])[group])
    tip0=top+off*32.
    lift=at(np.array([346.,439.,510.,664.,510.,564.,646.,464.,282.,557.,544.,320.])[group])
    lift*=1.+.092*np.sin(group[:,None]*3.3+off*1.2)
    tip1=tip0-lift*ease(start-.8,crest+3.1+.38*off,f)
    target=(tip1-py)/L
    # At the moment a tip overtakes its root in projection there must be
    # a tangential component. Otherwise a smooth lock appears to fold over.
    aim=1.-ease(.14,.6,np.abs(target))
    latitude=.45+.184*np.cos(2.6*u+.61*off)
    lateral=at(np.array([-.434,.255,-.33,.17,-.235,.118,.105,-.174,-.183,.178,-.048,-.27])[group])
    lateral=lateral+.024*off-.07*(u-.32)
    slope=slope*(1.-aim)+lateral*aim
    joined=ease(8240.,8252.5,f)
    bias=at(np.array([-.183,.03,-.159,.095,-.165,-.022,.105,-.031,-.041,.019,-.044,-.164])[group])
    drift=min(f,8255.)+3.*(1.-np.exp(-max(0.,f-8255.)/3.))
    sweepx=bias+.091*x0/350.+.284*np.sin(3.37*u-.185*(drift-8235.)+.14*off+.36*bow)
    sweepx+=.165*(u-.72)*ease(8241.,8254.,f)
    sweepx+=.166*np.sin(u*3.10-.189*(drift-8241.)+bow*.44)*ease(8246.,8253.,f)
    sweepx+=ease(8247.,8258.,f)*(.225+.42*bow)*(np.sin(5.*u-1.74+.078*off-.147*(drift-8256.)))
    sweepx+=ease(8243.,8256.,f)*(.24+.17*np.cos(2.*u+at(group)))*u**4
    sweepx-=.14*ease(8253.,8265.,f)*(.8+u*.34)
    sweepx+=.028*off+.035*bow
    shear=at(np.array([-.115,.05,-.07,.09,.019,-.04,.016,-.065,.045,.065,-.035,-.09])[group])
    follow=ease(8244.,8258.,f)
    gust=follow*(.158+.062*np.sin(at(group)*1.1)+.03*off)
    sweepx+=gust*(np.sin(4.5*(u-.6)+.18*(drift-8256.)+shear)-.37)
    sweepx+=follow*shear*np.sin(4.*u-.32*off)*1.53
    slope=slope*(1.-joined)+joined*(sweepx*.78+slope*.22)
    dx=np.sin(slope)
    ymax=np.sqrt(1.-dx*dx)
    wobble=(u-.49)*(.161-.081*windage)+.039*np.sin(u*3.6+off*.42)
    wobble-=wobble.mean(axis=1,keepdims=True)
    dy=(target/ymax.mean(axis=1,keepdims=True)+wobble)*ymax
    dy=np.clip(dy,-.993*ymax,.99*ymax)
    dz=np.sqrt(np.maximum(.0,1.-dx*dx-dy*dy))
    allpos=np.stack((dx,dy,dz),axis=2)
    pts=np.pad((allpos*L[:,:,None]/136.).cumsum(axis=1),((0,0),(1,0),(0,0)))
    pts[:,:,0]+=px
    pts[:,:,1]+=py
    zview=1./(1.+np.abs(pts[:,:,2])*.000075)
    pts[:,:,:2]*=zview[:,:,None]
    u=np.arange(137)[None,:]/136.
    w=width*(.76+.24*zview)*(1.21+.19*np.cos(u*4.+off))
    w*=at(np.array([1.25,1.09,1.16,1.41,2.02,.88,2.21,2.04,1.32,1.85,2.32,.74])[group])
    w*=.67+.22*ease(.0,.21,u)
    w*=np.maximum(0.,1.-u**2.48)**1.34
    w*=1.+.15*np.sin(5.8*u+at(group)*1.7)
    return np.dstack((pts[:,:,:2],w,pts[:,:,2])).astype('f')

class Veil(Breath):
    def __init__(self,w):
        super().__init__(w)
        self.sweep.release();self.plumes.release()
        self.guide=self.c.texture((137,62),4,dtype='f4')
        self.plumes=self.c.program(vertex_shader=source('silk.vert'),fragment_shader=source('silk.frag'))
        self.plumes['knots']=1
        self.sweep=self.c.vertex_array(self.plumes,[])
        self.sculpt.release();self.person.release()
        v=turn.read('profile.vert')
        g=turn.read('profile.frag')
        g=replace1(g,'fade*=smoothstep(-265.,-24.,y);','fade*=smoothstep(mix(-265.,-117.,r(8225.,8237.)),-18.,y); lit*=1.-.55*r(8222.,8235.);')
        g=replace1(g,'pixel=vec4(','''float arch=smoothstep(-44.,68.,y);
    lit*=mix(1.,arch,r(8225.,8244.));
    pixel=vec4(''')
        self.person=self.c.program(vertex_shader=v,fragment_shader=g)
        self.sculpt=turn.face_mesh(self.c,self.person)
        self.person['portrait']=0
        self.src=replace1(self.src,'a*=max(lake,extend);','''
    a*=max(lake,extend);
    // Below the waterline the old reflected strokes are occluded. Only
    // the actual suspended strands break the circular boundary.
    a*=mix(1.,1.-smoothstep(.278,.38,v),s(8234.,8248.));''')
        self.src=replace1(self.src,'body=veil*(1.-fall*hair.a)+hair.rgb*fall;', '''
    float behind=mask.a*(1.-smoothstep(.181,.265,abs(p.x)));
    veil=mix(body,veil,1.-s(8242.,8250.)*smoothstep(.016,.234,p.y));
    fall*=1.-behind*(1.-s(8238.,8250.));
    body=veil*(1.-fall*hair.a)+hair.rgb*fall;''')
    def draw(self,f):
        if 8140<=f<=8279:
            self.guide.write(locks(f).tobytes())
            self.guide.use(1)
        super().draw(f)

class Prelude(First):
    def render(self,f):
        cls=Veil if f<8283 else Spark
        if cls!=self.mode:
            if self.mode:self.c.release()
            self.cam=cls(self.w)
            self.c=self.cam.c
            self.mode=cls
        return self.cam.render(f)

if __name__=='__main__':sample(Prelude)
