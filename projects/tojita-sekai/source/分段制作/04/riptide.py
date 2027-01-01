"""04 / F4260 on. Water always opens aft of the shock."""
from press import *
from imprint import negative,leaves,coda
from silvers import archipelago

def trough(s,f,lens,focus,drift,opening,edition=0,bank=0,tilt=0,height=.26,power=1.):
    s.start('e0fcff')
    # Sky follows the optical horizon; never pan the near sea at its rate.
    horizon=max(-1.34,-focus[0]*np.tan(rad(lens[1])))
    cam=T(*focus[1:])@Z(lens[3])@T(0,horizon)
    if edition==2:
        s.draw('Azure',cam@T(0,1.23)@S(3.4,2.71),'pole')
        s.draw('morning',cam@T(-.58+.24*sin(rad(lens[2])),1.1)@S(3.3,1.59),'sky')
    else:
        if f in (4350,4351):
            s.draw('BayRaw',cam@T(.32*sin(rad(lens[2])),-.27)@S(5.23,3.04),'bay',mode=79)
        else:
            s.draw('BayRaw',cam@T(.32*sin(rad(lens[2])),.087)@S(3.56,2.04),'bay',mode=79)
    s.sheet(True)
    def layer(part,nx,ny,side):
        u=dict(lens=lens,orient=(*focus,0),wake=(drift,opening,0.,side),
               part=part,edition=edition,glide=(power,height,rad(bank),rad(tilt)))
        s.custom('bore',nx,ny,u,strips=part==3,foil='@Foil',sea='BayRaw',etch='plinth')
    for side in [-1,1]:
        layer(0,600,154,side)
        layer(3,11,600,side)
    layer(1,140,96,0.)
    if edition==0 and opening>.01:layer(2,136,2,0.)
    s.sheet()

def shatter(s,f):
    t=cut(f,4350,4367);a=out(f,4349.8,4355,3);b=out(f,4358,4363,3)
    dist=3.4+2.61*a+1.47*b+1.32*t
    pitch=42+7*a+18*b
    x=-.4-.29*a-.21*t
    trough(s,f,(dist,pitch,18-13*t,-12.+9*t),(1.52,x,.06-.28*t),.59*(f-4350),.23+.71*a+.16*b,
           tilt=3,bank=11+12*t,power=1.2,height=.44)

def bolt(s,f):
    if f<4328:
        d=f-4320
        t=1+d/37.
        s.start('fffff5')
        s.flat('BayRaw',-.034*t,-.028,4.63,'salt',height=2.604,mode=27,prop=(.21*t+.0021*d*d,))
        x=-.955-.38*t-.0059*d**3
        y=.187-.019*t-.0014*d*d
        w=.228+.03*t
        ix=-.955-.38*t-.0059*max(d-2.35,0)**3
        s.draw('brine',T(ix+.01,.035)@S(.52+.022*d*d,.038+.0038*d)@T(1,0),'5486c8 8ddcfe f5fee6 fffadc')
        s.draw('broadside',T(ix,.017+.008*t)@Z(-4*t)@S(.5*w,-.19*w),'5175ac 649fe5 92c9f8 b4e6ff',mode=22,second='Bay')
        porcelain(s,T(x,y)@Z(1+3*t),w,.13+.12*d,.13+.014*d*d)
        if d>=4:
            s.draw('brine',T(x+.07,y)@Z(-.82)@S(1.31,.016+.001*d)@T(1,0),'6fc6f3 98deef e8fcfe ffffff')
        s.draw('brine',T(ix+.04,.043)@S(.47+.022*d*d,.026)@T(1,0),'92bfd8 cfe8fa f6feff fffed4')
        return
    t=cut(f,4328,4335);j=out(f,4327.6,4333,2)
    if f<4335:
        trough(s,f,(2.93-1.7*j-1.03*t**3,4.+5*t,16-22*t,-10.+23*t),
               (1.47,.84-1.075*j+.29*t,-.252+.026*j-.08*t),.41*(f-4328),0.,
               bank=24+15*j,tilt=5-5*t,height=.248)
        return
    shutter(s,f)

def shutter(s,f):
    # A key on the porcelain passes through five exposures, with the sea caught in the glaze.
    n,r=divmod(f-4335,3)
    w=[4.35,5.87,8.62,12.83,21.5][n]*(1.+.033*r+.072*roll(r,1,3))
    angle=[-12,-19,-26,-31,-39][n]-r*1.85
    u=[-.76,-.63,-.34,.067,.61][n]+.076*r
    v=.21-.061*n-.043*r
    A=T(u,v)@Z(angle)@S(w*.5,w*.225,1)@T(.61,-.54)
    s.start('082e99')
    s.bg('Bay','sky',angle=-4-n*4,size=1.28)
    s.draw('broadside',A,'061e54')
    s.draw('broadside',A,'sky',mode=50,prop=(.035,))
    s.draw('clasp',A,'pollen')
    s.pull()
    s.custom('keylight',uniforms=dict(stepNo=n),snapshot='proof',key='clasp',grain='@Foil',cloud='morning')

