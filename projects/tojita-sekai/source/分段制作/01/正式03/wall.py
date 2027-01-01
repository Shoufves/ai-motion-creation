"""The sky printer, in facade units. Screen right is +X, the viewer is on -Y."""
from rail import Mesh,rot,ease,N,W,B,I,D,S,R,P,T,H,G
from math import pi,sin,cos
import numpy as np
PANELS=16
STEP=2*pi/PANELS
WIDTH=84.
DEPTH=WIDTH*.5/np.tan(STEP*.5)
HEIGHT=64.
def panel(m,i):
    mat=rot(-i*STEP)
    pivot=np.array([WIDTH/2,-DEPTH,0])
    m.v=(np.asarray(m.v)-pivot)@mat.T+pivot
    return m
def wheel(m,c,x,y,z,r,inside,d,n=48):
    for i in range(n):
        a=i*2*pi/n;b=(i+1)*2*pi/n
        def p(u,v,h):return (x+v*cos(u),y+h,z+v*sin(u))
        m.face(c,p(a,r,0),p(b,r,0),p(b,inside,0),p(a,inside,0))
        m.face(H,p(a,r,0),p(b,r,0),p(b,r,d),p(a,r,d))
def building():
    for i in range(-5,6):
        m=Mesh('Fresco %d'%i)
        m.face(T,(0,0,-4),(84,0,-4),(84,0,64),(0,0,64))
        yield panel(m,i)
        m=Mesh('Spine %d'%i)
        for x in (28,56):
            m.box(I,x,-.05,30,.14,.14,68)
            m.box(H,x+.13,-.045,30,.079,.081,68)
        for z in [13,30,47]:
            m.box(I,42,-.07,z,84,.095,.073)
        # Service plinth behind the city. The lift docks below the visible sky.
        m.box(I,42,-.25,-11.75,84,2.,16.)
        for z in [-3.65,-6.04,-9.53]:
            m.box(S,42,-1.47,z,84,2.65,1.47)
            m.box(W,42,-2.87,z+.48,84,.26,.36)
        for x in np.arange(3.5,84,7):
            m.box(P,x,-1.81,-10.85,2.45,2.78,14.04)
            m.box(D,x,-3.23,-6.85,1.32,.17,2.66)
            m.box(I,x,-3.35,-6.92,.72,.08,2.32)
        m.box(H,42,-.61,63.32,84,1.30,1.19)
        m.box(N,42,-1.17,65.8,84,2.6,3.1)
        for j in range(24):
            m.box(W,1.8+j*3.5,-2.5,65.62,2.62,.16,.68)
        m.box(W,42,-2.44,67.38,84,.32,.41)
        # The service deck carries small inspection cabins against the immense shutter.
        for x in (14,16,65):
            m.box(I,x,-2.81,64.58,1.74,1.32,.96)
            m.box(W,x,-3.47,64.61,1.29,.12,.69)
            m.box(B,x-.19,-3.56,64.58,.71,.12,.38)
        for x in (0,28,56):
            m.bar(D,(x,-3.5,61.17),(x,-6.81,70.44),1.58)
            m.bar(W,(x,-4.34,61.17),(x,-7.65,70.44),.92)
            m.bar(H,(x,-7.12,70.5),(x,-2.3,72.55),1.3)
        m.box(W,42,-1.1,63.29,84,.72,.42)
        m.box(N,0,-1.1,31,2.81,2.32,70)
        for k in [-1,1]:
            m.box(P,k*1.16,-1.48,31,1.06,2.83,70)
            m.box(I,k*.81,-2.88,31,.23,.14,70)
        m.box(B,0,-2,31,.58,.74,70)
        for z in np.arange(0,66,8.5):
            m.box(D,0,-1.59,z,3.7,3.2,1.12)
            m.box(W,0,-3.25,z,3.38,.29,.67)
            m.box(B,0,-3.46,z,.82,.19,.66)
        # Annular ribs and a concave canopy close the volume above the mural.
        for j in range(10):
            def crown(t,x):
                y=-42*(1.-cos(t*pi/20))
                return (42+(x-42)*(1+y/DEPTH),y,64+42*sin(t*pi/20))
            m.face((P if j in [0,1,7] else I) if i%2==0 else (W if j in [0,1,7] else S),crown(j,0),crown(j,84),crown(j+1,84),crown(j+1,0))
            for x in (0,28,56):
                m.bar(W if x else D,np.array(crown(j,x))-[0,.6,.6],np.array(crown(j+1,x))-[0,.6,.6],3.17 if not x else 1.2)
            if not j%3:m.bar(H,np.array(crown(j,0))-[0,.55,.6],np.array(crown(j,84))-[0,.55,.6],.88)
        m.face(S,crown(10,0),crown(10,84),(42,-DEPTH,106),(42,-DEPTH,106))
        yield panel(m,i)
