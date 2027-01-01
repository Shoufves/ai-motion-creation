"""The afterburn: carry the five stamen veins into the air. At the instant
of the pass there is no shell between the camera and the light. The ground
here is a reversed, painted sky, not the ground of the city."""
from overtake import *
import overtake

def kernel(o,lo=65.97,hi=101.9):
    # The two forks share the luminous tip. When seen broadside their
    # unequal, calligraphic trailing edges come into view.
    s=np.linspace(space(lo),space(hi),round((space(hi)-space(lo))/.85))[:,None]
    p,e,h,d=locus(s)
    _,r,up,n=frame(s)
    b=onset(s)
    side=smooth(92.,95.8,b)
    a=.54+.72*np.sin(b*.58)+.38*np.sin(b*.256)
    axis=r*np.cos(a)[...,None]+up*np.sin(a)[...,None]
    orth=unit(axis*(1.-side)[...,None]+up*side[...,None])
    v=np.linspace(-1.,1.,11)[None,:]
    for j in (201,202,203):
        o.mesh(np.broadcast_to(p,(len(p),v.size,3)),j,np.broadcast_to(orth,(len(p),v.size,3)),gc(s,v))

# An unfolding frond through space. Cusp and crenellations follow the print,
# and all the little veins return to one continuous stem.
def petal(o,b,angle,radius,depth,side,sweep,cloud,thickness=1.,holder=0):
    s=space(b)
    p,r,up,d=frame(s)
    theta=angle*D
    across=r*cos(theta)+up*sin(theta)
    vec=up*cos(theta)-r*sin(theta)
    u=np.linspace(0.,1.,77)[None,:]
    v=np.linspace(-1.,1.,25)[:,None]
    def surface(v,shift=0.):
        bulge=np.sin(pi*u)**.69
        breadth=thickness*depth*(.11+.29*bulge)*(.86+.18*np.sin(4.88*u+b))
        x=(u-.49)*depth*1.67
        z=radius+v*breadth*.69+depth*(.067*np.sin(u*7.+b)+.26*(u-.49)**2)
        x,z=polar(x,z,side*sweep*(u-.49))
        y=side*(depth*((u-.42)*.57+.19*np.sin(5.4*u+v*.63))-.34*v*breadth)
        return p+across*x[...,None]+vec*z[...,None]+d*(y+shift)[...,None]
    # The broad plane holds the flower; its spines turn to hairlines at
    # impact. Petal IDs use a separate range from the lead and distant vault.
    o.mesh(surface(v),211+holder,(b,side,cloud),gc(u,v))
    if holder==0:
        for j in (0,1,2):
            w=np.array([[-.005,.006]]).T/(1.+j*.65)
            t=w+(.084*j*side+.15*np.sin(u*5.57+b))*np.sin(pi*u)
            o.mesh(surface(t,-1.7),213,(b,side,cloud),gc(u,t))
def stem(o,start,end,ang0,ang1,base,weight,index,bank):
    s=np.linspace(space(start),space(end),int((space(end)-space(start))/7)+1)[:,None]
    p,r,h,n=frame(s)
    u=(s-s[0])/(s[-1]-s[0])
    a=(ang0+(ang1-ang0)*(.5-.5*np.cos(pi*u)))*D
    v=np.linspace(-1.,1.,14)[None,:]
    def form(v):
        nod=np.sin(pi*u)**.49
        hump=np.sin(7.*u+bank)
        width=weight*(1.13+.68*hump)*nod
        x=base+34.*hump+.08*width*v*v+(.05+.15*bank)*v*width
        z=width*v
        x,z=polar(x,z,a+.36*v*bank+.109*np.sin(15.*u))
        return p+r*x[...,None]+h*z[...,None]+n*(v*width*.27*bank)[...,None]
    o.mesh(form(v),214,(start,end,index),gc(u,v))
    for j,k in enumerate([.0,-.13,.105,-.41]):
        w=np.array([[k-.009,k+.009]])/(1.+j*.22)
        o.mesh(form(w)-n*1.7,215,(start,end,index),gc(u,w))
