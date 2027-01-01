"""One falling camera. The press and its reliefs stand still in world space."""
from ballistic import *

# The shape of the broken edge in each material: f, polar offset, inner radius, width, camber.
ledges=[
(1,[[10536,45,23,14,.04],[10543,30,9,22,.24],[10555,15,3.6,28,.13],
    [10564,-12,2.25,32,-.12],[10573,-33,4.1,34,.18],[10582,-43,22.,21,.12]]),
(2,[[10554,210,36,33,.11],[10567,190,11,39,.04],[10578,187,3.1,44,.17],
    [10586,193,1.75,47,-.36],[10592,207,2.55,36,-.09],[10601,252,12.,31,.18],[10610,291,24.,21,.06]]),
(3,[[10583,31,25,23,.44],[10596,-13,6.,47,.12],[10602,-29,2.51,47,.23],
    [10613,-38,1.7,42,.45],[10622,-13,3.38,37,.25],[10633,8,18,38,-.36],[10640,6,55,16,-.41]]),
(4,[[10603,100,43,43,-.06],[10621,86,15,44,.1],[10634,68,5.13,45,-.22],
    [10644,45,3.17,47,.16],[10661,62,6.8,55,.12],[10675,103,42,37,.31]]),
(5,[[10622,218,63,38,.22],[10632,242,24.,49,.0],[10641,228,3.7,38,-.21],
    [10658,232,2.87,33,.43],[10673,258,3.19,37,.12],[10681,261,22.,29,-.11],[10686,277,61.,23,-.08]]),
(6,[[10645,141,58,62,.17],[10664,129,10.8,66,-.13],[10672,122,3.11,76,.13],
    [10680,115,1.63,69,-.05],[10686,113,2.2,57,-.08],[10691,131,17.4,72,-.12],[10694,138,50.,28,-.05]]),
(7,[[10708,321,98,76,.01],[10717,326,47,86,.28],[10729,315,12.12,88,.17],
    [10742,290,5.,87,.43],[10750,266,4.19,84,.31],[10762,232,9.47,79,-.11],[10772,212,64,68,.16]]),
(8,[[10742,104,84,64,.09],[10752,111,33,79,.32],[10761,105,6.5,86,-.11],
    [10770,86,3.2,102,-.13],[10777,63,4.4,79,.29],[10784,60,24.,86,.09],[10787,55,52.,38,-.03]])]

# Each plate breaks away from the flank. Angle = load direction, so the camera never pierces its centre.
# kick, family, normal degrees, nearest lip radius, chord, inclination, tip camber, transverse lean
reliefs=[
 (1,11,25,2.1,23,.46,.25,.15),(2,12,201,3.3,28,-.25,.34,-.05),
 (3,13,-15,2.5,38,.42,.08,-.22),(4,14,-63,3.4,47,.26,.29,-.14),
 (5,15,-125,3.2,46,.58,.24,-.22),(6,16,176,2.15,51,-.27,.06,.28),
 (7,17,129,3.85,54,.24,.37,.09),(8,18,-14,2.31,60,.43,.24,-.11),
 (9,19,-47,3.54,55,-.31,.34,.09),(10,20,74,3.4,62,-.26,.2,-.05),
 (11,21,75,3.1,85,.57,.29,.19),(12,22,218,3.4,58,.22,.09,.144),
 (13,23,243,2.03,46,.42,.24,-.24),(14,24,196,3.2,58,.38,.22,-.14),
 (15,25,207,4.18,61,.27,.31,.08),(16,26,108,3.31,64,.17,.09,.033),
 (17,27,72,2.71,65,.29,.32,.09),(18,28,51,3.1,101,.32,.24,-.13),
 (19,29,-43,5.18,79,.24,.15,.11),(20,30,202,6.94,76,.47,.22,-.18),
 (21,31,157,4.6,75,.06,.285,-.25),(22,32,-25,3.8,94,.4,.12,.14),
 (23,33,-78,3.12,78,.58,.08,-.11),(24,34,-103,4.18,66,.53,.17,-.12),
 (25,35,151,3.8,71,.39,.19,-.23),(26,36,126,3.6,67,.17,.06,.14),
 (27,37,46,3.9,81,.25,.09,.26),(28,38,-113,3.27,79,.12,.36,.15),
 (29,39,132,4.1,83,.45,.17,-.18)]

