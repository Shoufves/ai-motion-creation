"""Cut 2: a city folded into a breaker. The water beneath remains unbroken."""
from helio import *

def foil(s,x,y,w,a=0,p='white',burst=0,spatial=False):
    m=(screen(x,y,.24) if spatial else T(x,y))@Z(a)@S(w)
    # Broad end into the wind, tab of the aft clamp still painted vermilion.
    s.draw('Spine',m@T(.02,-.021)@Z(90)@S(.332,.52),'061438')
    s.draw('Spine',m@Z(90)@S(.332,.52),p)
    s.draw('Bay',m@T(-.31,.048)@Z(26)@S(.114,.022),'ink',mode=17)
    s.draw('flat',m@T(-.24,.11)@Z(72)@S(.067,.022),'fc4642',mode=17)
    s.draw('Bay',m@T(.17,-.055)@Z(-7)@S(.24,.033),'salt',mode=29)
    if burst:
        s.draw('Bay',m@T(.49,.106)@Z(4)@S(.67*burst,.016),'sun',mode=17)
def iris(s,f):
    # Photograph the inner sky first; only the curved eye opening can see it.
    s.start('ffeeca')
    t=cut(f,4108,4139)
    a=out(f,4108,4114)
    b=out(f,4121,4126)
    c=roll(f,4130,4139,4)
    m=T(.05-.28*a+.11*b,-.08+.09*a)@Z(11-9*a-12*b+11*c)@S(.93+.22*a+.35*b+1.96*c)
    n=m@T(.14*(1-a)-.18+.1*b, .052)
    s.bg('Azure','salt',angle=28*t)
    s.draw('citadel',m@T(.04,-.73+.17*b)@Z(6-16*t)@S(2.06,1.15),'ultra')
    s.draw('iris',n@Z(-12+42*a-6*b+37*c)@S(.739,.739),'sea',mode=26,prop=(.17-.54*a+.41*b,.03))
    s.draw('breakwater',n@T(.21+.22*b,.40+.2*c)@Z(174-11*a-16*b)@S(.79,.395),'jade')
    # Horizon anchored in the pupil as the engraved sun moves faster than the lid.
    s.draw('district',n@T(.02,-.018)@Z(12+59*b)@S(.291,.291),'sun',mode=13)
    s.draw('Spine',n@T(.19-.31*a-.22*b,-.03-.05*c)@Z(92-16*t)@S(.134,.208),'light')
    s.draw('morning',n@T(.217,.221)@Z(31)@S(.073,.088),'light',mode=14)
    s.pull()
    s.bg('morning','fff7da fff4d7 ffc292 ff8f91',angle=10-8*t)
    s.draw('bloom',T(1.63-.41*a,.85+.35*b)@Z(-52+39*t)@S(1.47,.84),'flame')
    s.draw('bloom',T(-1.34+.15*a,-.77-.12*t)@Z(169+12*t)@S(1.47,.84),'ultra')
    s.draw('eyeWhite',m@S(2,1),'white',mode=23,second='proof')
    s.draw('lids',T(.003,-.013)@m@S(2,1),'ee605b')
    s.draw('lids',m@S(2,1),'cel')
    if f>=4121:
        s.draw('petal0',n@T(.47-.25*b,-.76-.1*b)@Z(31+19*b)@S(.11,.27),'rose')
