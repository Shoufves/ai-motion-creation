"""Time is absolute WAV frames. All sheets hang still on the path, not on the camera."""
from riftbase import *
from ballistic import onsets,backs
from apex import basis3
from scipy.interpolate import CubicSpline

# A still-readable saddle, then an asymmetric power stroke across each painted edge.
length=np.array([8.7,9,10,10.5,12,11.6,13,12.4,14.1,13.6,14.2,15.,
    16.2,14.8,15.7,16.2,16.8,17.1,18.6,17.7,18.2,19.2,21.7,20.,20.3,21.,21.6,22.,23.4,24.])
stops=np.r_[0,length.cumsum()]
edges=np.r_[np.rint(onsets).astype(int)-1,10794]
duration=np.array([3.59,3.12,3.46,3.22,3.61,3.35,3.,3.52,3.2,3.21,3.15,3.42,3.06,3.32,
     3.63,3.26,3.43,3.01,3.36,3.62,3.14,3.2,3.64,3.15,3.49,3.35,3.02,3.15,3.25,3.45])
wall=stops[-1]+136.
destination=np.array([0.,1.,wall])
approach=spline([[10794,136.,0.,0.,.0,.0,.0],[10800,131.,.29,.17,.0,-.012,.03],
 [10812,119.,.75,1.1,.048,-.018,.114],[10829,109.,-.59,1.53,.036,-.061,.177],
 [10847,94.,-2.13,2.1,-.043,-.019,.041],[10864,83.,-2.38,1.56,-.075,.035,-.118],
 [10882,72.,.2,-.3,-.042,.064,-.165],[10900,62.,1.75,-1.47,.028,.02,-.041],
 [10917,51.,1.38,-1.32,.051,-.033,.102],[10935,42.,-.8,.64,-.023,-.032,.16],
 [10950,31.,-.7,.4,-.031,.021,.067],[10961,18.,.41,-.17,.009,.023,-.036],
 [10974,0.,0.,0.,0.,0.,-.107],[10988,-24.,0.,0.,0.,0.,-.091],[11010,-86.,0.,0.,0.,0.,.0]])
def step(f):
    return int(np.clip(np.searchsorted(edges,f,side='right')-1,0,29))
def travel(f):
    if f>=10794:return wall-approach(min(f,11010))[0]
    i=step(f)
    t=f-edges[i]
    phase=np.clip(t/duration[i],0.,1.)
    power=1.-(1.-phase)**3*(1.+3.*phase)
    return stops[i]+length[i]*(.84*power+.16*t/(edges[i+1]-edges[i]))
def surge(f):
    v=(f-onsets)/1.24
    return float(np.exp(-v*v).sum()),float(np.exp(-((f-backs)/1.05)**2).sum())
def at(rows):
    a=np.array(rows)
    return CubicSpline(stops[a[:,0].astype(int)],a[:,1:],bc_type='natural')
turn=at([[0,0.,0.,0.],[1,1.7,4.6,-3.],[3,-5.,2.3,-12.],[5,-9.5,-4.7,-18.],
[7,2.5,-6.3,-11.],[9,10.6,-1.7,5.],[11,5.2,5.6,13.],[13,-3.6,5.1,15.],
[15,-9.2,-2.7,1.1],[17,-4.,-6.9,-14.],[19,7.5,-3.,-25.],[21,10.1,4.5,-32.],
[23,2.7,5.8,-23.],[25,-7.6,.6,-10.],[27,-5.8,-4.6,6.8],[29,2.,-1.,3.9],[30,0.,0.,0.]])
route=at([[0,0.,0.],[1,.06,2.15],[2,.1,2.41],[4,-2.56,.03],[6,-3.5,-1.19],
[8,-1.49,-2.52],[10,2.6,-1.35],[12,3.95,1.77],[14,.78,3.38],[16,-3.1,2.69],
[18,-4.5,-1.83],[20,-1.6,-4.1],[22,1.7,-2.7],[24,3.78,2.3],[26,1.97,2.92],
[28,-.82,.51],[29,-.5,.72],[30,0.,1.]])
def camera(f):
    if f>=10794:
        d,x,y,ya,pi,ba=approach(min(11010,f))
        return destination+np.array([x,y,-d]),basis3(ya,pi,ba)
    z=travel(f)
    return np.r_[route(z),z],basis3(*np.deg2rad(turn(z)))
