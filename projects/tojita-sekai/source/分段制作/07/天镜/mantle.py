"""The other side of the torn sky. The world seam and the force which opens
it are sampled on the same 3-D locus. At the throat the lips shut in reverse."""
import surge
from surge import *
from scipy.interpolate import CubicSpline
def stations(rows):
    a=np.asarray(rows,float)
    return PchipInterpolator(a[:,0],a[:,1:],axis=0)
force=stations([
  (23,228),(30,258),(32,277),(33.8,662),(34.55,650),(35.6,537),
  (37.,363),(38.,246),(39.,155),(40.21,86),(41.51,78),(42.07,100),
  (43.44,294),(44.25,564),(45.,513),(47.58,252),
  (48.2,396),(51.8,281),(52.49,371),(55.85,279),(56.27,364),(58,301),
  (60,271),(61.8,246),(63,213),(64,101),(65.7,95),(66,99),(67.,219),
  (68,388),(69.74,588),(72.3,633),(75.2,452),(78.,395),(80,475),
  (83,398),(86.,323),(89,442),(91,365),(93.,311),(94.7,258),(96.,105),
  (97.,-113),(98.4,-282),(102,-459),(108,-612),(116,-831),(120,-880),(131,-948)])
def ahead(b):
    if b<30.:return surge.flight(b)
    feel=(.37+.63*smooth(31.,32.,b))*(1.-smooth(60.,63.4,b)+smooth(66.,68.,b))
    push=float(force(b)[0])+feel*(1.-.81*smooth(33.,35.,b)*(1.-smooth(42.,43.,b)))*13.*sin((b-.067)*tau)
    return float(surge.flight(b)*(1.-smooth(30.,32.,b))+(space(b)+push)*smooth(30.,32.,b))
twist=stations([(19.,-94),(24.,-69),(30.,73),(32.,101),(34,62),(37.,14),(40.,-26),
  (44.,-81),(47.,-48),(49.,8),(52.,27),(55.,53),(58.,31),(60.,6),(63.,-14),(64.,-17),
  (67.,-17),(72.,16),(76.,111),(79.,152),(84.,89),(89.,153),(93.,185),
  (96.,193),(100.,146),(105.,78),(110.,58),(116.,-27),(120.,-18),(134.,9)])
def locus(s):
    b=onset(s)
    a=twist(b)[...,0]*D
    p,r,h,n=frame(s)
    nearwall=1.-smooth(60.,63.7,b)+smooth(67.,68.9,b)
    lx,ly=polar(27.*np.sin(.91*b-1.5)+15.*np.cos(.36*b),22.*np.cos(b*.79)+6.*np.sin(1.75*b),a)
    def vec(x,z):
        return r*np.asarray(x)[...,None]+h*np.asarray(z)[...,None]
    e=vec(np.cos(a),np.sin(a))
    g=vec(-np.sin(a),np.cos(a))
    over=smooth(91.6,95.4,b)*(1.-smooth(100.1,104.6,b))
    delta=vec(lx*nearwall+101.*over,ly*nearwall+13.*over)
    return p+delta,e,g,n
def continuous(o,start,end):
    # A scored skin. At a distance its front face appears at first as white
    # negative space. Only the passage of the prow frees its copperplate back.
    s=np.linspace(float(space(start)),float(space(end)),int((space(end)-space(start))/6)+1)[:,None]
    b=onset(s)
    p,r,h,n=locus(s)
    for side in (-1.,1.):
        v=np.linspace(.0,1.,23)[None,:]**1.35
        wing=.57*np.sin(.0071*s+side)+.33*np.cos(.0246*s+side*2.7)+.10*np.sin(.084*s+side)
        height=(179.+57.*np.cos(2.9*b+side)+145.*np.sin(.0057*s+.23+side)**2)
        bend=np.sin(.0039*s+2.62*side)
        x=side*v*height*(1.+.24*wing)
        y=-v*height*(.274+.433*bend+.18*v)
        z=height*(.46*np.sin(3.4*v)*bend+.41*v*wing+.22*v*v)
        pos=p+x[...,None]*r+y[...,None]*n+z[...,None]*h
        gap=(84.+34.*wing+16.*np.sin(b*1.14))
        dx=side*gap*(1.-.36*v)
        dz=side*(1.-.9*v)*(68.*bend+wing*35.)
        shift=dx[...,None]*r+dz[...,None]*h+n*(side*18.*(v-.58))[...,None]
        o.mesh(pos,71. if side<0 else 72.,shift,gc(s,v))
        z=np.array([[.0,.14,1.]])
        edge=p+n*(z*4.+z*wing*2.)[...,None]-h*(z*2.)[...,None]
        o.mesh(edge,73. if side<0 else 74.,np.broadcast_to(shift[:,:1],edge.shape),gc(s,z))