def barrel(s,f):
    # Track one rim; the camera passes a folded wall, the water garden and its hypostyle.
    t=(f-4139)/53
    beats=(4139,4152,4165,4178,4191)
    j=max(i for i,k in enumerate(beats) if f>=k)
    n=beats[j]
    hit=out(f,n,n+5,3)
    up=roll(f,n+8,n+13,3)
    progress=sum(out(f,k,k+6,3)*.55+cut(f,k,k+13)*.25+roll(f,k+8,k+13,3)*.20 for k in beats)
    bank=15-18*progress+18*sin(progress*1.5)
    x=-.46+.32*sin(progress*1.67)-.16*hit
    y=.17*cos(progress*1.76)
    w=.68-.094*j+.43*(1-hit)+.21*up
    shade=soft(f,4165,4169)*(1-soft(f,4188,4192)) if getattr(s,'polish',False) else 0.
    shadow=(x,y,rad(bank-5),shade)
    s.start('143997')
    s.bg('morning','sea',angle=bank*.53,x=.18*cos(5*t))
    s.sheet(True)
    # Distant sun pierces both raised edges. Deliberately offset the two inner vanishing lines.
    m=Z(bank)@T(-.44+.54*sin(t*4),-.07+.22*cos(t*4))
    s.draw('district',m@T(.68,.18,-8)@Z(-43*progress)@S(2.56,2.56),'sun',mode=13)
    s.draw('citadel',m@T(.037,-1.99,-6)@X(-25)@S(7.,4.),'bay')
    s.draw('breakwater',m@T(5.71-1.98*progress,-2.86,-6.9+.45*progress)@Z(17-5*progress)@S(8.,4.),'ultra')
    s.draw('breakwater',m@T(-10.+2.8*progress,2.91,-6.36+.43*progress)@Z(202-13*progress)@S(7.57,3.785),'sea')
    s.draw('citadel',m@T(-.6+progress*.67,-1.96+1.56*sin(progress),-3.1+.26*progress)@Z(18-26*progress)@Y(14)@S(4.92,2.77),
           'rose',mode=97 if shade else 0,prop=shadow)
    # Accleration has travel between drum hits. Each leaf has its own leading edge.
    for k,(z,sign,h,r,length,rot,name,palette) in enumerate([
        (1.17,-1,.17,1.22,1.78,79,'citadel','ink'),
        (-.88,1,-.44,1.17,1.89,23,'citadel','jade'),
        (-1.8,1,.75,1.39,2.46,143,'roller','sea'),
        (-3.3,-1,-.43,1.11,2.37,33,'citadel','negative'),
        (-4.85,1,.32,1.27,2.78,130,'bloom','rose'),
        (-6.,-1,.58,1.49,1.7,64,'roller','deep'),
        (-7.35,-1,-.64,1.22,2.25,9,'citadel','rose'),
        (-8.88,1,-.3,1.54,2.39,57,'citadel','sea'),
        (-10.1,1,.33,1.58,2.64,105,'roller','sun'),
        (-11.6,-1,.14,1.49,1.82,82,'citadel','ultra'),
        (-12.45,1,-.7,1.71,2.42,21,'bloom','rose'),
        (-13.9,-1,.41,1.29,2.65,93,'roller','jade'),
        (-15.4,-1,-.25,1.09,2.47,-22,'citadel','negative'),
        (-17.,1,.34,1.45,3.04,29,'citadel','ink'),
        (-18.,1,-.5,1.68,3.37,89,'roller','ultra'),
    ]):
        travel=z+progress*3.43
        if travel>7:continue
        # Fold toward the observer on one corner; alternate masonry, foam and overgrowth.
        p=m@T(sign*(r+.94-.76*t),h-.63+.67*t,travel)@Z(-sign*rot+9*sin(k+progress))@Y(31*sign)
        under=shade and name=='citadel' and palette=='rose'
        s.draw('breakwater' if name=='roller' else name,p,palette,4,
               (length,-.2+sin(k*5.+progress*.25)*.45,length*.86,k),(-.14*sign,.48*sign,.14,-.05),
               mode=98 if under else 36,prop=shadow if under else (.85,))
    foil(s,x,y,w,bank-5,'light',.5+.66*hit,spatial=True)
    s.sheet()
    # Whip the nearest sheet over the eye line only on the gust.
    for k,rot,palette,tex in [(4143,28,'rose','bloom'),(4156,-61,'cel','citadel'),(4171,22,'ink','roller'),(4186,-26,'jade','bloom')]:
        if k in (4156,4171):
            if abs(f-k)<4:
                q=(f-k)/3.
                m=T(1.82*q,1.32+.28*q*q)@Z(189+25*q)@Y(14*q)@S(2.33,1.165)
                s.draw('breakwater',m,'jade' if k==4156 else 'bay',mode=42)
            continue
        if k-3<f<k+4:
            q=(f-k)/3
            s.draw('breakwater' if tex=='roller' else tex,T(q*1.66,.26+q*1.81,2.14)@Z(rot+33*q)@Y(46-41*q),palette,4,(1.63,.08,1.3,q),(.14,.31,.1,-.16))

