"""Etched shore, folded as two families of vanes. +y down; the same petiole
curves resolve into the two city banks of the final print."""
import numpy as np
from math import pi

def woodblock():
    groups=[]
    # time of full registration, float through, azimuth, arc, radius, curl, facet count
    for g,(name,hit,fly,angle,span,radius,curl,n) in enumerate((
        ('limb',9906,9918,-.57,.95,.53,-.76,9),
        ('bight',9914,9929,1.76,1.34,.34,.8,12),
        ('hem',9926,9940,-1.37,1.97,.33,-.92,16),
        ('turn',9935,9949,.37,1.2,.37,1.03,10),
        ('branch',9948,9967,2.56,1.39,.44,-.71,12),
        ('frost',9962,9975,-1.91,1.93,.395,1.09,11),
        ('flight',9971,9989,.19,1.34,.338,-.69,10),
        ('counter',9983,10005,2.27,1.68,.288,.64,17),
        ('race',9991,10005,-.79,2.26,.258,-.89,19),
        ('return',10002,10020,.53,1.83,.305,.64,11),
        ('eyelash',10010,10024,-1.76,1.79,.338,1.17,14))):
        for i in range(n):
            t=i/(n-1.)
            key=angle+(t-.5)*span
            length=.205+.42*(.5-.5*np.cos(2*np.pi*(t+.065)))+.043*np.cos(i*2.91)
            half=span*radius*.84/n*(1.+.38*np.sin(i*5.2))
            r0=radius-.078*np.sin(np.pi*t)-.048*np.cos(2.8*t+g*1.34)
            width0=.53 if i%3==0 else 1.
            # Each shell is tapered from a fractured hub. A secondary stem
            # runs past the end of every third shell and stays longer in the air.
            for j in range(2 if i%3==1 else 1):
                u,v=np.meshgrid(np.linspace(0,1,37),np.linspace(-1,1,6),indexing='ij')
                r=r0+u*length*(1.21 if j else 1.)
                w=(np.sin(np.pi*u)**.59)*width0
                a=key+curl*((.59-.46*t)*u+.52*u*u)+np.sin(6*u+t*3.)*.031
                a+=((v*half*w*(.148 if j else 1.42))+(half if j else 0.))/(.38+.62*r)
                x=r*np.cos(a)
                y=r*np.sin(a)
                z=.068*np.sin(t*3.672+g)+.061*np.sin(np.pi*u)*np.sin(v*2.13)-.031*j
                begin=hit-12.+t*8.6
                end=fly+t*4.-3.7*np.sin(4.6*t)
                data=np.stack(np.broadcast_arrays(x,y,z,u,v,t,g,i,j,begin,end,key,half),axis=-1).astype('f')
                groups.append(np.stack([data[:-1,:-1],data[:-1,1:],data[1:,1:],data[:-1,:-1],data[1:,1:],data[1:,:-1]],axis=2).reshape(-1,13))
    return np.concatenate(groups)
