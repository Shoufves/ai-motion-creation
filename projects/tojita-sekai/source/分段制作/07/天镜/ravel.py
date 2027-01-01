"""The velvet of the sky folds into its own negative. The same world
coordinate s runs from the light's lead through the eye to the trailing scar."""
import arrebol
from arrebol import *

def plough(o,first,last,side,angle,turn,breadth,bank,stage):
    # A long oblique split, with a buckled cloud roof over the rip.
    s=np.linspace(space(score(first)),space(score(last)),(last-first)*5+1)[:,None]
    p,r,h,n=frame(s)
    u=(s-s[0])/(s[-1]-s[0])
    v=np.linspace(.0,1.,67)[None,:]
    a=D*(angle+turn*(.5-.5*np.cos(pi*u))+.13*turn*np.sin(u*8.))
    e=side*(r*np.cos(a)[...,None]+h*np.sin(a)[...,None])
    g=h*np.cos(a)[...,None]-r*np.sin(a)[...,None]
    span=breadth*(.28+.72*np.sin(pi*u)**.39)
    wave=.51+.49*np.sin(u*8.3+bank)
    base=(135.+156.*wave+51.*np.cos(2.4*u*2*pi+stage))
    def shape(v):
        flare=np.sign(v)*np.abs(v)**1.5*span
        curl=.53*np.sin(5.*u+bank)+.29*np.sin(11.*u+v+stage)
        phase=v*3.8+u*3.1+stage
        relief=np.abs(np.sin(phase*pi))-.45
        x=base+flare*(.83+.18*relief)
        z=(.37*span*curl+span*(.56*np.sin(4.*v+curl)*v-.26*v*relief))
        x,z=polar(x,z,(v-.12)*bank*.76)
        y=span*(.34*np.cos(4.*v+7.*u)*v+.13*v*relief)
        return p+e*x[...,None]+g*z[...,None]+n*y[...,None]
    o.mesh(shape(v),240,(first,side,stage),gc(s,v))
    q=np.array([[-.035,-.003]])
    o.mesh(shape(q),241,(first,side,stage),gc(s,q))

def stroke_cloud(o,f,side,deg,span,lip,skew,key,kind=242):
    # The inner edge is a long interrupted S; its shadow and the plate
    # are two faces on a shared crease. The beat peels them an instant apart.
    s=space(score(f))
    p,r,h,n=frame(s)
    a=deg*D
    e=side*(r*cos(a)+h*sin(a))
    g=h*cos(a)-r*sin(a)
    u=np.linspace(-1.,1.,103)[None,:]
    v=np.linspace(.0,1.,33)[:,None]
    def shape(v):
        A=(1.-u*u)**.62
        crest=np.sin(u*4.3+f*.617)
        curve=.81+.19*np.cos(u*4.-key)
        x=lip+span*(.37*u*u+.05*crest+v*A*curve)
        z=span*(u*1.28+v*.45*np.sin(u*2.+key))
        m=.086*np.sin(5.*v+3.*u+f)
        x,z=polar(x,z,skew*(.33*u+.26*v)+m)
        y=span*(.71*skew*u+.19*crest-.09*v+.31*v*v*skew+.16*np.abs(np.sin(pi*v*2.8)))*.86
        return p+e*x[...,None]+g*z[...,None]+n*y[...,None]
    o.mesh(shape(v),kind,(score(f),side,key),gc(u,v))
    if kind==242:
        w=np.array([[-.036,-.015,-.002]]).T
        o.mesh(shape(w),243,(score(f),side,key),gc(u,w))

def incision(o):
    # We see this cut turn from a streak of light to a blue-white canopy.
    # Across the furrows the whole flower can be read just once.
    p,r,h,n=frame(space(score(9314)))
    for side in (-1,1):
        u=np.linspace(0.,1.55,165)[None,:]
        v=np.linspace(-1.46,1.46,153)[:,None]
        pleat=side*(u*.85+.13*v+.046*np.sin(v*3.36-2.81*u))
        crest=np.abs(np.sin(pleat*12.9))-.61
        x=side*(u*1316.+4.+2.*np.sin(v*5.1))+v*216.
        y=-129.*crest+u*(74.-233.*v*side)-158.*v*v
        z=836.*v+75.*np.sin(4.83*u+v*1.45)
        q=p+r*x[...,None]+h*z[...,None]+n*y[...,None]
        o.mesh(q,244,(side,0.,0.),gc(u,v))
