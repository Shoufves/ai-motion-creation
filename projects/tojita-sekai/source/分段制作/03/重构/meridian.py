"""Meridian B. City printed on glass, then sky inside an eye."""
from zenith import *
from helio import cutout, suspension
from tide import barrel,foil

def recede(s,f):
    t=cut(f,3788,3800)
    a=out(f,3788,3795,2)
    w=soft(f,3791,3800)
    # The wide aperture is already there on the first frame, outside the crop.
    dw=2.95-2.42*w
    dh=1.98-1.64*w
    aspect=(dh/.73)/(dw/(.71*W))
    m=T(-.954*w,.018*w)@Z(-25*w)@S(dw,dh)
    s.start('fff2ba')
    s.bg('Azure','fbe6bf fff9d3 fffff4 92eef2',angle=182,x=-.08*t)
    hh=(.305-.113*a-.061*t)*.73/dh
    water=-hh-.046-.072*w
    s.draw('pipes',T(.06-.16*t,.42+.31*w)@Z(177+3*a)@S(1.18+.82*w,.531+.369*w),'royal')
    s.draw('pipes',T(-.12+.31*t,-.47+.24*t)@Z(-2+2*a)@S(2.9,1.31),'pollen',mode=53,prop=(water,0,-1))
    s.flat('spill',.42,water-.34,5.39,'lake',angle=-4*t,height=.77,mode=53,prop=(water,0,-1))
    s.flat('Bay',0,water,4.36,'080623',height=.018+.024*w,mode=17)
    s.flat('Bay',0,water+.007,3.78,'ffbe23',height=.011+.016*w,mode=17)
    s.draw('brine',T(.29,water-.025)@S(1.69,.034),'sun')
    s.draw('Drift',T(-.033+.113*w,.08*w)@Z(181-4*w)@S(1.5*hh*aspect,hh),'150d40')
    s.pull()
    s.bg('fluting','cedar',angle=28-16*w)
    s.draw('pipes',T(.52,-1.48+.41*w)@Z(-8)@S(3.,1.35),'pollen')
    s.draw('pipes',T(1.58,1.74-.83*w)@Z(182-13*w)@S(1.96,.88),'royal')
    s.draw('fluting',m,'sun',mode=64,second='proof')

def shutters(s,f):
    # Stay aligned on the press mark; from F3967 on this mark turns with each leaf.
    a=out(f,3941,3947,3)
    b=out(f,3955,3961,3)
    c=out(f,3968,3979,2)
    d=out(f,3981,3986,3)
    e=out(f,3988,3994,2)
    t=cut(f,3941,3994)
    s.start('14225c')
    s.bg('vapor','sky',angle=13-32*t,x=-.35*t)
    cx=.09+.04*a-.22*b+.37*c-.22*d-.39*e
    cy=-.09+.19*a+.11*b-.3*c+.23*d+.16*e
    radius=.83+.39*c-.61*d+.31*e
    s.flat('stippled',cx,cy,radius*2,'saffron',height=radius*2,angle=-6-16*d)
    s.draw('district',T(cx,cy)@Z(18+51*c-48*d+22*e)@S(radius),
           '2f0945 9a163f f94310 ffd019',mode=44,prop=(.36,-.021,.85,.93))
    s.draw('pipes',T(-1.1+.56*t,-1.7+.97*d-.45*e)@Z(-16+14*d)@S(3.11,1.39),'cedar')
    s.draw('pipes',T(1.82-.51*c,1.61-.48*d+.17*e)@Z(178-6*c)@S(2.07,.935),'porcelain')
    s.sheet(True)
    press=soft(f,3946,3968)
    dist=12.2-1.48*a-1.47*t-1.21*b-1.42*press+.54*c-1.36*d-3.12*e
    roll=-21+17*a-23*b+19*t+11*press+8*c-18*d+28*e
    pivot=T(cx*.25*dist,cy*.25*dist,4.-dist)@Z(roll)@Y(8-12*a+8*b-19*c+27*d)@X(-6+13*a-17*b+9*c)@T(0,0,5.71)
    for j in range(6):
        for i in range(14):
            x,y=i-7,j-3
            v=x+.5
            u=y+.5
            side=1 if v>0 else -1
            diag=abs(v)+.66*abs(u)-.83
            cue=3966.5+4.2*diag+1.38*u+1.08*side
            if diag>1.6:cue+=6.1
            if diag>2.55:cue+=3.
            crack=out(f,cue,cue+10,2)
            tip=out(f,cue+8,cue+23,3)
            tilt=side*(crack*(1.36+.2*sin(i+j*13))+.86*tip)
            expose=out(f,3954+.88*diag,3959+.88*diag,2)
            shine=sin(pi*crack)
            hinge=T(side*tip*(.38+1.32*d+1.2*e),u*(tip*.33+.55*e),crack*.43+tip*1.12)
            s.draw('vapor',pivot@hinge,'sky' if f>=3955 else 'cerulean',9,
                   (x*.266,.2655,y*.285,.2845),(5.71,tilt,0,-1. if side==1 else 0.),
                   mode=75,prop=(i/14,1-(j+1)/6,1/14,1/6),second='stippled',fx=(expose,shine))
    s.sheet()
    s.draw('pipes',T(-.23-1.92*c,-1.48+.59*a+.18*t-.22*b-.61*c)@Z(-9+19*a-27*b)@S(3.04,1.37),'cedar')
    for sign in [-1,1]:
        k=soft(f,3978 if sign==1 else 3986,3987 if sign==1 else 3995)
        v=T(sign*(2.63-1.38*sin(pi*k)),-.14,1.23)@Z(-sign*(36+82*k))@X(23)@S(.95)
        s.draw('sail',v,'sol' if sign==1 else 'electrum',10,(2.22,.7,.12*sign,.27),(.16*sign,.17,.26,-.28))

