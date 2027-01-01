"""Sea to zenith. The falling spray keeps going the other way."""
from ascent05 import cut,out,soft,roll,sin,cos,pi

PAPER=dict(paint='~Glaze',filament='~Filament',cloud='morning',base='BayRaw',foil='@Foil')
def hits(f,seq,d=5.,p=2.6):
    return sum(out(f,i-.27,i+d,p) for i in seq)

def cast(s,n,u,nx=1,ny=1,strips=False,**more):
    s.custom(n,nx,ny,u,strips,**dict(PAPER,**more))

def turn(s,f):
    t=cut(f,5496,5535)
    a=out(f,5495.72,5506,2.1)
    b=out(f,5508.71,5516,2.9)
    c=out(f,5517.73,5528,2)
    d=roll(f,5523,5535,2.66)
    travel=8.56*a+13.7*t+7.4*b+9.*c+10.1*d
    pitch=.009+.077*a+.206*b+.47*c+.86*d
    aim=(-.765+.46*a+.16*b+.136*c+.14*d,-.118+.142*a+.18*b+.103*c+.02*d)
    u=dict(ride=(travel,pitch,.093-.14*a-.13*b+.21*c+.07*d,1.48-.23*c),
           lift=(*aim,t,d),paper=1 if 5518<=f<=5520 else 0)
    s.start('1a5cf5')
    cast(s,'lift05',u)
    s.sheet(True)
    for side in (-1.,1.):
        for job,x,y in [(0,416,126),(1,14,940),(2,4,420)]:
            cast(s,'surf05',dict(u,job=job,side=side),x,y,job!=0)
    s.sheet()

def upwell(s,f):
    if f<5535:turn(s,f)
    elif f<5614:banks(s,f)
    elif f<5684:etch(s,f)
    else:ion(s,f)

def ground(s,u,qty=0):
    s.start('101968')
    cast(s,'vault05',u)
    if qty:streaks(s,u,qty,0)

def streaks(s,u,qty,layer):
    cast(s,'dust05',dict(u,num=float(qty),layer=layer),6,qty*2,True)

def vapour(s,u,count,mode=0):
    cast(s,'wreath05',dict(u,num=float(count),species=mode),36,count*2,True,bank='bank',crest='crest')

def needles(s,u,count,mode=0):
    cast(s,'rime05',dict(u,num=float(count),species=mode),16,count*12,(6,))

def banks(s,f):
    t=cut(f,5535,5614)
    h=hits(f,(5535,5544,5553,5562,5570,5579,5588,5596,5605),5)
    j=out(f,5534.64,5543,2.8)
    z=16*t+3.05*h+3.71*j+6.*roll(f,5604,5614,2.5)
    u=dict(cam=(.09-.69*sin(t*4.8)*j,.534-.339*j+.16*sin(5*t),-.14+.15*j+.13*sin(6*t),1.38),
           ride=(z,t,h,j),page=0)
    ground(s,u,560)
    s.sheet(True)
    vapour(s,u,23)
    needles(s,u,58)
    s.sheet()
    streaks(s,u,153,1)

def etch(s,f):
    drum=(5614,5621,5627,5632,5638,5645,5651,5656,5662,5667,5673,5680)
    h=hits(f,drum,3.72,2.87)
    t=cut(f,5614,5684)
    a=out(f,5613.71,5620,2.6)
    b=soft(f,5620,5644)
    j=out(f,5644.7,5655,2.75)
    c=roll(f,5666,5684,2.67)
    q=out(f,5661.76,5668,2.48)
    u=dict(cam=(.41-.83*b+.34*j,.062+.13*a-.28*j,-.78+.28*a+.22*b+.78*j-.14*q,1.5),
           ride=(h,t,2.53+.93*a+1.*b-1.32*j+.43*q+1.57*c,.34-.038*h+.26*j-.47*c),
           page=0 if f<5627 else 1 if f<5645 else 2 if f<5662 else 3 if f<5673 else 4)
    s.start('102188')
    cast(s,'intaglio05',u,frost='~FrostA',frostB='~FrostB')

def ion(s,f):
    t=cut(f,5684,5755)
    h=hits(f,(5684,5693,5702,5711,5720,5724,5728),4.7)
    a=out(f,5683.61,5695,2.73)
    u=cut(f,5684,5737)
    c=roll(f,5724,5737,2.28)
    b=soft(f,5737,5755)
    z=10.*a+24.*u+2.5*h+9.*c+1.9*b
    ctx=dict(cam=(-.32+.71*u-.11*c-.35*b,.26+.33*a-.49*u+.11*b,.15-.35*u+.12*c,1.46),
        ride=(z,t,h,b),page=0 if f<5711 else 1 if f<5724 else 2 if f<5737 else 3)
    s.start('030934')
    cast(s,'stratus05',ctx,frost='~FrostB')
    s.sheet(True)
    cast(s,'zen_ridge05',dict(ctx,num=19.),176,19*2,True,frost='~FrostA')
    s.sheet()
    streaks(s,ctx,480,0)
    if f < 5691:
        cast(s,'zen_splinter05',{},frost='~FrostA')