def knife(s,f):
    j=out(f,4366.85,4370)
    a=roll(f,4371,4376,2)
    trough(s,f,(6.82-2.25*j-3.1*a,83.,3.,-22.-12*j-18*a),
           (1.4,-.54+.18*j+.4*a,.31-.13*j-.22*a),.53*(f-4367)+10.,1.+.3*j,1,bank=12+6*j,tilt=-6.)

def overtake(s,f):
    t=cut(f,4376,4398)
    r=out(f,4375.6,4380,3)
    d=out(f,4384.4,4389,3)
    b=roll(f,4392,4398,3)
    v=.47*(f-4376)+1.93*d+3.3*b
    trough(s,f,(1.09+1.64*r-.9*d+.23*t-1.17*b,15-8*r+12*d-14*b,74-22*r-16*d-25*t,18-32*r+19*d+25*b),
           (1.61,.17-.75*r+.25*d+.45*b,-.13+.036*t-.088*d-.163*b),14.+v,.91+.17*r-.23*b,bank=19+8*r-45*d+55*b,tilt=4,height=.29)

def relief(s,f):
    n=cut(f,4398,4420)
    t=out(f,4397.88,4402,3)
    h=out(f,4402.1,4406,3)
    j=out(f,4411,4415,3)
    q=roll(f,4415,4420,3)
    trough(s,f,(1.58+4.5*t+2.65*h+3.2*j-5.5*q,87.-14*t,0.,52+15*t+8*h-11*j-35*q),
        (1.79,.08-.19*h-.29*j,-.08-.24*t-.16*h+.26*q),32+.69*(f-4398),.84-.28*t+.18*h+.34*j,3,bank=32)
    negative(s,f)

def breach(s,f):
    t=cut(f,4420,4446)
    a=out(f,4419.8,4425,3)
    b=out(f,4428.8,4433,2)
    c=out(f,4437,4442,3)
    z=roll(f,4442,4446,3)
    d=9.35-4.33*a-1.21*b-1.62*c-1.36*z
    trough(s,f,(d,26-13*a-10*b+8*c+19*z,-85+1.4*a-14*b+27*c+17*z,34-26*a-21*b+7*c-38*z),
        (1.38,-.26+.22*a-.24*b+.29*c,-.22+.16*a+.13*c-.23*z),49+.73*(f-4420)+1.3*b+2.1*z,.99+.11*c,2,
        bank=33-51*a+44*b-67*c,tilt=-6,height=.43)

def skim(s,f):
    a=out(f,4445.8,4450)
    b=out(f,4455,4459)
    c=out(f,4465,4469)
    t=cut(f,4446,4473)
    trough(s,f,(1.82+1.2*a+3.1*b-1.4*c,29+19*a-34*b+22*c,42-21*a+51*b-38*c,-14+8*a+32*b-51*c),
        (1.51,-.12-.38*a-.26*b+.44*c,.18-.15*a-.27*b+.29*c),72+.55*(f-4446)+2.7*c,1.03,bank=15-18*a+37*c)

def horizon(s,f):
    a=out(f,4472.9,4478,3)
    t=cut(f,4473,4490)
    trough(s,f,(3.2+8.1*a+10*t,63.+19*t,8.,19-12*a),(1.6,-.68-.35*t,.12-.41*t),
           90.+1.5*(f-4473),1.05,1)

def route(s,f):
    if f<4320:s.prelude(f)
    elif f<4350:bolt(s,f)
    elif f<4367:shatter(s,f)
    elif f<4376:knife(s,f)
    elif f<4398:overtake(s,f)
    elif f<4420:relief(s,f)
    elif f<4446:breach(s,f)
    elif f<4473:leaves(s,f)
    elif f<4490:coda(s,f)
    elif f<4631:archipelago(s,f)
    elif f<4772:
        from pelagic import story
        story(s,f)
    elif f<4912:
        from prism04 import split
        split(s,f)
    elif f<5193:
        from resonance import story
        story(s,f)
    elif f<5490:
        from chart04 import story
        story(s,f)
    else:raise ValueError(f)
if __name__=='__main__':run(route)
