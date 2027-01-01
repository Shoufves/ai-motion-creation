"""Instead of stopping the whole frame, the carriage jambs brake individually."""
from press import *

def relay(s,f):
    a=out(f,8985,8995,2.9)
    b=out(f,8994.6,9004,2.8)
    c=out(f,9003.5,9013,2.4)
    d=soft(f,9012,9022)
    e=roll(f,9015,9021,1.68)
    k=hit(f)
    x=-.61+.32*a+.44*b-.21*c-.24*d
    y=.043-.24*a+.33*b+.115*c-.185*d
    angle=-46+49*a-4*b+12*c
    # A cloud becomes the old roof of the train. The graphic hinge is the same height as the last joist.
    s.start(INK)
    s.bg('Press',LACE,angle=angle,x=-.25*a+.27*b,size=1.09+.43*b,mode=41,prop=(.39,))
    for i in (-1,1):
        m=T(x,y)@Z(angle+180*(i>0))@T(0,-.028-.35*a-.56*b-1.22*c)
        s.draw('citadel',m@T(0,.29)@S(2.94,.71,1),MORNING if i>0 else MINT)
        s.draw('spill',m@S(3.4,.81,1),MINT if i>0 else ROSE)
        s.draw('district',m@T(0,-.97)@S(3.4,.97,1),DUSK)
        s.draw('flat',m@T(0,.29)@S(3.4,.019,1),WHITE)
        s.draw('flat',m@T(0,.212)@S(3.4,.008,1),ROYAL)
        blade(s,m,(.23,0),6.,.148,0,WHITE)
    if f>=8995:
        bend=.45+.66*b
        m=T(x-.86*d,y+.17*d)@Z(angle+2-13*d)@S(1.-.32*d)
        s.draw('stem',m@T(0,-.039)@S(1.31*bend,.747*bend,1.)@T(.368,.154),INK)
        s.draw('stem',m@S(1.31*bend,.747*bend,1.)@T(.368,.154),PALE,mode=41,prop=(.18,))
    if f>=9004:
        t=soft(f,9003,9012)
        for j in range(2):
            q=Z(8+180*j)@T(0,-2.34+1.37*t)
            s.draw('citadel',q@S(2.41,.74,1),MORNING)
        petal(s,x+.17*(1.-d),y+.10*(1.-d),.43*c+.22*d,-34+12*d,32*e,.39,True)
    s.pivot=x,y
    s.flying=(.1*e,.0,.144*(1.-a),-.09*(1.-a))
    s.detune=1.2*(1-a)

def rail(s,f):
    a=run(f,20,4)
    b=soft(f,9021,9039)
    c=soft(f,9039,9057)
    k=hit(f)
    x=-.32+.68*sin(pi*a)-.05*c
    y=.04+.31*sin(pi*a*1.55)-.09*a
    phi=11.-16*b+2*c
    s.start(WHITE)
    s.bg('Carriage',ULTRA,angle=phi,x=-.29*b-.27*c,size=1+.82*b+1.29*c,mode=41,prop=(.16,))
    s.pull()
    s.print('glazing',dict(card='proof',cloud='morning',sky='Press',town='citadel'),
            pivot=(x,y),cue=(a,b,c,k),phase=rad(phi))
    petal(s,x,y,.62+.35*b-.11*c,-27-55*b-57*c,32-73*b+84*c,.58,True)
    s.pivot=x,y
    s.detune=.41+.47*k
    s.flying=(.026+.064*k,.0,0.,.0)

