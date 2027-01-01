"""Resolve the score into world stations before projection. Eight bars from
the torn eyelash to the underside of the imprint; the observer is never level
with its moving shadow."""
from gale import *
import gale
import jet

def timing():
    # x: beat on the original audio / y: arc length, measured on the spine.
    # A long leap over the outer face of the sky at the end of bar three.
    c=np.array([(6,6),(8,8),(9,9),(10,10.65),(11,13.28),(12,16.54),(13,19.52),
      (14,21.58),(15,22.91),(16,24.03),(17,25.),(18,26.),(32,40.),(34,42.),
      (37,44.7),(42,48.4),(47,52.1),(53,56.),(58,59.44),(62,62.11),(63,63),(64,64),(67,67)])
    c[:,1]=metres(c[:,1])
    cc=PchipInterpolator(*c.T)
    x=np.arange(-4.,134.00001,1./240.)
    i=np.floor(x)
    ticks=np.arange(-4.,135.)
    basis=(metres(ticks)-metres(ticks-1.))
    a=metres(ticks)
    a[(ticks>9)&(ticks<17) | (ticks>34)&(ticks<63)]=cc(ticks[(ticks>9)&(ticks<17) | (ticks>34)&(ticks<63)])
    a[(ticks>=17)&(ticks<=34)]=metres(ticks[(ticks>=17)&(ticks<=34)]+8.)
    t=(metres(x)-metres(i))/(metres(i+1.)-metres(i))
    m=PchipInterpolator(ticks,a)(i+t)
    return PchipInterpolator(x,m),PchipInterpolator(m,x)
space,onset=timing()
def phys(b):
    if b<=9. or b>=63.:return b
    if 17.<=b<=34.:return b+8.
    return float(clock(space(b)))
def eye(f):return camera(step(phys(score(f))))
def flight(b):
    if b<33.:return front(phys(b))
    return float(space(b)+250.)
def blade(o,b,deg,base,w,origin,lean,style):
    # A giant negative curl in the sky. It comes over and beyond the eye on
    # the left, then breaks away as the camera dives back under the white face.
    u=np.linspace(0.,1.,75)[None,:];v=np.linspace(0.,1.,25)[:,None]
    p,r,h,n,l=eye(step(b))
    a=deg*D
    x=(u-.51)*w*2.38
    z=base+w*(v*(.075+.48*np.sin(u*pi)**.47)+lean*(u-.5)+.12*np.sin(u*7.6+b))
    x,z=polar(x,z,a)
    y=origin+w*((.28+.19*cos(b))*np.sin(4.35*u+b+.6*v)+.13*(v-.51))
    pos=p+r*x[...,None]+h*z[...,None]+n*y[...,None]
    o.mesh(pos,66,(b,0.,style),gc(u,v))

def pull(o):
    for r in [
       (9.89, 7,76,311,59,.12,1),(10.68,134,88,369,71,-.16,0),
       (11.08,178,106,514,0,.12,4),(11.9,187,258,423,44,-.10,1),
       (12.87,234,86,438,63,.11,0),(13.31,166,99,436,70,.023,4),
       (14.61,28,107,331,72,.19,1),(15.38,198,85,421,66,-.17,4)]:
        blade(o,*r)
    for a in [
        (9.77, 45,1,91,.91,.32,1.68),(10.24,143,0,82,1.07,-.26,1.12),
        (10.76,197,4,124,.92,.26,1.24),
        (11.46,23,3,135,1.27,.18,1.57),(12.24,187,0,157,1.01,-.21,1.72),
        (12.8,151,3,145,1.16,-.34,1.26),
        (13.2,225,4,146,1.24,.22,1.56),(13.94,14,1,122,1.11,-.04,1.71),
        (14.38,208,0,161,1.12,.39,1.58),(15.85,136,3,91,1.11,.21,1.53)]:
        surf(o,*a,axis=eye)
def redraft(o):
    # 61 and 62 are radiating facets on the first split. Their hinge is
    # located on the appropriate spatial station but triggered on score time.
    for a in o.blocks:
        if int(a[0,5]) in [61,62] and a[0,6]>22.:a[:,6]-=8.
def build():
    o=Mason()
    sprint(o)
    o.blocks=[a for a in o.blocks if a[0,5] not in (63.,64.)]
    pull(o)
    press(o,33,42)
    cut(o,35.01,43.);outrun(o,35.01,43.)
    redraft(o)
    return o.get()
class Race(gale.Race):
    eye=staticmethod(eye)
    make=staticmethod(build)
    def stage(self,f):
        b=score(f)
        for suffix,t in [('',b),('1',b-.03986)]:
            for k,val in [('metres',space(t)),('lead',flight(t))]:
                if k+suffix in self.geo:self.geo[k+suffix]=float(val)
        return Day.stage(self,f)
    def sources(self):
        v,g,a,h=super().sources()
        v=v.replace('if(kind>=975.', 'if(kind==66.){ a.z+=.11*sin(st.x*8.+b);}else if(kind>=975.',1)
        g=g.replace('if(mode>=975.',(here/'flexion.frag').read_text(encoding='utf8')+'else if(mode>=975.',1)
        a=a.replace('21.5,24.1','13.8,16.7').replace('23.,26.','15.,18.').replace('27.,29.','19.,21.').replace('30.,33.','22.,25.')
        h=h.replace('k>=11.&&k<24.', 'k>=10.&&k<16.').replace('if(k>=24.)strength*=.73;','if(k>=16.)strength*=.86;')
        return v,g,a,h
if __name__=='__main__':test(Race)
