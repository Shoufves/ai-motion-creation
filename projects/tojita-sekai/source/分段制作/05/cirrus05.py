"""F5755: the perceived line across the reflected moon becomes an open silver cliff."""
from upwell05 import cast,cut,soft,out,roll,hits,sin,cos,pi

def dust(s,u,layer,count):
    cast(s,'course05',dict(u,layer=layer,num=float(count)),2,count*2,True)

def glacier(s,u):
    s.start('051039')
    cast(s,'silver05',u)
    dust(s,u,0,2350)
    s.sheet(True)
    for sign in (-1.,1.):
        for layer,n,x in ((0,1,82),(1,16,6),(2,43,1)):
            cast(s,'shelf05',dict(u,layer=layer,side=sign,num=float(n)),
                 216,2*x*n,False if not layer else (x,))
    s.sheet()
    dust(s,u,1,870)

def strike(s,u,style):
    s.pull()
    cast(s,'litho05',dict(u,style=style),negative='proof',fern='~FrostA')

def fissure(s,f):
    t=cut(f,5755,5790)
    a=out(f,5754.69,5766,2.53)
    k=roll(f,5771,5790,2.25)
    b=out(f,5789.81,5795,2.61)
    m=hits(f,(5797,5803,5807,5810,5814,5821),2.51)
    j=cut(f,5790,5825)
    seam=roll(f,5817,5825,2.65)
    z=17.6*a+32.*t+18.*k+4.1*b+.61*m+5.6*seam
    u=dict(cam=(-.058+.57*a-.87*t+.17*k-.041*m,.14+.26*a+.09*t-.23*b-.041*m,-.59+.56*a+.21*t-.28*b-.054*m,1.51),
           ride=(z,t,j,m),wave=(a,k,b,seam),page=0)
    glacier(s,u)
    if f>=5790:strike(s,u,0)

def circumpolar(s,f):
    t=cut(f,5825,5860)
    k=out(f,5824.79,5835,2.34)
    j=roll(f,5840,5860,2.03)
    b=out(f,5859.8,5866,2.55)
    m=hits(f,(5869,5873,5877,5884,5886,5889,5892),2.21)
    seam=roll(f,5886,5895,2.1)
    z=23.*k+31.*t+22.*j+8.*b+1.4*m+5.*seam
    u=dict(cam=(-.64+.33*k+.77*t-.36*j-.16*b-.052*m,-.11+.36*k+.19*t-.25*b+.015*m,
             -.46+.31*k+.36*t+.17*b-.035*m,1.41),
           ride=(z,t,cut(f,5860,5895),m),wave=(k,j,b,seam),page=1)
    glacier(s,u)
    if f>=5860:strike(s,u,1)

def cirrus(s,f):
    if f<5825:fissure(s,f)
    elif f<5895:circumpolar(s,f)
    else:fall(s,f)

def fall(s,f):
    if f<5966:
        t=cut(f,5895,5930)
        a=out(f,5894.68,5904,2.38)
        k=roll(f,5900,5930,1.81)
        b=out(f,5929.63,5936,2.32)
        n=hits(f,(5937,5941,5944,5952,5961,5963),2.48)
        r=roll(f,5957,5966,2.37)
        z=14.*a+25.*t+21.6*k+4.3*b+1.06*n+4.3*r
        u=dict(cam=(.29-.77*a-.11*t+.34*k+.08*b+.041*n,.13+.19*a+.17*k-.48*b-.042*n,.145-.28*a-.051*t+.24*b+.044*n,1.46),
               ride=(z,t,cut(f,5930,5966),n),wave=(a,k,b,r),page=2)
    else:
        t=cut(f,5966,6036)
        a=out(f,5965.69,5977,2.26)
        b=out(f,5991.7,5996,2.32)
        j=soft(f,5974,6006)
        n=hits(f,(5996,6000,6014,6022,6027),3.82,2.8)
        c=out(f,6013.72,6021,2.28)
        r=roll(f,6026,6036,2.42)
        d=soft(f,6024,6036)
        z=16.5*a+27.1*t+5.6*b+4.12*n+9.5*j+10.8*r
        u=dict(cam=((.33+.28*a-.74*j-.28*c)*(1.-d)-.04*d,
                    (-.27+.14*a+.39*j+.25*c)*(1.-d)+.24*d,
                    .36-.19*a-.45*j+.38*c-.21*d,1.37),
               ride=(z,t,c,n),wave=(a,j,b,r),page=3)
    s.start('080833')
    cast(s,'spring05',u)
    dust(s,u,0,3800)
    s.sheet(True)
    for phase,n in [(0,11),(1,37),(2,91)]:
        cast(s,'borealis05',dict(u,num=float(n),layer=phase),153,n*2,True)
    s.sheet()
    dust(s,u,1,690)
    if 5930<=f<5966 or 5992<=f<6003 or 6014<=f<6028:
        s.pull()
        cast(s,'engrave05',u,negative='proof')
    if f>=6024:
        s.pull()
        cast(s,'spark05',u,negative='proof')
