"""Tension / Sky exchange. Distance travelled, physical size and time are separate."""
from stride import *
from scipy.interpolate import CubicSpline

def burn():
    # Metres per frame, sampled on an absolute audio grid, not a distance grid.
    u=np.arange(-8,146,1/120.)
    k=PchipInterpolator(*np.array([
        (-8,2.9),(0,4.15),(.7,5.8),(1.8,6.3),(3.1,8.7),(4.15,10.5),
        (5.9,8.1),(7.73,11.2),(8.7,12.1),(10.8,9.6),(11.8,12.7),
        (12.64,14.6),(14.6,11.15),(15.84,15.72),(16.8,17.6),(18.,14.2),
        (19.64,14.77),(20.44,16.66),(21.97,11.85),(23.4,15.6),(24.34,18.9),
        (25.7,16.4),(27.7,19.2),(28.45,22.5),(29.9,18.65),(32,24.2),
        (33.15,21.),(35.,17.78),(36.21,22.),(39.47,18.2),(40.2,24.6),
        (42.1,21.),(44.2,25.4),(46.8,19.66),(48.32,25.),(50.,20.),
        (52.2,25.9),(54.84,20.5),(56.44,26.),(59.45,22.6),(60.5,28.4),
        (63.42,32.),(64.,7.),(64.05,.5),(65.9,.085),(66.19,2.),(67,11.6),
        (69,26),(77,29.),(85,33.),(93,30.),(104,38),(115,41.),(119.96,49.),
        (120.3,4.),(123,.86),(128,.83),(147,1.)]).T)(u)
    phase=(u+.12)%1-.12
    energy=.801+.83*np.exp(-((phase-.215)/.148)**2)
    speed=k*energy
    s=np.cumsum(speed)*(STEP/120.)
    s-=s[960]
    return PchipInterpolator(u,s),PchipInterpolator(s,u)
metres,clock=burn()
def line():
    # yaw, pitch and wing attitude. The lateral speed comes from banking and
    # crossing the wind, not oscillation of the camera on every attack.
    keys=np.array([
     [-6,-4,6,-7,.68],[0,0,2,-9,.69],[2,8,12,-4,.697],
     [4,4,17,3,.677],[6,-18,12,11,.663],[8,-23,-1,19,.69],
     [10,-13,3,15,.755],[12,13,18,3,.684],[14,31,23,-8,.66],
     [16,35,14,-14,.685],[18,26,0,-16,.702],[20,11,-5,-11,.742],
     [22,-16,7,2,.734],[24,-25,22,15,.673],[26,-21,31,19,.657],
     [28,-2,33,12,.698],[30,24,25,-6,.688],[32,35,11,-16,.66],
     [34,26,4,-17,.668],[36,7,8,-8,.677],[38,-11,26,6,.728],
     [41,-22,41,17,.712],[44,-42,29,20,.688],[47,-28,7,10,.648],
     [50,-15,-6,-7,.69],[53,14,-14,-21,.732],[56,43,2,-13,.681],
     [60,49,36,7,.663],[63,37,48,18,.675],[64,35,48,18,.707],
     [67,34,47,17,.672],[70,17,34,5,.696],[76,-30,9,-14,.698],
     [82,-23,41,0,.738],[90,21,37,5,.695],[96,34,18,15,.689],
     [110,-41,6,3,.711],[116,-25,27,-7,.65],[120,0,38,-6,.67],
     [129,4,39,0,.71],[146,7,42,2,.73]],float)
    keys[:,0]=metres(keys[:,0])
    e=PchipInterpolator(keys[:,0],keys[:,1:])
    ss=np.arange(-260,metres(138),1.)
    yaw,pitch=e(ss)[:,:2].T*D
    n=vectors(np.sin(yaw)*np.cos(pitch),np.cos(yaw)*np.cos(pitch),np.sin(pitch))
    p=np.cumsum(n,axis=0)-n*.5
    return CubicSpline(ss,p-p[260]),e
spine,roll=line()
def frame(s):
    p=spine(s)
    d=unit(spine(s,1))
    q=unit(np.cross(d,[0.,0.,1.]))
    v=np.cross(q,d)
    r=roll(s)[...,2]*D
    x=np.cos(r)[...,None]
    y=np.sin(r)[...,None]
    return p,q*x+v*y,v*x-q*y,d