def lightning(o,start,end):
    s=np.linspace(space(start),space(end),int((space(end)-space(start))/1.52)+1)[:,None]
    p,r,h,n=locus(s)
    v=np.linspace(-1.,1.,7)[None,:]
    for k in (75,76):
        sh=(len(s),v.size,3)
        o.mesh(np.broadcast_to(p,sh),k,np.broadcast_to(r,sh),gc(s,v))

def palm(o,b,axis,side,w,lip,skew,rake,inkno,fold=0.,tooth=0.):
    # A vault rising in reverse perspective: broad painted canopy to the
    # rear, enamel folds to the front. Visible on one side at a time.
    s=space(b)
    pos,r,h,n=frame(s)
    u=np.linspace(0.,1.,64)[:,None]
    v=np.linspace(0.,1.,17)[None,:]
    a=axis*D
    norm=h*cos(a)+r*sin(a)
    tng=r*cos(a)-h*sin(a)
    def run(v):
        q=u-.503
        belly=.061+np.sin(pi*u)**.67
        angle=skew*q+fold*(v-.28)+.3*np.sin(b*.93)
        x=(w*1.83*q+.67*w*tooth*v*q)
        z=side*(lip+w*v*belly*(.37+.18*tooth)+w*(.56*q*q+.09*np.sin(u*8.8+b)))
        x,z=polar(x,z,angle)
        y=w*(-.47*v+(q-.14)*rake+.25*belly*np.sin(4.6*u+v*.6))
        return pos+x[...,None]*tng+z[...,None]*norm+y[...,None]*n
    o.mesh(run(v),78,(b,side,inkno),gc(u,v))
    if abs(skew)>.38:
        q=np.array([[0.,.15,1.]])
        rim=run(0.)-n*(8.*q)[...,None]-norm*(1.97*q*side)[...,None]
        o.mesh(rim,79,(b,side,inkno),gc(u,q))

def mainfold(o):
    # Rising -> spilling over one wing -> dark folding over light -> entrapment.
    for a in [
      (29.8, 68,1,305,112,.81,.56,4,.13,.31),
      (31.1,-60,1,382,111,.46,-.72,0,.21),
      (32.22, 46,-1,436,136,.29,.51,1,.5),
      (32.86, -19,1,329,99,-.92,-.73,4,-.56),
      (33.34, 76,1,411,76,.78,-.48,0,.19,.75),
      (34.23, 55,-1,441,107,-.76,-.17,2,.4,.35),
      (35.42, 94,1,325,142,.14,.55,0,1.04),
      (36.08,-56,-1,408,91,.52,.69,1,.44),
      (37.25, 18,1,388,157,-1.07,.27,0,.57),
      (38.4, 11,-1,487,115,-.11,-.51,4,.13),
      (39.1, -16,-1,388,78,-.92,.33,3,.41),
      (39.96, 62,1,518,162,.72,.74,4,.37),
      (40.64,38,1,572,128,-.84,.49,1,.23),
      (41.7,91,-1,398,92,-.23,-.82,0,-.57,.87),
      (42.84,24,-1,465,139,.33,-.22,1,.1),
      (44.15,0,1,446,132,.91,.66,0,.38),
      (44.67,-52,1,358,96,.71,-.61,3,-.51,.85),
      (46.31,36,1,395,103,-.13,.59,1,.83),
      (47.04,83,-1,518,149,.92,.39,4,.28),
      (48.66,-5,-1,418,111,.74,-.7,0,-.72),
      (49.62,-22,1,345,88,-.35,.36,4,.12,.5),
      (50.74,-47,1,376,137,-.41,.48,0,.52),
      (52.11,75,1,501,106,-.94,.58,2,.11),
      (53.05,-42,1,381,103,.85,-.53,1,-.78,.32),
      (53.6,-27,1,311,128,.26,-.86,4,.21),
      (54.4,46,-1,384,134,-.33,.45,0,-.03,.67),
      (55.12,16,-1,555,139,.34,.38,3,-.71),
      (55.63,87,1,470,153,-.16,-.81,0,.63)]:
        if not 33.3<a[0]<48.2:palm(o,*a)