def continuous(kind,stations):
    table=np.array(stations,dtype='d')
    chain=CubicSpline(advance(table[:,0]),table[:,1:],axis=0,bc_type='natural')
    u,v=np.mgrid[0:1:181j,0:1:34j]
    z=chain.x[0]+u*(chain.x[-1]-chain.x[0])
    phase,radius,w,bend=chain(z).transpose(2,0,1)
    angle=np.deg2rad(phase)
    a=np.stack([np.cos(angle),np.sin(angle)],axis=-1)
    b=np.stack([-a[:,:,1],a[:,:,0]],axis=-1)
    center=track(z)
    # Large fields roll through the focal plane; the inner engraved prow peels in depth.
    lift=np.minimum(.62,.39+abs(bend))*(v-.08)
    bow=v*(.73+.44*v)-.21*bend*np.sin(6.*v)
    radial=np.maximum(.84,radius)+w*bow
    side=w*((v-.04)*(.69 if kind in (1,3,6,8) else -.71)+np.sin(2.41*v)*bend)
    xy=center+a*radial[:,:,None]+b*side[:,:,None]
    return np.dstack((xy,z-.42*w*lift,u,v,z))

def foil(index,kind,degree,radius,w,slant,curve,skew):
    moment=onsets[index]
    station=advance(moment)
    # A transverse sheet crosses the camera's peripheral vision on the crest, not the counter-beat.
    ahead=radius*1.96+.38*(advance(moment+2)-station)
    z=station+ahead
    angle=degree*pi/180.
    a=np.array([cos(angle),sin(angle)])
    b=np.array([-sin(angle),cos(angle)])
    u,v=np.mgrid[0:1:114j,0:1:32j]
    s=u-.5
    height=radius+w*(.617*v+curve*3.33*s*s+.16*skew*s)
    if kind in (14,16,19,20,28,29,30,31,35,38):
        height+=w*.064*np.sin(9.*s+kind)
    depth=z+w*(s*skew+v*slant+.093*np.sin(s*4.1+v*3.41)-.022*v)
    xy=track(z)+height[:,:,None]*a+w*(s+.061*v*v)[:,:,None]*b
    return np.dstack((xy,depth,u,v,np.full_like(v,station)))

def filament():
    # One scarlet vein visible both in front of the dive and as a diminishing scar from the edge.
    r=np.array([[10531,.179,.64],[10539,.54,.92],[10548,.86,.33],[10560,1.48,-1.45],
        [10578,-2.,-2.65],[10597,-1.54,-.54],[10618,1.12,2.97],[10631,2.76,1.88],
        [10650,-2.1,-2.32],[10664,-2.5,-2.27],[10680,1.45,3.14],[10703,5.31,2.19],
        [10719,1.78,-3.36],[10733,-3.,-4.43],[10755,-3.22,2.61],[10773,2.88,1.21],
        [10784,4.63,-1.04],[10790,6.43,-1.6],[10803,11.1,-2.41]])
    a=CubicSpline(advance(r[:,0]),r[:,1:],axis=0,bc_type='natural')
    u,v=np.mgrid[0:1:721j,0:1:3j]
    z=5.+(far_z-5.)*u
    x=a(z)
    theta=2.63+u*8.21
    theta=theta*(1.-np.clip((u-.84)/.16,0.,1.))+.22*np.clip((u-.84)/.16,0.,1.)
    width=(.031+.061*u)*(1.-.838*np.clip((u-.89)/.11,0.,1.))
    xy=(track(z)+x)+np.stack((np.cos(theta),np.sin(theta)),axis=-1)*width[:,:,None]*(v[:,:,None]-.5)
    return np.dstack((xy,z,u,v,z))
