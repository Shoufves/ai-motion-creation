"""A shore splinters at its printed seams. Coordinates in camera-height units."""
import numpy as np
from math import pi

def shell():
    strips=[]
    # The large unbroken wedges belong to one coast. Subsequent groups have their
    # own principal axis, thickness, distance and point of passage.
    fields=[(9829.,.0,1.25,9,2.1),(9842.,.69,1.1,8,3.8),(9855.,-.57,.87,7,2.2),
            (9864.,1.25,1.62,8,1.3),(9877.,-.26,1.12,9,2.35),(9890.,1.51,1.68,6,1.54)]
    rng=np.random.default_rng(48)
    def wedge(i,j,angle,scale,kind,step,cross,velocity):
        m,n=(35,4) if kind!=2 else (9,2)
        u,v=np.meshgrid(np.linspace(0,1,m),np.linspace(0,1,n),indexing='ij')
        t=(2.*u-1.)
        width=scale*rng.uniform(.124,.277)
        w=scale*rng.uniform(.21,.52)
        if kind==2:
            width*=.41
            w*=.40
        elif kind==1:
            width*=.45
            w*=1.12
        # Cut the plate on the bias, not along a rectangular crop.
        taper=np.clip(np.minimum((1-u)*rng.uniform(2.1,4.5),u*rng.uniform(2.3,5.7)),0.,1.)
        taper=taper**rng.uniform(.6,1.35)
        curve=rng.uniform(-.12,.21) if kind!=2 else rng.uniform(-.32,.32)
        if kind==0:
            shape=(i+j)%4
            if shape==0:taper=np.minimum((1.-u)*1.21,u*6.8)
            elif shape==1:taper=np.minimum((1.-u)*3.1,u*1.5)
            elif shape==2:taper=np.minimum(np.minimum((1-u)*5.,u*3.),.85+.22*t)
        x=t*w
        y=t*t*curve*w+(v-.5)*width*taper*(1.21+.42*t)
        z=.084*w*t*t+width*.44*t*v
        keys=(step,angle,kind,i+j*.057)
        def faces(pts,depth):
            xx,yy,zz=pts
            data=np.stack(np.broadcast_arrays(xx,yy,zz,u,v,*keys,cross,velocity,depth),axis=-1).astype('f')
            strips.append(np.stack([data[:-1,:-1],data[:-1,1:],data[1:,1:],data[:-1,:-1],data[1:,1:],data[1:,:-1]],axis=2).reshape(-1,12))
        faces((x,y,z),0.)
        if kind==0:
            for d in (0,-1):
                h=y[:,d:d+1] if d==0 else y[:,d:]
                b=z[:,d:d+1] if d==0 else z[:,d:]
                faces((x,h,b+width*.059*v*taper),1.)
    for i,(time,roll,scale,count,lens) in enumerate(fields):
        for j in range(count):
            angle=roll+2.*pi*j/count+rng.uniform(-.12,.16)
            moment=time+rng.uniform(.2,5.)+(1.42 if j%2==0 else .11)
            k=rng.uniform(.48,.88)
            speed=rng.uniform(.78,1.55)
            wedge(i,j,angle,scale,0,moment,k,speed*.83)
            for h in range(3 if j%3==0 else 2):
                drift=angle+rng.uniform(-.16,.22)
                delta=rng.uniform(-1.,2.5)
                wedge(i,j+h+1,drift,scale*rng.uniform(.41,1.12),1 if h==0 else 2,moment+delta,k*rng.uniform(.79,1.23),speed*rng.uniform(.72,1.07))
    return np.concatenate(strips)
