"""A silver fault folds flat, acquires a spectral seed print, then splits in depth."""
from upwell05 import cast,cut,out,soft,roll,hits,sin,cos,pi
from cirrus05 import dust
def samara(s,f):
    if f>=5860:
        from spindle import spindle
        return spindle(s,f)
    launch=out(f,5754.73,5767,2.18)
    reach=cut(f,5755,5789)
    seat=soft(f,5782,5790)
    lock=float(f>=5790)
    taps=sum(out(f,k-.85,k+1.45,2.1) for k in (5794,5799,5803,5807,5810,5814,5821))
    spread=out(f,5824.61,5835,2.03)
    peel=out(f,5824.41,5828,2.64)
    jump=out(f,5824.31,5834,2.48)
    glide=cut(f,5825,5860)
    h=turn=0.
    travel=9.*launch+32.*reach+9.*roll(f,5773,5789,1.5)+1.37*peel+13.*jump+26.*glide
    relief=hits(f,(5764,5772,5781),3.48,2.28)-3.*soft(f,5761,5785)
    relief+=hits(f,(5834,5842,5851),3.1,2.34)-3.*soft(f,5830,5856)
    x0=(-.07+.32*launch-.8*reach)*(1.-seat)-.52*seat
    x0+=-.02*lock+.6*spread+.86*jump-.35*glide-.14*turn-.083*h
    y0=.14+.23*launch-.59*reach+.053*lock+.21*spread+.39*jump-.27*glide+.19*turn-.016*h
    tilt=(-.56+.19*launch+.38*reach)*(1.-seat)+.44*spread-.29*glide-.12*turn
    c=(x0,y0,tilt,1.48)
    u=dict(cam=c,ride=(travel,reach,taps,h),wave=(launch,seat,spread,glide),fold=(lock,peel,jump,turn),
        page=0 if f<5790 else 1 if f<5825 else 2 if f<5860 else 3)
    s.start('f4fcff')
    cast(s,'cyanotype',u,fern='~FrostA',bolt='~Bolt',city='Chasm')
    if f<5788 or f>=5825:dust(s,u,0,720)
    s.sheet(True)
    for side in (-1.,1.):
        for layer,n,ny in [(0,5,28),(1,38,1)]:
            cast(s,'calyx',dict(u,layer=layer,num=float(n),side=side,boost=relief),125,n*ny*2,(ny,))
    s.sheet()
    if 5782<=f<5848:
        for key in (4,3,2,1,0):
            cast(s,'wingprint',dict(u,key=float(key)),188,86,bolt='~Bolt',fern='~FrostB')
        cast(s,'ovule',u,city='Chasm')
    if f<5788 or f>=5826:dust(s,u,1,150)
