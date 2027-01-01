"""The final high-register response. The water carries its map as a second skin."""
from press import *
from silvers import rush

def incise(s,f):
    t=cut(f,5259,5334)
    a=out(f,5258.7,5264,3)
    b=out(f,5263.4,5268,3)
    c=out(f,5271.6,5276,3)
    d=out(f,5280.58,5285,3)
    e=out(f,5289.24,5294,2)
    g=out(f,5298.32,5302,2)
    h=out(f,5308.83,5315.,3)
    i=out(f,5317.6,5322.,2)
    j=out(f,5322.1,5325.6,3)
    k=out(f,5328.82,5334.,2)
    x=-.54-.52*a+.66*b-.31*c-.58*d-1.23*e-1.53*g+.05*h-.43*i-.32*j-1.68*k
    y=-.23+.44*a-.17*b-.57*c+.61*d-.27*e+.49*g-.56*h-.17*i+.42*j-.63*k
    ang=27.-37*a+21*b+35*c-57*d+32*e-48*g+6*h+28*i-23*j+19*k
    scale=.46+.41*a+.32*b+.34*c-.87*d+.67*e+.43*g+.75*h+.32*i+1.2*j+1.74*k
    kick=.21+.14*a+.19*b+.16*c+.13*d+.32*e-.64*g+.081*i-.17*j
    speed=.35*t+.14*a+.22*b+.46*c+.25*d+.27*e+.28*g+.27*h+.3*i+.31*j+.4*k
    stamps=[(5258,5266),(5280,5286),(5290,5296)]
    u,z,p=1.,9.,0.
    for n,(start,end) in enumerate(stamps):
        if start<=f<end:
            m=cut(f,start,end);u=(-1)**n;z=-2.67+5.71*m;p=sin(m*pi)*(.21 if n<4 else .46)
    phase=0 if f<5272 else 1 if f<5281 else 2 if f<5290 else 4 if f<5299 else 0 if f<5309 else 3 if f<5318 else 4 if f<5323 else 2
    s.start('092593')
    s.custom('narrows',uniforms=dict(shift=(x,y,scale,ang),thrust=(speed,kick,.43*c-.24*g,.48*d+.66*h),pulse=(u,z,p,0.),phase=phase),
             city='Chasm',city2='basin',litho='Azure',art='citadel',foil='@Foil')
    # Lead porcelain is lost first to the flash of its own pink enamel.
    tr=T(x,y)@Z(ang)@S(scale)
    s.draw('broadside',tr@S(.275,.106),'061350')
    s.draw('broadside',tr@T(.006,.003)@S(.266,.094),'white',mode=50,prop=(.17,))
    s.draw('clasp',tr@T(.006,.003)@S(.266,.094),'pollen')
    if f in (5260,5273,5282,5291,5299,5310,5319,5323,5330,5331):
        rush(s,.072,pan=(.26*cos(rad(ang)),.32*sin(rad(ang))))
def reed(s,f,offset,size,roll,yaw,pitch,depth,scale,curl,phase,shine,t,lag=0.):
    glint=.7+.31*sin(f*.46)
    for slab,n,m in [(0,388,140),(1,296,68),(2,48,214),(3,13,854),(4,296,84)]:
        if slab==4 and size>2.:continue
        s.custom('swell',n,m,dict(map=(*offset,roll,size),wind=(lag,scale,curl,0.),
                 comb=(.0,yaw,pitch,depth),inkpot=(t,shine,.69+.32*glint+.13*t,.0),phase=phase,slab=slab),
                 strips=slab in (1,2,3),town='Chasm',foil='@Foil',city='basin',litho='bank')