def memory(s,f,key,j):
    nx=(-.28,.064,.22,.38,.46)[key]
    ny=(-.25,.046,.1,.19,.12)[key]
    # Occupy the same plane as its former traveller, with a drifting picture inside the frozen matte.
    s.start(INK)
    if key==0:
        s.bg('Lens','011433 184d99 75edf5 fffff0',-6+3*j,x=-.08-.1*j,size=1.13)
        s.flat('stem',nx,ny,3.28,COLD,6+7*j,offset=(.316,.577),mode=41,prop=(.13,))
        s.flat('crest',-1.4,.72,2.76,OPAL,157.)
    elif key==1:
        s.bg('ether',GHOST,8-9*j,x=.16-.13*j,size=1.36)
        s.flat('citadel',0,-.37,4.8,ULTRA,18.-13*j)
        s.flat('citadel',.06,.8,4.45,ROSE,204.-23*j)
        m=T(nx,ny)@Z(4+18*j)
        s.draw('broadside',m@S(1.44,.65,1.),MORNING)
        s.draw('clasp',m@S(1.44,.65,1.),ROSE)
    elif key==2:
        s.bg('Bay',MINT,4*j,x=-.09*j)
        for i in (-1,1):
            m=T(nx,ny)@Z(-13.+18*j+180*(i==1))
            s.draw('roller_full',m@T(.12,-.48)@S(1.75,.729,1.),ULTRA if i<0 else ROSE)
        s.flat('brine',nx,ny,2.27,MINT,191.)
    elif key==3:
        s.bg('ether',DUSK,27.-24*j,x=.12)
        for i in range(3):
            m=T(nx,ny)@Z(120*i-13+21*j)
            s.draw('@FrostA',m@T(0,.71)@S(.61,.86,1.),[MINT,OPAL,ROSE][i])
        s.flat('stippled',nx,ny,1.2+.17*j,GHOST)
        s.flat('stippled',nx,ny,.74+.17*j,ROYAL)
        spark(s,nx,ny,.31,WHITE,4,-1.3)
    else:
        s.bg('ether',NAVY,4.-2*j)
        s.flat('crest',1.,.92,3.71,MINT,181)
        s.flat('crest',-1.41,-1.07,3.39,ULTRA,3)
        m=T(nx,ny-.37)@Z(-16+27*j)@S(1.81,1.087,1.)@T(-.30,-.148)
        s.draw('turn2',T(0,.017)@m,OPAL)
        s.draw('turn2',m,'040923 122654 468ebe b6ffff',mode=19,second='@Filament',prop=(nx,ny))
    s.snapshot('$memory'+str(key))

def carriage(s,f):
    events=(9057,9074,9092,9105,9118,9127)
    anchors=[(-.39,-.36),(-.28,-.22),(.064,.016),(.22,.1),(.33,.16),(.38,.12)]
    k=max(j for j,t in enumerate(events[:-1]) if f>=t)
    begin,end=events[k:k+2]
    q=cut(f,begin,end)
    a=.42*q+.58*out(f,begin-.8,begin+6.,2.04)
    e=roll(f,9119,9127,1.5)
    speed=run(f,24,8)
    i=hit(f)
    theta=5+8*sin(3.4*speed)-9*sin(6.28*speed)+23*e
    x,y=np.array(anchors[k])*(1.-a)+np.array(anchors[k+1])*a
    x+=.065*sin(q*pi)
    y+=.113*sin(q*pi)
    scroll=-.71+.71*out(f,9056.,9062,2.18)
    for j in range(1,5):
        p=events[j]
        scroll+=.56*out(f,p-3.9,p+4.6,1.91)+.44*soft(f,p-8.,p+7.)
    for j in range(5):
        memory(s,f,j,cut(f,events[j]-7,events[j+1]+8))
    s.print('print',dict(early='$memory0',vessel='$memory1',wave='$memory2',
             high='$memory3',palm='$memory4',ribs='district',inprint='Press'),
             cue=(scroll,speed,e,i),phase=rad(theta))
    petal(s,x,y,(.57+.1*i+.041*k)*(1.+1.1*e),-139-49*k-49*a-54*e,
          59*cos((k+a)*1.6),.49,True)
    # Fast outside wires; a memory window may pause, but there is still a passing world.
    A=Z(theta)
    for j in range(3):
        t=run(f,24+j*2,3)
        if t>0. and t<1.:
            m=A@T(3.13-6.36*t,0)@Z(-15+9*j)
            s.draw('Spine',m@T(-.032,0)@S(.32,1.58,1),WHITE)
            s.draw('Spine',m@S(.32,1.58,1),DUSK)
            s.draw('flat',m@T(.04,0)@S(.011,2.61,1),MINT)
    s.pivot=x,y
    s.flying=(.048*i+.023,.015*i,.061*e,0.)
    s.detune=i*.58

def route(s,f):
    if f<B[20]:relay(s,f)
    elif f<B[24]:rail(s,f)
    else:carriage(s,f)
