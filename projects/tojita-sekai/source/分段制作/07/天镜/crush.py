"""The impression splits into its own proof sheets. Every lamina is part
of the negative, ink or enamel of one of the two lips, in world coordinates."""
from comet import *
import comet
def first(o):
    temp=Mason()
    plate(temp)
    for a in temp.blocks:
        if a[0,5]==2:
            # The surface comes at the eye in the first beat, not the third.
            c=spine(metres(3.12))
            new=spine(metres(1.49))
            a[:,:3]=(a[:,:3]-c)*.497+new+np.array([4.,0.,4.])
        o.blocks.append(a)

# Two independent manifolds peel to either side of the chase axis. Each is
# cut across its width into regions of light and dark, not complete rings.
def flake(o,at,axis,sweep,reach,interior,back,pig,bias,turn,wire=False,pattern=0):
    s=metres(at)
    loc=site(s)
    u=np.linspace(0.,1.,16 if wire else 31)[:,None]
    t=np.linspace(.0,1.,4 if wire else 12)[None,:]
    psi=bias
    def shell(u,v):
        rad=interior+(reach-interior)*(.29*u+.71*u*u)
        w=.047+.953*np.sin(3.08*np.clip(.88*u+.013,0.,1.))**.46
        k=axis+sweep*(v-.43)*w+turn*u+psi*np.sin(u*5.12)*.14
        rad=rad+np.sin(v*2.53)*.038*reach
        q=rad*(1.+.075*np.sin(4.8*v+3.*u+psi))
        depth=back*(u-.17)+reach*(.147*np.sin(pi*v+1.7*u)*u+.1*(v-.5))
        return loc(q*np.cos(k),depth,q*np.sin(k))
    name=(at,pig,pattern)
    o.mesh(shell(u,t),61. if not wire else 62.,name,gc(u,t))
    if pattern==1:
        vs=np.array([[1.055,1.063]])
        o.mesh(shell(u,vs),62.,(at,pig,1.),gc(u,vs))
    if pattern==2:
        for j in range(4):
            vs=np.array([[-.247,-.23]])*(1.+j*.53)
            o.mesh(shell(u,vs),62.,(at,pig,j%3),gc(u,vs))
def press(o,begin,end):
    rng=random.Random(20261231)
    Q=rng.uniform
    palette=[
    (4,1,4,2,0,4,1),(0,1,0,3,1,0,2),(4,4,2,1,4,0,1),(1,0,0,0,4,1,3),
    (1,0,1,2,4,0,4),(4,3,4,0,1,4,4),(0,1,4,1,0,0,2),(0,2,0,0,0,0,1),
    (1,1,4,4,0,0,3),(4,4,2,4,1,1,0),(0,1,4,1,0,0,2),(4,1,4,4,4,3,1)]
    yaw=[-.15,.69,.06,-.51,-1.28,-.84,-.32,.21,.95,1.24,.49,.07]
    for k in range(begin,end):
        z=k%12
        for j in range(7):
            at=k+[.82,.63,.91,.52,.99,.59,.71][j]+Q(-.09,.09)
            ang=yaw[z]+[0.,1.67,3.16,4.79,2.45,5.83,.91][j]+Q(-.19,.19)
            sw=Q(.96,1.93) if j<4 else Q(.13,.49)
            narrow=(j<2 and k%4==0)
            interior=Q(5.9,16.5) if j<4 else Q(13.,29.)
            if k==0:interior=Q(7.,13.)
            if narrow:interior*=.72
            R=Q(78.,174.) if j<4 else Q(37.,91.)
            Y=Q(-.29,.28)*R
            pattern=[1,3,0,0,2,0,0][(2*k+3*j)%7]
            flake(o,at,ang,sw,R,interior,Y,palette[z][j],Q(-2.1,2.1),
                  (.22+Q(.0,.59))*np.sign(np.sin(.91*k+.43)),False,pattern)
        for j in range(4):
            # Painted splinters turn edge-on in a different plane.
            phi=yaw[z]+1.79*j+Q(-.37,.37)
            flake(o,k+.26+j*.184,phi,Q(.039,.141),Q(36,73),Q(8,18),Q(-21,17),palette[z][j+1],Q(-.48,.48),Q(-.28,.28),True,1 if j==1 else 0)
def build():
    o=Mason()
    first(o);cut(o,1.,10.6);cut(o,25.1,38.);outrun(o,.0,38.)
    sea(o);aurora(o);scud(o);press(o,0,13)
    return o.get()
class Expanse(Exchange):
    make=staticmethod(build)
    def sources(self):
        v,g,a,h=super().sources()
        v=v.replace('if(kind>=50.',(here/'colour.vert').read_text(encoding='utf8')+'else if(kind>=50.',1)
        v=v.replace('float d=b-.84;','float d=2.01*b+.117;').replace('11.*tear+5.*r','6.*tear+3.*r').replace('36.*tear+9.*','22.*tear+5.*').replace('27.+r*13.', '12.+r*6.')
        g=g.replace('if(mode>=50.',(here/'colour.frag').read_text(encoding='utf8')+'else if(mode>=50.',1)
        h=(here/'grind.frag').read_text(encoding='utf8')
        return v,g,a,h
if __name__=='__main__':test(Expanse)
