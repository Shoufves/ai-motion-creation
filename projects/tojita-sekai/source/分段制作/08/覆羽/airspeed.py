"""Fixed world-space curled lips and arch soffits; no camera-parenting.
Each passage is placed once with a survey of the existing camera at its apex."""
from turnback import grid,cos,sin,np,D

def windbank(o,pose):
    events=[
        # frame / side / depth / distance from ray / span / projected turn / rise / skin
        (9551, 34, 3.2, 1.53,7.1,.51,2.14,12),
        (9557, -120,3.8,1.9,10.,-.47,2.51,13),
        (9563, -24,3.36,1.27,6.54,.46,1.81,14),
        (9570, 143,3.46,2.22,7.,-.62,3.25,12),
        (9577, -63,3.2,2.22,11.,.53,3.87,15),
        (9582, 157,4.43,1.88,9.3,-.43,2.9,14),
        (9587, 72,5.67,2.84,11.,.27,3.64,13),
        (9593, -18,3.67,1.34,9.2,-.62,2.1,12),
        (9597, -3,5.26,1.8,13.,-.31,3.2,14),
        (9603, 217,4.64,2.16,10.8,.27,2.25,15),
        (9607, 34,3.6,1.42,8.75,.51,2.62,14),
        (9614, -53,3.47,2.01,8.,-.29,3.9,13),
        (9620, 26,5.4,2.32,10.,-.6,3.16,12),
        (9629, 148,6.9,3.76,11.4,.72,4.42,15),
        (9634, -73,4.1,2.21,12.6,.39,1.65,13),
        (9639, -165,4.8,1.73,11.,-.17,1.36,12),
        (9644, -24,4.2,-1.24,11.,.37,2.21,14),
        (9648, -19,3.9,-1.14,12.,-.31,2.2,13),
        (9657, 34,6.7,-1.32,13.,.45,2.81,15),
        (9661, -12,5.35,-1.64,10.,-.27,1.43,12),
        (9671, -53,5.,-.25,10.,-.39,1.8,13),
        (9676, -27,4.8,-1.4,11.,.18,1.92,14),
        (9683, 41,5.,2.34,12.,-.42,3.54,15)]
    for i,(when,deg,depth,radius,size,lead,width,material) in enumerate(events):
        eye,basis,lens=pose(when)
        a=deg*D
        x=cos(a)*basis[0]+sin(a)*basis[1]
        y=-sin(a)*basis[0]+cos(a)*basis[1]
        z=basis[2]
        u,v=grid(127,15)
        mid=u*2.-1.
        length=size*(1.16 if material==15 else 1.)
        left=mid*length*(1. if material==15 else 2.33)
        arch=radius+(1.37+.51*sin(i*2.19))*width*mid**2*(1. if material==15 else 2.28)
        arch+=.19*np.sin(mid*5.+i*2.7)
        lift=depth+lead*left+2.3*mid*mid
        def place(h,d):
            return tuple(eye[k]+left*x[k]+(arch+h)*y[k]+(lift+d)*z[k] for k in range(3))
        if material==15:
            # A single cloud is draped over its own curved top, not stretched along the track.
            o.grid(place((v-.23)*width*1.92,-width*.38*np.sin(v*2.83)),(u,v),8,64+i)
            continue
        reach=width*1.26*(1.-mid**2)**.77
        if material==12:
            o.grid(place(v*reach,-v*v*.52*reach),(u,v),12,i)
            o.grid(place(-.094*v*reach,.155*v*width),(u,v),16,i)
            o.grid(place((v-.258)*reach-.42*width,.14*width),(u,v),17,i)
        elif material==13:
            o.grid(place((v-.18)*reach,.46*width*(1.-v)**1.8),(u,v),13,i)
            
        else:
            o.grid(place(.51*v*reach,.24*v*width),(u,v),14,i)
            o.grid(place(0.,-.169*v*width),(u,v),16,i)
            o.grid(place(.08*width*(v+.59),-.207*width),(u,v),16,i+.5)
