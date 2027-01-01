"""The standing waves pick up the timbre of the high synth."""
from press import *
from silvers import sight,rush

# x, z, height, yaw, depth, handedness
HALL=[
    (2.,-6.4,17.,37,1.,-1.),(-3.,9.2,28.,-19,1.8,1.),
    (-7.,-32.,31.,81,.66,-1.),(-17.,-4.1,14.,-15,.55,-1.),
    (-25.,13.,6.,-42,2.45,1.),(-27.,38.,51.,42,1.,1.),
    (-37.,-11.7,31.,-21,.95,-1.),(-41.,-15.,24.,-9,.46,-1.),
    (-39.8,-29.,28.,26,1.,-1.),(-48.,7.2,8.1,29,1.19,1.),
    (-61.,30.,39.,151,1.63,-1.),(-63.,-6.5,18.,-14,1.,-1.),
    (-80.,-16.,41.,66,1.36,-1.),(-94.,36.,24.,-26,1.47,1.),
    (-99.,-35.,16.,48,.97,1.),(-117.,28.2,36.,9,.7,-1.)
]
def organ(s,f,view,offset,cam,stage,tip,locations=HALL):
    tex=dict(litho='vapor',bay='BayRaw',city='Depth',foil='@Foil')
    s.start('dcffff')
    u=dict(optic=view,aim=(*offset,0.,0.),place=(*cam,0.),phase=stage,slab=0,
           action=(0.,.61,tip,0.))
    s.custom('shale',uniforms=u,**tex)
    s.sheet(True)
    if f<5105:
        s.custom('plume',72,42,dict(u,slab=4,tune=(.11*f,.0,.0,.0),form=(0.,1.,1.,1.)),**tex)
    for x,z,h,yaw,w,bank in locations:
        d=np.linalg.norm(np.subtract((x,0,z),cam))
        if d>123 or cam[0]<x-14.-h*.58:continue
        near=d<60
        strike=out(x-tip,-.15,6.7,2.5)
        u['block']=(x,z,h,bank)
        for mirror in (-1.,1.):
            if mirror<0. and d>62:continue
            u['wind']=(yaw,w,mirror,strike)
            for i,(mx,ny,n) in enumerate([(66,14,12),(22,1,40),(30,22,5),(12,48,0),(36,4,6)]):
                if i==1 and not near:continue
                if i==2 and x in (-25.,-41.,-48.,-94.,-99.):continue
                if i==4 and (not strike or mirror<0.):continue
                if not near:mx=max(5,mx//3);ny=max(1,ny//2)
                u['slab']=i
                s.custom('loom',mx,ny*2*n if n else ny,u,strips=(ny,) if n else False,**tex)
    s.sheet()

def high(s,f):
    if f>=5123:
        answer(s,f)
        return
    a=out(f,5052.65,5059,3)
    b=out(f,5069.8,5074,2.5)
    c=out(f,5078.58,5084,3)
    d=out(f,5087.44,5091,2)
    e=out(f,5091.56,5096,3)
    g=out(f,5100.5,5104,3)
    h=out(f,5104.6,5109,3)
    j=roll(f,5115,5123,2)
    t=f-5053
    x=6.-.81*t-3.31*a-1.56*b-4.4*c-1.67*d-3.71*g-6.7*j
    y=.57+2.41*a-.21*b+.47*c-2.77*d+1.41*e-.81*g+4.36*h+5.43*j
    z=-.61+1.55*sin(.135*t)-1.53*b+1.13*c+1.*g
    loc=(x,y,z)
    tilt=16-28*a+32*b-48*c+17*d+12*e+24*g-54*h-37*j-1.23*max(0,t-55)
    look=(1.54-.34*a+.12*b+.25*c-.54*d+.25*e,-96+12*a-21*b+33*c-22*d+6*e-18*g-44*h-19*j,
          .41+14*a-22*b+18*c-8*d+16*e-4*g+17*h-34*j,tilt)
    phase=0 if f<5070 else 1 if f<5079 else 0 if f<5101 else 2 if f<5105 else 0
    organ(s,f,look,(.02,-.03+.17*a),loc,phase,x-7.21-.125*t-6.*soft(f,5076,5094))
    if f in (5053,5054,5071,5080,5089,5093,5101,5106,5122):rush(s,-.214,pan=(.06,.13))

def answer(s,f):
    r=cut(f,5123,5193)
    a=out(f,5122.57,5127,3)
    b=out(f,5129.38,5133,2)
    c=out(f,5135.45,5139,3)
    d=out(f,5139.95,5144,3)
    e=out(f,5148.75,5152,3)
    g=out(f,5152.9,5157,2.5)
    h=out(f,5164.5,5168,3)
    j=out(f,5170.3,5174,3)
    v=out(f,5175.19,5178,2)
    w=out(f,5177.65,5184,3)
    anchor=(0.,0.,32.,-9.,1.17,1.)
    base=(anchor,)
    loc=(4.+12.*a-4.*b-14*c+8*d+6*e-6*g,.16+7*a+2*b+7*c-9*d+5*g+4*h,
         -4.-28.*a+2*b+9*c+9*d-5*e+3*g)
    target=(10.+1.6*b-4*c+7*d+.115*(f-5123),15.-1.64*a+2*b-3*c+6*d+1*e,1.-1.75*c)
    tilt=-43+21*a+13*b+28*c-16*d-39*e+21*g+.36*(f-5123)
    stage=2 if f<5136 else 1 if f<5149 else 0
    if f<5153:
        organ(s,f,sight(loc,target,1.63+.32*b-.11*c+.13*d,tilt),(-.31+.14*a+.13*c,.08-.24*c),loc,
              stage,2.4-3.6*a-2.1*b-6.83*c-4.*d,base)
    else:
        s.start('0a238b')
        s.bg('Azure','ultra',size=1.24,x=-.67+.9*cut(f,5153,5193),angle=-27+41*j)
    if f>=5140:
        rip(s,f)
    if f in (5123,5130,5136,5141,5150,5154):rush(s,.013,pan=(.11,-.23))

def rip(s,f):
    t=cut(f,5140,5193)
    a=out(f,5139.96,5144.2,2)
    b=out(f,5148.57,5152,3)
    c=out(f,5152.84,5157,3)
    d=out(f,5160.,5164,2)
    e=out(f,5164.53,5169,3)
    g=out(f,5170.35,5173,2)
    h=out(f,5175.12,5178,2)
    i=out(f,5177.66,5181,2)
    j=out(f,5187.74,5190,2)
    k=out(f,5190.35,5193,2)
    x=2.64-2.64*a-.86*b-.47*c+.31*d+.81*e-.61*g-.78*h+.38*i-.61*j-1.44*k-.42*t
    y=-.88+.94*a+.24*b-.72*c-.29*d+.82*e+.21*g-.61*h+.73*i-.61*j+.41*k
    angle=-16+2*a+28*b-21*c+19*d+28*e-61*g+13*h+23*i-11*j
    size=.41+.03*a+.71*b-.29*c+.44*d+.49*e-.17*g-.72*h+.24*i+1.6*j+1.7*k
    amplitude=.021+.11*a+.072*b+.37*c+.31*d+.42*e-.53*g+.48*h-.34*i+.11*j
    turn=1.+24.*b-19*c+11*e-58*g+31*h+39*i
    strum=1.4*t+.4*c+.31*g-.43*h
    for side in (-1.,1.):
        for slab in range(3 if f>=5155 else 2 if f>=5153 else 1):
            s.custom('surge',[195,88,9][slab],[39,112,308][slab],
                dict(sweep=(x,y,angle,size),stretch=(turn,amplitude,0.,strum),
                      kick=(side,.0,side+7.,0.),slab=slab,phase=0 if f<5165 else 1 if f<5178 else 2),
                strips=slab!=0,litho='morning',city='plinth',foil='@Foil')
    if f in (5165,5171,5176,5188,5191):rush(s,.0,pan=(.26,.08))

if __name__=='__main__':run(high)
