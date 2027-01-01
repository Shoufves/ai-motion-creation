"""Revised projection after Heliograph. Do not touch the original study."""
from take import *

def slit(s,x,y,theta,r,colour='561670 187fff 84ffef fffde1'):
    s.flat('morning',0,0,2*W,colour,height=2,mode=20,prop=(x,y,theta,r))

def seize(s,f):
    t=cut(f,3665,3693)
    j=out(f,3665,3670)
    u=out(f,3674,3679)
    v=out(f,3683,3687)
    k=roll(f,3689,3693)
    w=roll(f,3671,3674)
    s.start('091230')
    if f<3674:
        s.bg('Chasm','ultra',angle=112-23*j)
        s.flat('citadel',.19,1.22-.77*j+.14*w,5.5,'rose',angle=172+12*j)
        s.flat('district',.01,.15,2.6+.52*j,'sun',angle=54+17*j,height=2.6+.52*j,mode=13)
        m=T(-.07,.075,-.03)@X(-29+32*j)@Z(-122+50*j)@S(.86+.08*j+.27*w)
        bloom(s,m,.26+.14*j,t,1,iris=1)
        hand(s,-.22,-.39,3.54+.28*w,-2+6*j,2,'white','district',.6)
        slit(s,-.26,.036,.38,.112-.077*j)
    elif f<3683:
        # The sky rolls off the latch into the shape of the thumb.
        s.bg('Chasm','jade',angle=-9-38*u)
        s.flat('citadel',-.96,.61,5.15,'ultra',angle=237+11*u)
        s.flat('citadel',.99,-.72,4.93,'deep',angle=42-13*u)
        s.draw('district',T(-.22,.17)@X(39)@Z(22-54*u),'sun',3,(-1.9,4.68,.89,.6),(-.37,.06,.34,1.08))
        hand(s,-.08,-.58,6.14+.51*u,-8+13*u,2,'noir','basin',.43)
        slit(s,-.25,.15,.47,.06-.035*u,'920641 ff4537 ffdb36 fffff6')
    else:
        s.bg('morning','negative',angle=172-27*v)
        s.flat('citadel',0,-1.18+.52*v,5.43,'dusk',angle=17)
        m=T(-.31,.04)@Z(41-15*v)
        s.draw('district',m@T(.01,1.23-.15*v),'rose',3,(3.0,3.61,1.52,.79),(-.48,.14,.29,2.8))
        s.draw('Depth',m@T(.01,-1.39+.25*v),'sea',3,(-.25,3.74,1.57,.85),(.23,.35,.29,4.3))
        hand(s,-.44,-.97-.27*v,9.61+.7*v,-4-8*k,2,'white','Chasm',.72)
        slit(s,-.36,.09,.43,.12-.103*v+.062*k,'ca1448 ff6713 fff262 fffff4')

def project(s,f):
    a=out(f,3693,3699)
    b=out(f,3700,3706)
    t=cut(f,3693,3718)
    h=roll(f,3711,3718)
    x=-.5+.23*a+.49*b-.26*h
    y=-.22+.43*a-.08*b+.02*h
    lightx=-.28-.61*a-.36*b-.67*h
    lighty=-.13-.3*a-.15*b-.31*h
    s.start('08113e')
    s.bg('district','ultra',-48+14*t)
    m=T(x,y)@Z(43-49*a-19*t-37*b)@X(-32+45*a+13*b)@S(.65+.35*a+.31*b+.33*h)
    bloom(s,m,.24+.24*a+.31*b+.12*h,t*1.9,2,iris=1)
    s.pull()
    preserve=soft(f,3700,3704) if getattr(s,'edition',False) else 0.
    s.bg('Chasm','salt',angle=-12-18*a+12*b+44*h,mode=16,second='proof',
         prop=(lightx,lighty,.48+.14*a-.39*b,.06+.35*a+1.23*b+2.4*h),
         fx=(preserve,1.+.24*b+.3*h,x,y))
    s.flat('citadel',.32,-1.51+.56*a-.39*b-.46*h,5.26,'noir',angle=-15+9*b)
    hand(s,lightx-.075,lighty-.23,2.22+.49*t,5-17*t,2,'cel','morning',.39)
    slit(s,lightx-.05,lighty-.035,.48+.14*a-.39*b,.022+.018*b,'fe4247 ffac13 fff585 fffef0')