def breaker(s,f):
    n=f-5299
    if f<5334:
        t=cut(f,5299,5334)
        a=out(f,5298.6,5304,3)
        b=out(f,5308.91,5313,4)
        c=out(f,5317.74,5321,3)
        d=out(f,5322.1,5326,3)
        e=out(f,5328.7,5334,2)
        side=.81-1.44*a+.47*b+.33*c-.68*d+1.47*e
        lift=.34-.87*a-.32*b+.48*c-.36*d+.11*e
        zoom=3.21+.41*a+1.11*b-.81*c+1.04*d+.42*e
        angle=38.-58*a+11*b+25*c-31*d+32*e
        yaw=12.-32*a+46*b+14*c-33*d
        pitch=-36+28*a+.9*b-21*d+23*e
        depth=-.45+.17*b-.17*c+.66*d
        scale=.44+.06*a+.12*b+.04*c-.2*d+.19*e
        curl=.32+.14*t+.32*b-.118*d
        phase=4 if f<5309 else 3 if f<5318 else 1 if f<5323 else 2
        shine=.41
        s.start('0728ac')
        s.bg('ether','ultra' if phase==4 else 'royal',size=1.31,angle=.61*angle)
        s.sheet(True)
        reed(s,f,(side,lift),zoom,angle,yaw,pitch,depth,scale,curl,phase,shine,t*1.31,-.21+.31*t)
        s.sheet()
        if f in (5299,5300,5310,5319,5323,5329):rush(s,.0,pan=(.24,-.12))
        return
    t=cut(f,5334,5443)
    a=out(f,5333.66,5341.2,3)
    b=out(f,5343.25,5348.,2)
    c=out(f,5350.79,5355,2)
    d=out(f,5359.6,5363,3)
    e=out(f,5364.21,5368,3)
    g=out(f,5372.67,5378,3)
    h=out(f,5381.75,5385,3)
    i=out(f,5386.0,5390,3)
    j=out(f,5394.77,5402,3)
    k=out(f,5403.34,5409,3)
    m=out(f,5416.69,5421,2.5)
    p=out(f,5421.1,5426,2)
    q=out(f,5429.73,5434,2)
    b0=out(f,5434.41,5440.,3)
    travel=.32*t+.38*a+.21*b+.26*c+.19*d+.2*e+.5*g+.24*h+.25*i+.27*j+.41*k+.51*m+.28*p+.41*q+.17*b0
    side=.18+.73*a-.23*b-.63*c-.34*d+.72*e-.17*g+.38*h-.35*i+.28*j+.42*k-.43*m-.57*p+.24*q+.68*b0
    lift=-.39+.46*a+.16*b-.17*c+.36*d-.37*e-.17*g+.23*h+.21*i-.47*j-.36*k+.13*m+.29*p-.23*q+.26*b0
    angle=-26+43*a-18*b-16*c+46*d-43*e+12*g+7*h-18*i+11*j-18*k-22*m+76*p-27*q+7*b0
    yaw=-61+47*a-27*b+78*c-59*d-16*e+31*g+29*h+8*i-34*j-22*k+48*m+19*p-56*q+13*b0
    pitch=17-23*a-25*b+47*c-7*d+18*e-22*g-11*h+27*i-22*j+31*k-63*m+31*p+24*q-21*b0
    zoom=1.93-.87*a+.38*b-.43*c+.81*d-.63*e-.24*g+.57*h-.35*i-.34*j+.62*k+.55*m-.7*p+.62*q+.29*b0
    depth=.63-.7*a+.38*c+.43*e-.95*g+.47*h+.44*i-.92*j+.71*k+.56*m-.47*p+.7*q
    scale=.52+.11*a+.21*b-.26*c+.3*d-.36*e+.53*g+.26*h-.08*i+.08*j+.36*k-.66*m+.21*p+.13*q
    curl=.13+.61*a+.53*b-.71*c-.21*d+.26*e+.12*g+.52*h+.14*i-.19*j+.29*k+.21*m-.82*p+.74*q
    phase=3 if f<5351 else 4 if f<5360 else 2 if f<5365 else 0 if f<5386 else 1 if f<5395 else 0 if f<5417 else 2 if f<5421 else 3 if f<5430 else 1
    shine=.26+.69*g+.14*j
    s.start('092675')
    sky='void' if f<5351 else 'cerulean' if f<5360 else 'pollen' if f<5365 else 'ultra' if f<5373 else 'sky' if f<5386 else 'chalk' if f<5395 else 'sky' if f<5417 else 'pollen' if f<5421 else 'ultra'
    if f<5373:
        zoom=min(1.29,zoom)
        pitch*=.53
        yaw*=.79
        lift=max(-.19,min(.26,lift))
    elif f<5417:
        t0=cut(f,5373,5417)
        off=soft(f,5403.,5417.)
        side=.09+.41*g-.51*h-.36*i+.92*j-1.02*k-.49*t0
        lift=-.31+.14*g-.52*h+.19*i+.38*j-.24*k
        angle=-11+14*g+24*h-52*i+22*j+23*off
        yaw=-31+26*g-18*h+71*i-61*j+41*off
        pitch=19-25*g+19*h+8*i-26*j+11*off
        zoom=1.11-.4*g+.66*h-.46*i-.338*j+.18*k+1.3*off
        depth=-.21+.12*g+.63*h-.28*i-.28*j+.36*off
        scale=.71+.266*g+.21*h-.24*i+.24*j-.22*off
        curl=.74+.22*g+.43*h-.56*i+.52*j+.09*k
        if f>=5395:sky='053491 157ced 73e2ff ffffff'
    s.bg('Azure',sky,size=1.12,x=.092*travel-.33,y=.012*angle,angle=angle*.56)
    s.flat('crest',-1.29+.67*sin(travel*.82),.12*cos(travel*.74),3.1+.4*t,sky,angle=angle*.29)
    s.sheet(True)
    reed(s,f,(side,lift),zoom,angle,yaw,pitch,depth,scale,curl,phase,shine,travel,.13*sin(travel*3.31))
    s.sheet()
    if 5395<=f<5417:
        x0=1.96-3.85*soft(f,5394.6,5409.)-.055*(f-5403.)
        y0=-.455+.083*cos(.39*(f-5395))
        s.pull()
        s.custom('breakers',uniforms=dict(aim=(x0,y0,0.,0.)),art='proof',foil='@Foil',city='district')
        M=T(x0,y0)@Z(7.)@S(.177,.072)
        s.draw('broadside',M@S(1.12,1.18),'051e58')
        s.draw('broadside',M,'white',mode=50,prop=(.26,))
        s.draw('clasp',M,'pollen')
    if f in (5334,5352,5361,5365,5373,5382,5387,5396,5418,5423,5431):rush(s,-.07,pan=(.171,.14*sin(f)))

