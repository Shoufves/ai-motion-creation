"""Foreshorten, throw and receive the arc. The upper surface is a two-tone
woodcut until a quarter turn uncovers the cloud painted under its enamel."""
from quill import *
import quill
def herald(o,b,sign,height,base,power,inked,shape):
    # The lapped sheets depart at a grazing angle in the direction of the
    # wound. The widest print is longer than the full foreground crossing.
    s=space(b)
    p,x,y,n=locus(s)
    theta=height*D
    r=x*cos(theta)+y*sin(theta)
    h=y*cos(theta)-x*sin(theta)
    u=np.linspace(-1.,1.,69)[None,:];v=np.linspace(.0,1.,24)[:,None]
    extent=405.+127.*sin(b*1.13)
    edge=(.002+.998*np.sin(.5*pi*(1.+u))**.94)
    z0=(28.*np.sin(4.88*u+b)+u*43.+sign*base)
    x0=extent*u
    def bend(v):
        u0=x0+power*v*(u*38.+87.*np.sin(3.1*u+b))
        z1=z0+sign*extent*v*edge*(.97+.14*np.sin(5.*u+b))
        off=power*extent*(.77*u+.46*v+.179*np.sin(8.*u-3.2*v))
        return p+r*u0[...,None]+h*z1[...,None]+n*off[...,None]
    q=bend(v)
    o.mesh(q,84.+shape,(b,sign,inked),gc(.5+.5*u,v))
    if shape==1:
        w=np.array([[-.03,-.023]]).T
        o.mesh(bend(w),86,(b,sign,inked),gc(.5+.5*u,w))
def siege(o):
    for row in [
      (32.52,1,8,82,.73,4,0),(33.06,-1,16,86,-.76,0,1),
      (33.72,1,2,74,-.82,1,0),(34.34,-1,-11,87,.63,4,0),
      (34.85,1,-8,116,.46,0,1),(35.26,-1,3,94,-.69,2,1),
      (35.94,1,13,78,-.58,4,0),(36.39,-1,12,81,.31,0,0),
      (36.87,1,3,72,.58,3,1),(37.53,-1,17,65,-.39,1,1),
      (38.24,1,9,62,.65,0,0),(39.03,-1,29,83,-.44,4,0),
      (39.67,1,33,78,.69,4,1),(40.27,-1,24,113,.47,1,1),
      (40.76,1,13,118,-.45,0,0),(41.63,-1,-9,127,-.48,0,1),
      (42.14,1,-29,105,.77,2,0),(42.43,-1,-18,97,.29,4,0),
      (43.05,1,-16,64,-.86,1,1),(43.9,-1,6,83,-.65,0,1),
      (44.31,1,11,65,-.79,4,1),(45.12,-1,21,77,.38,1,0),
      (45.82,1,27,55,.11,3,0),(46.21,-1,6,91,-.58,4,0),
      (46.7,1,-8,82,.53,0,1),(47.47,-1,3,84,-.24,0,0),
      (48.28,1,-5,75,-.51,1,0)]:
        herald(o,*row)
    # Pressure travels across a single sheet. These are the ink undercuts,
    # scooped from the same high side, not separate, evenly spaced obstacles.
    for i in [31,32,33,34,35,36,37,38,39,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,
              56,57,58,59,60,61,62,63]:
        count=1 if i in (39,41,45) else 2 if i<56 else 3
        if i in [62,63]:count=4
        for j in range(count):
            at=i+[.195,.528,.82,.966][j] if i<62 else i+.116+.24*j
            if at>=63.55:continue
            lamina(o,at,(-1)**(i+j),j)
def lamina(o,b,side,part):
    s=space(b)
    p,e,z,n=locus(s)
    theta=sin(1.54*b)*.79+part*.34
    r=e*cos(theta)+z*sin(theta)
    h=z*cos(theta)-e*sin(theta)
    u=np.linspace(-1.,1.,46)[None,:];v=np.linspace(.0,1.,9)[:,None]
    length=156.+55.*cos(3.*b)
    x=u*length
    wing=np.sin((u+1.)*pi*.5)**.72
    span=48.+32.*sin(2.78*b)
    clearance=27. if 33.64<b<34.85 or 53.82<b<54.88 or 32.3<b<32.88 else 0.
    q=(28.+clearance+17.*cos(3.21*b)+60.*(1.-wing)+v*span*wing+11.*np.sin(5.*u+b))*side
    y=28.*np.sin(u*5.+b)+x*.44*cos(1.41*b)-v*.24*span
    pos=p+x[...,None]*r+q[...,None]*h+n*y[...,None]
    inked=[0.,1.,0.,4.,1.,2.,4.,3.][(int(b)+part*3)%8]
    o.mesh(pos,87,(b,side,inked),gc(.5+.5*u,v))
def build():
    o=Mason()
    begin(o);arrest(o);siege(o)
    return o.get()
class Race(quill.Race):
    make=staticmethod(build)
    def sources(self):
        v,g,a,h=super().sources()
        v=v.replace('if(kind>=71.',(here/'crosswind.vert').read_text(encoding='utf8')+'else if(kind>=71.',1)
        g=g.replace('if(mode>=71.',(here/'crosswind.frag').read_text(encoding='utf8')+'else if(mode>=71.',1)
        return v,g,a,h
if __name__=='__main__':test(Race)