def camera(f):
    b=score(f);s=metres(b)
    p,rt,up,d=frame(s)
    d=unit(spine(s+47.)-spine(s-5.))
    up=unit(np.cross(rt,d))
    rt=np.cross(d,up)
    return p,rt,up,d,roll(s)[-1]
def site(s):
    p,rt,up,d=frame(s)
    def lay(x,y,z):return p+rt*np.asarray(x)[...,None]+up*np.asarray(z)[...,None]+d*np.asarray(y)[...,None]
    return lay
def plate(o):
    loc=site(0.)
    p,rt,up,d,fl=camera(FIRST)
    for side in (-1,1):
        u=np.linspace(-3.2,3.2,178)[None,:]
        v=np.linspace(0,5.,15)[:,None]
        x=u+.071
        y=-.032-.204*u+side*v
        o.mesh(p+rt*(x*19./fl)[...,None]+up*(-y*19./fl)[...,None]+19*d,1,(side,0,0),gc(x,y))
    # The front of the lake opens first, the two edges do not pivot together.
    loc=site(metres(3.12))
    for side in (-1.,1.):
        u=np.linspace(-1.03,1.03,151)[None,:]
        v=np.linspace(0.,1.,87)[:,None]
        z=v*side*1.11
        x0,z0=polar(u,z,.215)
        p=loc(-15.6+x0*61.,-14.*(u*u+z*z)-abs(z)*4.,-12.8+z0*61.)
        o.mesh(p,2.,(side,0.,0.),gc(u,z))

def cut(o,a,b):
    # Film edges are grown in the frame of the sky and rolled away from the
    # same incision. No camera-relative shims on the way past.
    s=np.linspace(metres(a),metres(b),int((metres(b)-metres(a))/2.15)+1)[:,None]
    i=clock(s)
    phase=PchipInterpolator(*np.array([(0,14),(3.6,17),(6,41),(8,74),(10,97),(12,56),
     (15,-6),(18,-65),(20,-72),(22,-40),(24,9),(26,28),(28,61),(30,80),(32,87),(34,67),(37,9),(43,-24),(52,-68),(57,-14),(64,23)]).T)(i)*D
    v=np.linspace(0,1.,39)[None,:]
    p,rt,up,d=frame(s)
    wander=np.sin(.0139*s)*8.+np.sin(.0035*s+1.48)*11.
    rise=np.sin(.0081*s-.31)*9.+np.cos(.003*s+1.8)*6.
    for side in (-1.,1.):
        teeth=.65*np.sin(s*.018+side*.7)+.28*np.sin(s*.049+side)+.07*np.sin(.165*s)
        span=68+44*teeth+16.*np.sin(i*1.12+side*2.8)
        bend=np.sin(s*.0087+side*.83)
        twist=phase+side*(.39+.38*bend)*v
        v1=side*span*v
        x,z=polar(v1,(v**1.41)*span*bend*.62,twist)
        xyz=p+rt*(wander+x)[...,None]+up*(rise+z)[...,None]+d*(span*(.27*v*v-.6*v*bend))[...,None]
        # Pass rolled displacement as an independent vector on the two
        # physical halves. It is applied in the vertex stage after detonation.
        xx,zz=polar(side*(37.+11.*teeth),13.*bend,phase)
        vec=rt*xx[...,None]+up*zz[...,None]+d*(side*5.2)
        o.mesh(xyz,31. if side<0 else 32.,vec,gc(s,v))

def outrun(o,a,b):
    # Optically small pressure wave whose two calligraphic arcs precede the
    # moving rip. Width is in metres, not a fixed glyph in front of the lens.
    s=np.linspace(metres(a),metres(b),int((metres(b)-metres(a))/1.45)+1)[:,None]
    p,rt,up,d=frame(s)
    x=np.sin(.0139*s)*8.+np.sin(.0035*s+1.48)*11.
    z=np.sin(.0081*s-.31)*9.+np.cos(.003*s+1.8)*6.
    v=np.linspace(-1.,1.,7)[None,:]
    for j in range(2):
        o.mesh(np.broadcast_to(p+(rt*x[...,None]+up*z[...,None]),(len(p),7,3)),33.+j,rt,gc(s,v))