def breaker(s,f):
    a=out(f,4192,4199)
    b=roll(f,4203,4209)
    t=cut(f,4192,4209)
    s.start('ffd161')
    s.bg('morning','fff8d9 ffe18b f7784c e93656',angle=-19+12*a)
    s.draw('citadel',T(.37,-.38)@Z(12-18*a)@S(2.73,1.53),'rose')
    s.draw('breakwater',T(1.1-.79*a-.6*t,-.32+.26*a-.14*b)@Z(12-8*a+19*b)@S(2.81+.36*t,1.405+.18*t),'ink')
    s.draw('citadel',T(.41,.28)@Z(-25+7*a)@X(15),'negative',3,(.033+1.27*a,2.5,.86,-.7),(.15,.17,.03,.5))
    foil(s,-.54-.66*a,.08+.18*a,.39+.44*b,8+28*b,'light',1.0)
    s.draw('breakwater',T(-.84+.43*t,-1.61+.84*a+.41*b)@Z(-4-12*t)@S(-2.23,1.115),'sea')
    s.draw('bloom',T(1.86-.13*t,-.97+.24*a)@Z(174-12*t)@S(1.21,.69),'flame')

def return_light(s,f):
    a=out(f,4209,4214)
    b=out(f,4222,4228)
    t=cut(f,4209,4235)
    c=roll(f,4230,4236,3)
    s.start('fffae6')
    s.bg('morning','jade',angle=35-79*t)
    s.draw('breakwater',T(1.37-.58*t,.32)@Z(20-8*t)@S(2.84,1.42),'sea')
    s.draw('citadel',T(.28,-.66)@Z(-4-12*t)@S(2.77,1.56),'negative')
    s.draw('district',T(-.74,.04)@X(-6+11*a)@Z(15-28*t),'flame',6,(.3+1.18*a,3.8,.79,.14),(-.58,.03,.04,.21))
    s.draw('citadel',T(-.74,.04)@X(-6+11*a)@Z(15-28*t),'ultra',6,(.3+1.18*a,3.8,.56,.31),(-.58,.03,.04,.21))
    # Reflection of her back, kept within the large print. The same opening as the first study.
    if f<4222:
        m=T(.12+.19*a,-.274+.054*a)@Z(-8+9*a)@S(-1.93,.822)
    else:
        m=T(1.09+.29*b+.44*c,-.09-.01*c)@Z(-5+6*b)@S(-2.57-.11*c,1.096+.05*c)
    v=m@np.array([.811,.015,0,1.])
    x,y=v[:2]
    s.bg('morning','fff6e4 b9ecea fff9d3 ffd068',angle=13-17*t,mode=43,prop=(x+.03,y-.072,.12-.08*b,0.))
    if f>=4222:
        M=T(x,y+.155)@Z(-8+19*t)
        s.draw('district',M,'sun',6,(-.15,3.11+1.1*b,.64+.53*c,.061),(.44,.09,.14,.18))
        M=T(x+.05+.08*c,y+.33+.11*b)@Z(17+29*b+21*c)
        s.draw('district',M@S(.38),'flame',mode=13,prop=(.43,))
        s.draw('citadel',M@Z(33)@S(.27),'cel',mode=14)
        s.draw('morning',M@Z(-52*b)@S(.19),'sea',mode=14)
    else:
        s.draw('Spine',T(x,y+.095)@Z(89+22*a)@S(.09,.149),'rose')
    s.draw('Thread',T(.016,-.009)@m,'f94644')
    s.draw('Thread',T(-.013,.008)@m,'fdf7d5')
    s.draw('Thread',m,'salt' if f<4222 else 'white',mode=95 if getattr(s,'edition',False) else 39)
    s.draw('bloom',T(1.3-.42*t,-1.53+.81*a-.71*b)@Z(-3+24*t)@S(1.6,.90),'rose')