def corolla(o,at,bias,z0,roll,span,tilt,index):
    p,r,h,n=frame(space(at))
    r,h=r*cos(roll*D)+h*sin(roll*D),h*cos(roll*D)-r*sin(roll*D)
    u=np.linspace(0.,1.,116)[None,:];v=np.linspace(0.,1.,86)[:,None]
    x=(u-.5)*span+bias
    z=(.5-v)*span*.667+z0
    y=(x-bias)*tilt+span*.112*np.sin(3.87*u+v*3.2)+span*.19*(u-.33)**2
    pos=p+r*x[...,None]+h*z[...,None]+n*y[...,None]
    o.mesh(pos,220,(at,np.sign(bias),index),gc(u,v))
def motion(o):
    # The broad lily is torn loose and blown out to port. It is the last
    # large shape before the eye reaches its cobalt negative.
    for i,d in enumerate([
        (66.41,72.44,204,64,148,99,0,-.32),
        (67.05,73.24,23,119,179,182,1,.16),
        (67.42,74.86,-15,-182,126,106,4,.51),
        (68.49,76.35,129,273,208,117,3,.83),
        (69.05,77.16,-93,18,129,49,2,-.77),
        (72.18,78.87,-216,-148,139,124,1,.28),
        (74.53,82.37,49,183,169,157,0,-.48),
        (76.38,84.64,271,124,128,98,4,.56),
        (78.7,86.97,111,51,174,175,2,.88),
        (80.,87.43,-77,92,131,102,0,-.19),
        (82.2,90.31,-188,-67,195,133,1,-.44),
        (84.3,90.79,96,183,213,97,0,.62),
        (86.65,92.07,-79,-190,224,186,3,-.38),
        (88.65,94.48,241,132,178,58,1,.32)]):
        if i not in (2,5,7,8,9,10,13):stem(o,*d)
    corolla(o,72.87,330,65,-22,1050,-.32,0)
    corolla(o,79.39,-322,172,13,1507,.31,1)
    corolla(o,85.07,545,162,29,1396,-.15,2)
    corolla(o,90.53,-512,-70,-28,1213,.28,3)
    for row in [
        (67.29,-28,168,576,1,.42,0),
        (68.04,149,191,614,-1,-.86,1),
        (69.14,65,252,568,1,.53,4),
        (69.9,14,221,589,1,.12,1),
        (70.46,206,195,717,-1,-.75,0),
        (71.14,61,185,440,-1,.09,4),
        (72.21,3,247,771,1,.17,2),
        (73.35,161,167,563,1,.68,0),
        (74.23,91,232,607,-1,.34,4),
        (75.17,205,138,489,1,.52,3),
        (76.23,35,171,394,-1,.57,4),
        (76.87,178,146,527,1,-.44,1),
        (77.82,72,246,811,-1,-.24,4),
        (78.31,157,186,406,-1,.45,3),
        (79.33,-36,164,507,1,.24,1),
        (80.04,226,315,825,-1,-.34,1),
        (80.87,162,204,567,1,.21,1),
        (81.68,59,190,583,-1,.21,0),
        (82.17,-30,274,682,1,-.21,2),
        (83.09,198,184,485,-1,.51,4),
        (84.54,128,192,619,-1,.84,0),
        (85.18,241,208,611,1,.37,2),
        (85.93,69,223,701,-1,-.59,0),
        (86.45,-40,231,604,-1,-.24,0),
        (87.32,11,206,538,1,.59,1),
        (88.15,119,351,636,1,.26,1),
        (89.13,237,223,609,-1,-.87,0),
        (89.76,141,186,458,1,.3,2),
        (91.37,127,231,702,1,.33,0),
        (92.86,59,246,606,-1,.36,1),
        (94.16,78,250,572,-1,.52,4)]:
        if 71.15<row[0]<74.26 or 76.45<row[0]<81.55 or 83.<row[0]<86.77 or 89.<row[0]<91.39:continue
        petal(o,*row)
    # Cloud negatives, carried by the shocks of the bassline. Alternating
    # velocities, different transverse angles and nonrepeating gaps.
    rnd=random.Random(721);R=rnd.uniform
    for k in range(67,94):
        for j in range([2,3,1,2,3,2,2,1][k%8]):
            t=k+[.22,.67,.88][j]
            a=57.*sin(1.79*t)+j*153.+R(-16.,16.)
            if k>90:a=180.-a*.24
            petal(o,t,a,R(81.,123.),R(197.,387.),1 if j==1 else -1,R(-.78,.74),[4,0,1,0,2][int(t*5)%5],.714,1)
