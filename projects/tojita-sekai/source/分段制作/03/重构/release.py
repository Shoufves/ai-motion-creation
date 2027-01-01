"""Crescent against counterform, printing pass and full broadside release."""
from tide import *
def crescents(s,f):
    j=out(f,4235,4240)
    v=out(f,4240,4245)
    b=roll(f,4243,4248,3)
    u=cut(f,4235,4248)
    x=-.64+.52*j+.13*b
    y=.32-.27*j-.02*b
    s.start('111643')
    s.bg('morning','deep',angle=-33+19*j)
    s.flat('citadel',-.28,-.94+.56*j,4.88,'sea',angle=-23+12*j)
    s.flat('breakwater',0,1.41-.66*j,4.96,'ultra',angle=174-11*j)
    # Reversed sides of the amber bite. No texture is stretched in the sliver.
    r=.62+.36*j+.63*b
    a=-88+44*j+32*v
    m=T(x,y)@Z(a)
    s.draw('Azure',m@S(.71*r),'bay',mode=14)
    s.draw('citadel',m@T(0,-.07)@S(.72*r),'light',mode=14)
    s.draw('district',m@T(.28*(1-v),-.11)@Z(94-34*u)@S(1.22*r),'flame',mode=44,prop=(.54,-.09,.86,.08))
    s.draw('breakwater',m@T(.5-.28*j,-.07)@Z(-3+32*j)@S(r*1.86,.93*r),'jade',mode=47)
    s.draw('district',m@T(.13,-.13)@Z(235+53*v+17*b)@S(.93*r),'negative',mode=44,prop=(.47,.17,.94,.91))
    s.draw('morning',m@T(.012,.024)@Z(258+53*v)@S(.69*r),'sun',mode=44,prop=(.28,.26,.97,.04))
    s.draw('bloom',T(1.78+.15*j,.84-.31*v)@Z(-129+15*v)@S(1.71,.966),'rose')
    s.draw('bloom',T(-1.92+.36*v,-.97+.18*j)@Z(194+21*b)@S(1.52,.877),'jade')
    foil(s,x,y,.28+.15*v+.26*b,-5+23*j-18*v,'light')
def throat(s,f):
    a=out(f,4248,4252)
    b=roll(f,4252,4256)
    x=-.13+.14*a
    y=-.02+.04*a
    s.start('fbfbd5')
    s.bg('morning','warm',angle=19-19*a)
    d=.98-.85*a-.09*b
    s.draw('breakwater',T(-.21-.48*a,1.23+d)@Z(172+10*a)@S(3.26,1.63),'sea')
    s.draw('citadel',T(.48,1.52+d*.77)@Z(208-24*a)@S(2.85,1.61),'rose')
    s.draw('district',T(-1.19,-1.29-d)@Z(18+9*a)@S(2.24,1.26),'rose',mode=44,prop=(.4,.55,.96,.12))
    s.draw('citadel',T(.19*a,-.48-d)@Z(-9+4*a)@S(2.23,1.26),'ultra')
    s.draw('breakwater',T(1.31-.18*a,-.79-d*.69)@Z(18-16*a)@S(2.1,1.05),'jade')
    s.draw('morning',T(-.76,1.2+d)@Z(102)@S(1.33),'sun',mode=44,prop=(.28,.2,.97,.04))
    s.draw('citadel',T(-.34,-.94-d)@Z(-3+5*a)@S(3.45,1.93),'cel')
    w=.64-.25*a+.08*b
    if getattr(s,'edition',False) and f>=4250:
        notch=out(f,4249.6,4251.6,2)
        m=T(x,y)@Z(10-10*a)@S(w)
        s.draw('Spine',m@T(-.044,.023)@Z(90)@S(.332+.138*notch,.52+.103*notch),'061444')
        s.draw('Spine',m@T(.053,-.067)@Z(90)@S(.39,.61),'061444')
    foil(s,x,y,w,10-10*a,'white')
def porcelain(s,m,w,power,tail=0.,reg=0):
    v=m@S(w*.5,w*.225,1.)
    if tail>0:
        base=m@T(.28*w,-.036*w)
        s.draw('brine',base@Z(-5)@S(.25*w+.69*tail,.098*tail)@T(1,0),'095fb0 39c9ea ffa556 fff6d1')
        s.draw('brine',base@Z(1.3)@S(.41*w+1.45*tail,.11*tail)@T(1,0),'6caaee b4eafb f1f6fe fffff4')
    s.draw('broadside',T(-.008*w,-.012*w)@v,'061549')
    s.draw('broadside',v,'04163f 1d5ec6 b9e2ff fffbed' if not reg else '0b1e67 379dce fff2c7 fffff7',mode=50,prop=(power,))
    s.draw('clasp',v,'f01230 961344 ff6e28 fdd79e')
