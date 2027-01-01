"""04 high register: surface tension changes from diffraction to resonating steel."""
from press import *
from silvers import sight,rush

def banner(s,f,loc,point,lens,tilt,offset,keel,flare,flip=0,phase=0,mode=0):
    s.start('ecfdff')
    v=sight(loc,point,lens,tilt)
    u=dict(optic=v,place=(*loc,0.),aim=(*offset,0.,0.),action=(0.,flare,keel,flip),phase=phase,slab=0)
    tex=dict(bay='BayRaw',foil='@Foil',litho='morning',city='Chasm')
    s.custom('shale',uniforms=u,**tex)
    s.sheet(True)
    t=(f-4912)*.118
    for side in (-1,1):
        for i in range(6):
            a=i+int(side<0)
            if i==0:k=0
            elif i==1:k=1
            elif i==5:k=3
            else:k=2
            base=(.2 if i in (0,1,5) else a)
            mult=[1.,1.,.87,1.19,1.11,1.05][i]*(1.+.14*side)
            u['form']=(base,float(side),mult,[2.36,2.36,1.14,3.4,4.21,2.71][i])
            u['slab']=k
            u['tune']=(t,mode,t*.66+.44*side,.0)
            s.custom('plume',[160,160,140,5][k],[82,53,18,328][k],u,strips=k==3,**tex)
    u['slab']=4
    s.custom('plume',96,64,u,**tex)
    s.sheet()
    return u

def shot(s,f):
    t=cut(f,4912,4960)
    a=out(f,4911.7,4917,3);b=out(f,4920.4,4925);d=out(f,4929.33,4934,3)
    e=out(f,4938,4941);g=out(f,4947,4951)
    h=roll(f,4954,4960,2)
    k=-t*47.-1.8*e-2.3*g
    cam=(k+1.-4.55*a+7*b+1.3*d+5*e-2*g,1.7+.44*a+.93*b+2.14*d-4.42*e+3.86*g-1.11*h,
        -1.53-4.6*a+3.24*b-6.18*d+4.61*e+2.67*g+2.8*h)
    phase=1 if 4930<=f<4938 else 3 if 4947<=f<4951 else 0
    banner(s,f,cam,(k+3.+t*1.2+2.*g,1.63+1.5*g,0.),1.47,32-43*a+22*b-11*d-28*e+56*g,(.21,-.04+.1*b),k,
           .31+.51*a-.32*b+.38*d+.31*e,phase=phase)
    if f in (4912,4922,4930,4939,4948):rush(s,.027,pan=(.166,.05))

def harp(s,f):
    r=cut(f,4960,5053)
    a=out(f,4959.85,4963.6,3)
    b=out(f,4964.45,4970,3)
    c=out(f,4973.5,4978.5,3)
    d=out(f,4981.89,4986.,3)
    strikes=(4985.25,4988.5,4991.48,4994.44,4998.84)
    j=sum(out(f,k-.18,k+2.8,3) for k in strikes)
    e=out(f,4998.75,5002,3)
    g=out(f,5007.66,5012,3)
    h=out(f,5016.85,5020,2)
    i=out(f,5021.15,5026,3)
    m=out(f,5030,5035,3)
    n=out(f,5034.52,5038.5)
    p=out(f,5041.18,5045.5)
    x=out(f,5045.25,5052,2)
    pitch=-16+24*a-13*b+14*c+23*d-4*j+37*e-55*g-42*h+31*i+17*n
    skew=-61+68*a+27*b-42*c+10*d+9*j+14*e-54*g+18*h+46*i-49*m-6*p
    angle=37-44*a+21*b-29*c+4*d+2.6*j+23*e-51*g-16*h+23*i+49*m-23*n-35*p+22*x
    loc=.48-.19*a+.21*b-.07*c-.04*j+.36*e-.57*g+.61*h-.86*i+.45*m-.35*n+.29*p-.53*x
    y=-.02-.06*b+.3*c-.14*d+.17*e-.41*g+.34*h-.17*m+.23*n+.17*x
    size=1.33-.49*a+.18*b-.14*c+.04*j+.28*g+.22*h-.47*i+.22*m+.31*n+.51*p+.83*x
    z=1.18-1.31*a+.39*c-.54*d+.081*j+.31*g+.19*h+.31*i+.25*m+.28*p+.4*x
    lift=.29+.16*a+.47*b+.14*c-.11*d+.04*j-.54*e+.38*g+.37*h-.24*i
    phase=0 if f<4982 else 1 if f<4999 else 2 if f<5017 else 0 if f<5030 else 1
    s.start('efffff')
    s.bg('ether','ultra' if not phase else 'sol' if phase==2 else 'chalk',angle=-7+angle*.54,size=1.12,x=.14*r,y=.27-.23*g)
    if phase==1:s.bg('bank','061550 0642cf 219eff caffee',angle=angle*.23,size=1.1,x=.18-.32*j/5)
    s.sheet(True)
    for side in (0,1):
        for k,(row,width) in enumerate(zip([.0,.14,.246,.412,.54,.67,.91,.988,-.072,-.106,-.174,1.102,1.21],
                [.38,.061,.19,.47,.26,.092,.34,.063,.029,.011,.012,.024,.009])):
            if side==1 and k>3:break
            lag=out(f,4982.+k*2.82,4985.+k*2.82)
            len0=[1.,.94,.87,.59,.73,.52,.91,.8,.68,.31,.42,.34,.54][k]
            spring=.62+.32*sin(.57*f+row*1.46)
            pulse=.45*b+.21*c+.55*d-.71*e+.5*g+.76*h-.57*i+.21*m
            pressure=lag*(1.-e)+g*.47+h*.49-i*.5+n*.48+x*.31
            s.custom('bowstring',320,6,dict(lean=(loc,size,angle,width),
                   arc=(row,k,lag+.31*sin(k*2.1),len0),pitch=(pitch,1.14*r+.6*b-.84*d,f*.12,skew),
                   drive=(lift,pulse,spring,pressure),action=(z,0.,0.,y),slab=side,phase=phase),
                   litho='morning',city='Depth',foil='@Foil')
    s.sheet()
    if f>=5030:
        t=cut(f,5030,5053)
        cx=2.7-2.84*m-.42*n-.56*p-.54*t-.77*x
        cy=.54-.47*m+.06*n+.12*p-.27*x
        w=.29+.15*t+.29*n+.87*p+3.01*x+2.61*roll(t,.88,1.)
        angle=21.-15*m+6*n-16*p+31*x
        s.pull()
        s.custom('needle',uniforms=dict(impulse=(cx,cy,angle,w)),underneath='proof',foil='@Foil',litho='vapor')
        line=T(cx,cy)@Z(angle)@S(w)@T(-.07,.012)@Z(-7)
        s.draw('broadside',line@S(.58,.237),'051643')
        s.draw('broadside',line@T(.023,.002)@S(.565,.194),'white',mode=50,prop=(.16,))
        s.draw('clasp',line@T(.023,.002)@S(.565,.194),'pollen')
    if f in [4960,4965,4999,5008,5018,5035,5046,5052]:rush(s,.016,pan=(.212,-.074))

def story(s,f):
    if f<4912:
        from prism04 import split
        split(s,f)
    elif f<4960:shot(s,f)
    elif f<5053:harp(s,f)
    else:
        from aeolian04 import high
        high(s,f)
if __name__=='__main__':run(story)
