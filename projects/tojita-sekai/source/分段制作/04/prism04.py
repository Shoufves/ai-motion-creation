"""Refracted view inside the splitting surface, F4772 onwards."""
from press import *
from silvers import rush

def quartz(s,origin,span,angle,kind=0):
    s.custom('facet',7,9,dict(gem=origin,edge=span,turns=angle,phase=kind),
             art='proof',bay='BayRaw',foil='@Foil',city='Chasm')

def split(s,f):
    # From under the pressure front: the blue outside world becomes the negative space.
    t=cut(f,4772,4912)
    speed=7.6*t+.7*soft(f,4787.,4793.)+.97*soft(f,4819,4823)+.48*soft(f,4831.,4835.)
    a=out(f,4771.9,4776)
    b=out(f,4788.8,4793)
    c=out(f,4797.67,4802)
    d=out(f,4819.5,4823)
    h=out(f,4832.6,4837)
    echo=sum(out(f,k-.16,k+2.63,3) for k in (4803.7,4807.1,4809.9,4813.1,4816.1))
    lead=2.2-1.36*a-1.84*cut(f,4776,4788.)-.28*b-.77*c-.049*echo
    tilt=-32+14*a+7*b+29*c+3.6*echo-75*d-16*h
    width=.356+.196*b+.1*c+.073*echo
    x=-.18*b+.44*c-.47*d
    y=-.15+.46*a-.22*b-.16*c+.28*d
    zoom=1.09-.25*a+.11*b-.31*c-.037*echo+.41*d+.17*h
    phase=0 if f<4789 else 1 if f<4798 else 0 if f<4820 else 2 if f<4824 else 1
    if f>=4838:
        skylight(s,f)
        return
    s.start('001349')
    s.custom('keel',uniforms=dict(glass=(x,y,tilt,zoom),swell=(lead,width,.0,speed),
                                 cut=(phase,.86*d*(1.-soft(f,4837,4843)),0.,0.)),
             foil='@Foil',sky='BayRaw',residue='gallery',coral='citadel')
    if f in [4772,4773,4789,4790,4820,4821]:rush(s,.11,pan=(-.25,.04))
    if f<4798:return
    s.pull()
    s.sheet(True)
    for i,start in enumerate((4798,4804,4807,4810,4813,4816,4820,4824,4829,4833,4838)):
        j=cut(f,start,start+11-i%3)
        if j<=.0 or j>=1.:continue
        ang=19.+13.*i
        side=(-1)**i
        pos=(-2.85+j*6.1,side*(1.05-j*.57),1.1+1.9*j,.06+.12*sin(2.47*i))
        quartz(s,pos,(2.78,.39,.21,.13),(188*j+7*i,42.-92*j,ang,1.-(i%2)*.73))
    s.sheet()

def skylight(s,f):
    u=cut(f,4838,4912)
    a=out(f,4837.7,4844)
    b=out(f,4854.3,4859)
    c=out(f,4867.5,4873)
    d=out(f,4876,4880.73)
    e=out(f,4890,4896)
    g=roll(f,4901,4912,2)
    time=.27*u+.17*a+.15*b+.1*c+.13*d+.07*e+.41*g
    open0=soft(f,4845,4855)
    up=.64*out(f,4853.88,4858,2)+.36*cut(f,4854,4868)
    cut0=out(f,4867.6,4872)
    toss=sum(out(f,k-.22,k+3.7) for k in (4876.4,4881.1,4890.3,4903.1))
    xc=.64-.41*a+.22*open0-.44*up-.41*c+.26*d-.36*e
    yc=.44-.49*a+.13*b-.13*up-.13*c+.21*d
    size=.46+.72*a+.17*open0+.21*up+.44*c+.26*d+1.37*e+1.87*g
    tilt=-26+18*a-12*b+9*up+54*c-21*d+17*e
    s.start('031139')
    s.custom('dioptre',uniforms=dict(eye=(xc,yc,size,tilt),flash=(cut0+.26*toss,int(4868<=f<4876),0.,0.)),
             cloud='morning',shore='citadel',metal='Chasm',foil='@Foil')
    m=T(xc,yc)@Z(tilt)@S(size)@T(-.536-.067*up,0.)@Z(-3)
    s.draw('broadside',m@S(.224,.094),'04164d')
    s.draw('broadside',m@T(.012,.004)@S(.212,.087),'white',mode=50,prop=(.21,))
    s.draw('clasp',m@T(.012,.004)@S(.212,.087),'pollen')
    s.pull()
    s.sheet(True)
    for i in range(13 if f<4868 else 0):
        t=(i-6)*.165
        sg=(-1)**i
        drift=.16+.041*i
        w=1.+.61*sin(i*4.7)
        v=(.16+.53*u)*sin(i*1.234+time)+.117*(i-7)
        sweep=cut(f,4838+3.6*i,4859+3.71*i)
        z=-2.+.19*i+.79*c+1.72*g+.36*sin(3.*i+19.*time)
        x=-3.32-1.43*t+3.4*time+1.63*cos(i*3.77)+1.93*sweep
        y=v*1.2+.26*sg+sg*open0*(1.82+.22*i+.63*up)
        theta=14+41*sin(i*2.36)+151*sg*(time-.28)
        quartz(s,(x,y,z,.11*sg*w),(3.12*w,.29*w,.45*w,.35),(7*i+312*time*sg,-18+32*cos(i*3.6+time),theta,.47+.46*sg),
               1 if 4868<=f<4872 else 0)
    for i,start in enumerate([4837.8,4845.8,4867.9,4876.3,4880.8,4889.7,4902.6]):
        k=cut(f,start,start+(9 if i<2 else 13))
        if k<=0 or k>=1:continue
        h=(-1)**i
        pos=(-2.25+4.69*k,(k-.25)*.63*h,1.4+1.61*k,.22*h)
        quartz(s,pos,(4.6,.61,.51,.46),(26*i+173*k,47-86*k,71*h-29.*k,.66))
    s.sheet()
    if f in [4855,4869,4877,4891,4904,4905]:rush(s,.07,pan=(.26,.05))

if __name__=='__main__':run(split)
