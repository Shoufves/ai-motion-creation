"""Separate relief-print plates. Draw in 1600x900 design units at twice film sampling."""
from variation import ART,at,cv
import numpy as np
from math import pi,cos,sin
from pathlib import Path

W=(2480,1395)
S=W[0]/1600
paper=(249,251,249,255)
pale=(208,231,252,255)
black=(6,28,104,255)
blue=(7,43,193,255)
deep=(8,57,140,255)
ink=(13,85,220,255)
rose=(254,43,113,255)
petal=(255,161,200,255)
mint=(18,210,176,255)
ice=(131,235,219,255)
dots=(21,117,253,255)
blank=(0,0,0,0)
v=lambda xy:np.asarray(xy,float)
def unit(p):
    return p/np.maximum(1.e-6,np.linalg.norm(p,axis=-1,keepdims=True))
def normal(d):
    return np.stack([-d[...,1],d[...,0]],axis=-1)
def curve(a,b,c,d,n=150):
    t=np.linspace(0,1,n)[:,None]
    return v(a)*(1-t)**3+3*v(b)*t*(1-t)**2+3*v(c)*t*t*(1-t)+v(d)*t**3
def basis(ax):
    t=unit(np.gradient(ax,axis=0))
    return t,normal(t)
def arc(x,y,rx,ry,a,b,tilt=0):
    t=np.linspace(a,b,240)
    return np.array([x,y])+np.outer(rx*np.cos(t),[cos(tilt),sin(tilt)])+np.outer(ry*np.sin(t),[-sin(tilt),cos(tilt)])
def xy(ps):
    return np.round(v(ps)*S).astype('int32')

class Block:
    def __init__(self,n):
        self.n=n
        self.rng=np.random.default_rng(n)
        self.a=np.zeros((*W[::-1],4),'uint8')
    def save(self):
        if self.a[...,3].max()==0:raise ValueError(self.n)
        at.put(ART/f'Copper{self.n}.png',self.a)
        return self
    def poly(self,ps,c):
        cv.fillPoly(self.a,[xy(ps)],c,cv.LINE_AA)
    def line(self,ps,c,w=1):
        cv.polylines(self.a,[xy(ps)],False,c,max(1,round(w*S)),cv.LINE_AA)
    def dot(self,p,rx,ry,angle,c):
        cv.ellipse(self.a,tuple(xy(p)),(max(1,round(rx*S)),max(1,round(ry*S))),angle,0,360,c,-1,cv.LINE_AA)
    def ribbon(self,path,rad,c):
        d=basis(path)[1]*np.broadcast_to(rad,(len(path),))[:,None]
        self.poly(np.vstack((path+d,(path-d)[::-1])),c)
    def wash(self,path,wa,wb,c):
        k=np.linspace(0.,1.,len(path))
        self.ribbon(path,wa+(wb-wa)*k,c)
    def nick(self,p,q,c,wd=3):
        axis=v(q)-p
        r=normal(unit(axis))*wd
        self.poly([p,v(p)+r+axis*.32,q,v(p)-r*.5+axis*.27],c)

def pinna(p,path,width,bg,cut,*,curl=1,rail=blue,density=21,flute=.65,secondary=False):
    """Palmate plume with a cut rachis and alternating engraved vanes."""
    m=len(path)
    rng=p.rng
    u=np.linspace(0.,1.,m)
    d,n=basis(path)
    k=np.maximum(np.sin(u*pi),0.)
    scallop=1.-.077*np.abs(np.sin((u**1.2)*density*.68*pi))-.12*np.exp(-((u-.647)*23.)**2)
    radius=width*(k**flute)*scallop*(.68+.53*u)
    top=path+n*(radius*(1.+.21*curl))[:,None]
    under=path-n*(radius*(1.-.21*curl))[:,None]
    p.poly(np.vstack([top,under[::-1]]),bg)
    p.poly(np.vstack([path,under[::-1]]),rail)
    for sign,edge in [(1,top),(-1,under)]:
        c=cut if sign>0 else paper if rail!=paper else blue
        for j in range(1,density+1):
            idx=int((.05+.93*(j/(density+1))**.88)*(m-1))
            hinge=int((.02+.76*(j/(density+1))**1.25)*(m-1))
            start=path[hinge]
            end=edge[idx]+n[idx]*(-.026*sign*radius[idx])
            bend=(idx-hinge)*np.linalg.norm(path[-1]-path[0])/m
            trace=curve(start,start+.25*n[hinge]*width*sign+.31*bend*d[hinge],
                        end-.32*bend*d[idx]-.27*radius[idx]*n[idx]*sign,end,36)
            w=width*(.014+.034*(j%4==0))*rng.uniform(.57,1.35)
            p.wash(trace,w,max(.5,w*.17),c)
            if secondary and j%3!=0:
                mm=basis(trace)[1]
                for r in [.6,1.12,1.42]:
                    p.line((trace+mm*(w*2+sign*r*width*.021))[9:31],c,.75)
    p.wash(path,width*.044,.66,cut)
    p.line(top,cut,max(.8,width*.019))