def vane(o,s,side,angle,span,draft,lift,inkid,flip=1.,kind=41):
    # Crosswind rather than vanishing-point ribbons. Two related silhouettes:
    # an almost tangential cloud crest and a wide leaf of a pressure wave.
    loc=site(s)
    u=np.linspace(0,1.,25)[:,None]
    v=np.linspace(.0,1.,7)[None,:]
    j=1.7*np.sin(.041*s)
    force=span*(.18+.39*np.sin(u*np.pi)**.67)
    wgt=.07+np.sin(u*np.pi)**.84
    r=lift+span*(.21*(u-.42)**2+.074*np.sin(4.17*u)**2)+draft*(v-.04)*wgt
    h=span*(u-.46)
    a=angle*D+j*.08+flip*(.084+.18*np.sin(s*.11))*(u-.37)
    x,z=polar(side*r,h,a)
    depth=flip*(.11+np.sin(.11*s)*.25)*h-1.08*v*draft-.085*force*np.sin(3.*v)
    pos=loc(x,depth,z)
    o.mesh(pos,kind,(s,side,inkid),gc(u,v))

def rapid(o,a,b):
    # Lay up wind-sheared strata at real, non-periodic spacing. The pulses
    # bunch up at crests but their width/stand-off never scales with propulsion.
    rnd=random.Random(27486)
    def R(a,b):return rnd.uniform(a,b)
    for i in range(a,b):
        side=1 if i%2==0 else -1
        a0=(-32 if side==1 else 30)+28*sin(i*1.619)
        for t in ([-.042,.138,.356] if i%4==0 else [-.038,.232] if i%4==3 else [.084]):
            s=metres(i+t)+R(-1.,1.)
            vane(o,s,side,a0+R(-9,17),R(82,131),R(5,13),R(5.7,10.3),[1,2,0,4,3,0][i%6],side,41)
    s=181.
    while s<metres(b):
        phase=clock(s)
        side=rnd.choice([-1,1])
        pocket=sin(s*.0043-.57)
        angle=R(-27.,32.)+59.*sin(phase*1.1)+32.*sin(s*.0034)
        if abs(pocket)<.88:
            vane(o,s,side,angle,R(62,110),R(4.2,19),R(12.3,25.4),rnd.choice([0,1,1,4,0,3,2]),side,42)
        s+=R(23.,56.)
def edge(o,i,side,ang,start,end,height,width,turn,tip,ix,rough=.0):
    s=metres(i)
    loc=site(s)
    u=np.linspace(.0,1.,95)[:,None]
    v=np.linspace(.0,1.,28)[None,:]
    a=ang*D
    w=width*(.01+np.sin(u*np.pi)**.75)
    x=side*(height+tip*np.cos(4.1*u+1.34)+w*v+.059*w*np.sin(u*23.+v*3.)*rough)
    h=(u-.46)*(end-start)+w*(.24*v*v-.1*v)
    x,z=polar(x,h,a+turn*(u-.5))
    depth=start+u*(end-start)*.69+w*.53*np.sin(.42*(v+.03)*3.14159+u*3.)+44.*np.sin(4.45*u-.56)
    o.mesh(loc(x,depth,z),43,(s,side,ix),gc(u,v))
    v1=np.array([[0.,.017]])
    x1=side*(height+tip*np.cos(4.1*u+1.34)-2.1+v1*w+.059*w*np.sin(u*23.)*rough)
    x,z=polar(x1,(u-.46)*(end-start),a+turn*(u-.5))
    o.mesh(loc(x,start+u*(end-start)*.69+w*.53*np.sin(.0396+u*3.)+44.*np.sin(4.45*u-.56),z),44,(s,side,ix),gc(u,v1))