# Each phrase changes side, surface and exit direction. Azimuth, centre relief,
# incline, broken edge, scale of printing; every number is in the local attack frame.
plan=[
 (-42,.26,-.28,.58,1.5),(135,.193,.28,.28,1.83),(43,.174,-.28,.64,1.71),(-69,.139,.43,.35,2.27),
 (-145,.234,-.41,.35,2.11),(172,.175,-.24,.38,1.98),(132,.177,.36,.72,2.16),(7,.22,-.36,.58,1.83),
 (-38,.203,-.4,.33,1.99),(57,.186,.39,.48,1.88),(86,.132,-.24,.51,2.33),(-127,.19,.3,.32,1.57),
 (-32,.161,-.32,.58,2.1),(170,.221,.26,.55,1.76),(126,.183,.27,.37,1.95),(-121,.164,-.34,.55,2.32),
 (61,.169,.21,.68,2.29),(8,.238,-.36,.35,1.86),(143,.209,.47,.64,1.87),(-69,.144,-.4,.49,2.18),
 (-122,.149,.26,.32,2.37),(37,.194,-.42,.62,2.09),(14,.155,-.49,.67,2.1),(-128,.162,.43,.62,1.95),
 (-84,.144,-.35,.36,2.25),(139,.217,.24,.63,2.07),(36,.157,-.3,.41,2.23),
 (-39,.173,.27,.52,1.87),(173,.197,-.44,.66,2.22),(52,.197,.29,.4,2.24)]
def pleat(i,j):
    a,r,lean,camber,span=plan[i]
    az=np.deg2rad(a+([0.,146.+25.*sin(1.82*i),-84.-21.*cos(1.55*i)][j]))-np.deg2rad(turn(stops[i])[2])*.52
    R=np.array([cos(az),sin(az)])
    T=np.array([-sin(az),cos(az)])
    reach=length[i]*([.705+.085*cos(1.19*i),.446+.031*sin(i*1.4),1.119][j])
    u,v=np.mgrid[0.:1.:104j,0.:1.:54j]
    k=(u-.5)*2.
    if j:lean*=-.91
    # Rolled tip and convex rear. Negative shaping inside the material is shader cut.
    wide=span*(.53 if j==0 else .38 if j==1 else .61)
    x=wide*k+.11*np.sin(2.7*k+i)*v
    y=r*(1. if j==0 else 1.47 if j==1 else 2.05)+v*(.84 if j!=1 else .62)+camber*k*k*.52
    y+=.068*np.sin(4.*k+.482*i)+.047*np.cos(6.*v+1.3*i)*v
    uvz=1.+.76*k*lean-.14*v+.14*np.sin(2.8*k+.97*i)*v+.116*v*v
    z=stops[i]+reach*uvz
    mid=route(z.clip(0,stops[-1]))
    xy=mid+reach/.91*(x[:,:,None]*T+y[:,:,None]*R)
    return np.dstack([xy,z,u,v,np.full_like(u,float(i))])
def mount(ctx,program,kind,net):
    a,b=net.shape[:2]
    g=(np.arange(a-1)[:,None]*b+np.arange(b-1)[None,:]).reshape(-1,1)
    verts=ctx.buffer(net.astype('f4').tobytes())
    inds=ctx.buffer((g+np.array([0,b,b+1,0,b+1,1])).astype('u4').tobytes())
    va=ctx.vertex_array(program,[(verts,'3f 2f 1f','corner','st','key')],inds)
    return kind,va,net[:,:,2].min(),net[:,:,2].max()
def assemble(ctx,program):
    return [mount(ctx,program,j,pleat(i,j)) for i in range(1,30) for j in range(3)]