# Unfolded inlay: the long masks are on oblique, bent ceramic, not on the image plane.
# u follows a single continuous engraving. v can open the two lips to different depths.
def cantilever(f,angle,span,reach,radius,lean,curve,spin,flip=False):
    ez=advance(f)
    u,v=np.mgrid[0:1:169j,0:1:42j]
    h=(u-.5)
    b=(v-.5)
    phase=np.radians(angle)+h*spin
    along=np.stack([np.cos(phase),np.sin(phase)],axis=-1)
    across=np.stack([-along[:,:,1],along[:,:,0]],axis=-1)
    d=ez+span*(lean*h+curve*h*h-.074*b)
    place=track(np.clip(d,0,far_z))
    # A bent-over enamel must remain on its side of the axis even at its most concave.
    side=np.sign(radius)
    delta=(.5+side*b)
    lip=side*(.027*reach+.31*abs(radius)+reach*delta**1.73)
    xy=place+along*(span*h)[:,:,None]+across*lip[:,:,None]
    return np.dstack([xy,d,u,1.-v if flip else v,np.full_like(u,ez)])

def escarpment(f,phi,w,radius,shear,curve,side=-1):
    z=advance(f)
    u,v=np.mgrid[0:1:65j,0:1:147j]
    s,p=(u if side==1 else 1.-u),v-.5
    ang=np.radians(phi)+p*curve
    co,si=np.cos(ang),np.sin(ang)
    dist=.62+max(.0,radius)+w*(.727*s+.31*p*p)
    h=w*p
    xy=np.stack([dist*co-h*si,dist*si+h*co],axis=-1)
    d=z+w*(p*shear-.21*s+.343*p*p)
    xy+=track(np.clip(d,0.,far_z))
    return np.dstack([xy,d,u,v,np.full_like(u,z)])

def capture(c,p,kind,surface):
    # The first six spans feed a continuous fissure. Keep a real airway clear, also in the
    # folded centre of the enamel. The inner contour is measured from the local rail in world units.
    if kind!=50:
        where=surface[:,:,2].clip(0,far_z)
        center=track(where)
        xy=surface[:,:,:2]-center
        r=np.linalg.norm(xy,axis=2)
        clearance=(.97+.0045*where)
        if kind in (59,60,61):clearance*=1.48
        if kind in (56,57,58):clearance*=1.32
        surface[:,:,:2]=center+xy*np.sqrt(1.+(clearance/(r+.0001))**2)[:,:,None]
    a,b=surface.shape[:2]
    g=(np.arange(a-1)[:,None]*b+np.arange(b-1)[None,:]).ravel()[:,None]
    vbo=c.buffer(surface.astype('f4').tobytes())
    ibo=c.buffer((g+np.array([0,b,b+1,0,b+1,1])).astype('u4').tobytes())
    va=c.vertex_array(p,[(vbo,'3f 2f 1f','corner','st','key')],ibo)
    return kind,va,surface[:,:,2].min(),surface[:,:,2].max()
def collection(c,p):
    slices=[capture(c,p,k,continuous(k,knots)) for k,knots in ledges]
    slices+=[capture(c,p,row[1],foil(*row)) for row in reliefs if row[0] not in (2,4,7,9,11,12,13,14,15,16,17,18,20,22,24,28,29)]
    slices.append(capture(c,p,50,filament()))
    # There is just one canyon; its light bank leaves a full beat before the shadow.
    slices.extend(capture(c,p,k,s) for k,s in [
        (51,escarpment(10554.7,194,22.,-1.47,.85,.44,1)),
        (52,escarpment(10565.4,16,29.,-1.73,-.41,-.33,-1)),
        (53,cantilever(10579.2,-37.,48.,26.,-10.7,.43,.69,.49,True)),
        (54,cantilever(10594.9,28.,52.,24.,8.93,-.41,.37,-.72)),
        (55,cantilever(10603.5,123.,64.,44.,15.14,-.36,.14,.59,True)),
        (56,cantilever(10629.1,-35.,54.,31.,-8.73,.68,.42,-.11)),
        (57,cantilever(10649.3,124.,74.,41.,10.43,-.493,.44,.32)),
        (58,cantilever(10666.4,-59.,103.,74.,18.49,.402,.32,.13,True)),
        (59,cantilever(10683.2,8.,67.,37.,-9.48,-.54,.17,.52,True)),
        (60,cantilever(10710.2,98.,114.,73.,23.72,-.275,.36,-.38)),
        (61,cantilever(10728.3,143.,141.,77.,-26.93,.317,.19,.25,True)),
        (62,cantilever(10754.7,49.,101.,38.,16.44,-.87,.13,.29)),
        (63,cantilever(10782.7,77.,123.,72.,28.27,.44,.15,.24))])
    return slices