def cutters(s,f,x,y,r):
    if f>=4012:return
    # Two jaws arrive in cross-rhythm; a third copper leaf shears across their meeting.
    for i,(on,closed,peel,end,sgn,tex,col) in enumerate([
            (3995,3997,3999,4005,1,'district','400a3b b12265 f42149 ffe268'),
            (3997.8,3999.9,4000.4,4005.4,-1,'plinth','130b4e 4d1646 ff4425 fff158'),
            (4001,4003.4,4005,4011,1,'vapor','290838 e31337 ffa717 ffffc5')]):
        if not on<f<end:continue
        a=out(f,on,closed,2)
        u=soft(f,peel,end)
        k=cut(f,on,end)
        h=(1-a)*1.63+u*u*1.73
        v=T(x+sgn*(.52*(1-a)-1.39*u+.21-.47*k),y+sgn*(-1.46+h-.11*i)+[.25,-.83,.54][i],.39+.91*u)
        v=v@Z((180 if sgn<0 else 0)+[-9,-6,27][i]-30*(1-a)+39*u-14*k)
        v=v@X(-24+39*k)@Y(14*sgn-25*u)
        s.draw(tex,v,col,3,(-.36,3.78,1.91+.08*i+.15*k,1.06+.11*i),
               (.29*sgn,.41,.19,1.16*i),mode=76,prop=(k,i))

def sky_eye(s,f):
    t=cut(f,4069,4082)
    a=out(f,4069,4076,3)
    h=roll(f,4076,4082,3)
    s.start('090f33')
    s.bg('ether','cerulean',angle=9+52*t,x=.22*t)
    s.draw('bank',T(-.54+1.26*t,-.76+.3*t)@Z(-18+20*t)@S(2.48,1.395),'milk')
    x=.08-.55*a+.48*t
    y=.074-.31*a+.33*t
    r=1.27-.92*a+.18*t+.68*h
    m=T(x,y)@Z(28-35*t)
    s.draw('iris',m@Z(-32+83*t)@S(r),'pole',mode=26,prop=(.31-.34*a,.02))
    s.draw('stippled',m@S(r*.395),'electrum')
    s.draw('iris',m@T((.13-.09*t)*r,.081*r)@S(.331*r),'void',mode=72)
    for i in range(11):
        u=out(f,4069+i*.79,4075+i*.81)
        s.draw('sail',m@Z(-112+11*i+36*t)@T(0,.56+.42*u+.46*h)@X(13+44*u),
               'sun' if i%2 else 'pollen',10,(1.3,.21,.075,.04),(.07,.11,.096,.071))
    s.pull()
    s.bg('gallery','sky',angle=-14+13*t)
    s.flat('pipes',-.6+.31*t,-1.53+.79*a-.42*t,4.82,'cedar',angle=12-26*t)
    s.flat('crest',1.65+.27*a-.7*h,.84,3.1,'saffron',angle=174+27*t)
    w=2.51-1.63*a+.32*t+.67*h
    window=T(-.11+.13*t,.07*t)@Z(-21+52*a-22*t)
    s.draw('fluting',window@S(w,.75*w),'electrum',mode=62,second='proof')

