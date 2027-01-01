"""Geometry for the waterworks beyond the first open shutter. Y down."""
from functools import lru_cache
from math import pi, sin, cos
import numpy as np
from dew import Loom

TAU = 2*pi

def station(g, x, y, z, r, garden, phase):
    def polar(t, h, a):
        return x+r*t*np.cos(a), y+r*h, z+r*t*np.sin(a)

    def section(a, b, m, start=0, end=TAU, sides=96):
        def fn(u,v):
            return polar(a[0]+(b[0]-a[0])*v, a[1]+(b[1]-a[1])*v, start+(end-start)*u)
        g.surface(sides, 1, fn, m)

    # The inside is a blue reflecting basin seated on a fluted ceramic trumpet.
    for a,b,m in [
        ((.001,.045),(.83,.045),10),
        ((.823,.049),(.829,-.041),3),
        ((.829,-.041),(.86,-.041),6),
        ((.86,-.041),(.86,0),1),
        ((.86,0),(1.,0),2),
        ((1.,0),(1.,.028),1),
        ((1.,.028),(.954,.037),3),
        ((.954,.037),(.948,.061),9),
        ((.948,.061),(.953,.079),2),
        ((.953,.079),(.77,.093),3),
        ((.755,.093),(.245,.33),12),
        ((.241,.33),(.212,.42),1),
        ((.212,.42),(.212,7.),4),
        ((.24,.47),(.24,.55),3),
        ((.24,.55),(.24,.574),2)
    ]:
        section(a,b,m)
    for i in range(23):
        a=TAU*i/23+phase
        def gill(u,v):
            radius=.23+.7*(1.-v)**1.53
            height=.087+.46*v*v+.041*np.sin(u*pi)*np.sin(v*pi)
            return polar(radius,height,a+(.205*u-.102)*(.7+.3*v)+.077*v)
        g.surface(4,10,gill,2 if i%6==0 else 1)
        if i%3==0:
            g.line(polar(.218,.37,a),polar(.218,6,a),.016*r,2)
            g.line(polar(.231,.42,a+.127),polar(.231,6,a+.127),.013*r,3)
        if i%5 in (2,3):
            section((1.002,.002),(1.002,.024),5 if i==2 else 6,a,a+.26,10)
    if not garden:
        for i in range(7):
            a=TAU*i/7.
            g.line(polar(.11,.08,a), polar(.11,-.32-.21*cos(3*a),a), r*.035,1)
        return
    # Discrete plates under the central water vane and feathered radial sectors.
    section((.0,-.023),(.201,-.023),2)
    section((.201,-.023),(.225,.045),3)
    section((.148,-.04),(.148,-.019),9)
    section((.0,-.04),(.148,-.04),6)
    growth=.69 if z>15 else 1.
    height=.63 if z>15 else .31
    for i in range(11):
        a=TAU*i/11+phase
        if i in (5,7,8,9) or (z>15 and i in (3,4)):
            continue
        def rib(u,v):
            h=.073+height*v**1.57
            return polar(.057+.511*v*growth,-h+.062*np.sin(u*pi)*np.sin(v*pi),a+.49*u-.27+.237*v)
        g.surface(10,16,rib,13 if i<5 else 1)
        curve=lambda t:polar(.057+.511*t*growth,-.073-height*t**1.57,a-.27+.237*t)
        g.tube(curve,r*.0054,3,n=16,m=6)
        g.tube(lambda t:polar(.057+.511*growth,-.073-height,a+t*.49-.033),r*.0061,5 if i==2 else 2,n=8,m=6)
        g.line(polar(0,-height-.233,0),curve(1),.0019*r,3)
    g.line(polar(0,.008,0),polar(0,-height-.052,0),.014*r,3)
    g.line(polar(0,-height-.052,0),polar(0,-height-.233,0),.0074*r,2)
    g.line(polar(0,-height-.226,0),polar(0,-height-.255,0),.009*r,5)
    if garden:
        for a,scale in [(0.17,1.34),(.82,1.47),(1.58,1.76),(2.253,.82),(2.97,.62),(3.41,.74),(3.96,.77),(5.94,1.05)]:
            def tree(u,v):
                theta=a+(u-.5)*scale*.71
                return polar(.913-.022*np.sin(u*pi),-.221*scale*(1.-v),theta)
            g.surface(11,2,tree,8)
        # One overflow comes over the side, broken into several ribbons.
        for i,(a,w,h) in enumerate([(5.22,.187,2.71),(5.409,.063,2.47),(5.474,.019,1.88)]):
            def spill(u,v):
                return polar(1.002+.061*(1.-np.exp(-v*19.))+.006*np.cos(u*17.),
                             .007+h*v,a+w*u+.025*v)
            g.surface(9,19,spill,7)
            g.tube(lambda v:polar(1.002+.061*(1.-np.exp(-v*19.)),.007+h*v,a+.025*v),.0012*r,6,n=24,m=5)

