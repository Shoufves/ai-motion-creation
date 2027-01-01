"""Last call. A long perspective change through a sheet of stars. No exit yet."""
from upwell05 import cast,cut,soft,out,roll,hits,pi,cos,sin
from cirrus05 import dust

def bloom(s,u,far=False):
    s.start('05183f')
    cast(s,'parhelion05',u,bolt='~Bolt')
    if not far:dust(s,u,0,4190)
    for layer,num,nx in ((0,86,172),(1,43600,1),(2,6900,2),(3,530,2)):
        cast(s,'drift05',dict(u,num=float(num),layer=layer),nx,num*2,True)
    if u['page'] in (8,9):dust(s,u,1,822)

def facets(s,u):
    s.pull()
    cast(s,'fission05',u,negative='proof',bolt='~Bolt')

def spur(s,f):
    t=cut(f,6598,6633)
    a=out(f,6597.82,6604,2.5)
    b=out(f,6605.7,6610,2.56)
    c=out(f,6614.74,6624,2.34)
    j=cut(f,6633,6668)
    k=out(f,6632.8,6639,2.56)
    n=hits(f,[6637,6642,6646,6650,6656,6662,6665],2.44)
    h=roll(f,6660,6668,2.12)
    z=7.81*a+6.*b+18.*c+14.1*t+6.06*k+2.94*n+4.*h
    u=dict(cam=(.48-.33*a+.11*b-.69*c-.12*k+.086*n,.14+.26*a-.32*b+.21*c+.21*k-.042*n,
            -.01-.27*a+.49*b+.13*c-.28*k-.04*n,1.61),
           ride=(z,t,j,n),wave=(a,b,c,h),page=8)
    bloom(s,u)
    if f<6615 or f>=6633:facets(s,u)

def divide(s,f):
    t=cut(f,6668,6703)
    a=out(f,6667.64,6679,2.16)
    b=roll(f,6682,6703,2.04)
    c=out(f,6702.75,6709,2.3)
    j=cut(f,6703,6735)
    n=hits(f,[6707,6712,6716,6720,6726,6729,6732],2.34)
    h=roll(f,6726,6735,1.71)
    z=21.*a+18.*t+15.*b+4.1*c+2.1*n+8.8*h
    u=dict(cam=(.26+.36*a-.47*t-.27*c-.044*n,-.25+.34*a+.18*t+.11*c+.021*n,
                -.21+.33*a+.16*b-.22*c-.019*n,1.53),ride=(z,t,j,n),wave=(a,b,c,h),page=9)
    bloom(s,u)
    if f>=6703:facets(s,u)

def rocket(s,f):
    t=cut(f,6735,6808)
    a=out(f,6734.6,6741,2.32)
    n=hits(f,[6735,6743,6753,6762,6771,6779,6788,6797,6806],4.68,2.65)
    i=hits(f,[6738,6747,6756,6764,6773,6782,6791,6800,6808],2.77,2.58)
    j=soft(f,6752,6785)
    b=out(f,6772.74,6785,2.7)
    end=roll(f,6794,6809,2.01)
    z=34.7*t+10.32*n+14.4*end
    u=dict(cam=(-.47+.28*a+.78*j-.37*b-.16*end,.302+.23*a-.5*j+.31*b-.23*end,
                -.3+.45*j-.33*end,1.39),ride=(z,t,i,n),wave=(a,j,b,end),page=10)
    bloom(s,u)
    s.sheet(True)
    for k,n0,w,r in ((0,21,216,42),(1,125,132,7),(2,420,46,2)):
        cast(s,'corolla05',dict(u,num=float(n0),layer=k),w,n0*r*2,(r,))
    s.sheet()
    dust(s,u,1,2289)
    if f in (6753,6754,6771,6772,6788,6789,6790,6806,6807):facets(s,u)

def highwater(s,f):
    t=cut(f,6808,6870)
    a=out(f,6807.81,6822,3.66)
    b=out(f,6815.34,6842,2.3)
    n=hits(f,[6813,6817,6822,6827,6830,6835,6839,6844,6848,6851,6856],4.3,2.2)
    tail=soft(f,6856,6870)
    z=20.1*a+3.41*b+2.1*t+.54*tail
    u=dict(cam=(.061-.14*a+.041*b,.164-.09*a+.02*t,.16-.13*a-.029*b,1.6),
           ride=(z,t,tail,n),wave=(a,b,soft(f,6835,6859),tail),page=11)
    bloom(s,u,True)

def apogee(s,f):
    if f<6668:spur(s,f)
    elif f<6735:divide(s,f)
    elif f<6808:rocket(s,f)
    else:highwater(s,f)