def parallax(s,f):
    # The huge dark recess is the shadow within the golden lunar print.
    t=cut(f,4082,4095)
    dive=out(f,4082,4089,2)
    kick=roll(f,4089,4095,3)
    s.start('070f29')
    s.bg('gallery','light',angle=104-43*t)
    s.flat('pipes',-.31,-.57+.33*t,5.11,'pole',angle=-16+21*t)
    s.flat('citadel',1.16,1.37-.87*t,5.06,'jade',angle=182-26*t)
    s.pull()
    s.bg('iris','cerulean',angle=-13+57*t)
    cx=.15-.92*dive+.81*t
    cy=.47-.52*dive+.15*kick
    size=1.55-.4*dive+.63*kick
    m=T(cx,cy)@Z(27-42*t)@S(size)
    s.draw('iris',m@S(2.41),'royal',mode=26,prop=(.42-.6*t,.03))
    s.draw('stippled',m,'saffron')
    s.draw('district',m@Z(-41+84*t),'sun',mode=44,prop=(.2,.34,.87,.87))
    s.draw('fluting',m@T(.255,.20)@S(.839),'080a21 060f30 121856 082e6a',mode=2,prop=(.11,.03))
    # A cut through the entire aperture, not a second orbiting vehicle.
    sweep=.64*soft(f,4082,4094)+.36*cut(f,4082,4094)
    k=T(2.87-5.73*sweep,.68-1.31*sweep)@Z(27-13*t-27*kick)
    s.draw('broadside',k@S(2.29,1.03),'080b2d 0c1047 032185 0a0c2a')
    s.draw('clasp',k@S(2.29,1.03),'131648 282083 2e34d3 69b5ea')
    s.draw('fluting',k@T(-.855,-.041)@Z(-7)@S(.756,.451),'electrum',mode=64,second='proof')

def line(s,f):
    t=cut(f,4095,4108)
    enter=out(f,4095,4100,2)
    coil=roll(f,4100,4108,2)
    m=T(-.12+.19*enter-.02*coil,.025-.105*t)@Z(2+9*t)@S(.737+.069*enter+.124*coil)
    n=m@T(.19-.27*enter+.04*t,.046)
    s.start('fff8cd')
    s.bg('Azure','cerulean',angle=19-41*t)
    s.draw('citadel',m@T(-.2+.41*t,-.56+.11*t)@Z(8-23*t)@S(2.49,1.4),'shale')
    s.draw('iris',n@Z(-38+26*t)@S(.742),'pole',mode=26,prop=(.21-.04*t,.013))
    s.draw('stippled',n@S(.298),'electrum')
    s.draw('fluting',n@T(.106-.067*t,.061)@S(.258),'void',mode=2,prop=(.06,))
    s.draw('morning',n@T(-.36+.72*t,.34-.16*t)@Z(16-54*t)@S(.062,.085),'light',mode=14)
    s.pull()
    s.bg('gallery','milk',angle=-31+22*t)
    s.flat('pipes',-.45-.56*t,-1.55+.61*(1-t),4.57,'cedar',angle=-8+19*t)
    s.flat('crest',2.16-.56*t,.88+.15*t,2.89,'saffron',angle=183-9*t)
    s.draw('eyeWhite',m@S(2,1),'white',mode=23,second='proof')
    s.draw('lids',T(.003,-.013)@m@S(2,1),'ee605b')
    s.draw('lids',m@S(2,1),'cel')
    for i,(d,v,shade) in enumerate([(.24,.055,'porcelain'),(.08,.18,'salt'),(.02,.012,'cel'),(-.12,.055,'porcelain')]):
        spring=.62*soft(f,4094+i*.8,4103+i*.8)
        q=T(.18+.47*t+d,2.17+.22*t-.21*spring)@Z(-26-13*spring)
        s.draw('morning',q,shade,3,(3.14+.04*i,1.59,1.906-.213*spring,v),(.11,.01,.12,1.1),mode=77)

