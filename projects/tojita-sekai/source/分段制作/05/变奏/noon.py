"""Last long note: celestial seam, broadside stellar tide, sunlit crossing, line of air."""
from upwell05 import cut,soft,out,roll,hits,cast,streaks

def noon(s,f):
    if f<6668:
        t=cut(f,6598,6633)
        a=out(f,6597.85,6605,2.44)
        b=out(f,6605.68,6612,2.62)
        j=out(f,6614.83,6624,2.49)
        g=roll(f,6615,6633,2.2)
        h=float(f>=6633)
        n=0.
        z=9.*a+5.8*b+14.*t+15.*j+7.*g+3.*h+2.37*n
        cam=(.44-.27*a+.11*b-.58*j-.06*h+.06*n,.14+.28*a-.17*b+.13*j-.042*n,
           -.07-.19*a+.39*b+.23*j-.049*n,1.46)
        u=dict(ride=(z,t,n,g),cam=cam,wave=(a,b,j,h),page=8)
    elif f<6735:
        t=cut(f,6668,6703)
        a=out(f,6667.77,6679,2.3)
        b=roll(f,6675,6703,2.06)
        j=float(f>=6703)
        n=e=0.
        z=19.*a+24.*t+16.*b+4.7*j+1.44*n+9.*e
        cam=(.23-.77*a+.46*t+.29*j-.028*n,-.23+.39*a+.19*t-.09*j-.016*n,
           -.26+.43*a-.17*b-.083*n,1.45)
        u=dict(ride=(z,t,n,e),cam=cam,wave=(a,b,j,e),page=9)
    elif f<6808:
        t=cut(f,6735,6808)
        impacts=(6738,6756,6773,6791)
        beats=[out(f,on-.94,on+6.3,2.87) for on in impacts]
        n=sum(beats)
        i=hits(f,(6744,6753,6762,6771,6779,6788,6797,6806),3.9)
        a=out(f,6734.7,6742,2.3)
        j=soft(f,6755,6785)
        b=out(f,6772.8,6787,2.73)
        e=roll(f,6791,6808,2.35)
        z=51.7*t+sum(w*k for w,k in zip((13.3,16.7,20.8,24.97),beats))+1.12*i+10.86*e
        cam=(-.36+.12*a+.76*j-.24*b-.25*e,.26+.17*a-.32*j+.18*b-.19*e,
            -.22+.33*j-.11*e,1.32)
        u=dict(cam=cam,ride=(z,t,i,n),wave=(a,j,b,e),page=10)
    else:
        t=cut(f,6808,6870)
        # The horizon holds, only the last grains and cloud light settle.
        a=1.
        b=out(f,6821.65,6842,2.3)
        n=hits(f,(6813,6817,6822,6827,6830,6835,6839,6844,6848,6851,6856),4.3,2.2)
        tail=soft(f,6856,6870)
        z=20.1+.37*b+.21*t+.11*tail
        u=dict(cam=(-.079,.074,.03,1.6),
            ride=(z,t,tail,n),wave=(a,b,soft(f,6835,6859),tail),page=11)
    paint(s,u,f)

def paint(s,u,f):
    page=u['page']
    s.start('eff7ff')
    cast(s,'atmosphere',u,fern='~Bolt',city='Chasm')
    for layer,num,nx in ((0,56,177),(1,38700,1),(2,5280,2),(3,417,2)):
        cast(s,'sleet',dict(u,num=float(num),layer=layer),nx,num*2,True)
    if page==10:
        s.sheet(True)
        for layer,n,r,k in [(0,22,206,38),(1,105,124,7),(2,320,48,2)]:
            cast(s,'summit',dict(u,num=float(n),layer=layer),r,n*k*2,(k,))
        s.sheet()
        streaks(s,u,510,1)
        for ordinal,at in enumerate((6738,6756,6773,6791)):
            if at<=f<at+13:
                link=dict(u,stroke=(float(ordinal),float(f-at),out(f,at-.84,at+6.42,2.24),cut(f,at,at+12)))
                s.sheet(True)
                cast(s,'upstroke',link,249,18*2*17,(17,),city='Chasm')
                s.sheet()
    elif page!=11:
        s.sheet(True)
        for group,n in enumerate((14,109)):
            cast(s,'comet',dict(u,num=float(n),layer=group),163,2*n*7,(7,),city='Chasm')
        if 6598<=f<6633 or 6668<=f<6703:
            cast(s,'comet',dict(u,num=9.,layer=2),220,2*9*10,(10,),city='Chasm')
        s.sheet()
    if f<6615 or 6629<=f<6668 or 6699<=f<6735 or 6796<=f<6808:
        s.pull()
        cast(s,'sailcloth',u,negative='proof',vein='~Bolt')
