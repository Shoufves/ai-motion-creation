"""Once more from rest. A puncture in the flower becomes a folded vault.
The eye crosses the caustic, looks along the retreating print, then bank-turns
into the untouched side. All bearings refer to a common transported frame."""
from recoil import *
import recoil
glance=stations([
  (66,0,0,0,.69),(69,2,2,1,.654),(73,-7,-2,7,.643),(78,2,0,-4,.712),
  (81,4,2,-7,.659),(85,-5,4,-4,.646),(89,4,1,9,.68),
  (92,10,-3,9,.71),(94.,18,-5,4,.675),(95.1,27,1,-9,.662),
  (95.9,44,5,-18,.617),(96.55,74,6,-22,.569),(97.2,103,7,-20,.585),
  (97.61,110,7,-8,.61),(98.4,107,8,10,.637),
  (99.54,71,7,18,.64),(101.8,18,5,11,.688),
  (103.8,5,2,6,.68),(105.2,3,3,7,.714),(107,-2,0,3,.714),
  (110,2,-5,0,.706),(113,-6,3,-12,.66),(116,4,5,-7,.639),
  (119,1,1,0,.657),(120,0,0,0,.696),(123,-2,-2,-1,.726),
  (131,-6,-4,-5,.764)])
def chase(f):
    b=score(f)
    p,r,h,d,fl=eye(f)
    if b<=66.:return p,r,h,d,fl
    yaw,pitch,roll0,focus=glance(b)
    yaw*=D; pitch*=D; roll0*=D
    fw=d*cos(yaw)+r*sin(yaw)
    right=r*cos(yaw)-d*sin(yaw)
    n=fw*cos(pitch)+h*sin(pitch)
    up=h*cos(pitch)-fw*sin(pitch)
    return p,right*cos(roll0)+up*sin(roll0),up*cos(roll0)-right*sin(roll0),n,float(fl+(focus-fl)*smooth(66.,67.,b))

def ribbon(o,start,stop,k,side,radius,arc0,arc1,width,material,shift):
    # Concave sweep of a single giant curved piece of sky, not a billboard.
    s=np.linspace(space(start),space(stop),round((space(stop)-space(start))/7)+1)[:,None]
    t=(s-s[0])/(s[-1]-s[0])
    v=np.linspace(.0,1.,27)[None,:]
    p,r,h,n=frame(s)
    def lay(v):
        wing=.04+.96*np.sin(t*pi)**.54
        q=(.5-.5*np.cos(t*pi))
        rot=arc0*D+q*((arc1-arc0)*D)+side*shift*v+.35*np.sin(t*7.+k)*v
        relief=np.sin(5.*t+k*.647)
        ridge=radius*(1.02+.22*relief+.21*np.sin(10.7*t+k))
        gap=(.46+.87*wing)*width
        z=gap*v*.25*np.sin(2.73*t+4.81*v+k)+.087*gap*np.cos(6.*t-k)*v
        x,z=polar(side*(ridge+gap*v),z,rot)
        y=gap*(.32*np.sin(v*3.1+t*3.51)*v+.24*v*v)*side
        return p+r*x[...,None]+h*z[...,None]+n*y[...,None]
    a=lay(v)
    o.mesh(a,89,(start,stop,material),gc(s,v))
    if k%3!=0:
        w=np.array([[-.016,-.009]])
        o.mesh(lay(w),90,(start,stop,material),gc(s,w))
def archipelago(o):
    for j,r in enumerate([
        (66.34,71.96,1,144.,16,113,411,0,-.59),
        (66.13,70.6,-1,81.,-14,15,611,4,1.08),
        (67.47,72.83,-1,151.,85,26,568,2,.75),
        (69.7,76.09,1,135.,-84,54,656,1,1.19),
        (71.,75.46,-1,96.,43.,95,446,0,-1.13),
        (72.1,78.12,1,221.,161,227,783,4,-.64),
        (73.6,79.7,-1,111.,-47,28,455,3,-1.16),
        (75.3,81.37,1,151.,7.,-98,557,0,.92),
        (76.74,83.91,-1,177.,-6,-93,612,1,.16),
        (78.2,84.8,1,209.,72.,-12,719,4,-.77),
        (80.59,86.2,1,95.,-101,-244,628,0,.69),
        (81.15,87.7,-1,134.,-78,-38,517,2,-1.16),
        (83.97,88.7,1,187.,91.,180,719,4,.46),
        (85.18,91.38,-1,139.,-103.,-227,546,0,-.98),
        (86.5,94.9,1,166.,-85.,-20,777,4,1.21),
        (88.04,94.55,-1,174.,-82.,17.,691,1,-.68),
        (90.14,95.,1,126.,62.,81.,553,2,.69),
        (91.48,96.67,-1,222.,-29.,88.,637,4,.45),
        (93.14,102.96,1,343.,-61.,-21.,1045,1,.73),
        (93.81,102.32,1,512.,43.,79.,937,0,-.79),
        (95.1,101.37,1,523.,8.,-1.,800,3,.61),
        (97.13,101.47,1,173.,-83.,-137.,684,2,-.44),
        (99.98,107.13,-1,189.,103.,-9.,761,0,-.51),
        (101.2,106.08,1,127.,-114.,7.,635,4,-.84)]):
        ribbon(o,r[0],r[1],j,*r[2:])

