"""Third call. From an optical speck to a world of hot minerals, then its inner light."""
from upwell05 import cast,cut,out,soft,roll,hits,pi,cos,sin
from cirrus05 import dust

def printcut(s,u,p):
    s.pull()
    cast(s,'gouge05',dict(u,plate=p),negative='proof',bolt='~Bolt')

def skin(s,f):
    t=cut(f,6317,6352)
    intro=out(f,6316.91,6323,2.87)
    lunge=roll(f,6333,6352,1.79)
    stop=out(f,6351.78,6357,2.53)
    j=cut(f,6352,6387)
    n=hits(f,[6359,6365,6369,6376,6382],2.77,2.75)
    part=roll(f,6379,6387,2.8)
    z=16.*intro+34.*t+24.1*lunge+5.*stop+1.47*n+8.4*part
    u=dict(cam=(.013-.38*intro+.86*t-.15*lunge+.032*n,.24+.21*intro-.13*t+.03*lunge-.023*n,
                -.13+.24*intro-.28*t+.18*stop+.031*n,1.42),
           ride=(z,t,j,n),wave=(intro,lunge,stop,part),page=4)
    s.start('081662')
    cast(s,'crown05',u)
    dust(s,u,0,3540)
    s.sheet(True)
    for i,n0,nu,nv in [(0,360,32,12),(1,102,74,23),(2,22,96,36)]:
        cast(s,'emerald05',dict(u,num=float(n0),layer=i),nu,2*n0*nv,(nv,))
    s.sheet()
    dust(s,u,1,1280)
    if f<6322:
        s.pull()
        cast(s,'mouth05',u,negative='proof')
    if f>=6352:printcut(s,u,0)

def mantle(s,f):
    if f<6387:skin(s,f)
    elif f<6457:matrix(s,f)
    elif f<6527:nacre(s,f)
    else:erupt(s,f)

def matrix(s,f):
    t=cut(f,6387,6422)
    a=out(f,6386.61,6398,2.6)
    j=roll(f,6399,6422,2.45)
    b=out(f,6421.71,6427,2.7)
    n=hits(f,[6426,6431,6435,6440,6448,6451],2.84)
    k=roll(f,6449,6457,2.8)
    z=13.5*a+28.*t+26.5*j+3.1*n+8.33*k
    u=dict(cam=(.54-.27*a-.74*t+.14*j+.25*b+.062*n,.24+.47*a-.32*t-.27*b+.07*n,
                .26-.31*a-.21*t+.23*b+.03*n,1.45),
           ride=(z,t,cut(f,6422,6457),n),wave=(a,j,b,k),page=5)
    s.start('101069')
    cast(s,'ore05',u,bolt='~Bolt')
    dust(s,u,0,4418)
    s.sheet(True)
    for phase,n0,width,spans in [(0,49,56,28),(1,134,12,6),(2,241,9,3)]:
        cast(s,'agate05',dict(u,layer=phase,num=float(n0)),width,n0*2*spans,(spans,),bolt='~Bolt')
    s.sheet()
    dust(s,u,1,1374)
    if f>=6422:printcut(s,u,1)

def nacre(s,f):
    t=cut(f,6457,6492)
    a=out(f,6456.73,6466,2.24)
    b=roll(f,6463,6492,2.22)
    j=out(f,6491.76,6498,2.5)
    n=hits(f,[6497,6503,6506,6510,6517,6523,6525],2.5)
    k=roll(f,6517,6527,2.64)
    z=16.8*a+21.6*t+22.1*b+4.3*j+1.24*n+9.8*k
    u=dict(cam=(-.23-.45*a+.74*t+.29*b-.35*j-.073*n,.17+.41*a-.13*b-.42*j+.047*n,
                -.21+.17*a+.14*t-.26*j-.03*n,1.55),
           ride=(z,t,cut(f,6492,6527),n),wave=(a,b,j,k),page=6)
    wood(s,u)
    if f>=6492:printcut(s,u,2)

def wood(s,u):
    s.start('081441')
    cast(s,'ore05',u,bolt='~Bolt')
    dust(s,u,0,3400)
    s.sheet(True)
    for layer,count in [(0,15),(1,39)]:
        cast(s,'veins05',dict(u,layer=layer,num=float(count)),70,2*count*36,(36,),bolt='~Bolt')
    s.sheet()
    dust(s,u,1,1220)

def erupt(s,f):
    t=cut(f,6527,6598)
    a=out(f,6526.62,6539,2.45)
    b=soft(f,6531,6556)
    j=out(f,6557.73,6563,2.78)
    n=hits(f,[6554,6558,6562,6576,6584,6589],3.62,2.9)
    k=roll(f,6589,6598,2.75)
    z=18.3*a+23.2*t+23.7*b+2.2*n+7.*k
    u=dict(cam=(-.71+.19*a+.91*b-.09*n,.28+.24*a-.31*b+.05*n,
                -.23+.52*b-.18*j-.064*n,1.68),
           ride=(z,t,cut(f,6554,6598),n),wave=(a,b,j,k),page=7)
    wood(s,u)
    if f>=6558:printcut(s,u,3)
