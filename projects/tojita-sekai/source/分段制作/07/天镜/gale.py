"""The pressure front: world-space motion of folded leaves at the crest.
The rift is moving away while its two entrails return towards the eye."""
from advance import *
import advance
def surf(o,b,degrees,tonal,R,near,bend,wing,axis=None):
    # Encode a rest position and a separate tangent vector for each vertex.
    ca=camera if axis is None else axis
    s=metres(b)
    origin,r,up,n,lens=ca(step(b))
    a=degrees*D
    longitudinal=r*cos(a)+up*sin(a)
    across=up*cos(a)-r*sin(a)
    u=np.linspace(-1.,1.,55)[None,:]
    v=np.linspace(0.,1.,16)[:,None]
    k=cos(b*3.7)
    L=R*.53
    shape=(.06+.94*(1.-u*u)**.63)
    lift=wing*.5
    def lay(v):
        # Slightly concave upper lip, almost hairline at either end.
        x=(u-.12*k)*2.14
        z=near+.17*np.sin(4.9*u+.27*b)+bend*u*u+shape*v*wing
        y=1.+.28*k*u+.39*abs(bend)*np.sin(u*3.14+1.33*k)+.32*v*np.sin(5.7*u-.97*b)
        pos=origin+L*x[...,None]*longitudinal+L*z[...,None]*across+R*y[...,None]*n
        vel=-n*R*(.55+.33*v+.11*np.sin(u*5.))[...,None]+across*L*(1.28+.72*v+.97*u*u)[...,None]+longitudinal*L*(.51*np.sin(3.*u+1.7)+k*.83)[...,None]
        return pos,vel
    pos,vel=lay(v)
    o.mesh(pos,1000.+b,vel,gc(u*.5+.5,v+tonal*2.))
    if int(b*5)%3==0:
        for i in [1,2]:
            w=np.array([[-.018-i*.026],[-.01-i*.026]])
            pos,vel=lay(w)
            o.mesh(pos,1000.+b,vel,gc(u*.5+.5,w+14.42))
def arch(o):
    for a in [
        (9.84, 45,1,91,.91,.32,1.68),
        (10.38,157,4,68,1.12,-.66,1.71),
        (10.86,208,0,91,.83,-.31,1.68),
        (11.11, 25,3,134,1.14,.46,1.37),
        (11.83,134,1,95,1.22,-.13,1.38),
        (12.34,  7,4,81,1.21,-.84,1.41),
        (12.87,212,2,124,1.03,.07,1.44),
        (13.39, 26,1,169,1.23,.42,1.67),
        (13.76,184,3,75,1.09,-.64,1.01),
        (14.22,172,4,102,1.02,-.21,1.72),
        (14.82,-19,3,128,1.23,.31,.96),
        (15.17,232,1,103,1.16,.24,1.31),
        (15.76,124,0,105,1.37,.11,1.52),
        (16.17,198,1,173,.99,-.28,1.42),
        (16.72,-28,2,98,1.22,-.59,.99),
        (17.16,176,4,97,1.04,.27,1.84),
        (17.42,205,0,129,1.09,-.47,1.66),
        (18.05,218,3,98,1.15,.02,1.04),
        (18.44,31,1,98,1.27,.31,1.23),
        (19.05,151,3,134,1.11,.07,1.64),
        (19.54,225,2,108,1.22,.32,1.45),
        (20.13,137,0,148,1.23,.02,1.44),
        (20.91,178,4,116,.97,-.02,1.97),
        (21.34,-47,1,113,1.32,.24,1.71),
        (21.78,205,0,122,1.27,.32,1.85),
        (22.53,179,4,143,1.11,.31,1.67),
        (23.49,78,3,87,1.57,-.27,1.24),
        (23.88,151,1,84,1.26,-.12,1.42),
        (24.34,0,0,141,1.18,.2,1.68)
      ]:surf(o,*a)
def build():
    o=Mason()
    sprint(o)
    o.blocks=[a for a in o.blocks if a[0,5] not in (63.,64.)]
    arch(o)
    return o.get()

class Race(advance.Race):
    make=staticmethod(build)
    def sources(self):
        v,g,a,h=super().sources()
        v=v.replace('if(kind==63.',(here/'backrush.vert').read_text(encoding='utf8')+'else if(kind==63.',1)
        g=g.replace('if(mode==63.',(here/'backrush.frag').read_text(encoding='utf8')+'else if(mode==63.',1)
        h=h.replace('if(k>=11.&&k<24.)strength*=.32;', 'if(k>=11.&&k<24.)strength*=.49;')
        return v,g,a,h
if __name__=='__main__':test(Race)