def leaf(o,b,ang,reach,rest,length,flip,ink,tilt,throat=False):
    # One curled paring: moving crest, a crease and an unpainted sliver.
    s=space(b)
    p,r,h,n=frame(s)
    alpha=ang*D
    across=r*cos(alpha)+h*sin(alpha)
    upward=h*cos(alpha)-r*sin(alpha)
    u=np.linspace(-1.,1.,49)[:,None]
    v=np.linspace(.0,1.,14)[None,:]
    def lay(v):
        breadth=(1.-u*u)**.69
        x=rest+reach*(.18*u*u+v*breadth*.63+.086*np.sin(4.3*u+b))
        z=u*length
        x,z=polar(x,z,u*tilt+.19*v*sin(3.5*b))
        dep=length*(.39*u+.117*np.sin(5.*u-b))*.69*flip-v*reach*.47
        return p+across*x[...,None]+upward*z[...,None]+n*dep[...,None]
    o.mesh(lay(v),93 if throat else 91,(b,flip,ink),gc(.5+.5*u,v))
    if not throat and int(b*17)%3==0:
        v0=np.array([[-.057,-.051]])
        o.mesh(lay(v0),92,(b,flip,ink),gc(.5+.5*u,v0))
def driving(o):
    rng=random.Random(5121707)
    R=rng.uniform
    # From partly shut to huge. The edges physically sweep behind the eye;
    # longer crossing chords carve black and white planes into each other.
    for i in range(67,95):
        heading=61.*np.sin((i-73)*.46)+33.*cos(.24*i)
        m=[3,2,2,3,4,2,1,3][i%8]
        for j in range(m):
            s=i+[.23,.65,.87,.439][j]+R(-.079,.071)
            deg=heading+[.0,173.,256.,72.][j]+R(-24.,31.)
            pal=[0,1,4,2,0,3,1,0][(i+j*3)%8]
            l=R(134.,279.)
            if 77<=i<82:deg+=93.
            leaf(o,s,deg,R(133,241),R(44,106),l,R(-1.2,1.2),pal,R(-.81,.81))
        if i in (68,72,74,76,80,81,84,85,89,91,92):
            surf(o,i+.34,heading+47.,i%5,148,.84,.13,1.87,axis=eye)
    # At the pass, the still blue-white fabric suddenly stays behind.
    for i in [94.56,95.07,95.48,96.14,96.51,96.73,97.04,97.24,98.03,98.62,99.17,100.24,101.27,102.11,103.5]:
        side=1. if int(i*11)%2 else -1.
        deg=90.*side+R(-32.,32.)
        if i>100:deg+=37.
        leaf(o,i,deg,R(111.,238.),R(69.,133.),R(171.,288.),R(-.75,.71),int(i*7)%5,.33*side,True)

def estrade(o):
    # The moving light leaves a jagged trace in the underside. Its two lips
    # exist on both sides of the moment we pass its head, in the same frame.
    s=np.linspace(space(67.2),space(108.),1462)[:,None]
    p,e,h,n=locus(s)
    b=onset(s)
    u=np.linspace(0.,1.,27)[None,:]**1.49
    normal=np.sin(s*.0061)
    for side in (-1.,1.):
        reach=269.+82.*normal+58.*np.sin(s*.019+side)
        y=np.sin(s*.0047+side)*104.*u
        amp=u*reach
        swept=np.sin(s*.00313+side*.8)
        rise=amp*(.57*swept+.324*np.sin(u*5.2))
        point=p+e*(side*amp)[...,None]+h*rise[...,None]+n*y[...,None]
        shift=side*e*(87.+61.*normal+26.*swept)[...,None]+h*(57.*np.sin(s*.005+2.*side))[...,None]
        o.mesh(point,94 if side<0 else 95,shift*(1.-.12*u)[...,None],gc(s,u))
def vault(o):
    archipelago(o);estrade(o);driving(o)
    lightning(o,66.02,100.)
def build():
    o=Mason()
    wall(o);vault(o)
    return o.get()
class Race(recoil.Race):
    eye=staticmethod(chase)
    make=staticmethod(build)
    def maps(self):
        super().maps()
        path=art/'Plumage.png'
        self.upload('silk',rgb(path))
    def sources(self):
        v,g,a,h=super().sources()
        v=v.replace('if(kind>=84.',(here/'overtake.vert').read_text(encoding='utf8')+'else if(kind>=84.',1)
        g=g.replace('if(mode>=84.',(here/'overtake.frag').read_text(encoding='utf8')+'else if(mode>=84.',1)
        g=g.replace('sampler2D flower,','sampler2D silk,flower,',1)
        v=v.replace('float lift=1.-smoothstep(60.6,63.9,b);','float lift=1.-smoothstep(60.6,63.9,b)+smoothstep(66.,67.2,b);')
        g=g.replace('beat>64.03','(beat>64.03&&beat<66.26)||beat>100.85')
        for shadow in ('&& beat<64.',):
            g=g.replace(shadow,'&& (beat<64.||beat>66.84&&beat<96.4)')
        g=g.replace('1.-smoothstep(63.3,64.,beat)','1.-smoothstep(63.3,64.,beat)+smoothstep(66.9,68.,beat)*(1.-smoothstep(95.,96.4,beat))')
        g=g.replace('if(beat<53.||length(tc)', 'if(beat>68.3||beat<53.||length(tc)')
        a=a.replace('col=vec4(pigment,1.);',(here/'beyond.glsl').read_text(encoding='utf8'))
        return v,g,a,h
if __name__=='__main__':test(Race)
