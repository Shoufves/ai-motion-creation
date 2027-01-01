"""At the lip of the artificial sky, its incision and the eye part ways.
Both curves pass the same cobalt promontory but not at the same time."""
from jet import *
import jet

def keyed(keys,kind=CubicSpline):
    v=np.array(keys,float)
    v[:,0]=metres(v[:,0])
    return kind(v[:,0],v[:,1:],axis=0)
delta=keyed([
 (7,0,0),(8.8,0,0),(10.,22,16),(11,68,41),(12.,145,110),
 (14.,421,264),(16.,606,437),(18.,648,551),(19.,576,539),(20.,443,455),
 (21.,309,337),(22.,176,179),(23.,76,55),(24.,4,3),(25.,0.,0.),(26.,0.,0.)])
headings=keyed([
 (8.,-23,-1,19,.69),(9.,-18,1,18,.68),(10.,-6,9,13,.678),
 (11.,9,15,7,.68),(12.,18,14,0,.644),(13.,14,6,-9,.618),
 (14.,1,-7,-15,.636),(15.,-15,-18,-17,.649),(16.,-32,-29,-15,.661),
 (17.5,-50,-32,-9,.672),(19,-60,-35,-2,.701),(20.,-60,-34,4,.697),
 (21.5,-51,-30,10,.678),(22.5,-41,-19,14,.641),
 (23.,-33,-9,17,.62),(23.65,-27,10,19,.631),
 (24.,-23,22,15,.658),(25.,-23,29,13,.691),(26.,-21,31,19,.657)])
def swing(s):
    return float(smooth(metres(8.9),metres(10.5),s)*(1-smooth(metres(24),metres(25.1),s)))
def ride(s):
    if s<metres(8.8) or s>metres(25):return spine(s)
    x,h=delta(s)
    return spine(s)+[x,0,h]
def camera(f):
    b=score(f)
    if b<=8.9 or b>=25.1:return jet.camera(f)
    s=metres(b)
    p,r,u,d,fl=jet.camera(f)
    yaw,el,bank,lens=headings(s)
    mix=swing(s)
    n=unit((1-mix)*d+mix*np.array([sin(yaw*D)*cos(el*D),cos(yaw*D)*cos(el*D),sin(el*D)]))
    q=unit(np.cross(n,[0,0,1.]))
    h=np.cross(q,n)
    a=(bank*mix+(1-mix)*roll(s)[2])*D
    return ride(s),cos(a)*q+sin(a)*h,cos(a)*h-sin(a)*q,n,fl*(1-mix)+lens*mix
def flysite(s):
    p=ride(s);d=unit(ride(s+3)-ride(s-3))
    q=unit(np.cross(d,[0.,0.,1.]));u=np.cross(q,d)
    return lambda x,y,z:p+q*np.asarray(x)[...,None]+u*np.asarray(z)[...,None]+d*np.asarray(y)[...,None]
def bough(o,first,last):
    # An immense print has become a physical layer in the vault. Its surface
    # slopes away from the racing fissure. The loops of its underside are solid.
    s=np.linspace(first,last,561)[:,None]
    u=(s-first)/(last-first)
    p=spine(s)
    t=clock(s)
    for side in (-1.,1.):
        swell=np.sin(6.73*u+side*3.95)
        nose=(.29+.71*np.sin(u*pi)**.61)
        width=(1320.+side*41.)*nose*(1.+.22*swell+.06*np.sin(u*16.+side)+.033*np.sin(52.*u))
        def shape(v,pad=0.):
            x=v*width
            c=np.cos(9.*u-1.44*v+side)
            r=side*(x+pad)+np.sin(9.37*u)*88.+np.sin(19.79*u)*22.
            y=-v*width*(.28*c-.12)+.13*v**1.6*side*width
            z= -x**2*.00071 + x*(.16*-side+.23*c)+16.*swell-87.-127.*np.sin(3.14*u)+.2*y
            return p+vectors(r,y,z)
        v=np.linspace(0,1.,83)[None,:]
        h=shape(v)
        # the lip has a single continuous impression on both faces
        o.mesh(h,50.,(first,last,side),gc(s,v))
        a=np.linspace(0.,1.,8)[None,:]
        o.mesh(shape(a*.0)-vectors(side*2.1*np.sin(pi*a),a*8.,a*47.),51,(first,last,side),gc(s,a))
        w=np.linspace(0.,1.,11)[None,:]
        o.mesh(shape(.015*w)+vectors(-side*2.5*(1.-w),-3.*w,4.1+4.8*np.sin(w*pi)),52,(first,last,side),gc(s,w))