def aqueduct(g, path, width, material, hanging=False):
    def point(t, x, y):
        center=np.array(path(t))
        v=np.array(path(t+.00001))-np.array(path(t-.00001))
        length=np.hypot(v[0],v[2])
        return center[0]+x*v[2]/length,center[1]+y,center[2]-x*v[0]/length

    def strip(a,b,m):
        g.surface(64,1,lambda u,v:point(u,width*(a[0]+(b[0]-a[0])*v),width*(a[1]+(b[1]-a[1])*v)),m)
    strip((-.5,0),(.5,0),material)
    strip((-.49,.252),(.49,.252),3)
    for sign in (-1,1):
        strip((sign*.5,0),(sign*.5,.053),2)
        strip((sign*.5,.053),(sign*.46,.23),3)
        strip((sign*.46,.23),(sign*.46,.29),1)
        g.tube(lambda t:point(t,width*sign*.33,width*.32),.071*width,1,n=48,m=7)
        if hanging:
            g.tube(lambda t:point(t,width*sign*.45,-.089*width),.011*width,6,n=48,m=6)
            for i in range(23):
                g.line(point(i/22,width*sign*.45,-.089*width),point(i/22,width*sign*.45,0),.012*width,2)
    if hanging:
        strip((-.238,.005),(.238,-.005),10)

def path(a,b,c,d):
    def curve(t):
        return tuple((1.-t)**3*w+3*(1.-t)**2*t*x+3*(1.-t)*t*t*y+t**3*z for w,x,y,z in zip(a,b,c,d))
    return curve

@lru_cache(maxsize=1)
def geometry():
    g=Loom()
    p=path((1.727,.799,-.963),(1.727,.799,4.69),(4.78,.799,3.51),(5.52,.799,6.326))
    aqueduct(g,p,.476,11)
    g.beam((1.84,.878,-.928),(1.84,.878,-.521),.227,.148,5,(0,1,0))
    # Reinforced landing, rising diagonals and collars under the deck.
    x,y,z=p(.49)
    g.beam((x,.868,z),(x,17.,z),.483,.545,4)
    g.beam((x,.936,z),(x,1.226,z),.659,.72,2)
    g.beam((x,.889,z),(x,1.669,z),.511,.578,2)
    g.beam((x,1.679,z),(x,1.838,z),.659,.72,2)
    for side in (-1,1):
        g.line((x+.097*side,1.74,z),np.array(p(.49+.164*side))+(0.,.093,0.),.065,2)
        g.line((x+.097*side,1.86,z),np.array(p(.49+.204*side))+(0.,.093,0.),.034,1)
    g.beam((5.449,.859,5.741),(5.47,.859,6.273),.59,.151,2,(0,1,0))
    station(g,5.52,.799,9.03,3.081,True,.42)
    station(g,13.72,-1.44,22.16,4.813,True,.92)
    station(g,3.96,2.59,20.02,4.105,False,.73)
    station(g,19.72,.47,39.15,7.213,False,-.63)
    aqueduct(g,path((6.45,.751,11.84),(6.64,.766,14.37),(9.12,-1.46,17.13),(10.65,-1.44,18.73)),.67,2,True)
    aqueduct(g,path((16.81,-1.44,25.39),(18.91,-1.44,29.),(13.3,.47,31.52),(16.38,.47,33.57)),1.,2)
    branch=path((5.52,2.14,9.03),(10.36,2.14,9.32),(16.77,1.54,10.19),(24.,.61,9.27))
    aqueduct(g,branch,1.12,1,True)
    for side in [-1,1]:
        g.line((5.73,3.62,9.03+side*.28),np.array(branch(.149))+(0.,.208,side*.371),.082,2)
    for t in [.098,.148,.199]:
        x,y,z=branch(t)
        g.beam((x,y+.21,z),(x,y+.41,z),.113,1.07,2)
    aqueduct(g,path((-16.,1.8,8.02),(-4.,1.8,11.01),(-3.11,2.59,15.061),(1.479,2.59,16.855)),.71,2)
    for i in range(3):
        wire=path((5.51+i*.153,1.73,8.96),(6.23+i*.19,4.72,8.43),(4.13+i*.04,5.88+i*.48,2.26),(1.38,1.23+i*.24,.58))
        g.tube(wire,.059 if i==0 else .033,3 if i==1 else 1,n=44)
        for b in [.23,.51,.72,.93]:
            g.line(wire(b),wire(b+.009),.078 if i==0 else .052,3)
        g.tube(path((3.9+i*.36,3.49,20.62),(3.2+i*.36,7.81,15.31),(12.53+i*.36,5.53,16.77),(13.4+i*.36,.52,22.2)),.148,1,n=36)
    g.beam((1.45,1.32,.57),(1.77,1.32,.57),.71,.5,9)
    for x,y,z,w in [(8.12,-.315,13.12,1.58),(8.98,-1.31,13.517,1.13),(13.,-.65,9.2,2.48),
                     (2.864,.07,16.24,1.27),(1.81,1.03,15.93,.81),(18.3,-.763,13.,3.13)]:
        g.beam((x,y,z),(x,21,z),w,w*.84,12)
        g.beam((x-w*.36,y-.54*w,z),(x-w*.36,13,z),w*.28,w*.94,1)
        g.beam((x+w*.08,y,z-.441*w),(x+w*.08,7.2,z-.441*w),w*.401,w*.113,9)
        g.beam((x,y-.024,z),(x,y+.093,z),w*1.041,w*.99,2)
        g.line((x+w*.36,y,z),(x+w*.36,y-.921*w,z),.011*w,6)
    return np.vstack(g.data).astype('f4')