def machine():
    m=Mesh("Lift")
    m.box(N,0,-3.62,0,3.5,2.01,9.2)
    m.box(P,0,-4.71,0,4.36,1.41,6.91)
    for k in [-1,1]:
        m.box(W,k*2.11,-2.19,0,.89,3.97,7.15)
        for z in [-3.04,0,3.04]:
            wheel(m,H,k*1.9,-5.56,z,.63,.01,.5,20)
            wheel(m,P,k*1.9,-5.59,z,.34,.01,.05,20)
    for z in [-4,4]:
        m.box(S,0,-4.53,z,3.7,.89,.86)
        m.box(D,0,-4.95,z,2.86,.24,.61)
        for x in [-.74,0,.74]:m.box(T,x,-5.11,z,.32,.1,.42)
    for c,y,r,b in [(H,-5.62,3.21,0),(W,-5.8,3.06,2.29),(B,-5.92,2.34,0),(N,-6.,1.96,0),(T,-6.06,1.28,0),(W,-6.12,.87,0)]:
        wheel(m,c,0,y,0,r,b,.66)
    m.box(N,14.3,-1.54,.0,27.7,1.8,2.55)
    m.box(W,14.3,-2.35,.28,27.7,.88,1.13)
    m.box(B,14.3,-2.81,.38,27.7,.21,.23)
    m.box(T,14.3,-2.58,-1.04,27.7,.29,.23)
    m.box(W,14.3,-2.61,-1.24,27.7,.27,.17)
    m.bar(H,(0,-3.82,3.53),(21,-2.41,1.03),.22)
    m.bar(I,(0,-3.83,3.77),(21,-2.42,1.21),.13)
    for x in np.arange(4,21,3):
        m.bar(S,(x,-2.56,1.0),(x-1,-3.9+.066*x,3.62-.121*(x-1)),.14)
    for x in (6,17.6,27.7):
        m.box(D,x,-1.57,0,1.28,2.83,3.3)
        m.box(I,x,-3.04,0,1.02,.28,2.62)
        wheel(m,B,x,-3.31,0,.47,.19,.19,18)
    m.box(D,-4.34,-6.3,.03,5.4,1.43,.65)
    m.bar(H,(-6,-6.36,.12),(-1.4,-4.04,3.74),.24)
    m.box(I,-6.3,-6.61,.1,1.23,2.33,3.93)
    m.box(P,-6.34,-7.84,.1,.94,.21,2.91)
    m.box(B,-6.34,-7.96,.34,1.13,.25,.45)
    yield m
    m=Mesh("Indexer")
    for j in range(12):
        a=j*pi/6
        m.bar(N,(cos(a)*2.48,-5.92,sin(a)*2.48),(cos(a)*2.95,-5.92,sin(a)*2.95),.24 if j==0 else .085)
    yield m
def carriage(f):
    return 65.-69*ease(517,665,f)
def pose(f,name):
    if name not in ['Lift','Indexer']:return np.zeros(3),np.eye(3)
    t=-.051*carriage(f) if name=='Indexer' else 0.
    return np.array([0.,0.,carriage(f)]),np.array([[cos(t),0,-sin(t)],[0,1,0],[sin(t),0,cos(t)]])
def camera(f):
    k=ease(535,650,f);l=ease(554,672,f);glide=ease(612,745,f)
    eye=np.array([-6.6+18*l+13*glide,-31.-118*k-9*glide,51-47*k-2.7*glide])
    a=.01+.12*ease(519,579,f)-.224*l
    pitch=.012+.182*k-.035*glide
    right=np.array([cos(a),-sin(a),0])
    fw=np.array([cos(pitch)*sin(a),cos(pitch)*cos(a),sin(pitch)])
    if f>=667:
        slide=ease(667,751,f)
        eye=np.array([-48.+1.6*slide,-128.-4*slide,1.5])
        pitch=.279-.048*slide
        right=np.array([1.,0.,0.])
        fw=np.array([0.,cos(pitch),sin(pitch)])
        return eye,np.array([right,np.cross(right,fw),fw]),1.36-.074*slide
    return eye,np.array([right,np.cross(right,fw),fw]),.92-.290*k+.088*glide