def foil(o,i,width,dx,dy,dz,a,rot,pal,layer=54):
    # Porcelain talons precede the fracture, driven apart at the two corners.
    s=metres(i)
    u=np.linspace(.0,1.,96)[:,None]
    v=np.linspace(.0,1.,27)[None,:]
    loc=site(s)
    l=width
    def point(v):
        w=l*(.005+np.sin(pi*u)**.82)*(.46+.12*np.cos(u*6.27+pal))
        x=l*(u-.48)
        z=w*v-.26*l*np.sin(4.*u+.57)
        x,z=polar(x,z,a*D+rot*(u-.5))
        return loc(dx+x,dy-l*.4*np.sin(3.*u+1.1*v),dz+z)
    o.mesh(point(v),layer,(s,np.sign(dx),pal),gc(u,v))
    t=np.linspace(0,1,3)[None,:]
    rim=point(t*.0)+vectors(0.,7.*t,-12.*t*np.sin(u*pi))
    o.mesh(rim,55,(s,np.sign(dx),pal),gc(u,t))

def aurora(o):
    bough(o,697.,2664.)
    # From a distance these cuts read as a concave moon. The eye crosses
    # the blue underside after the light has already reached its far lip.
    for data in [
      (11.15,382,-230.,31.,94.,-41.,.9,1),
      (12.25,328,-313.,78.,-8.,142.,.75,0),
      (14.71,550,-461.,23.,153.,149.,.31,2),
      (16.36,499,-357.,73.,99.,130.,.23,4),
      (19.3,566,-532.,41.,-1.,202.,1.5,0),
      (21.7,638,-575.,58.,168.,150.,1.38,1),
      (24.74,518,-222.,154.,137.,-61.,-.61,0),
      (24.95,471,158.,180.,111.,37.,.08,4),
      (24.37,362,167.,117.,-69.,29.,.49,2),
      (25.47,443,-182.,130.,-102.,167.,-.55,3)
      ]:
        if data[0] in (11.15,):foil(o,*data)
    for side in (-1,1):
        a=np.linspace(-1.,1.,153)[:,None];v=np.linspace(.0,1.,55)[None,:]
        loc=site(metres(24.38))
        x,h=polar(a*268.,side*v*268.,.202)
        o.mesh(loc(x,41.-(a*a+v*v)*67.+58.*a,h+24.),56,(metres(24.38),side,0.),gc(a,v))

def skim(o,s,degrees,side,material,plume,seed,W,A,L):
    # The leading edge is much longer than it is wide; its back is scalloped,
    # and its two vanishing points are outside the action lane.
    u=np.linspace(.0,1.,30)[:,None];v=np.linspace(0.,1.,6)[None,:]
    loc=flysite(s)
    width=W*np.sin(pi*u)**.78*(1.73-u)
    x=side*(L+width*v+.13*A*(u-.47)**2)
    z=A*(u-.51)
    x,z=polar(x,z,degrees*D+side*.104*np.sin(4.6*u+seed))
    y=-.8*width*v+np.sin(u*4.9+seed)*3.-side*.08*A*(u-.41)
    o.mesh(loc(x,y,z),57+plume,(s,side,material),gc(u,v))
def fletch(o,start,end):
    r=random.Random(7395);R=r.uniform
    for i in range(start,end):
        count=[3,1,2,2,3,2,1,2][i%8]
        side=r.choice([1,-1])
        if i<5:count=1
        if 13<=i<24:continue
        if i in (21,22):side=1
        ang=R(5.,49.)*side
        for j in range(count):
            t=metres(i+[-.105,.1,.289][j])
            wide=R(2.6,9.8) if j==0 else R(1.1,4.4)
            skim(o,t,ang+R(-12.,11.),side,r.choice([0,1,4,2,0,1]),0,R(0.,6.),wide*.66,R(97.,164.),R(13.,21.4))
    s=188.
    while s<metres(end):
        t=clock(s)
        side=r.choice([1,-1])
        if not 12.3<t<24.5:
            deg=R(-43,62)*side
            skim(o,s,deg,side,r.choice([1,4,1,0,0,2,3]),1,R(0.,6.),R(5.2,12.),R(119.,253.),R(30.,50.))
        s+=R(25.,52.)
