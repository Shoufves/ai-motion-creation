"""Unfold the sky left in the wake of the arc. Distances are in the same
frame as the last look back. No reset of the travelling camera."""
import lightsail
from lightsail import *

def frond(o,f,deg,lip,width,bank,style,reach=.54):
    # A four-lobed slice of porcelain: one unprinted edge; a branch of
    # negative air between two serrated ridges; light on the reverse.
    t=score(f)
    p,r,h,n=frame(space(t))
    e=r*cos(deg*D)+h*sin(deg*D)
    z=h*cos(deg*D)-r*sin(deg*D)
    u=np.linspace(-1.,1.,83)[None,:]
    v=np.linspace(0.,1.,18)[:,None]
    body=(1.-u*u)**.68
    x=u*width
    g=body*(.89+.074*np.sin(15.*u)+.085*np.sin(10.2*u+f))
    y=(.31*u-.36*u*u+bank*(v-.1)*g+.115*np.sin(4.*u-f))*width
    height=lip+width*(.37*u*u+reach*v*g+.084*np.sin(3.78*u+bank*4.44))
    x,height=polar(x,height,bank*.76*u-.14*v)
    pos=p+e*x[...,None]+n*y[...,None]+z*height[...,None]
    o.mesh(pos,224,(t,bank,style),gc(u,v))
def reef(o):
    # The serrations unfurl out of the leading filament. Each lateral
    # thrust has a distinct bare side. No fronds in the space of the pass.
    for q in [
        (8877,-12,45,295,-.21,0),(8882,144,59,304,.22,0),
        (8890,102,83,351,.63,4),(8898,-26,73,340,.29,1),
        (8904,239,68,349,-.42,0),(8910,-18,51,251,.59,2),
        (8918,119,51,267,.42,4),(8931,43,65,313,.16,1),
        (8939,189,54,329,-.72,1),(8946,123,66,289,-.48,0),
        (8955,-71,72,445,.31,4),(8965,206,61,324,.55,4),
        (8975,156,78,530,.65,1),(8981,11,54,358,-.12,4),
        (8987,191,71,399,.53,0),(8996,91,76,493,.45,0),
        (9002,-132,51,417,.32,2),(9009,167,63,311,.48,0),
        (9016,42,47,384,-.48,0),(9022,111,38,317,.44,4),
        (9030,-152,54,285,-.51,1),(9039,162,46,435,.52,4),
        (9046,-11,55,342,.13,0),(9052,239,74,489,-.39,0),
        (9061,133,46,317,.31,3),(9068,17,103,387,.46,4),
        (9079,-166,77,489,.17,4),(9088,7,79,530,-.48,0),
        (9096,76,78,315,.27,0),(9104,164,67,510,-.42,0),
        (9110,34,96,361,.161,1),(9117,183,86,380,-.59,4),
        (9168,115,114,618,-.61,4),(9172,-117,89,574,.34,1),
        (9183,21,118,471,.36,0),(9192,105,63,509,-.35,4),
        (9196,214,85,705,.31,2),(9203,-42,68,611,.53,0),
        (9213,154,72,479,-.17,4),(9219,63,113,553,.68,1),
        (9232,193,96,595,-.24,4),(9239,-112,115,590,.72,1),
        (9246,214,88,412,.29,0),(9252,-16,104,629,-.61,3),
        (9259,151,64,630,.58,1),(9265,21,86,473,-.61,4),
        (9273,169,84,710,.54,4),(9280,-128,104,595,.62,0),
        (9289,86,138,470,-.33,1),(9295,166,114,505,.29,4)]:
        if 9240<q[0]<9290:continue
        frond(o,*q)
