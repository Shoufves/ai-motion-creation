"""Cuts of a stellar discharge. R: core; G: travel from root; B: branching depth."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'PV/runtime'))
import numpy as np
import cv2 as cv
from random import Random
from math import sin,cos,pi
root=Path('production/05/Art')

def corona(name,seed):
    image=np.zeros((3072,4096,4),np.uint8)
    r=Random(seed)
    choose=r.uniform
    def v(a):return complex(cos(a),sin(a))
    def point(c):return (round(c.real),round(c.imag))
    def draw(u,a,length,width,depth,travel):
        n=max(4,int(length/(9+depth*3.6)))
        count=3+2*depth
        branches={r.randrange(n) for _ in range(count)}
        direction=a
        bend=choose(-.51,.61)*1.16
        spine=[]
        for i in range(n):
            t=i/n
            angle=a+bend*sin(t*pi)+choose(-.21,.21)
            direction=.71*direction+.29*angle
            pos=u+v(direction+choose(-.42,.42))*length/n*choose(.65,1.35)
            w=width*(1.-t*.78)*choose(.57,1.32)
            if i in branches and depth and 90<u.real<4090 and 10<u.imag<3066:
                split=(1 if r.random()>.45 else -1)*choose(.32,1.07)
                size=length*choose(.23,.52)*(1.-t*.57)
                if size>19:draw(pos,direction+split,size,width*choose(.16,.48),depth-1,travel+length*t)
            spine.append((u,pos,w,t))
            u=pos
        for u,pos,w,t in spine:
            tag=min(255,int((travel+t*length)*.082))
            col=(int(245-39*depth),tag,r.randrange(183,247),255)
            for k in range(1+depth):
                q=u+v(a+1.57)*r.gauss(0,.8*w+3)
                cv.line(image,point(q),point(pos+(q-u)*1.21),(col[0],tag,81,222),max(1,round(.081*w)),cv.LINE_AA)
            for k in range(int(w*3.+1)):
                p=u+(pos-u)*r.random()+v(a+1.57)*r.gauss(0,1.9*w+25)
                size=max(1,int(3.*r.random()**4+1.6))
                cv.circle(image,point(p),size,(col[0],tag,r.randrange(64,224),255),-1,cv.LINE_AA)
            cv.line(image,point(u),point(pos),col,max(1,int(w)),cv.LINE_AA)
            cv.line(image,point(u),point(pos),(col[0],tag,255,255),max(1,int(.37*w)),cv.LINE_AA)
    for angle,length,w,depth in [(-1.8,2600,34,5),(-.77,1970,27,5),(-2.42,2180,40,5),(-1.03,2680,47,5),(-1.51,2540,36,5)]:
        draw(1870+2890j,angle,length,w,depth,0)
    cv.imencode('.png',image)[1].tofile(root/(name+'.png'))
if __name__=='__main__':corona('Bolt',269)
