"""Pressure in section. Only the viewpoint passes under water."""
from press import *
from silvers import sight,rush
from imprint import blade

def bed(s,f,loc,lens,aim,phase,lead=0,waterline=0,strike=0):
    s.start('060f45')
    u=dict(place=(*loc,4631.),optic=lens,aim=(*aim,0.,0.),action=(lead,waterline,strike,0.),phase=phase,slab=0)
    s.custom('shelf',uniforms=u,foil='@Foil',city='Chasm',bay='BayRaw',litho='citadel',mist='morning',art='Valley')
    s.sheet(True)
    return u

def register(s,u,base,angles,cutaway=True):
    for slab in ([0,1,2,3,4] if cutaway else [0,1,3]):
        nx,ny=[(292,77),(108,66),(132,37),(316,13),(316,13)][slab]
        s.custom('shell',nx,ny,dict(u,slab=min(slab,3),axle=base,drift=(*angles,-1. if slab==4 else 1.)),
                 strips='columns' if slab in (1,2) else False,
                 foil='@Foil',city='district',litho='Bay',art='Chasm')

def section(s,f):
    t=cut(f,4631,4657)
    a=out(f,4630.72,4639,2)
    b=out(f,4639,4644)
    c=out(f,4648,4652,3)
    x=1.06-1.39*a-.71*b-.38*t
    y=.23-.16*a+.08*b+.39*c
    tilt=13-12*a-14*b+29*c
    u=bed(s,f,(0.,-2.,-12.),(1.49,0.,0.,tilt),(0.,0.),int(f>=4648),x,y,.32*t)
    u['action']=(x,y,.21*t,1.)
    register(s,u,(4.71-1.84*a+.46*t,-6.49+1.61*a+1.13*b,1.,.88),(53.+13*c,-21.+18*b,31.*t))
    s.sheet()
    m=Z(tilt)@T(x,y+.067-.052*x+.053*sin(2.56*x+(f-4631)*.066))@Z(-3.)
    s.draw('brine',m@S(1.5,.028+.016*b)@T(1,0),'97c6ff 36d0d4 f3ffed ffffff')
    s.draw('broadside',m@T(.0,-.008)@S(.118,.046),'061145')
    s.draw('broadside',m@S(.112,.039),'f5ffff')
    s.draw('clasp',m@S(.10,.033),'pollen')
    if f in [4631,4632]:rush(s,.064,pan=(-.28,.0))

def fault(s,f):
    t=cut(f,4657,4701)
    a=out(f,4656.65,4662)
    b=out(f,4668,4673)
    c=out(f,4679.1,4685)
    e=out(f,4692.1,4697)
    g=out(f,4682.85,4688,2)
    x=-4.+4.*a+2*t
    z=-12.+6.*a+2.*t
    loc=(x,-1.-t,z)
    u=bed(s,f,loc,sight(loc,(1.2,.7,.45),1.38,-14+34*a-47*b+43*c+33*e),(-.18,.12),2 if f<4679 else 3,-4.,.0,.22*a+.29*b+.19*c+.24*e+.19*t)
    if f>=4683:
        u['action']=(-4.,.0,.27*g+.52*e,1.)
    register(s,u,(1.2,0.,.45-.57*roll(f,4696,4701,2),1.),(47.+23*t,24.-16*t,38.-46*t))
    if 4663<=f<4675:
        j=cut(f,4663,4674)
        m=-3.4+6.8*j**1.16
        blade(s,(m-.4,1.8,1.26),(.86,-3.85,.32),
              (.33,.24,-.51,.81),(27.-42*j,26.,12.),'porcelain','Bay',1,j,1)
    s.sheet()
    if f in (4657,4658,4679,4683,4699,4700):
        rush(s,-.29,pan=(.12,.03))

