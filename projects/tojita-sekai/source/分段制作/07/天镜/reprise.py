"""Use the same negative as the split sky. Let the image fold at the
stamens, then make the printed veins long enough to pass through them."""
from ravel import *
import ravel

def turnovers(o):
    u=np.linspace(0.,1.,83)[None,:]
    v=np.linspace(-1.,1.,97)[:,None]
    for at,side,angle,span,delay,ink in [
      (9250.,-1,-24.,386.,6.5,0),(9258.9,1,-19.,476.,7.,1),
      (9267.3,-1,-12.,423.,6.7,2),(9267.3,1,-12.,362.,7.4,3)]:
        p,r,h,n=frame(space(score(at+delay)))
        a=D*angle
        r,h=r*cos(a)+h*sin(a),h*cos(a)-r*sin(a)
        x=span*side*(.036+u+.075*v+.016*np.sin(6.*v+u))
        z=span*(.66*v+.08*np.sin(3.7*u+v))
        depth=span*(.08*np.sin(3.*u-v*4.)+.071*v*v+.032*np.sin(19.*u+v*3.))
        o.mesh(p+x[...,None]*r+h*z[...,None]+n*depth[...,None],247,(at,side,ink),gc(u,v))

def traces(o):
    # Fold segments measured in world units. The vanishing point stays open.
    u=np.linspace(0.,1.,108)[:,None]
    v=np.linspace(.0,1.,27)[None,:]
    for j,(at,side,yaw,aperture,width,length,flex,index) in enumerate([
        (9301.,-1,-24,98,433,817,.76,1),
        (9303.3,1,-35,76,226,728,-.23,0),
        (9305.5,-1,-2,103,141,692,-.41,4),
        (9307.7,1,37,77,385,988,.59,1),
        (9309.9,-1,57,84,314,718,.57,0),
        (9312.1,1,62,76,103,720,.63,4),
        (9314.3,-1,28,96,142,1044,-.48,2),
        (9316.5,1,-9,70,417,927,-.51,4),
        (9318.7,-1,-19,73,261,830,-.52,0),
        (9320.9,1,-54,116,211,712,.35,1),
        (9323.1,-1,-64,56,297,1046,.72,1),
        (9325.3,1,-38,72,141,817,.62,0),
        (9327.5,-1,1,48,275,935,.49,4),
        (9329.7,1,19,67,343,1032,.40,2),
        (9331.8,-1,31,74,290,980,.39,0),
        (9332.9,1,37,73,182,889,.37,4),
        (9334.,-1,-7,86,176,893,.57,1),
        (9335.1,1,-18,67,291,793,.31,0)]):
        p,r,h,n=frame(space(score(at)))
        strength=[1.,.37,.7,1.25,.91,.48,.36,1.23,.91,.63,1.16,.55,1.,1.21,.83,1.13,.51,.94][j]
        a=yaw*D+flex*(1.-u)*1.42+side*v*.34+.18*np.sin(5.6*u+j*.71)
        depth=(u-.32)*length+.15*width*v
        span=(.05+np.sin(u*pi)**.8)*width
        far=aperture+.39*length*(u-.63)**2
        rad=(far+span*v*(.37+.13*np.sin(5.*u+j))) * side
        x,z=polar(rad,side*(1.69*strength*span*(v-.34)+48.*np.sin(u*6.+j)),a)
        q=p+r*x[...,None]+h*z[...,None]+n*depth[...,None]
        o.mesh(q,248,(at,side,index),gc(u,v))

def build():
    o=Mason()
    wall(o);kernel(o);motion(o);ridge(o);reef(o);relief(o);skyward(o)
    def keep(a):
        k,at=map(float,a[0,5:7])
        if k in (224,225) and at>=score(9170):return False
        if k==245 and at>=score(9247):return False
        if k in (240,241) and at>9300:return False
        return True
    o.blocks=[a for a in o.blocks if keep(a)]
    turnovers(o);traces(o)
    return o.get()

class Finish(ravel.Race):
    make=staticmethod(build)
    def sources(self):
        v,g,a,h=super().sources()
        v=v.replace('if(kind==240.',(here/'retreat.vert').read_text(encoding='utf8')+'else if(kind==240.',1)
        g=g.replace('if(mode==240.',(here/'retreat.frag').read_text(encoding='utf8')+'else if(mode==240.',1)
        a=a.replace('vec3 print=texture(etch,tex).rgb;', (here/'current.glsl').read_text(encoding='utf8'),1)
        h=h.replace('float angle=.19+', 'float angle=(v.w==248.?.72:.19)+',1)
        return v,g,a,h

if __name__=='__main__':test(Finish)