def ridge(o):
    # The wound is entered at a shallow angle. Its upper silhouette is a single
    # curling, printed horizon. We see both the open cut AND the trailing light.
    s=np.linspace(space(90.),space(107.),891)[:,None]
    b=onset(s);p,r,h,n=frame(s)
    x=np.linspace(.0,1.,43)[None,:]
    for j in (-1.,1.):
        d=np.sin(.0043*s)
        a=j*(188.+53.*d+x*1216.)
        a=np.where(j>0,a+63.,a)
        z=-167.+54.*np.sin(.0064*s+.3)+x*(194.+215.*np.sin(.003*s+1.4))+x**2*184.
        p1=p+r*a[...,None]+h*z[...,None]+n*(237.*x*np.sin(.0064*s+.14))[...,None]
        sh=h*(117.+45.*d)[...,None]*j+r*(112.+43.*d)[...,None]*j
        o.mesh(p1,217 if j<0 else 218,sh*(1.-.72*x)[...,None],gc(s,x))
    # White teeth on the underside; no occluders in the near sight line.
    for i in range(94,104):
        for t,k in [(i+.23,140.),(i+.72,194.)]:
            petal(o,t,k,118.,287.,1,.34,(i+3)%5,.65,1)
    # Each lobe hinges on the lower bevel. The camera tears it up first;
    # the hot print arrives with the delayed fork on the same surface.
    for k,at in enumerate([95.4,96.58,97.46,98.38,99.02,99.74,100.47,101.21,102.09,103.58]):
        m=space(at)
        w=[289.,315.,265.,364.,219.][k%5]
        t=np.linspace(-1.,1.,91)[:,None]
        v=np.linspace(0.,1.,28)[None,:]
        s=m+t*w
        p,r,h,n=frame(s)
        d=np.sin(.0043*s)
        c=1. if k not in [6,9] else -1.
        limb=(1.-t*t)**.72*(1.+.13*np.sin(t*8.+at))
        x=c*(188.+53.*d+v*w*limb*(1.86+.59*t))+(63. if c>0 else 0.)
        z=-168.+54.*np.sin(.0064*s+.3)-v*w*limb*(.94+.38*t+.6*np.sin(v*4.6+t))
        pos=p+r*x[...,None]+h*z[...,None]-n*(v*w*limb*.79)[...,None]
        wind=(-r*(.86+.47*t)[...,None]*c+h*(.12-.82*t)[...,None])*w*(v*limb)[...,None]
        o.mesh(pos,221+(k%2),wind,gc(s+.0*v,v))
    # The new sky comes over our high shoulder before it swings round in front.
    for t,a,r0,w,i in [(97.92,21.,248.,937.,1),(98.73,4.,186.,699.,0),
                      (99.17,29.,264.,939.,4),(99.96,131.,172.,613.,4),
                      (100.6,205.,291.,858.,0),(101.32,-47.,221.,959.,1),
                      (102.58,139.,201.,581.,2),(103.06,8.,163.,718.,0)]:
        petal(o,t,a,r0,w,-1 if i==1 else 1,.29,i)
def build():
    o=Mason();wall(o);kernel(o);motion(o);ridge(o)
    return o.get()
class Race(overtake.Race):
    make=staticmethod(build)
    def sources(self):
        v,g,a,h=super().sources()
        v=v.replace('if(kind>=89.','if(kind>=89.',1)
        v=v.replace('if(kind==89.',(here/'lightsail.vert').read_text(encoding='utf8')+'else if(kind==89.',1)
        g=g.replace('if(mode==89.',(here/'lightsail.frag').read_text(encoding='utf8')+'else if(mode==89.',1)
        g=g.replace('&& (beat<64.||beat>66.84&&beat<96.4)', '&& beat<64.')
        a=a.replace('col=vec4(pigment,1.);',(here/'nocturne.glsl').read_text(encoding='utf8'))
        h=h.replace('if(s>.001){','if(beat>=65.)s*=1.-smoothstep(93.7,95.7,beat);if(s>.001){')
        return v,g,a,h
if __name__=='__main__':test(Race)