def city(s,f):
    a=out(f,3731,3736)
    b=roll(f,3737,3744,3)
    t=cut(f,3731,3744)
    s.start('161335')
    s.bg('Chasm','ultra',angle=24+48*a+17*b)
    s.flat('morning',-.22,.24,3.53,'sun',angle=31-45*a,height=2.46,mode=17)
    m=T(.28,.63+.32*b)@Z(-1-46*t)@X(48+12*a)@Y(-12)@S(1.19-.33*a+.33*b)
    bloom(s,m,.81+.14*a,2.83+t,1,iris=1)
    # Two arcades approach from below. The dark cornice projects against the bright field.
    s.sheet(True)
    for i in range(4):
        sign=1 if i%2 else -1
        p=(i//2)
        m=T(sign*(1.0+.46*p+.57*b),-.95-.31*p-.52*b,-.75+1.59*p+.51*a+.91*b)@Z(sign*(31+12*p+10*t))@X(-36)
        s.draw('citadel',m,'jade' if not p else 'deep',4,(1.62, .35,1.53,.15+p),(.12*sign,.36*sign,.02,.05))
    s.sheet()
    s.flat('citadel',.07,-1.34+.37*a-.51*b,5.95,'noir',angle=-8-10*t)
    

def cutout(s,f,cel='Decision'):
    j=out(f,3744,3749)
    u=roll(f,3751,3757)
    t=cut(f,3744,3767)
    k=out(f,3757,3762)
    b=roll(f,3762,3767,3)
    s.start('f7f0d1')
    if f<3757:
        s.bg('morning','a1f3e4 c3fff6 fffda7 fff6c6',angle=24-24*j-58*u)
        s.flat('citadel',.73,-1.2+.57*j+.23*u,4.45,'jade',angle=15-13*j)
        s.pull()
        s.bg('district','071333 072058 033489 164ab4',angle=28-26*j+56*u)
        s.flat('bloom',1.82-.25*j,.54,2.85,'rose',angle=-72-13*j)
        s.flat('bloom',-1.6+.15*j,-.72,3.35,'flame',angle=201-16*u)
        g=T(-.91+.64*j-.6*u,-.31+.37*j+.32*u)@Z(-39+32*j+11*u)@S(1.94-1.03*j+1.64*u)
        s.draw(cel,g@S(1.51,1),'ff941e')
        s.draw(cel,g@S(1.5,1)@T(-.009,.009),'fff6df')
        s.draw(cel,g@S(1.5,1)@T(-.014,.012),'light',mode=23,second='proof')
    else:
        s.bg('Azure','ffd474 ffa35b fff4c1 fff3d3',angle=-146-34*k)
        s.flat('citadel',-.15,.75-.18*k,5.37,'rose',angle=195-15*k)
        s.flat('citadel',-1.75+.85*k,.24,5.81,'ultra',angle=-70-19*k)
        s.flat('citadel',1.74-.71*k,.04,5.75,'ultra',angle=65+22*k)
        s.flat('citadel',.88,-1.36-.56*k,6.8,'deep',angle=11-7*k)
        w=4.38-2.51*k-.59*b
        s.flat(cel,-.12+.29*k,.02,w,'101232',angle=-198+17*k)
        s.flat(cel,-.12+.29*k-.017,.02+.008,w,'deep',angle=-198+17*k,mode=3,second='Chasm',prop=(.32,))

def suspension(s,f,cel='Decision'):
    j=out(f,3767,3771)
    k=out(f,3770,3775)
    h=out(f,3779,3782)
    v=out(f,3783,3787)
    t=cut(f,3767,3788)
    s.start('fff5d2')
    y=-.339+.04*t
    x=.118-.128*j+.078*t
    # Two distant cities do not cross the clear space under the sky.
    s.bg('morning','b2e7eb f1fcd8 fffbe1 fff5cf',angle=180,x=-.1*t)
    s.flat('citadel',0,.81-.25*j,4.4,'sea',angle=180)
    s.flat('bloom',-1.92+.11*k,.61,2.28,'ultra',angle=-129-7*t)
    s.flat('bloom',1.92-.09*h,.75,2.21,'rose',angle=-60+8*t)
    s.flat('bloom',-1.88+.12*h,-.64,2.22,'jade',angle=206-5*t)
    s.flat('bloom',1.97-.14*v,-.32,2.22,'ink',angle=4+3*t)
    w=1.36-.252*j-.066*t
    a=y+.393+.029*k-.04*h
    m=T(x,a)@Z(180)@S(w*.5,w/3.)
    s.draw(cel,T(-.006-.011*k+.011*h,.007)@m,'ff6254')
    s.draw(cel,m,'071637')
    s.flat('Bay',0,0,2*W,'bay',height=2,mode=15,prop=(y,))
    s.draw(cel,T(x,y-(a-y))@Z(180)@S(w*.5,-w/3.),'296ed1 63b5ee 8bede6 fcfad8',mode=22,second='Bay')
    for i,o in enumerate([k,h,v]):
        if o>0:
            dx=[-.28,.36,.04][i]
            s.flat('Bay',x+dx*o,y-.054-o*(.081+.069*i),.015+o*[.92,1.5,3.68][i],['fff7a8','ffae77','f9fff9'][i],height=.044-.026*o,mode=17)

def heliograph(s,f):
    if f<3647:orbit(s,f)
    elif f<3665:projector(s,f)
    elif f<3693:seize(s,f)
    elif f<3718:project(s,f)
    elif f<3731:antiphon(s,f)
    elif f<3744:city(s,f)
    elif f<3767:cutout(s,f)
    else:suspension(s,f)

if __name__=='__main__':run(heliograph)