def sea(o):
    for q in [
      (2.68,1,-18.,-13,188,90,131,.74,16,1,.45),
      (4.45,1,66,-71,171,57,197,1.03,26,0,.7),
      (5.2,-1,5,-87,143,60,136,.23,19,1,.12),
      (6.96,-1,31,-74,216,115,196,-.21,59,4,.27),
      (7.15,1,22,-125,220,66,153,.72,34,2,.42),
      (8.89,-1,51,-82,206,78,255,-.54,23,0,.31),
      (9.47,1,-26,-74,167,84,191,.08,31,1,.42),
      (11.1,-1,-41,-97,183,89,163,.25,38,4,.39),
      (25.47,-1,20,-212,301,72,188,.92,46,4,.71),
      (26.13,1,-52,-249,342,111,301,-.33,52,1,.7),
      (27.68,-1,9,-174,416,115,316,-.61,34,2,.4),
      (29.04,1,64,-211,436,79,264,1.41,32,0,.8),
      (30.28,-1,62,-190,352,81,363,.74,54,4,.44),
      (31.71,1,-27,-216,366,140,376,-.73,74,1,.9),
      (32.66,-1,-53,-310,242,126,340,1.09,61,3,.1),
      (34.,1,24,-123,449,103,374,.52,77,4,.8)]:
        edge(o,*q)
    for t,w,a,side,mat in [(4.4,348,12,1,0),(7.82,414,189,1,0),
          (10.,591,175,-1,1),(26.1,533,139,-1,0),(28.2,687,64,1,2),
          (30.16,642,41,-1,1),(31.7,927,127,1,4),(33.5,583,11,1,2)]:
        fleece(o,t,w,a,side,mat)
def scud(o):
    # The negative of an ink cloud lifts off the cut and lags behind the lens.
    u=np.linspace(.0,1.,48)[None,:]
    v=np.linspace(.0,1.,18)[:,None]
    for i,deg,high,sx,sz,c in [
         (12.15,15.,-46.,250.,80.,1),(13.16,18.,-66.,326.,110.,4),
         (14.53,30.,-71.,379.,144.,0),(15.23,18.,-76.,225.,90.,1),
         (16.10,24.,-76.,354.,132.,1),(17.49,32.,-76.,380.,120.,0),
         (18.46,31.,-103.,386.,174.,2),(19.21,24.,-78.,405.,131.,0),
         (20.25,16.,-88.,547.,98.,1),(21.6,9.,-71.,376.,128.,0),
         (22.35,3.,-51.,310.,103.,4)]:
        s=metres(i)
        p,r,h,n,_=camera(step(i))
        vec=unit(ride(s+1.)-ride(s-1.))
        x,z=polar(sx*(u-.51),sz*(.49-v),deg*D)
        arc=37.*np.cos(3.*u+v*2.4)
        if i==14.53:continue
        origin=p+high*h+vec*52.+r*(43.*cos(1.45*i))
        pos=origin+r*x[...,None]+h*(.87*z+.52*arc-13.)[...,None]+n*(arc+sx*(u-.37)*.39)[...,None]
        o.mesh(pos,59,(s,high,c),gc(u,v))
def build():
    o=Mason()
    plate(o);cut(o,1.,10.6);cut(o,25.1,38.);outrun(o,.0,38.)
    sea(o);fletch(o,1,35);aurora(o);scud(o)
    return o.get()
def front(b):
    # Jet runs away over the outer sheet. Its advancing tip is visible
    # before the cut; at the far edge the viewer catches up and overtakes it.
    top=float(PchipInterpolator([8.,9.,11.,12.,14.,16.,18.,20.,22.,23.,24.,24.7,26.,27.],
             [776.,860.,1130.,1340.,1670.,1980.,2268.,2461.,2512.,2522.,2534.,2717.,3002.,3200.])(b))
    mu=smooth(8.,10.,b)*(1.-smooth(24.1,26.2,b))
    return float(lead(b)*(1.-mu)+mu*top)
class Exchange(Needle):
    make=staticmethod(build)
    eye=staticmethod(camera)
    def sources(self):
        v,g,a,h=super().sources()
        v=v.replace('if(kind==1.){',(here/'fold.vert').read_text(encoding='utf8')+'else if(kind==1.){',1)
        g=g.replace('if(mode==31.',(here/'fold.frag').read_text(encoding='utf8')+'else if(mode==31.',1)
        a=(here/'summit.frag').read_text(encoding='utf8')
        return v,g,a,h
    def stage(self,f):
        b=score(f)
        for suffix,t in [('',b),('1',b-.03986)]:
            for k,val in [('metres',metres(t)),('lead',front(t))]:
                if k+suffix in self.geo:self.geo[k+suffix]=float(val)
        return Day.stage(self,f)
if __name__=='__main__':test(Exchange)
