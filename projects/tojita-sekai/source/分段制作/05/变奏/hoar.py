"""The last cloud edge acquires an engraved rib; individual ice covers shear off."""
from upwell05 import cast,cut,out,soft,roll,hits,streaks,sin,pi

def hoar(s,f):
    if f>=5684:
        mesa(s,f)
        return
    t=cut(f,5614,5684)
    n=hits(f,(5614,5621,5627,5632,5638,5645,5651,5656,5662,5667,5673,5680),3.4)
    a=out(f,5613.72,5622,2.35)
    b=soft(f,5626,5649)
    c=out(f,5644.78,5652,2.55)
    d=roll(f,5667,5684,2.15)
    pos=(.04-.59*a+.88*b-.41*d,.14+.163*b-.39*d,-.41-.18*a+.55*c+.36*d,1.45)
    j=hits(f,(5627,5645,5662,5673),3.15)
    u=dict(cam=pos,ride=(31.*t+1.9*n+5.*d,t,n,j),page=0)
    s.start('edf6ff')
    cast(s,'photosphere',u)
    s.sheet(True)
    for k in range(2):
        cast(s,'alpine',dict(u,num=16.,layer=k),50,16*24*2,(24,),frost='~FrostA',spruce='~FrostB')
    s.sheet()
    streaks(s,u,216,1)
    if f>=5673:cast(s,'quill',u,frost='~FrostA')

def mesa(s,f):
    t=cut(f,5684,5755)
    h=hits(f,(5684,5693,5702,5711,5720,5724,5728),4.3)
    u=cut(f,5684,5737)
    c=roll(f,5724,5737,2.28)
    b=soft(f,5737,5755)
    z=7.*out(f,5683.65,5692,2.52)+26.*u+2.59*h+8.73*c+1.9*b
    ctx=dict(cam=(-.32+.71*u-.11*c-.35*b,.26+.33*out(f,5683.6,5695,2.6)-.49*u+.11*b,.15-.35*u+.12*c,1.46),
        ride=(z,t,h,b),page=1 if f<5737 else 2)
    s.start('ecf3ff')
    cast(s,'photosphere',ctx)
    s.sheet(True)
    cast(s,'ledge',dict(ctx,num=19.),176,19*2,True,frost='~FrostA')
    s.sheet()
    streaks(s,ctx,390,0)
    if f<5691:cast(s,'zen_splinter05',{},frost='~FrostA')
