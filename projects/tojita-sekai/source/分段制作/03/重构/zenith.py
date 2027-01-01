"""The shutter of the false sky: central review only, through F4138."""
from reeds import *
from tide import iris
pal.update({'cerulean':'08183b 004c7b 009cce e4ffce','saffron':'781d31 e9341c ffa806 fffe9c',
            'eclipse':'0b0b1e 151243 1c1b72 143298','void':'090a1b 0d1636 191055 231053',
            'shale':'04142e 072669 05aa9c e5ffdd','electrum':'0b1031 c0440b ffac00 ffeea1',
            'halo':'ede4be fffae6 fffef3 abf2d5','sol':'fffeca ffaf02 f8293d 230e3b',
            'sky':'072450 1979e3 8fe8f6 fffada'})
def bare(s,f):
    # The last clear drop strikes the drumhead. The outside and inside exchange places.
    j=out(f,3928,3933)
    t=cut(f,3928,3941)
    b=roll(f,3936,3941,3)
    s.start('ffe6bd')
    s.bg('gallery','milk',angle=-4+8*t)
    s.draw('pipes',T(-.34,-1.08+.47*j)@Z(6-6*j)@S(3.11,1.398),'cedar')
    s.draw('bank',T(-.4,.82-.52*j)@Z(168+11*t)@S(2.38,1.34),'pollen')
    s.pull()
    s.bg('fluting','eclipse',angle=6+14*t)
    v=T(-.05+.38*j,-.314+.35*j+.14*b)@Z(-31+19*j)
    s.draw('stippled',v@S(.78+1.37*j+.75*b),'electrum',mode=61,second='proof')
    for i in range(12):
        theta=i*25-84-11*t
        m=v@Z(theta)@T(0,.27+.15*sin(i+2*t))@Y(49*sin(i+t))
        s.draw('sail',m,'sol' if i%3 else 'shale',10,(1.25+.48*j+.44*b,.39,-.17,.13),(-.21,.16,.07,.114))
    s.flat('stippled',.09,-.09,.68+.14*j,'sol',height=.68+.14*j)
    s.flat('pipes',-.17,-1.17+.49*j,4.92,'cedar',angle=-6+11*t)

def ceiling(s,f):
    a=out(f,3941,3946)
    b=out(f,3955,3960)
    c=out(f,3968,3974)
    d=out(f,3981,3987)
    e=roll(f,3987,3994,3)
    t=cut(f,3941,3994)
    s.start('080826')
    s.bg('vapor','sky',angle=21-25*t,x=-.2*t)
    sunx=-.81+.45*a+.32*b+.08*d
    suny=.09+.32*a-.18*b+.07*t
    ss=.72+.08*a+.18*c+.21*d
    s.flat('stippled',sunx,suny,ss*2,'saffron',height=ss*2)
    s.flat('crest',1.49+.63*c,-.35,2.65,'halo')
    s.sheet(True)
    bank=-32+18*a-14*b+31*c+16*d-13*e+9*t
    pan=13-14*a+19*b-25*c+10*d-8.5*t
    tilt=12-18*a-9*b+24*c-7*d+3*t
    z=3.13-2.8*a+.26*b-1.83*c-1.82*d-2.07*e-.83*t
    base=T(-.86+.38*b+.58*c,.22+.1*t,z)@Z(bank)@Y(pan)@X(tilt)
    h,w=6,14
    for j in range(h):
        for i in range(w):
            x=(i-w*.5)
            y=j-h*.5
            p=math.hypot(x+.45,y+.36)
            time=3940+p*2.43+1.1*y
            hit=out(f,time,time+6)
            open=out(f,3967+p*3.02+y*.89,3980+p*3.02+y*.89,3)
            if open>.985 and p<1.6:continue
            if open>.986 and p<2.25:open=1.
            ang=-open*(1.49+.57*cos(2*j+i))-.12*hit+.15
            lift=hit*.31+1.91*open
            palette='shale' if hit<.2 else ('electrum' if hit<.8 else ('sky' if f>=3955 else 'cerulean'))
            if f>=3968 and open>.33:palette='saffron' if (i+j)%3!=0 else 'pole'
            s.draw('vapor',base,palette,9,(x*.266,.265,y*.285,.282),(5.71,ang,lift,0),mode=67 if f<3955 else 68,prop=(i/w,1-(j+1)/h,1/w,1/h),second='fluting' if f<3955 else 'bank')
    s.sheet()
    if f<3968:
        r=.69-.16*a+.18*b
        m=T(-.86+.49*a+.67*b,.14-.13*a+.19*b)@Z(11+8*a)@S(r)
        s.draw('stippled',m,'saffron')
        s.draw('fluting',m@Z(48+48*b)@S(.89),'eclipse',mode=44,prop=(.44,.21,.83,.96))
        s.draw('pipes',T(.04,-1.63+.85*a-.17*b)@Z(-12+16*a)@S(2.74,1.23),'eclipse')
        s.draw('crest',T(-1.91,-.96+.14*a-.28*b)@Z(-12+17*b)@S(1.46,.82),'milk')
        s.draw('bank',T(1.67,1.18-.11*b)@Z(166+5*b)@S(1.61,.905),'light')
    else:
        s.draw('pipes',T(-1.32-1.92*c,-1.17+.05*c-.11*t)@Z(-22+16*c)@S(2.37,1.067),'cedar')
        for sign in [-1,1]:
            k=out(f,3976 if sign==1 else 3982,3984 if sign==1 else 3991)
            v=T(sign*(2.4-1.16*sin(pi*k)),-.14,1.23)@Z(-sign*(36+82*k))@X(23)@S(.95)
            s.draw('sail',v,'sol' if sign==1 else 'electrum',10,(2.22,.7,.12*sign,.27),(.16*sign,.17,.26,-.28))