def register(s,f):
    # Five physical carriers pass the seam from alternating sides and leave an impression.
    t=cut(f,4256,4271)
    pulses=[out(f,k-.2,k+2.4,3) for k in (4256,4259,4262,4265,4268)]
    j,b,h,k,e=pulses
    x=.06+.37*t
    y=.02+.062*t
    d=.77+.39*j+.66*b+.57*h+1.24*k+2.95*e
    theta=8-14*j+7*b+12*h-15*k
    s.start('0b1549')
    s.bg('Chasm','deep',angle=-43+19*t)
    s.draw('breakwater',T(-.2-.26*t,1.12-.33*j)@Z(173-8*t)@S(3.27,1.635),'sea')
    s.draw('citadel',T(-.63,-.41-.4*t)@Z(7-18*t)@S(3.36,1.89),'ultra')
    planes=[
        ('district','sun',-1.9,1.1,-22,2.1),
        ('breakwater','jade',1.87,-.79,11,1.94),
        ('citadel','rose',-1.59,-1.15,55,2.49),
        ('bloom','flame',2.08,.9,207,1.85),
        ('morning','negative',-1.3,.52,9,2.14)]
    for i,(tex,p,cx,cy,angle,width) in enumerate(planes):
        w=pulses[i]
        if w<.005:continue
        tail=out(f,4258+3*i,4264+3*i)
        M=T(x,y)@Z(theta)@T(cx*(1.-.37*w+.69*tail),cy*(1.-.41*w+.49*tail))@Z(angle-22*w)
        if i==0:s.draw(tex,M@S(width),p,mode=44,prop=(.41,-.21,.91,.2))
        if i in (1,2,3):s.draw(tex,M@S(width,width*.54),p)
        if i==4:s.draw(tex,M@S(width),p,mode=44,prop=(.57,.22,.93,.24))
    # Each impact knocks a different layer into the common silhouette.
    m=T(x,y)@Z(theta)
    for i,col in enumerate(['0d1a46','02bcd1','fa2e57','ffbf15','f6ffea']):
        amount=pulses[i]
        if not amount:continue
        drift=1-pulses[min(i+1,4)] if i<4 else 0.
        s.draw('broadside',m@T(-.015*amount,(-1)**i*drift*.152)@Z((-1)**i*drift*13)@S(.522*d,.24*d),col)
    porcelain(s,m,d,.05+.14*b+.23*h+.63*k,reg=1)

def throw(s,f):
    # A full side elevation cuts in on the drum roll. Air, sky wall, water and ribs all have
    # different departures; the silhouette clears the frame just before the long lens.
    t=cut(f,4271,4283)
    kick=out(f,4271,4275,3)
    coast=cut(f,4274,4283)
    hit=out(f,4275,4279,2)
    release=cut(f,4278,4283)
    x=1.04-.98*kick-.61*hit-.63*release
    y=-.04+.14*hit+.04*release
    a=.17+.76*coast+.88*coast**2
    s.start('121344')
    s.bg('Chasm','ink',angle=14-13*t,x=a-.35)
    s.draw('citadel',T(-1.21+.94*a,-.69+.08*t)@Z(7-5*t)@S(3.57,1.98),'negative')
    s.draw('breakwater',T(-1.48+1.44*a,.86-.47*t)@Z(172+5*t)@S(2.96,1.48),'bay')
    s.draw('bloom',T(-.53+2.23*a,-.91+.32*hit)@Z(199+7*kick)@S(2.06,1.14),'rose')
    s.draw('breakwater',T(-.48+2.62*a,-1.28+.14*t)@Z(7+5*t)@S(2.24,1.12),'jade')
    s.draw('citadel',T(-.69+3.6*a,.99+.28*t)@Z(175-9*t)@S(2.85,1.62),'rose')
    w=4.86-2.27*kick-1.56*hit-.61*release
    m=T(x,y)@Z(-6+6*t)
    porcelain(s,m,w,.46-.33*kick-.07*hit,.36+.31*hit+1.02*release)
    if f<4278:
        s.draw('citadel',T(-2.8+3.2*kick+.54*coast,-3.45-.62*kick)@Z(21+2*t)@S(4.95,2.79),'cel')
    else:
        s.draw('bloom',T(-4.51+11.22*release,-1.73+.57*release)@Z(14+17*t)@S(2.63,1.48),'ink')
def passage(s,f):
    if f<4235:sequence(s,f)
    elif f<4248:crescents(s,f)
    elif f<4256:throat(s,f)
    elif f<4271:register(s,f)
    elif f<4283:throw(s,f)
    else:after(s,f)
def after(s,f):
    j=out(f,4283,4291)
    t=cut(f,4283,4320)
    s.start('fffff5')
    s.flat('BayRaw',-.034*t,-.028,4.63,'salt',height=2.604,mode=27,prop=(.21*t,))
    x=-.903-.052*j-.38*t;y=.187-.019*t
    w=.278-.05*j+.03*t
    s.draw('brine',T(x+.01,.035)@S(.52,.038)@T(1,0),'5486c8 8ddcfe f5fee6 fffadc')
    s.draw('broadside',T(x,.017+.008*t)@Z(-4*t)@S(.5*w,-.19*w),'5175ac 649fe5 92c9f8 b4e6ff',mode=22,second='Bay')
    porcelain(s,T(x,y)@Z(1+3*t),w,.13,.29-.16*j)
    s.draw('brine',T(x+.04,.043)@S(.47,.026)@T(1,0),'92bfd8 cfe8fa f6feff fffed4')
if __name__=='__main__':
    if not (ART/'BayRaw.png').exists():stow('BayRaw',read(R/'02/Final02/Art/Bay.png'))
    run(passage)