def counterprint(s,idx,opacity):
    s.pull()
    s.custom('brilliance',uniforms=dict(par=(float(idx),opacity,0.,0.)),print0='proof',floor0='Depth',dry='@Foil')

def crack(s,f):
    from riptide import trough
    a=out(f,5416.7,5420,3)
    b=out(f,5420.97,5426,3)
    c=out(f,5429.87,5433.7,2)
    d=out(f,5434.34,5439,3)
    z=roll(f,5438,5443,2)
    t=cut(f,5417,5443)
    lens=(1.13-.19*a+.31*b+.41*c-.61*d+.81*z,17-13*a+6*b+46*c-34*d+26*z,
          -28.-29*a-28*b+47*c+42*d+63*z,-15+37*a+43*b-89*c+37*d+12*z)
    focus=(1.51,.14+.41*a-.86*b+.32*c-.45*d+.48*z,-.41+.17*a-.11*b+.38*c-.21*d)
    trough(s,f,lens,focus,120.+.82*(f-5417),.89+.18*t,2,bank=24+38*a-87*b+42*c+21*d,tilt=-4.+8*a-5*b,height=.297,power=1.29)
    counterprint(s,1 if f<5421 else 0 if f<5430 else 2 if f<5435 else 3,.11)
    if f in (5417,5422,5431,5435,5442):rush(s,.067,pan=(.32,-.173))

def plain(s,f):
    from riptide import trough
    t=cut(f,5443,5474)
    a=out(f,5442.58,5448,3)
    b=soft(f,5446,5457)
    c=soft(f,5454,5471)
    d=out(f,5473.8,5479,3)
    e=cut(f,5474,5490)
    scale=2.2+3.4*a+1.92*b-3.1*c+2.93*d+1.07*e
    lens=(scale,12.+17.*a+22*b-41*c-3.*d+1.64*e,
          76.+7.*a-39*b-32*c-13.*d-.92*e,-31+12.*a+31.*b-19.*c+11.*d+.7*e)
    focus=(1.72,-.27-.08*a+.16*b-.23*c-.29*d-.22*e,-.14+.26*a-.37*b+.15*c-.14*d-.045*e)
    trough(s,f,lens,focus,146.+1.17*(f-5443)+2.73*a+2.16*c,
           1.22-.36*b+.46*c-.52*d-.15*e,0,bank=-24+43*a+7*b-44*c+21*d-5*e,tilt=-3+4*b-2*e,
           height=.424,power=1.27)
    if f<5474:
        counterprint(s,0 if f<5453 else 1 if f<5460 else 3,.07+.21*t)
        if f in (5443,5444,5453,5460):rush(s,.024,pan=(.21,.033))

def chorus(s,f):
    if f<5299:incise(s,f)
    elif f<5417:breaker(s,f)
    elif f<5443:crack(s,f)
    else:plain(s,f)
if __name__=='__main__':run(chorus)