def leaves(s,f,press=None):
    a=out(f,3994,3999)
    b=out(f,4003,4009)
    c=out(f,4012,4018)
    d=out(f,4025,4032)
    e=out(f,4038,4045)
    u=cut(f,3994,4048)
    t=.54*a+.63*b+.7*c+.77*d+1.11*e+.45*u
    # A fan of etched wind reeds gradually acquires the curve of an eyelid.
    s.start('160e48')
    if f<4012:
        s.bg('vapor','sol',angle=23-16*t)
        s.draw('crest',T(1.31,-.95)@Z(-6*t)@S(1.78,1.),'porcelain')
    else:
        s.bg('vapor','shale',angle=31-15*t)
        s.draw('pipes',T(-.31,-.79+.12*d)@Z(-22+14*d)@S(3.79,1.71),'cedar')
    x=-.48+.221*a-.34*b+.81*c+.35*d-.52*e
    y=.31-.27*a+.14*b-.44*c+.41*d-.09*e
    r=.71+.14*a-.41*b+.34*c-.26*d+.12*e
    m=T(x,y)@Z(11+31*t)
    s.draw('stippled',m@S(1.31*r),'saffron' if f<4012 else 'milk')
    s.draw('stippled',m@Z(-23*t)@S(r*1.17),'shale',mode=44,prop=(-.32,-.18,.89,.09))
    s.sheet(True)
    # Interlocking ranks with distinct root placement and profile, never a full radial wheel.
    for sign in [1,-1]:
        for i in range(16):
            j=i/15.
            delay=(i%7)*1.4+2.*(sign==-1)
            t0=out(f,3994+delay,4002+delay)
            t1=out(f,4012+delay,4021+delay)
            t2=out(f,4023+delay,4032+delay)
            t3=out(f,4034+delay,4042+delay)
            target=1.62*(j-.5)
            phi=sin(j*pi)
            tx=target*2.19
            ty=sign*(.18+.61*phi)
            x0=x+.02+(.91+.42*t1)*target*(.33+t0*.29+.26*t2)
            y0=y+sign*(.31+.24*phi)
            dx=(1-t3)*x0+t3*tx
            dy=(1-t3)*y0+t3*ty
            angle=-47*target+11*t-26*t0-18*t2+40*t3+22*sin(1.8*i+u)*(.85-t3)
            z=.79*sin(.89*i+t+.23*sign)+1.97*t1-1.73*t2-1.*t3
            B=T(dx,dy,z)@Z((180 if sign<0 else 0)+angle)@X(19+33*t1-62*t2)@Y(-30*target+43*t0-58*t1+23*t2)
            length=.85+.31*phi+.26*sin(5*i+t)+.6*t0+.33*t1-.61*t3
            width=.23+.042*sin(i*2.16)+.14*t0+.26*t1-.28*t2-.04*t3
            col=['pole','sol','cedar','pollen','electrum','shale'][int(i+sign)%6]
            if f>=4025 and (i+sign)%3!=0:col='electrum' if sign==1 else 'pole'
            s.draw('sail',B,col,10,(length,width,-.16*sign,.21),(.21*target,.16,.09,.19*sin(t+i)))
    s.sheet()
    if press:press(s,f,x,y,r)
    if f>=4012:
        # The cut in the crown is a window, not a cross-faded illustration.
        s.pull()
        k=roll(f,4041,4048)
        w=2.71-1.08*e-.41*k
        s.bg('fluting','cedar',angle=-33+41*e)
        s.draw('bank',T(1.82,1.51-.76*d)@Z(166)@S(2.1,1.181),'electrum')
        s.draw('pipes',T(-1.37,-1.31+.26*c)@Z(-13)@S(2.17,.98),'pole')
        s.draw('fluting',T(-.21+.19*e,0)@Z(-21+38*d-14*e)@S(w,w*.871),'sun',mode=62,second='proof')
