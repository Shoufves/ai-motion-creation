"""Transition from silver seed to gravity shear, then turn along the hanging threads."""
from upwell05 import cut,out,soft,roll,hits,cast,streaks,sin,pi

def spindle(s,f):
    if f>=5966:
        plumes(s,f)
        return
    n=0.
    fwd=1.
    t=cut(f,5895,5930)
    k=out(f,5894.26,5907,2.47)
    g=roll(f,5906,5930,1.9)
    b=float(f>=5930)
    m=e=0.
    spin=soft(f,5894,5903)
    pos=(.47-.85*fwd+.11*n-.72*k+.59*t-.11*b-.024*m,.02+.35*fwd-.07*n+.24*k+.15*g-.08*m,-.49+.31*spin+.29*t+.31*b+.54*e,1.38)
    z=-2.1+2.1*fwd+1.17*n+12.2*k+8.*t+12.*g+1.6*b+.84*m+7.2*e
    page=0 if f<5895 else 1 if f<5930 else 2
    u=dict(cam=pos,ride=(z,t,n,m),wave=(fwd,k,b,e),page=page)
    s.start('f6faff')
    cast(s,'zinc',u,city='Chasm')
    # At oblique incidence the image in a single drop passes a reflected horizon.
    s.pull()
    layers=[(0,81),(2,1),(1,33)] if f==5926 else [(0,81),(1,33),(2,1)]
    for layer,n0 in layers:
        crossing=layer==1 and 5895<=f<5925
        if crossing:s.sheet(True)
        cast(s,'filigree',dict(u,layer=layer,num=float(n0)),3,n0*2,True,
             mirror='proof',city='Chasm',veins='~Bolt')
        if crossing:s.sheet()
    if page==1:streaks(s,u,164,1)

def plumes(s,f):
    t=cut(f,5966,6036)
    a=out(f,5965.69,5977,2.26)
    b=out(f,5991.7,5996,2.32)
    j=soft(f,5974,6006)
    n=hits(f,(5996,6000,6014,6022,6027),3.1,2.8)
    c=out(f,6013.22,6021,2.28)
    r=roll(f,6026,6036,2.42)
    d=soft(f,6024,6036)
    z=19.1*a+32.2*t+6.6*b+3.4*n+7.9*j+11.8*r
    u=dict(cam=((.38+.31*a-.9*j-.33*c)*(1.-d)-.04*d,
        (-.26+.23*a+.41*j+.25*c)*(1.-d)+.24*d,
        .41-.17*a-.39*j+.29*c-.21*d,1.37),
        ride=(z,t,c,n),wave=(a,j,b,r),page=3)
    s.start('dfecff')
    cast(s,'zinc',u,city='Chasm')
    s.sheet(True)
    for l,count in [(0,13),(1,43),(2,64)]:
        surf=u
        if not l and 6001<=f<6019:
            # The broad face bites on the snare. The two fine cuts still travel.
            catch=.75*out(f,6013.22,6019,2.64)+.25*soft(f,6004,6014)
            drift=f-6001
            slow=n-hits(6000,(5996,6000),3.1,2.8)
            surf=dict(u,ride=(z-(.44*min(drift,3)+2.96*slow)*(1.-catch),t,c,n))
        if l==1:
            surf=dict(u,ride=(z+3.06*soft(f,5966,5975)+2.27*soft(f,5983,5987),t,c,n))
        if l==2:
            surf=dict(u,ride=(z+7.17*soft(f,5966,5978)+3.63*soft(f,5989,5995),t,c,n))
        cast(s,'fountain',dict(surf,num=float(count),layer=l),167,count*2,True)
    s.sheet()
    if 6001<=f<=6004 or 6014<=f<6018:
        s.pull()
        cast(s,'snap',dict(u,kind=0),original='proof')
    streaks(s,u,470,1)
    if f>=6023:
        s.pull()
        cast(s,'spark05',u,negative='proof')
