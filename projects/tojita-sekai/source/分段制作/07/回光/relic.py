"""A projected calyx. Every sheet is a curved world surface. Individual
sections are in register for a moment from the F9288 station only."""
import numpy as np
from math import sin,cos,pi,radians

def casts(o,eye):
    p,r,h,d,l=eye(9288.)
    v,u=np.mgrid[0:1:76j,0:1:68j]
    for j,(dist,angle,end) in enumerate([
        (1214,-13,50),(1390,50,111),(1091,111,171),
        (1282,171,228),(1578,228,281),(1331,281,347)]):
        # Lobes join along the engraved valleys, not a set of radial spokes.
        a=np.deg2rad(angle+(end-angle)*u)+.095*np.sin(v*5.)+.092*np.sin(v*11.4)
        radius=v*1.448
        x=radius*np.cos(a);y=radius*np.sin(a)
        z=dist*(1.-.39*v*v+.12*np.sin(7.*u)*v*v+.11*np.sin(4.1*v+2.*u))
        shift=x*.561+.067;high=y*.589+.032
        q=p+z[...,None]*(d+shift[...,None]*r/l+high[...,None]*h/l)
        o.mesh(q,269,(j,dist,float(j%3)),np.stack((x,y),-1))
    # The echo of the four seeds which were struck off the shutter. We pass
    # asymmetric wind-pressed faces, the undersides catching the new light.
    first=[
        (9208,-38,633,61,1.3,0),(9215,112,860,101,-.21,2),
        (9223,188,783,98,-.82,1),(9229,59,648,202,.78,3),
        (9235,-90,954,82,.42,1),(9241,132,772,92,.12,0),
        (9250,40,942,224,-.36,3),(9259,-138,1004,178,.57,2),
        (9267,75,1064,183,-.39,1),(9272,-48,682,151,-.44,0),
        (9278,159,826,202,.61,2),(9285,-64,656,240,-.28,4)]
    last=[(9299,-41,643,147,.24,1),
        (9301,-163,574,97,.54,0),(9305,37,652,57,.76,2),(9310,136,722,62,.82,1),
        (9312,-35,680,75,-.56,3),(9316,97,810,84,-.73,0),
        (9320,-144,688,58,.12,2),(9323,29,614,45,.57,3),(9327,-64,639,78,.61,1),
        (9329,135,594,107,.32,0),(9331,-164,541,78,-.43,2),
        (9333,116,446,106,.49,3),(9335,-103,447,146,.31,1),(9336,163,527,202,.18,0)]
    v,u=np.mgrid[0:1:34j,0:1:54j]
    for j,(at,angle,span,lip,slant,shade) in enumerate(first+last):
        pos,right,up,forward,_=eye(float(at))
        a=radians(angle)
        across=cos(a)*right+sin(a)*up
        along=cos(a)*up-sin(a)*right
        sign=1 if j%3 else -1
        t=2.*u-1
        w=v-.42+.41*t
        rib=lip+span*(.32*t*t+.085*np.cos(4.*t)+(.63+.147*np.sin(4.*t))*w+.074)
        x=span*sign*(.96*t+.16*np.sin(4.*t-.52*w))
        z=span*(slant*t*.51+.15*np.sin(5.*t+1.73*w)-.21*w)
        p=pos+across*rib[...,None]+along*x[...,None]+forward*z[...,None]
        o.mesh(p,270,(at,sign,shade),np.stack((u,v),-1))
    # Inner flying pistils, paired by their point of attachment, never by angle.
    for i,t in enumerate([9297,9303.33,9307.71,9311.76,9314.35,9318.69,9321.,
                         9325.33,9328.,9330.05,9331.92,9333.25,9334.4,9335.36]):
        angle=[11,137,-46,39,205,139,-17,56,173,139,-107,-52,142,-137][i]
        pos,r,h,d,_=eye(t)
        a=radians(angle)
        normal=cos(a)*r+sin(a)*h;tangent=cos(a)*h-sin(a)*r
        scale=(462+102*cos(i*1.72))*(1.-.34*min(1.,max(0.,(t-9324.)/9.)))
        c=scale*(.42*np.sin(3.*u+v)+.21-u*.72)
        x=scale*((u-.4)*1.7+.06*np.sin(6.*v+.28*i))
        y=81.+13.*sin(i)+scale*(.64*(v-.37)+.53*(u-.56)**2+.04*np.sin(6.*u))
        p=pos+normal*y[...,None]+tangent*x[...,None]+d*c[...,None]
        o.mesh(p,271,(t,i,0),np.stack((u,v),-1))