def heart(o):
    p,r,h,n=frame(space(score(9287)))
    u=np.linspace(-1.,1.,71)[None,:]
    v=np.linspace(0.,1.,25)[:,None]
    for j in range(6):
        a=tau*j/6.+.18
        span=378.+42.*sin(j*1.7)
        x=(u+.18*np.sin(u*pi))*(span*(.22+.78*v))
        z=span*(.08+.92*v)+55.*np.sin(u*2.4+j)*v
        x,z=polar(x,z,a+.21*(v-.3)*sin(a))
        y=-70.+96*v+35*np.sin(u*3.1+j)
        q=p+r*x[...,None]+h*z[...,None]+n*y[...,None]
        o.mesh(q,246,(score(9281+j*.34),j,0),gc(u,v))
def skyward(o):
    for a in [
        (9167,9226,1,-41,171,1037,.48,1),
        (9173,9221,-1,45,-134,788,-.63,3),
        (9193,9249,-1,-43,158,947,1.4,2),
        (9203,9255,1,123,-109,1093,-1.6,4),
        (9224,9278,1,-14,-115,881,.82,5),
        (9246,9285,-1,122,-102,965,-1.51,0),
        (9261,9305,1,23,102,951,1.13,3),
        (9282,9329,-1,-163,229,715,-.76,1),
        (9314,9335,1,-81,82,699,-.78,5)]:
        if 9203<a[0]<9294:continue
        plough(o,*a)
    # One continuous rearward fold replaces the old fan-like equal spokes.
    plough(o,9205,9272,1,-34,26,1340,.20,2)
    plough(o,9212,9268,-1,42,-22,980,-.25,3)
    for args in [
        (9174,-1,62,518,96,.76,0),(9182,1,-18,437,95,-.52,2),
        (9189,-1,43,771,86,-.23,4),(9199,1,-32,920,98,.74,1),
        (9204,-1,107,486,62,.87,5),(9212,1,41,578,69,.48,0),
        (9216,-1,-18,791,62,-.64,3),(9220,1,85,683,91,.37,4),
        (9226,-1,-71,858,77,-.84,1),(9231,1,122,553,82,-.61,3),
        (9235,1,31,711,94,.82,4),(9241,-1,55,819,106,-.52,5),
        (9245,1,92,455,96,.69,0),(9250,-1,22,831,54,-.41,4),
        (9254,1,19,620,89,-.42,0),(9258,1,-38,946,67,.54,2),
        (9262,-1,-86,614,73,.82,4),(9266,-1,14,953,61,-.52,0),
        (9271,1,-11,633,85,.41,5),(9277,-1,36,619,144,.49,1),
        (9284,1,128,597,106,-.64,4),(9291,-1,-57,651,137,.63,1),
        (9298,1,85,690,104,-.71,0)]:
        if 9206<args[0]<9300:continue
        stroke_cloud(o,*args)
    for f,i,ang,lip,ix in [
        (9213,1,-32,139,0),(9222,-1,-26,212,4),(9230,1,-37,142,1),
        (9237,-1,-32,155,0),(9243,1,-35,172,4),
        (9250,-1,-27,106,1),(9258,1,-36,83,0),(9266,-1,-41,91,4),
        (9272,1,-32,191,1),(9279,-1,-39,192,0)]:
        stroke_cloud(o,f,i,ang,545 if f<9250 else 731,lip,.38*i,ix,245)
    incision(o)
    # The unbound edges pass within two frames of the viewer. Outer
    # silhouettes are swept apart, not cut from one spinning object.
    for i,f in enumerate([9301.15,9303.4,9305.6,9307.8,9310.,9312.2,9314.4,9316.6,
                           9318.8,9321.,9323.2,9325.4,9327.5,9329.7,9331.9,9333.1,9334.2,9335.4,9336.4]):
        side=(-1)**i
        angle=35.*sin(.612*i)-14.+1.6*i
        dim=612.-14.*i
        d=87.-3.24*i
        k=[4,0,1,5,2,1,0,3][i%8]
        stroke_cloud(o,f,side,angle,dim,d,side*(.49+.33*cos(.68*i)),k,245)
    leaflet(o)
def build():
    o=Mason();wall(o);kernel(o);motion(o);ridge(o)
    reef(o);relief(o)
    o.blocks=[a for a in o.blocks if int(a[0,5]) not in (224,225) or a[0,6]<score(9170)]
    skyward(o)
    return o.get()
class Race(arrebol.Race):
    make=staticmethod(build)
    def sources(self):
        v,g,a,h=super().sources()
        v=v.replace('if(kind==225.',(here/'sunder.vert').read_text(encoding='utf8')+'else if(kind==225.',1)
        g=g.replace('if(mode==225.',(here/'sunder.frag').read_text(encoding='utf8')+'else if(mode==225.',1)
        return v,g,a,h
if __name__=='__main__':test(Race)
