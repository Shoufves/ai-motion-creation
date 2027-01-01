from press import *

def pressure(s,f):
    z=out(f,8845,8853,2.36)
    j=out(f,8854,8860,2.56)
    k=out(f,8861,8866,2.7)
    crush=soft(f,8864,8872)
    x,y=SEAM
    s.start(INK)
    s.print('pressing',dict(previous='impact',town='district',fibre='@Glaze'),
            focus=(x,y),bend=(z*(1.-j),j,k*(1.-crush),j),tmp=0.)
    offset=.52*z*(1.-j)-.20*j
    y+=offset*cos(rad(8))
    x-=offset*sin(rad(8))
    # In this impression the familiar stem stops, but the plates on its sides keep sliding.
    if f>=8855:
        width=1.45*j+2.54*k-.38*crush
        s.flat('stem',x,y,width*.97,ROUGE,8,offset=(.316,.577))
        s.flat('stem',x,y,width,COAST if f<8863 else OPAL,8,offset=(.316,.577),mode=41,prop=(1.-k*.37,))
    for i in range(12):
        t=out(f,8845+i%4,8860+i%4,2.4)
        a=(i%2)*180+7+cos(i*22.)*24*(1.-crush)
        r=(.56+.083*i)*t*(1.+.87*j)
        m=T(x,y)@Z(a)@T(r,0)
        blade(s,m,(0,0),(.52+.11*i)*z,.014+.022*sin(i*4)**2,0,[MINT,ROSE,OPAL][i%3])
    if f<8863:
        spark(s,x,y,.123+.047*(1.-z)-.075*j,SURF,6.-14*j,1.19-.51*z+.37*j)
        spark(s,x,y,.096+.047*(1.-z)-.063*j,WHITE,6.-14*j,1.07-.33*z+.33*j)
    else:spark(s,x,y,.063-.041*crush,CREAM,0,1.82)
    s.flying=(0.,.03*(1.-z),.14*hit(f,0,2),.004)
    s.detune=1.43*hit(f,0,2)
    s.pivot=x,y

def burst(s,f):
    a=run(f,3,5)
    b=out(f,B[3]-.45,B[4],2.5)
    c=out(f,B[4]-.4,B[5]+4,3.4)
    d=soft(f,B[5],B[7])
    e=roll(f,B[6],B[8],2.27)
    x=.249-.36*c+.12*e
    y=-.1+.07*b+.08*c-.18*e
    angle=8-24*b+38*c-14*d
    radius=.67+.4*b+.22*c+1.7*e
    sky(s,f,DUSK,x,y,angle,.84)
    for i in range(2):
        p=T(x,y)@Z(angle+180*i)
        m=p@T(.1,-.13-.17*b-.86*c-.7*d)
        s.draw('citadel',m@T(0,0.09)@S(2.95,.91,1),ROSE)
        s.draw('citadel',m@S(2.94,.91,1),COAST if i else LACE)
        s.draw('spill',p@T(.06,-.46-.27*b-.86*c-.7*d)@S(2.56,.26,1),MINT if i else ROSE)
        for j in range(5):
            s.draw('@Filament',m@T(.0,.035*j)@S(3.13,.003+(.017 if j==1 else .0),1),[WHITE,ROSE,SURF,COLD,PALE][j])
    # The narrow imprint tears out into genuine folded leaves.
    parent=T(x,y,.08)@Z(angle-12*d)@X(66*(1-b)+9+36*d)@Y(-13+31*c-6*d)
    for side in (-1,1):
        for j in range(3):
            time=out(f,8871+j*3,8885+j*3,2.1)
            m=T(x,y)@Z(angle+side*(14+21*j)+180*(side>0))@S(time)
            s.draw('@Bolt',m@Z(79)@T(0,1.08)@S(1.52,1.2,1.),[MINT,ROSE,PAPER][j])
    scatter(s,f,x,y,angle,.53+.32*b+.63*c,20,d)
    spark(s,x-.08*d,y,.14+.05*hit(f),WHITE,-12,1.66)
    s.sheet(True)
    bloom(s,parent,radius,.44+.54*b,[ROSE,COLD,SAKURA,MINT,SAKURA],rot=-11+28*a,
          tear=.07*c+.11*d,burst=.14*d)
    s.sheet(False)
    if f<B[5]:
        spark(s,x-.042*c,y-.046*b,.056+.049*b-.091*c,CREAM,angle,1.77-.71*c)
    s.pivot=x,y
    s.flying=(0.,.0,.04+.18*hit(f)+.25*e,-.063*(1.-b))
    s.detune=hit(f)
def route(s,f):
    if f<B[3]:pressure(s,f)
    elif f<B[8]:burst(s,f)
    else:
        from city import xylem
        xylem(s,f)