def delta(s,f):
    a=out(f,4235,4240)
    j=out(f,4247,4251)
    b=out(f,4256,4259)
    c=out(f,4268,4273)
    t=cut(f,4235,4283)
    n=(a+out(f,4240,4244)*.38+j+out(f,4251,4254)*.29+b+.19*out(f,4259,4262)+.3*out(f,4262,4265)+c+.46*out(f,4274,4278)+.59*out(f,4279,4283))
    snap=roll(f,4277,4283,2)
    x=-.82+.35*a+.84*j-.77*b-.26*c-.47*snap
    y=-.27+.16*a-.22*j+.49*b-.15*c+.13*snap
    s.start('131135')
    s.bg('Chasm','bay',angle=67-13*n,x=.38*sin(n),y=-.37*cos(n))
    m=T(x,y,-.25+.25*b)@X(78*snap)@Z(-12+32*a-54*j+44*b-27*c+17*snap)@Y(-28+18*a-9*b)@X(28-58*j+36*b)
    s.sheet(True)
    # Like turning a folio inside out, expose its several different coastlines.
    for i,(tex,col,bias,phase,rr,h,slope) in enumerate([
        ('district','rose',-1.5,-2.38,1.19,.44,1.18),
        ('citadel','jade2',-.91,-2.14,1.1,.69,1.71),
        ('roller','ink',-.44,-1.16,1.17,.49,1.51),
        ('morning','lemon',-.25,-.77,.89,.19,1.64),
        ('citadel','negative',-.1,-.12,.87,.39,1.68),
        ('bloom','flame',.34,.05,.89,.39,1.16),
        ('roller','sea',.28,.74,.87,.3,1.53),
        ('district','peach',.61,1.07,.57,.23,1.19),
        ('citadel','bay',.29,1.76,.56,.42,.84),
        ('morning','white',.67,2.05,.43,.118,.88)
    ]):
        u=phase+.46*n+.11*sin(f*.19-i)
        angle=2.43+.79*sin(2.7*t+i*.89)+.34*n
        # pull every ink towards the outgoing light in reverse printing order
        fold=out(f,4255+(9-i)*2,4279+(9-i)*.3,2)
        radius=rr*(1.+.23*sin(i+1.5*n))*(1.-.84*fold)
        A=m@T(.15*n*i/10.,0,bias)@X((i-5)*7+28*sin(n+i)-24*fold)@S(1.53+.64*a-.77*j+.59*b,1.61*(1-.45*fold),1.)
        s.draw(tex,A,col if fold<.74 else 'salt',6,(u,angle,radius,h*(1.-.76*fold)),(slope+.08*n,.19-.05*i,.05,.87*i),mode=37,prop=(.93,))
    s.sheet()
    if f<4256:
        # A hollow cut in place of a superimposed craft.
        s.draw('morning',T(x,y)@Z(18*n)@S(.26-.051*j),'sun',mode=13)
        foil(s,x,y,.45-.2*j,12-7*t,'light',0)
    else:
        for i,pal in enumerate(['sea','rose','jade','sun','light']):
            k=out(f,4256+3*i,4261+3*i,3)
            if k<.005:continue
            M=T(x+.02,y-.06,i*.06)@Z(28-i*11-13*c)@X(i*7-11)
            s.draw('breakwater',M@T(.83*c,0)@X(12+59*c)@S(1,-1,1),pal,6,(-2.89+.64*i+.19*n,2.07+.11*i,.48+.87*k-.58*c,.21-.09*c),(.34+.21*n,.3,.18,.42*i),mode=37,prop=(.91,))
        foil(s,x,y, .42+.21*b-.24*c-.13*snap,16-12*c,'light',0)
        if f>=4274:
            s.flat('Bay',0,0,2*W,'light',height=2,mode=38,prop=(x,y,3.68,.039+.027*snap))
def hush(s,f):
    j=out(f,4283,4292)
    t=cut(f,4283,4320)
    s.start('fffff5')
    s.tex('BayRaw')
    s.flat('BayRaw',-.034*t,-.028,4.63,'salt',height=2.604,mode=27,prop=(.21*t,))
    x=-.86-.07*j-.41*t;y=.151-.015*t
    m=T(x,y)@S(.16)
    s.draw('Spine',T(x,.037+.008*t)@Z(-92)@S(.043,.12),'salt',mode=22,second='Bay')
    s.flat('Bay',x+.83,.058,1.989,'light',angle=.03,height=.024,mode=17)
    s.flat('Bay',x+.46,.049,1.23,'salt',angle=-.8,height=.034,mode=17)
    foil(s,x,y,.31-.064*j+.019*t,-3+7*t,'white',1)
    s.flat('Bay',x+.87,y+.026,1.62,'fffce7',angle=1,height=.007,mode=17)
def sequence(s,f):
    if f<4139:iris(s,f)
    elif f<4192:barrel(s,f)
    elif f<4209:breaker(s,f)
    elif f<4235:return_light(s,f)
    elif f<4283:delta(s,f)
    else:hush(s,f)

if __name__=='__main__':
    if not (ART/'BayRaw.png').exists():stow('BayRaw',read(R/'02/Final02/Art/Bay.png'))
    run(sequence)