def eclipse(s,f):
    # A separate quiet: the image is subtracted rather than miniaturized.
    a=out(f,4051,4055)
    b=out(f,4060,4064)
    c=out(f,4064,4068)
    t=cut(f,4048,4069)
    s.start('110e35')
    s.bg('gallery','0f092b 15114f 231864 343699',angle=147-23*t)
    s.draw('iris',T(.08-.04*t,0)@Z(-26+17*t)@S(.94),'cedar',mode=72)
    s.draw('iris',T(.05,0)@Z(-18*t)@S(.794),'0a122c 21175b 332496 15a7ca',mode=72)
    for i,(k,col,theta) in enumerate([(a,'7e114c f82849 ff6a58 ffd6a2',150),(b,'c64c04 ffaa0d fffc27 fffdd7',-56),(c,'0538a3 02d1cf 67fff4 fffbea',47)]):
        if k<=0.:continue
        d=(.73+.15*i)*(1.-k)
        m=T(.05+d*cos(rad(theta)),-d*sin(rad(theta)))@Z(theta-35*(1-k))
        s.draw('iris',m@S(.929-.05*i),col,mode=71,prop=(2.51*k,))
    s.draw('pipes',T(.03,-.32)@Z(2.6*t)@S(1.81,.552),'pole',mode=66,prop=(0,-.15,.02,.083+.14*c))
    s.flat('Bay',.07,.04,.118+.21*a+.32*b+1.31*c,'fffada',angle=-3,height=.023+.086*c,mode=17)
def focus(s,f):
    a=out(f,4069,4074)
    b=out(f,4082,4087)
    c=out(f,4095,4100)
    t=cut(f,4069,4108)
    v=roll(f,4102,4108)
    x=.12-.43*a+.55*b-.21*c
    y=.14-.26*a+.23*b-.11*c
    r=1.34-.89*a+.43*b-.24*c
    s.start('100c3a')
    s.bg('ether','cerulean',angle=15+31*a-51*b+3*c)
    s.draw('bank',T(.58,-.66+.25*b)@Z(-13)@S(2.48,1.395),'milk')
    m=T(x,y)@Z(19-14*a-8*b+11*c)
    s.draw('iris',m@Z(-11+64*t)@S(r),'pole',mode=26,prop=(.11,.02))
    s.draw('stippled',m@S(r*.39),'electrum')
    s.draw('stippled',m@T(.07,.06)@S(.346*r),'void')
    for i in range(13):
        q=i/13.
        u=out(f,4069+q*8.,4075+q*8)
        s.draw('sail',m@Z(-101+11*i)@T(0,.54+.23*u+.4*b)@X(15+23*u),'sun' if i%2 else 'pollen',10,(1.3,.21,.075,.04),(.07,.11,.096,.071))
    s.pull()
    s.bg('gallery','sky' if f<4082 else 'milk',angle=-13+4*t)
    s.flat('pipes',-.51,-1.53+.57*a-.31*b,4.82,'cedar',angle=7-11*t)
    s.flat('crest',1.63,.97,3.12,'saffron',angle=193-13*t)
    w=2.47-1.52*a+1.06*b-.47*c+.52*v
    m=T(.11*sin(t*6),.067*t)@Z(-23+42*a-17*b+12*c)
    if f<4095:
        s.draw('fluting',m@S(w,.73*w),'electrum',mode=62,second='proof')
    else:
        s.draw('eyeWhite',m@S(w,.5*w),'ink',mode=23,second='proof')
        s.draw('lids',m@S(w,.5*w),'cel')
def full(s,f):
    if f<3928:organ(s,f)
    elif f<3941:bare(s,f)
    elif f<3994:ceiling(s,f)
    elif f<4048:leaves(s,f)
    elif f<4069:eclipse(s,f)
    elif f<4108:focus(s,f)
    else:iris(s,f)
if __name__=='__main__':run(full)
