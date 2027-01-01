"""The city on the shell is seen edge-on, then across its tangent and down into it."""
from upwell05 import cast,cut,soft,out,roll,hits,streaks,sin,cos,pi

def facets(s,f):
    if f>=6457:
        graft(s,f)
        return
    flank=f>=6387
    if not flank:
        a=out(f,6316.84,6327,2.25)
        t=cut(f,6317,6352)
        g=roll(f,6334,6352,2.15)
        stop=float(f>=6352)
        n=peel=0.
        z=15.*a+27.*t+15.*g+3.5*stop+1.13*n+6.1*peel
        p=(.02-.55*a+.68*t+.18*stop-.12*n,.24+.13*a-.26*t+.07*stop+.05*n,
           -.17+.33*a+.22*g-.16*stop-.044*n,1.34)
        u=dict(cam=p,ride=(z,t,n,peel),wave=(a,g,stop,0.),page=0 if f<6352 else 1)
    else:
        t=cut(f,6387,6422)
        a=out(f,6386.91,6397,2.41)
        g=roll(f,6405,6422,1.79)
        n=peel=0.
        top=soft(f,6414,6422)
        z=7.*a+18.*t+8.41*g+1.78*n+6.4*peel
        p=(-.23+.49*a+.21*t-.24*top-.067*n,.21+.096*a-.29*t+.13*top-.014*n,
           -.47+.28*a+.13*t+.34*top-.044*n,1.49)
        u=dict(cam=p,ride=(z,t,n,peel),wave=(a,g,top,1.),page=2 if f<6422 else 3)
    s.start('eef7ff')
    cast(s,'alabaster',u,city='Chasm',forest='~Bolt')
    s.sheet(True)
    for l,n in [(0,123),(1,187),(2,41)]:
        cast(s,'cathedral',dict(u,num=float(n),layer=l),12,n*2*12,(12,),city='Chasm',forest='~Bolt')
    s.sheet()
    if f<6324:
        s.pull()
        cast(s,'mouth05',u,negative='proof')
    if 6352<=f<6387 or f>=6418:
        s.pull()
        cast(s,'rub',u,negative='proof',forest='~Bolt')
    elif not flank:
        streaks(s,u,210,1)

def graft(s,f):
    sky=f>=6527
    if not sky:
        t=cut(f,6457,6492)
        a=out(f,6456.7,6466,2.14)
        g=roll(f,6463,6492,2.28)
        b=float(f>=6492)
        n=tail=0.
        z=14.*a+32.*t+21.2*g+2.7*b+1.12*n+7.2*tail
        c=(-.12-.41*a+.86*t-.34*b-.081*n,.11+.39*a-.18*g-.17*b+.036*n,
            .31-.41*t-.24*b-.027*n,1.45)
        u=dict(cam=c,ride=(z,t,n,tail),wave=(a,g,b,tail),page=6)
    else:
        t=cut(f,6527,6598)
        a=out(f,6526.7,6538,2.36)
        g=soft(f,6536,6557)
        b=out(f,6557.81,6564,2.08)
        n=hits(f,(6545,6554,6558,6562,6576,6584,6589),3.31)
        tail=roll(f,6589,6598,2.36)
        z=17.6*a+38.*t+12.1*g+1.64*n+9.2*tail
        c=(-.62+.3*a+1.04*g-.038*n-.16*tail,.29+.21*a-.44*g+.055*n,
             -.34+.36*g+.19*b-.044*n,1.62)
        u=dict(cam=c,ride=(z,t,n,tail),wave=(a,g,b,tail),page=7)
    s.start('f5f5fa')
    cast(s,'alabaster',u,city='Chasm',forest='~Bolt')
    s.sheet(True)
    for k,count in [(0,15),(1,39)]:
        relief=u
        if k and f<6492:
            surge=3.8*(hits(f,(6464,6474,6483),3.28)-3.*t)
            relief=dict(u,ride=(z+surge,t,n,tail))
        if k and f>=6527:
            thrust=4.35*soft(f,6527,6537)+4.23*soft(f,6541,6547)+6.39*soft(f,6575,6580)
            relief=dict(u,ride=(z+thrust,t,n,tail))
        if not k and 6563<=f<6580:
            gate=1.-out(f,6575.19,6580,2.87)
            drift=1.4*(n-hits(6562,(6545,6554,6558,6562),3.31))+.51*min(f-6562,3)
            relief=dict(u,ride=(z-gate*drift,t,n,tail))
        cast(s,'cambium',dict(relief,num=float(count),layer=k),70,2*count*36,(36,),bolt='~Bolt')
    s.sheet()
    if 6492<=f<6527 or f>=6558:
        s.pull()
        cast(s,'rub',u,negative='proof',forest='~Bolt')
        if 6563<=f<=6566 or 6576<=f<6580:
            s.pull()
            cast(s,'snap',dict(u,kind=1),original='proof')
    else:streaks(s,u,314,1)