def hem(o,start,end,offset=0):
    rng=random.Random(911+start)
    R=rng.uniform
    for k in range(start,end):
        # Not seven splinters on every beat. The visible side of the paper is
        # exchanged with the negative while its shoulder passes the near plane.
        angle=[75,169,119,42,64,17,-52,-91][(k//4)%8]
        n=[2,1,2,2,3,1,1,2][k%8]
        for j in range(n):
            rad=angle+[0.,151.,243.,82.][j]+R(-24.,24.)
            pal=([1,0,3,0,2,4,0,1][(k+offset)%8]+j)%5
            surf(o,k+[.275,.49,.813,.91][j]+R(-.071,.084),rad,pal,R(93,182),
                 R(.72,1.25),R(-.59,.61),R(.88,2.11),axis=eye)
def wall(o):
    # The two halves meet along the same scar as the eyelid of the lake.
    s=space(64.)+132.
    p,e,h,n=locus(s)
    u=np.linspace(-1.,1.,134)[:,None]
    v=np.linspace(0.,1.,59)[None,:]
    a=-.24
    for side in (-1.,1.):
        x=u*787.
        gap=side*v*714.+5.*np.sin(8.17*u)-13.*np.sin(3.9*u)
        pos=p+e*x[...,None]+h*gap[...,None]+n*(.00021*(x*x+gap*gap)+.017*x)[...,None]
        o.mesh(pos,82,(e*.14+h)*side,gc(x,gap))
def dusk(o):
    # Inverted tesserae on a common hinge. Facing strokes are in antiphase
    # until the white interval is no longer wide enough to cross.
    R=random.Random(819).uniform
    for k,t in enumerate([55.8,56.25,56.72,57.27,57.86,58.17,58.71,59.16,59.47,59.88,
                          60.4,60.78,61.28,61.81,62.25,62.5,62.75,63.,63.24,63.53]):
        s=space(t)
        p,e,h,n=locus(s)
        u=np.linspace(-1.,1.,48)[None,:];v=np.linspace(.0,1.,11)[:,None]
        side=(-1.)**k
        a=R(-.39,.38)
        breadth=R(378.,759.)
        x=u*breadth
        z=side*(R(28,71)+np.sin(4.62*u+k)*23.+v*breadth*.473+np.abs(u)**1.7*234)
        x,z=polar(x,z,a)
        y=-135.*v+u*R(-152.,182.)+124.*u*u
        pos=p+e*x[...,None]+h*z[...,None]+n*y[...,None]
        o.mesh(pos,81,(t,side,[1.,0.,4.,0.,3.,1.,2.,4.][k%8]),gc(.5+.5*u,v))
def arrest(o):
    continuous(o,26.2,63.06)
    lightning(o,24.2,65.95)
    mainfold(o);hem(o,30,33);hem(o,48,61)
    dusk(o);wall(o)
def build():
    o=Mason()
    arrest(o)
    return o.get()
class Race(surge.Race):
    make=staticmethod(build)
    def maps(self):
        super().maps()
        self.upload('flower',rgb(art/'Votive.png'))
    def sources(self):
        v,g,a,h=super().sources()
        v=v.replace('if(kind>=975.',(here/'mantle.vert').read_text(encoding='utf8')+'else if(kind>=975.',1)
        v=v.replace('void main(){','uniform vec3 flare;\nvoid main(){',1)
        v=v.replace('if(kind==1.)gl_Position.z=0.;','if(kind==1.)gl_Position.z=0.; if(kind==75.||kind==76.)gl_Position.z-=.002;')
        g=g.replace('if(mode>=975.',(here/'mantle.frag').read_text(encoding='utf8')+'else if(mode>=975.',1)
        g=g.replace('uniform sampler2D feather,','uniform sampler2D flower,feather,',1)
        g=g.replace('uniform vec3 org;', 'uniform vec3 org, flare;')
        g=g.replace('col=vec4(c,1.);',(here/'beam.glsl').read_text(encoding='utf8')+'col=vec4(c,1.);')
        a=a.replace('col=vec4(mix(c,deep,outer),1.);',(here/'vault.glsl').read_text(encoding='utf8'))
        h=h.replace('if(s>.001){',(here/'angle.glsl').read_text(encoding='utf8')+'if(s>.001){')
        return v,g,a,h
    def stage(self,f):
        b=score(f)
        self.geo['flare']=tuple(locus(ahead(b))[0])
        for suffix,t in [('',b),('1',b-.03986)]:
            for k,val in [('metres',space(t)),('lead',ahead(t))]:
                if k+suffix in self.geo:self.geo[k+suffix]=float(val)
        return Day.stage(self,f)
if __name__=='__main__':test(Race)
