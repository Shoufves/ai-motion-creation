"""Ice fern. Draw the veins and polished cross sections separately from the camera."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'PV/runtime'))
import cv2 as cv
import numpy as np
from math import sin,cos
from random import Random

out=Path('production/05/Art')
def etch(seed,file):
    shape=3690
    field=np.zeros((shape,shape,4),np.uint8)
    rng=Random(seed)
    r=rng.uniform

    def point(c):
        return (int(c.real+.5),int(c.imag+.5))
    def draw(points,g,v,b):
        p=np.array([point(z) for z in points],np.int32)
        cv.fillPoly(field,[p],(min(255,int(b)),min(255,int(v)),min(255,int(g)),255),cv.LINE_AA)
    def blade(start,angle,length,radius,depth):
        e=complex(cos(angle),sin(angle))
        end=start+e*length
        half=start+length*e*r(.37,.76)
        wide=e*radius*1j
        pos=1.-start.imag/shape
        rid=int(r(38,225))
        p0=start-.14*wide
        p1=start+.21*wide
        volume=r(.85,1.)
        if depth:
            n0=rng.randrange(8,15) if depth==2 else rng.randrange(4,8)
            for i in range(n0):
                k=(i+.51)/n0
                if i==2 and depth==2:continue
                for j in [-1,1]:
                    if rng.random()<.18:continue
                    if depth==2:
                        side=1 if j==1 else .72
                        l=length*(.31+.28*sin(4.3*k))*(1.-k*.73)*side*r(.72,1.13)
                    else:
                        l=length*r(.17,.54)*(1.-k*.7)
                    l=max(12,l)
                    a=angle+j*r(.72,1.043)
                    start0=start+(k+r(-.026,.04))*e*length
                    blade(start0,a,l,min(.64*radius,l*r(.031,.129)),depth-1)
                    if i%3:
                        blade(start0+e*radius*.34,a+.045*j,l*.86,radius*.055,0)
        q=half+wide*.6
        t=half-wide
        l=(start+end)*.5+.18*wide
        tip=start+.93*length*e
        draw([p0,t,end,p1,q],71,218,rid)
        draw([p1,q,end,l],r(144,222),194,rid)
        draw([start,t,l],r(60,123),100,rid)
        draw([l,t,end],r(85,156),123,rid)
        draw([start,l,end,l-.09*wide],223,250,rid)
        draw([start,q,end,q-.09*wide],249,245,rid)
        if radius>5:
            for k in range(rng.randrange(5,13)):
                u=r(.12,.91)
                w=wide*r(-.4,.47)
                a=start+u*length*e+w
                draw([a,a+.012*wide,a+r(.061,.34)*length*e],r(96,245),76,rid)
        if depth>0:
            for j in [-1,1]:
                p=tip+.23*j*wide
                draw([p,l+.12*wide*j,tip+.31*wide*j,end+.036*length*e],232,204,rid)
    blade(complex(1720,3500),-1.527,3290,93,2)
    cv.imencode('.png',field)[1].tofile(out/(file+'.png'))
if __name__=='__main__':
    etch(717,'FrostA')
    etch(372,'FrostB')