def relief(o):
    # Shoulders of the petals pitch over independently of the ribs.
    marks=[
      (8875,143,-1),(8882,17,1),(8890,245,1),(8896,-82,-1),
      (8904,232,1),(8914,-34,1),(8927,-126,-1),(8936,115,-1),
      (8962,-128,1),(8971,148,-1),(8984,-42,1),(8993,112,-1),
      (8999,175,1),(9005,206,1),(9013,137,-1),(9019,19,1),
      (9028,-118,-1),(9041,212,1),(9048,110,-1),
      (9065,152,1),(9072,26,1),(9079,194,1),(9087,39,-1),
      (9094,210,-1),(9100,59,-1),(9107,161,1),(9114,15,-1),
      (9158,88,-1),(9171,218,-1),(9187,217,-1),
      (9191,28,1),(9199,214,-1),(9205,79,-1),(9217,-45,1),
      (9226,188,1),(9236,-64,1),(9244,163,-1),(9250,221,1),
      (9256,-61,1),(9265,171,-1),(9274,244,1),(9281,127,-1),
      (9289,179,1),(9297,62,1),(9302,-135,-1),(9309,195,1)]
    for j,(f,a,sgn) in enumerate(marks):
        t=score(f);s=space(t);p,r,h,n=frame(s)
        r,h=r*cos(a*D)+h*sin(a*D),h*cos(a*D)-r*sin(a*D)
        u=np.linspace(-1.,1.,93)[None,:]
        v=np.linspace(0.,1.,28)[:,None]
        w=515.+99.*sin(1.54*t)
        dist=120.+54.*sin(t*1.55)+(29. if f>9230 else .0)
        flank=(1.-u*u)**.41
        crest=dist+w*(.57*u*u+v*flank*.99+.044*np.sin(7.11*u+t))
        x=w*u*(1.28+.26*v)
        x,crest=polar(x,crest,sgn*(.246*u+.18*v)+.24*np.sin(3.21*u-1.+t))
        y=w*(sgn*.47*u+.32*v+.174*np.sin(5.*u+2.*v+t))
        xyz=p+r*x[...,None]+h*crest[...,None]+n*y[...,None]
        o.mesh(xyz,225,(t,sgn,j%5),gc(u,v))
def fan(o):
    # 22 pleats and their floating guards, each with a common pivot below
    # the flight plane. The two outer spans are already under tension as we
    # see the whole print; the dry final roll unpins it from outside in.
    u=np.linspace(0.,1.,13)[None,:]
    v=np.linspace(0.,1.,78)[:,None]
    release=[9250,9258,9264,9281,9301,9306,9310,9314,9319,9323,9330,
             9333,9327,9321,9316,9312,9308,9303,9295,9267,9261,9253]
    for j,k in enumerate(release):
        o.mesh(vectors(u+0*v,v+0*u,v*0+0*u),230,(float(j),score(k),0),gc(u,v))
        w=np.linspace(-1.,1.,7)[None,:]
        o.mesh(vectors(w+0*v,v+0*w,v*0+0*w),231,(float(j),score(k),0),gc(w,v))
    for j in range(3):
        t=np.linspace(0.,tau,94)[:,None]
        q=np.linspace(0.,1.,13)[None,:]
        o.mesh(vectors(q+t*0,t+q*0,0*q+0*t),232,(0.,0.,j),gc(t,q))
    # Peripheral prints partly peeled from the fan and a layer of streamers
    # deployed towards the camera. They share the same cuts as the giant folds.
    v=np.linspace(0.,1.,55)[:,None]
    for i in range(20):
        j=(i//2 if i%2==0 else 21-i//2)
        k=[9200,9207,9216,9225,9233,9245,9250,9256,9261,9267,9272,9280,
           9286,9292,9298,9301,9306,9311,9317,9320][i]
        o.mesh(vectors(u+0*v,v+0*u,v*0+0*u),233,(float(j),score(k),float(i)),gc(u,v))
def leaflet(o):
    # Curled individual last petal, still in the light at the hand-off.
    for k in range(8):
        u=np.linspace(-1.,1.,57)[:,None]
        v=np.linspace(-1.,1.,22)[None,:]
        o.mesh(vectors(u+v*0,v+u*0,0*v+u*0),234,(k,0.,0.),gc(u,v))
def build():
    o=Mason();wall(o);kernel(o);motion(o);ridge(o)
    reef(o);relief(o);fan(o);leaflet(o)
    return o.get()
class Race(lightsail.Race):
    make=staticmethod(build)
    def sources(self):
        v,g,a,h=super().sources()
        v=v.replace('z*1.00003-.084','z*(kind>=230.?1.000007:1.00003)-.084')
        v=v.replace('if(kind>=201.',(here/'foil.vert').read_text(encoding='utf8')+'else if(kind>=201.',1)
        g=g.replace('if(mode>=201.',(here/'foil.frag').read_text(encoding='utf8')+'else if(mode>=201.',1)
        a=a.replace('col=vec4(pigment,1.);',(here/'caelum.glsl').read_text(encoding='utf8'))
        return v,g,a,h
if __name__=='__main__':test(Race)