def town(p,axis,towers,ht,palette,sign=1,lean=0,offset=0):
    """Cut the skyline directly into a curved ground line; roofs share its vanishing normals."""
    front,shade,inlay,roof=palette
    rng=p.rng
    _,N=basis(axis)
    n=len(axis)
    x=0.
    while x<.99:
        step=rng.uniform(.25,1.78)/towers
        j=min(n-1,int(n*x))
        k=min(n-1,max(j+1,int(n*(x+step))))
        x+=step
        foot=axis[j]
        width=axis[k]-foot
        L=unit(width)
        height=ht*(.165+rng.uniform(.26,1.08)**2.9)*(.94+.44*sin(x*8.+offset))
        V=unit(N[j]*sign+L*lean)
        base=foot-.041*height*V
        top=foot+V*height
        sh=width*rng.uniform(.22,.69)
        ridge=width-sh
        rear=V*.14*np.linalg.norm(width)
        p.poly([base,top,top+width,base+width],shade)
        p.poly([base,top,top+ridge+rear,base+ridge],front)
        if x<.48 or height>.6*ht:
            p.poly([top,top+ridge+rear,top+width,top+sh-rear],roof)
        if height>.49*ht:
            p.line([base+width*.18,top+width*.18],inlay,1.23)
            p.line([top+width*.35,top+width*.35+.123*height*V],shade,1.4)
        if rng.random()>.38:
            a,b=width*.21,width*.76
            r=height*rng.uniform(.075,.19)*V
            p.poly([top+a,top+a+r,top+b+r,top+b],shade)
        levels=int(height/7.75)
        if np.linalg.norm(width)>8:
            for j0 in range(2,levels):
                t=top-j0*V*7.75
                if rng.random()>.43:p.line([t+.15*ridge,t+ridge*.8],inlay,1.34)
                if j0%5==0:p.line([t+width*.49,t+width*1.17],front,2.)
    p.line(axis,roof,3.)

def star(p,pt,sz,c,tilt=0):
    t=np.linspace(0,pi*2,150)
    x,y=np.cos(t)**3*sz[0],np.sin(t)**3*sz[1]
    p.poly(v(pt)+np.outer(x,[cos(tilt),sin(tilt)])+np.outer(y,[-sin(tilt),cos(tilt)]),c)

def facet(p,origin,tip,width,sides,inked=1,skew=.36):
    axis=v(tip)-origin
    edge=normal(unit(axis))*width
    a=v(origin)+axis*(.73-.25*skew)+edge
    b=v(origin)+axis*(.78+.21*skew)-.74*edge
    h=v(origin)+axis*.88+.24*edge
    p.poly([origin,a,tip,b],sides[0])
    p.poly([origin,b,h],sides[1])
    p.poly([a,h,tip],sides[2])
    p.poly([tip,b,h],sides[3])
    if inked:
        p.line([origin,a,tip,b],sides[4],1.3)
        for i in range(2,14):
            k=.053*i
            t=p.rng.uniform(.06,.47)
            point=a*k+h*(1.-k)
            p.line([v(origin)*t+(1.-t)*point,v(origin)*(t+.31)+(.69-t)*point],sides[4],1.13)
        for k in (.88,.79,.51):
            p.line([v(origin)+k*(a-origin),v(origin)+k*(h-origin)],sides[4],1.25)