def cornea(s,f):
    # The lid slows but the three subjects moving across its reflection do not.
    t=cut(f,4108,4121)
    a=out(f,4108,4119,2)
    v=roll(f,4114,4121,3)
    m=T(.05-.17*a,-.08+.09*t)@Z(11-7*a-7*v)@S(.93+.14*a+.11*t+.19*v)
    n=m@T(-.04-.16*a+.23*v,.052+.043*sin(t*pi))
    s.start('fff4cc')
    s.bg('Azure','salt',angle=18*t)
    s.draw('citadel',m@T(1.34-3.23*t,-.82+.39*a-.41*v)@Z(26-53*t)@S(2.06,1.15),'ultra')
    s.draw('iris',n@Z(-12+39*t)@S(.739),'sea',mode=26,prop=(.17-.42*a+.33*v,.03))
    s.draw('breakwater',n@T(.21+.36*t,.40+.29*t-.24*sin(t*pi))@Z(174-68*t)@S(.79,.395),'jade')
    s.draw('district',n@T(.02,-.018)@Z(12+41*t)@S(.291),'sun',mode=13)
    s.draw('Spine',n@T(.19-.44*t,-.03+.08*sin(t*pi))@Z(92-13*t)@S(.134,.208),'light')
    s.draw('morning',n@T(.217-.33*t,.221+.06*sin(t*pi))@Z(31+82*t)@S(.073,.088),'light',mode=14)
    s.pull()
    s.bg('morning','fff7da fff4d7 ffc292 ff8f91',angle=10-6*t)
    s.draw('bloom',T(1.63-.41*a,.85+.35*v)@Z(-52+27*t)@S(1.47,.84),'flame')
    s.draw('bloom',T(-1.34-.41*t,-.77-.12*t)@Z(169+17*t)@S(1.47,.84),'ultra')
    s.draw('eyeWhite',m@S(2,1),'white',mode=23,second='proof')
    s.draw('lids',T(.003,-.013)@m@S(2,1),'ee605b')
    s.draw('lids',m@S(2,1),'cel')

def inside(s,f):
    # Pass the inner skyline; inherit the next travelling shot's moon and foil in projection.
    t=cut(f,4121,4139)
    a=out(f,4121,4128,2)
    v=roll(f,4127,4139,2)
    u=soft(f,4126,4139)
    x=-.038+.41*a-.31*t+.005*v
    y=.24+.18*a-.19*t-.174*v
    rad=.61+.76*a-.517*v
    s.start('04163f')
    s.bg('morning','sea',angle=21-6*u)
    s.draw('iris',T(x,y)@Z(32-56*a+79*t)@S(2.26*rad),'sea',mode=26,prop=(.14+.11*t,.02))
    moon=T(x,y)@Z(58+29*a-72*u)@S(rad)
    s.draw('district',moon,'sun',mode=13)
    # Hinge the engraved blocks out of the inside radius of the crescent.
    fan=soft(f,4120,4127)*(1.-soft(f,4131,4139))
    for i in (0,1):
        h=fan*(.91-.31*i)
        edge=moon@T(.32,.2)@Z(87-186*t+77*i)
        s.draw('citadel' if not i else 'pipes',edge,'pole' if not i else 'electrum',
               7,(0.,6.284,.879-h,h+.003),(.01,.0,.035,.0),mode=78,prop=((87-186*t+77*i)*pi/180,))
    # On the deepest part of the iris the engraving wraps into a physical skyline.
    s.draw('pipes',T(.44-1.42*u,1.25+1.3*v)@Z(141+35*t)@S(2.67,1.2),'jade')
    s.draw('citadel',T(1.41-2.84*u,-1.63+.75*sin(pi*t))@Z(18-41*t)@S(2.68,1.51),'ultra')
    s.draw('breakwater',T(1.42+.81*t,1.31-.64*u)@Z(174-21*t)@S(1.67,.834),'jade')
    s.draw('morning',T(.51-.53*a-.59*t,.63+.57*t)@S(.23,.21),'light',mode=14)
    x=-.39-.68*a+.68*u
    y=.089+.101*t-.27*sin(pi*t)
    w=.64+.67*a-.256*u
    foil(s,x,y,w,17-31*a+28*u,'light')

def revised(s,f):
    if f<3744:heliograph(s,f)
    elif f<3767:cutout(s,f,'Drift')
    elif f<3788:suspension(s,f,'Drift')
    elif f<3801:recede(s,f)
    elif f<3827:latch(s,f,glass=True)
    elif 3941<=f<3994:shutters(s,f)
    elif 3994<=f<4048:leaves(s,f,cutters)
    elif 4069<=f<4082:sky_eye(s,f)
    elif 4082<=f<4095:parallax(s,f)
    elif 4095<=f<4108:line(s,f)
    elif 4108<=f<4121:cornea(s,f)
    elif 4121<=f<4139:inside(s,f)
    elif f<4139:full(s,f)
    else:barrel(s,f)
if __name__=='__main__':run(revised)