def lifts(o):
    # Larger cloud sides intercept the near layers at oblique angles.
    for q in [
     (1.58,-1,43.,-14,99,43,101,-.55,18,4,.55),
     (3.24,1,-18.,-17,199,77,115,.79,23,1,.69),
     (4.7,1,66,-71,186,44,179,1.03,26,0,.7),
     (6.25,-1,-16,-146,193,62,162,.66,34,2,.22),
     (7.24,-1,16,-122,236,89,228,-.31,55,4,.27),
     (8.1,1,24,-91,291,51,220,1.43,19,1,.14),
     (9.75,1,-29,-95,309,104,191,.49,38,3,.12),
     (11.63,-1,42,-66,227,71,235,1.44,41,0,.18),
     (12.45,1,-49,-174,227,72,306,.27,35,4,.65),
     (13.67,1,45,-154,251,116,248,-1.31,68,1,.24),
     (14.89,-1,-72,-135,236,82,312,.48,49,0,.71),
     (16.91,1,18,-212,301,135,288,1.17,78,4,.7),
     (17.12,-1,-5,-91,341,90,306,-.89,49,2,.64),
     (18.42,1,-20,-274,237,102,294,.43,61,3,.12),
     (19.8,-1,49,-265,227,62,308,-.79,32,1,.51),
     (21.31,1,5,-186,321,87,241,-.65,53,0,.57),
     (23.,-1,-25,-127,320,110,234,.83,70,2,.62),
     (24.44,1,94,-315,226,76,407,-1.22,31,0,.73),
     (25.47,-1,20,-212,301,72,188,.92,46,4,.71),
     (26.13,1,-52,-249,342,101,286,-.33,60,3,.7),
     (27.68,-1,9,-174,416,98,316,-.61,34,2,.4),
     (29.04,1,64,-211,436,79,264,1.41,32,0,.8),
     (30.28,-1,62,-190,352,81,363,.74,54,4,.44),
     (31.71,1,-27,-216,366,140,376,-.73,74,1,.9),
     (32.66,-1,-53,-310,242,126,340,1.09,61,3,.1),
     (34.,1,24,-123,449,103,374,.52,77,4,.8),
     (35.33,-1,-6,-234,305,91,242,-.81,39,2,.44)]:
        if round(q[0],2) not in [1.58,6.25,8.1,9.75,12.45,18.42,19.8,21.31,26.13,27.68,30.28,34.]:
            edge(o,*q)
def fleece(o,i,radius,angle,side,material):
    u=np.linspace(0.,1.,79)[None,:]
    v=np.linspace(0.,1.,45)[:,None]
    s=metres(i)
    loc=site(s)
    x=radius*(u-.29)
    z=side*radius*((.47-v)*.61+.169)
    x,z=polar(x,z,angle*D)
    p=loc(x,radius*(.41*u+.19*v-.36+.32*np.sin(u*5.1+.32)),z)
    o.mesh(p,45,(s,side,material),gc(u,v))
def immersion(o):
    for t,w,a,side,mat in [
     (2.7,235,165,1,1),(4.4,381,7,1,0),(6.6,384,150,-1,0),
     (9.6,454,11,-1,4),(10.5,584,99,1,2),(13.18,442,216,1,4),
     (14.7,650,16,-1,0),(16.37,598,155,1,2),(18.9,600,61,1,4),
     (20.87,527,168,-1,3),(23.1,755,192,1,1),(24.8,535,33,1,4),
     (27.4,893,171,-1,2),(30.16,642,41,-1,1),(31.7,927,127,1,4),
     (33.5,583,11,1,2)]:
        if t not in [2.7,6.6,10.5,16.37,20.87,24.8,30.16]:
            fleece(o,t,w,a,side,mat)
def build():
    o=Mason()
    plate(o);cut(o,1.,38.);outrun(o,.0,38.);lifts(o);rapid(o,1,35);immersion(o)
    return o.get()

def lead(b):
    # The pulse travels through the membrane before the eye traverses its wound.
    return float(metres(b)+PchipInterpolator([-.8,0.,.65,1.8,3.,7.,10.,16.,19.,24.,28.,32.,53.,64.,65.,69.,80.,131.],
     [2.,16.,73.,143.,155.,199.,151.,253.,204.,259.,194.,271.,255.,50.,41.,195.,212.,300.])(b)+
     9.*sin(tau*(b-.049))*smooth(.05,1.,b))
class Needle(Day):
    make=staticmethod(build)
    eye=staticmethod(camera)
    def sources(self):
        v,g,a,h=super().sources()
        v=v.replace('vec3 displaced(float b){','uniform float metres, metres1, lead, lead1;\nvec3 displaced(float b){')
        v=v.replace('if(kind==30.){',(here/'pinion.glsl').read_text(encoding='utf8')+'else if(kind==30.){')
        g=g.replace('void main(){','uniform float metres, lead;\nvoid main(){')
        g=g.replace('if(mode==30.){',(here/'silver.glsl').read_text(encoding='utf8')+'else if(mode==30.){')
        return v,g,a,h
    def stage(self,f):
        b=score(f)
        for suffix,t in [('',b),('1',b-.03986)]:
            for k,val in [('metres',metres(t)),('lead',lead(t))]:
                if k+suffix in self.geo:self.geo[k+suffix]=float(val)
        return super().stage(f)
if __name__=='__main__':test(Needle)