def paper(s,f,interval):
    t=cut(f,4727,4772)
    j=out(f,4727,4732)
    h=out(f,4735.6,4740.1)
    b=sum(out(f,k-.18,k+2.1,2) for k in [4741,4747.2,4753.9,4760.3,4766.9])
    angle=-31+12*j+6*h+4.6*b-18.*out(f,4747,4750)+39.*out(f,4759.8,4763)
    size=1.5-.52*j+.18*h+.054*b+.76*roll(f,4764,4772,3)+1.1*sin(b*1.57)**2
    s.custom('score',uniforms=dict(cut=(-.56+.09*b,-.72+t*1.84,3.*t,.23*h+.10*b),move=(.48-j*.76+.09*b,-.18+.086*j,angle,size),
                                   folio=(interval,0.,0.,0.)),
                         spire='citadel',frieze='pipes',print='Chasm',plate='district',mist='morning',foil='@Foil')

def pipe(s,f):
    t=cut(f,4701,4728)
    a=out(f,4700.6,4706,2)
    b=out(f,4713.8,4719)
    z=-5.+15.8*t+8.*a+4.*b
    k=(z+2.9-1.6*(1.-a))
    u=bed(s,f,(-.34+.91*sin(8.*t),-.57-.23*t,z),(1.83-.34*a,2.+9*sin(6.*t),11.-8.*t,-33.+36.*a-15.*b+48*t**3),(.1,-.13),2,-3.,0.,k)
    if f>=4727:
        s.sheet()
        paper(s,f,0. if f<4741 else (1. if f<4760 else 2.))
        s.sheet(True)
        t2=cut(f,4727,4748)
        u.update(phase=4,place=(.22,-.64,z+t2*6.66,4631.),action=(0.,0.,k+t2*16.,0.))
    if f<4748:
        for m,az in enumerate([1.,5.,8.2,9.8,13.,17.1,21.2,23.,24.2,27.2,29.4,31.,31.8,32.7]):
            if az+3.<z:continue
            u['hinge']=(m,az,(-1.)**m,[.88,1.42,2.,1.43][m%4])
            s.custom('tunnel',20,120,u,foil='@Foil',litho='Bay',art='Depth')
    s.sheet()
    if f<4735:
        p=out(f,4700.88,4709,2)
        q=out(f,4711.45,4717,3)
        h=out(f,4723,4729,2)
        y=-.34+.42*p+.21*sin(2*pi*t)
        w=3.65-2.8*p+2.39*q-1.7*h
        m=Z(-16+24*a+12*t)@T(1.48-2.27*p+.28*t-.84*q-1.2*h,y)
        s.draw('brine',m@T(.09,0)@S(2.35,w*.109)@T(1,0),'0e246f 3086ef 71ffee ffffff')
        s.draw('broadside',m@T(.045,-.034)@S(.34*w,.078*w)@T(1.,0),'062375')
        s.draw('broadside',m@S(.34*w,.078*w)@T(1.,0),'fcffff')
        s.draw('clasp',m@S(.34*w,.078*w)@T(1.,0),'pollen')
    else:
        u=cut(f,4735,4772)
        for i,(a,b) in enumerate([(4739,4747),(4746,4753),(4753,4761),(4759,4767),(4765,4773)]):
            v=cut(f,a,b)
            if v<=0. or v>=1.:continue
            d=(-1)**i
            blade(s,(-4.+4.*v**2,d*(-.34+1.44*v),1.2),(3.1,-1.61*d,1.3),
              (.43,.87*d,-.74,.56),(-32.+80*v,-74.*v,25-7*i),['pole','sea','pollen','cedar','porcelain'][i],
              ['morning','Chasm','Bay','vapor','Depth'][i],i%3,v,i)
    if f in [4703,4715,4728]:rush(s,-.24,pan=(-.18,-.03))

def vault(s,f):
    t=cut(f,4772,4912)
    loc=(-3.-1.*t,-4.+.71*t,-5.+1.47*t)
    u=bed(s,f,loc,(1.63,15.,30.,-24+56*t),(-.12,.12),2,-3,.12,.6)
    register(s,u,(3.1,-.6,4.,1.),(68.+19*t,9.,-17.))
    s.sheet()

def story(s,f):
    if f<4631:
        from silvers import archipelago
        archipelago(s,f)
    elif f<4657:section(s,f)
    elif f<4701:fault(s,f)
    elif f<4772:pipe(s,f)
    else:vault(s,f)
if __name__=='__main__':run(story)
