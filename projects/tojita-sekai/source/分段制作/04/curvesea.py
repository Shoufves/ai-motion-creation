"""曲海 / alternate entry. Shore, foam, surf and print share one field in world space."""
from press import Press, at, ROOT, run, out, cut, roll, soft, sin
from silvers import sight, rush

def cast(s, f):
    a=out(f,5333.64,5341,3)
    b=out(f,5342.73,5348,2)
    c=out(f,5350.81,5356,3)
    d=out(f,5359.91,5364,2)
    e=out(f,5364.49,5369,2)
    h=out(f,5372.61,5379,3)
    i=out(f,5381.94,5386,3)
    j=out(f,5386.31,5392,2)
    k=out(f,5394.78,5402,2)
    l=out(f,5403.3,5409,3)
    m=roll(f,5406,5417,2)
    dt=f-5334
    # A single bow wave travels up either bank. The camera crosses its crest only once.
    keel=-9.8+.174*dt+2.66*a+1.73*b+3.4*c+2.45*e+1.18*h+9*k+15*l+26*m
    port=.093+.135*a+.157*b+.287*c+.178*d+.184*e+.142*h+.033*i+.077*j+.134*k
    star=.073+.096*a+.141*c+.32*d+.214*e+.151*h+.124*i+.088*j+.087*k
    loc=(-7.3+2.3*a+2.9*b-3.3*c+4.31*d-.088*dt+3.34*e-3.32*h+4.1*i-4.16*j+1.5*k-2.67*l-4.21*m,
         1.86+4.22*a-3.19*b+1.5*c-1.04*d+1.27*e-.21*h-1.7*i+2.71*j+.5*k+2.84*l-4.5*m,
         -15.76-4.*a+4.61*b-2.1*c+1.31*d-7.9*e+2.47*h+5.44*i-1.01*j+4.8*k+10.4*l+22*m+.055*dt)
    target=(1.21-.39*a-.92*c+1.22*d-2.53*e+2.15*h+1.04*j-1.45*k-3.1*l-8.9*m,
         .58+.34*a+.66*c+1.08*d+3.4*e+.72*h-1.44*i+2.61*j-.53*k+1.06*l-5.14*m,
         -6.+4.*a+1.2*b+2.4*c+4.15*k+9*l+13*m)
    lens=1.36+.34*a-.27*b+.24*c-.31*d+.18*e-.11*h+.34*i-.43*j-.23*k+.23*l+.29*m
    cork=-31.+39*a+18*b-44*c+28*d-18*e+14*h+23*i-21*j-28*k+42*l+51*m
    lens-=.14*e-.16*i+.09*k-.27*l
    stage=0 if f<5360 else 1 if f<5365 else 0 if f<5387 else 2 if f<5395 else 3
    loc=(loc[0]+7.2*l,loc[1]-4.2*l+1.67*m,loc[2])
    U=dict(place=(*loc,0.),optic=sight(loc,target,lens,cork),aim=(.06-.16*h+.09*j,.017-.091*c+.1*e,0.,0.),
           phase=stage,action=(port,star,keel,.41*dt+.71*a+2.5*k+3.6*l),
           light=(a+.16*c,.27*d+.53*h+.23*i,.36*h+.56*j+.21*k,m),slab=0)
    tex=dict(bay='BayRaw',foil='@Foil',city='Chasm',litho='Azure',art='citadel',
             under='basin',spray='crest',pall='morning',cliff='Depth')
    s.start('eafcff')
    s.custom('undertow04',uniforms=U,**tex)
    s.sheet(True)
    for side in (-1,1):
        for slab,nx,ny,strips in [(1,265,376,False),(2,108,164,False),(3,136,40,True),
                                 (4,8,330,True),(5,226,44,False),(6,265,62,False),(8,265,62,False)]:
            s.custom('undertow04',nx,ny,dict(U,slab=slab,bank=side),strips=strips,**tex)
    if f<5405:
        s.custom('undertow04',144,72,dict(U,slab=7,bank=1.),**tex)
        if f>=5395:s.custom('undertow04',156,9,dict(U,slab=9,bank=1.),**tex)
    s.sheet()
    if f in (5334,5344,5352,5361,5365,5373,5383,5387,5405,5415,5416):
        rush(s,-.101 if f<5396 else -.36,pan=(-.048,.025),roll=.047 if f<5396 else .088)

def route(s,f):
    if 5334<=f<5417:cast(s,f)
    else:
        from riptide import route as base
        base(s,f)
if __name__=='__main__':
    from bend04 import render
    render(route)
