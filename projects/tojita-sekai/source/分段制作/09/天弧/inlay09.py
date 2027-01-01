"""Object placement on the attack path. All generated relief remains fixed during exposure."""
from ballistic import *

def ornament():
    # Remove only the one ultramarine channel. Inside the carved roses the same blue stays.
    col=rgb(art/'Rosace.png')
    high=col[:,:,2].astype('i4')
    key=(np.maximum(col[:,:,0],col[:,:,1])<37)&(high<148)
    n,cc=cv.connectedComponents(key.astype('u1'),connectivity=8)
    channel=(cc==cc[465,838]).astype('u1')
    boundary=cv.morphologyEx(channel,cv.MORPH_CLOSE,cv.getStructuringElement(cv.MORPH_ELLIPSE,(4,4)))
    # Label the two halves in paint coordinates.
    k=np.where(boundary,0,1).astype('u1')
    n,labels=cv.connectedComponents(k)
    out=np.zeros_like(k)
    out[labels==labels[52,55]]=127
    out[labels==labels[-47,-53]]=255
    assert .17<np.mean(out==0)<.53 and np.mean(out==255)>.18 and np.mean(out==127)>.18
    return np.dstack((col,out))

def bend(k,offset,width,push,rake,bow,stretch):
    # Local radial/polar basis of a steeply raked edge on the shell.
    n,angle,reach=k
    eye,a=aim(onsets[n]-.34)
    u,v=np.mgrid[0:1:123j,0:1:54j]
    s=u-.5
    angle=np.radians(angle)+s*bow
    x=width*(s+stretch*v*s*s)
    if n in (22,24,28,29):
        x*=1.+1.92*(s*2.)**4
    y=offset+push*v+.24*s*s+.086*np.sin(s*7.6+.537*n)
    left=x*np.sin(angle)+y*np.cos(angle)
    down=-x*np.cos(angle)+y*np.sin(angle)
    z=1.+rake*s+.18*v+.166*np.sin(s*4.2+.4*n)
    body=np.dstack([left/.91,down/.91,z])*reach
    xyz=body@a+eye
    return np.dstack([xyz,u,v,np.full_like(u,onsets[n])])

def gilding(side):
    # Both banks follow the diagonal in the source glaze. They shear in Z but never in screen space.
    moment=10724.28
    eye,a=aim(moment)
    u,v=np.mgrid[0:1:137j,0:1:103j]
    # Pull the outer china back along its normal so the painted rim peels out of view
    # before the edge of the plate enters the frustum.
    x,y=(u-.5)*2.21,(v-.51)*1.24
    x+=.23*y-.064
    y+=.094-.026*side
    z0=17.3 if side<0 else 26.54
    z=1.01+side*.093+.124*x-.142*y+.074*np.sin(4.8*x+2.3*y)
    bx=np.abs(2*u-1)**4;by=np.abs(2*v-1)**4
    z-=.361*(bx+by)
    x*=1.+3.74*bx
    y*=1.+4.17*by
    body=np.dstack((x/.91,y/.91,z))*z0
    xyz=body@a+eye
    return np.dstack((xyz,u,v,np.full_like(u,moment)))

# Index, bearing in the attack frame, clearance in world units, inner stroke, tangential span,
# radial length, depth shear, twist of the ends, and curvature. No section is a ring.
rails=[
 ((2,-152,6.6),.23,2.11,.61,-.51,-.57,.07),
 ((3,64,6.7),.18,2.46,.71,.52,.43,-.39),
 ((4,16,5.7),.36,1.81,.99,-.31,.35,.19),
 ((7,-33,7.5),.26,2.51,.61,.32,.42,.31),
 ((8,129,8.9),.42,3.32,.94,-.33,-.295,-.13),
 ((9,31,9.8),.213,3.31,1.23,.29,.24,-.22),
 ((11,-48,9.3),.282,1.96,.73,-.42,.19,-.16),
 ((12,41,9.8),.23,2.17,.84,.22,.438,.21),
 ((13,141,11.2),.214,3.49,.87,.13,.23,-.12),
 ((14,169,13.6),.17,2.65,.72,.64,-.39,.33),
 ((15,-146,13.8),.242,3.64,.74,.47,-.55,.21),
 ((16,-87,12.7),.174,3.37,.91,.25,-.26,-.21),
 ((17,-13,12.7),.229,2.51,.72,-.86,.4,-.52),
 ((18,153,10.6),.33,2.61,.42,.23,-.48,-.26),
 ((20,-27,15.4),.236,2.44,.49,.58,.25,.07),
 ((22,29,13.9),.175,2.72,.8,.53,.14,.21),
 ((22,-156,10.3),.164,2.87,.73,.07,-.57,.19),
 ((24,123,17.6),.198,2.49,.717,.11,-.63,.28),
 ((28,163,18.6),.226,3.42,.894,.35,-.461,-.14),
 ((29,-59,16.85),.23,3.65,.98,.15,.34,.22)]
def musicbox():
    # One uninterrupted bank along the interior of the instrument. The carving changes
    # hands on the off-beat, but its load-bearing edge stays in world space.
    u,v=np.mgrid[0:1:307j,0:1:77j]
    z=114.+u*119.
    angle=np.radians(np.interp(u,[0.,.21,.36,.55,.76,1.],[36.,62.,4.,-32.,-86.,-171.]))
    d=(v-.5)
    reach=4.6+3.02*np.cos(8.4*u+.321)+1.11*np.cos(31.*u+2.)+13.*d*d
    reach+=24.*(1.-np.clip(np.minimum(6.*u,8.*(1.-u)),0.,1.))**2
    # The visible facets reverse from blue to ivory one bay at a time.
    across=33.*d
    h=np.stack([np.cos(angle)*reach+np.sin(angle)*across,np.sin(angle)*reach-np.cos(angle)*across],axis=2)
    xyz=track(z)+h
    return np.dstack((xyz,z,u,v,z))

def plates():
    yield 92,musicbox()
    for i,args in enumerate(rails):yield 70+i,bend(*args)
    yield 90,gilding(-1)
    yield 91,gilding(1)
