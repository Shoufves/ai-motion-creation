"""First plate: the hand becomes the projector. Source clock, not segment time."""
from atelier import *
def bloom(s,M,degree,time,scheme=0,breath=0,iris=0):
    # Every plane has a separate root, fold and material. Hinge time travels clockwise.
    s.sheet(True)
    colorset=[
        ['bay','jade','ultra','rose','jade2','sea','rose','ultra','salt'],
        ['rose','rose','sun','peach','rose','flame','rose','rose','warm'],
        ['sun','rose','peach','rose','rose','sun','rose','flame','rose'],
        ['light','jade','white','salt','white','ultra','white','jade','salt'],
        ['deep','ink','sea','negative','sea','jade','bay','jade','ultra'],
        ['sun','jade2','sun','rose','jade','flame','ultra','sea','rose']
    ]
    for j,(m,number,gap,phase,length,width) in enumerate([(0,9,.24,0,1.56,.552),(1,6,.085,23,1.24,.61),(2,5,-.04,-4,.88,.48)]):
        for i in range(number):
            k=(i+5*j)*1.353+3.25
            theta=360*i/number+phase+5*cos(5.133*k)
            d=min(1,max(0,1.32*degree-.1*j+.11*cos(k*4.65+time*1.6)))
            lift=(.052*sin(k*11.)-.16+.92*(1-d)+.19*j+.035*sin(time*1.7+k))*1.04
            roll=.091*cos(k*5.61)+.21*(1-d)-.09-.026*j
            L=length*(1+.115*sin(1.77*k)+breath)
            m=M@Z(theta)@X(-2*cos(k*10))@Y(-5+3*sin(k*6.+time*.6))
            pal=colorset[([0,1,2],[3,0,4],[4,0,5],[5,1,3])[scheme][j]][i]
            inside=(i+2*j)%3==1 and j<2
            if iris:inside=j==0 or (j==1 and i%2==0)
            s.draw('petal%d'%((i+j)%3),m,pal,1,(L,width*(.914+.13*cos(k*1.25)),lift,k),(roll,-gap),mode=8 if inside else 0,prop=(0,.51 if j else .66,k),fx=(.05,1.2,.09*sin(k+time*.7),.07*cos(k+time*.4)),second=['citadel','Chasm','morning','district','Azure'][int(k*5)%5])
    for i in range(72):
        a=2.39996*i
        k=i*.729
        near=.57+i*.007
        theta=math.degrees(a)+1.5*sin(k*3.+time*1.5)
        length=.29+.105*cos(a*4.)**2+.102*sin(k*7.76)
        amp=length*(.72+.64*degree)*near+.021*sin(time*6+k*2)
        m=M@Z(theta)@Y(15*cos(a))
        s.draw('anther',m,['lemon','sun','lemon','warm','lemon','sun'][i%6],2,(.39+.12*sin(k*1.5),amp,.08*sin(k*2.),k),(.116,.42+.18*sin(k*4.7)))
    s.sheet(False)

def hand(s,x,y,scale,ang,pose,palette,fill=None,amount=.5,relief=True):
    centre=[(.75,.53),(.684,.663),(.644,.4)][pose]
    if relief:
        s.flat('turn'+str(pose),x-.015,y-.021,scale,'fd2757',ang,offset=centre)
        s.flat('turn'+str(pose),x+.012,y+.009,scale,'fcf2cb',ang,offset=centre)
    s.flat('turn'+str(pose),x,y,scale,palette,ang,offset=centre,mode=3 if fill else 0,second=fill or 'flat',prop=(amount,),fx=(0,1.19))

def orbit(s,f):
    a=soft(f,3621,3648)
    b=out(f,3638,3646)
    c=roll(f,3643,3647)
    j=0 if f<3630 else 1 if f<3638 else 2
    s.start('090d2c')
    s.bg('Depth','deep',angle=-8-9*a,x=-a*.26)
    s.flat('bloom',1.41,1.12-a*.33,2.34,'ultra',angle=-21+6*a)
    s.flat('bloom',-1.16,-1.16+a*.22,2.88,'bay',angle=163-4*a)
    x=.22-.16*a
    y=-.15+.27*a
    r=.44-.24*a+.06*(1-b)
    s.disc(x,y,r+.02,'10deff')
    s.blade('Lens',x,y,r,r,14*f/30.,'negative',prop=(.21,))
    s.blade('morning',x,y,r*.8,r*.8,-8,'bay')
    press=0.
    if not j and getattr(s,'edition',False):
        down=out(f,3620.6,3624,2)
        up=soft(f,3625,3630)
        press=down*(1.-up)
        reach=-1.22+2.55*down-2.68*up
        s.draw('citadel',T(x,y)@Z(-21+21*down+14*up)@S(r),'sun',mode=94,
               prop=(reach,.52*down-.18+.47*up),second='morning')
    hand(s,x-.12,y+(.39 if j==0 else -.19)-.25*b-.058*press,3.23+.18*a,(-6,7,1)[j]+c*8-2.6*press,j,'light' if j==0 else 'white','district',.33)
    if j:
        s.disc(x,y,.144-.092*b+.1*c,'fff587')
        s.flat('morning',x+.005,y+.007,.23-.21*b,'flame',angle=24+62*b,height=.17-.16*b,mode=17)

def weightless(s,f):
    strike=out(f,3647,3653)
    t=cut(f,3647,3665)
    inhale=soft(f,3653,3663)
    hinge=soft(f,3656,3663)
    tip=roll(f,3658,3664,2)
    x=.17-.29*strike
    y=.04+.085*strike
    g=.74+.23*strike
    s.start('fee7b9')
    s.bg('morning','light',angle=-6-6*strike,y=.13)
    s.flat('citadel',.58,-1.29+.93*strike,4.84,'ink',angle=13-4*t*.39)
    s.flat('bloom',1.36,1.49-.79*strike,2.7,'rose',angle=-74-3*t*.39)
    s.flat('bloom',-1.83,-.99+.29*strike,2.46,'jade',angle=199)
    s.flat('district',x+.03,y-.04,2.12*g,'rose',angle=-48+33*strike+15*t,height=2.12*g,mode=13,prop=(.02,))
    s.flat('morning',x-.01,y+.015,1.72*g,'sun',angle=-58+33*strike+23*t,height=1.72*g,mode=13,prop=(.05,))
    # The anchored sky turns within the print while the outer edge holds.
    city=soft(f,3650,3666)
    s.flat('citadel',x+.24-.33*city,y-.19+.069*city,2.31*g,'bay',
           angle=-16+7*t,mode=18,prop=(x,y,.74*g),second='Chasm',fx=(0,1,.092*city,-.039*city))
    arc=T(x-.01,y+.015)@Z(-58+33*strike+23*t)@S(.86*g)@T(.32,.20)
    s.draw('citadel',arc,'1a0b45 85344d ff8905 fff8ab',7,
           (2.067+.279*city,1.63,.598,.286),mode=99,prop=(city,))
    hand(s,x-.12+.02*tip,y-.48+.138*strike-.173*tip,3.20+.18*strike+.16*tip,-6+5*strike-tip,
         2,'noir','Chasm',.44)
    if f<3663:
        sx=.217-.149*strike+.122*inhale-.153*tip
        sy=.272+.226*strike+.074*inhale-.435*tip
        spin=19-10*strike+23*inhale-11*tip
        m=T(sx,sy)@Z(spin)@X(-11-67*hinge)
        s.draw('morning',m@S(.226+.061*strike+.092*tip,.066+.035*strike),'sea',mode=96,prop=(hinge,))
    if f>=3663:
        k=cut(f,3662,3665)
        s.flat('morning',0,0,2*W,'561670 187fff 84ffef fffde1',height=2,mode=20,
               prop=(-.26+.13*(1-k),.036+.19*(1-k)**2,.38+.032*(1-k),.013+.099*k*k))

def projector(s,f):
    if getattr(s,'polish',False):return weightless(s,f)
    k=out(f,3647,3654)
    b=out(f,3665,3673)
    c=out(f,3683,3692)
    o=roll(f,3679,3693,3)
    u=cut(f,3647,3693)
    a=.17-.29*k-.23*b+.25*o
    y=.04+.085*k-.16*b-.16*o
    s.start('fee7b9')
    if f<3665:
        s.bg('morning','light',angle=-6-6*k,y=.13)
        s.flat('citadel',.58,-1.29+.93*k,4.84,'ink',angle=13-4*k)
        s.flat('bloom',1.36,1.49-.79*k,2.7,'rose',angle=-74-3*u)
        s.flat('bloom',-1.83,-.99+.29*k,2.46,'jade',angle=199)
    else:
        s.bg('Depth','noir',angle=20-48*b-12*o,x=.18*o)
        s.flat('citadel',.53,1.21-.6*b,5.6,'bay',angle=168-12*b)
        s.flat('bloom',-1.14,1.24-.31*b,2.7,'jade',angle=220-5*u)
    g=.74+.23*k-.455*b+.35*o
    if f<3665:
        s.flat('district',a+.03,y-.04,2.12*g,'rose',angle=-48+33*k+39*u,height=2.12*g,mode=13,prop=(.02,))
        s.flat('morning',a-.01,y+.015,1.72*g,'sun',angle=-58+33*k+59*u,height=1.72*g,mode=13,prop=(.05,))
        s.flat('citadel',a+.24,y-.19,2.31*g,'bay',angle=-16+15*u,offset=(.5,.5),mode=18,prop=(a,y,.74*g),second='Chasm')
    if f>=3665:
        axis=T(a,y)@Z(-30+b*35+u*12)@X(-36+8*b)@S(.59+.1*b+.39*o)
        bloom(s,axis,.34+b*.2+o*.25,u,1,iris=1)
    hand(s,a-.12,y-.48+.138*b,3.20+.18*k-.38*b+.35*o,-6+5*k+7*b-3*o,2,'noir' if f<3665 else 'white','Chasm' if f<3665 else 'basin',.44 if f<3665 else .62)
    r=.093+.047*k+.06*b-.12*o
        # The seam in the shell, seen through the palm.
    width=r*(4.7+1.8*c)
    s.flat('flat',a,y,width+.016,'ffdf59',angle=18+7*b-12*c,height=r*.97+.019,mode=17)
    s.flat('morning',a,y,width,'sea',angle=18+7*b-12*c,height=r*.96,mode=17,prop=(.92,))

def unseal(s,f):
    a=out(f,3693,3699)
    b=out(f,3700,3706)
    t=cut(f,3693,3718)
    h=roll(f,3711,3718)
    x=-.5+.23*a+.49*b-.26*h
    y=-.22+.43*a-.08*b+.02*h
    lightx=-.28-.61*a-.36*b-.67*h
    lighty=-.13-.3*a-.15*b-.31*h
    s.start('08113e')
    s.bg('district','ultra' if f<3700 else 'deep',-48+14*t)
    M=T(x,y)@Z(43-49*a-19*t-37*b)@X(-32+45*a+13*b)@S(.65+.35*a+.31*b+.33*h)
    bloom(s,M,.24+.24*a+.31*b+.12*h,t*1.9,2,iris=1)
    s.pull()
    s.bg('Chasm' if f<3700 else 'basin','salt' if f<3700 else 'bay',angle=-12-18*a+12*b+44*h,
         mode=16,second='proof',prop=(lightx,lighty,.48+.14*a-.39*b,.06+.35*a+1.23*b+2.4*h))
    s.flat('citadel',.32,-1.51+.56*a-.39*b-.46*h,5.26,'noir',angle=-15+9*b)
    hand(s,lightx-.075,lighty-.23,2.22+.49*t,5-17*t,2,'cel','morning',.39)
    s.flat('morning',lightx,lighty,.33+.24*b,'lemon',angle=16+7*a-21*b,height=.07+.04*b,mode=17,prop=(.95,))

def antiphon(s,f):
    n=(f-3718)//13
    r=(f-3718)%13
    u=(f-3718)/49.
    j=out(r,0,5,4);tip=roll(r,8,13,3)
    ax=[(.11,.07,.56,1.05,5,-11),(.51,.81,1.29,.79,48,7),(-.42,-.06,1.76,1.45,-17,23),(-.34,.18,.99,.78,18,-12)][n]
    x,y,w,v,el,yaw=ax
    x+=[-.14,-.36,.52,-.12][n]*(1-j)+.095*tip
    z=(1-j)*-.14
    y+=[.1,.18,.14,-.31][n]*(1-j)-.09*tip
    M=T(x,y,z)@Z(50-96*u-23*j-19*tip)@X(el-10*(1-j))@Y(yaw)@S(w*(1-j)+v*j+.24*tip)
    s.start('08183c')
    s.bg(['Chasm','Depth','Azure','morning'][n],['deep','chalk','jade','negative'][n],angle=32-69*u)
    if n==1:
        s.flat('citadel',-.23,-1.25+.87*j,4.72,'bay',angle=-8-8*tip)
        s.flat('citadel',-1.94-.17*j,.12,4.35,'ultra',angle=-74-12*j)
    bloom(s,M,.82+.18*j,u*4,[0,1,0,3][n],.04*tip,iris=n in (1,3))
    if n==0:
        d=.29+.24*j+.14*tip
        s.flat('Azure',x,y,d,'deep',angle=13*u,height=d,mode=14)
        s.flat('windD_high',x-.04,y-.03,d*1.19,'light',angle=26-21*u)
    if n==1:
        s.flat('citadel',.43,-1.4+.46*j-.28*tip,4.12,'deep',angle=-13-5*tip)
    if n==2:
        s.flat('morning',x,y,1.26+.2*tip,'ink',angle=-12*j,height=1.21+.22*tip,mode=19)
        s.flat('windD_high',x-.12,y-.045,1.47+.22*tip,'light',angle=31+42*u+13*tip)
        s.flat('bloom',2.11-.41*j-.52*tip,1.28-.7*j,3.28,'deep',angle=-72+16*u)
    if n==3:
        s.pull()
        s.bg('Chasm','ultra',angle=116+37*j-5*tip,mode=16,second='proof',prop=(-5,0,0,5))
        s.flat('Azure',x,y,.51,'deep',angle=177,height=.52,mode=14)
        s.flat('citadel',0,1.92-1.12*j,4.91,'deep',angle=194-13*j)
        s.flat('citadel',0,-1.65+.79*j,4.12,'jade',angle=-12+10*j)
        s.flat('windD_high',x-.011,y,.68-.13*j,'light',angle=90+68*j+20*tip)

def levitate(s,f):
    t=cut(f,3767,3788)
    a=out(f,3767,3771,3)
    k=out(f,3779,3783)
    b=roll(f,3783,3788)
    s.start('f8efcd')
    s.bg('morning','f5eed3 afdee1 3282dc 0a2485',angle=180,x=-.11*t)
    y=-.28-.08*a-.04*b
    s.flat('citadel',0,1.17-.57*a,3.97+.15*t,'ultra',angle=180)
    s.flat('bloom',-1.61-.12*a,.58,1.94,'ink',angle=-129-3*t)
    s.flat('bloom',1.82+.12*a,.75,2.22,'bay',angle=-86+2*t)
    x=-.33+.31*a+.18*t
    s.flat('district',x+.07,y+.35,.96-.2*a+.07*k,'sun',angle=28-8*t,height=.96-.20*a+.07*k,mode=13)
    s.flat('Azure',x,y+.24,1.76-.29*a-.6*b,'sun',height=.18-.12*a,mode=17)
    s.flat('windD_high',x-.02,y+.39,.82-.21*a-.25*b,'deep',angle=164+16*t)
    s.flat('Bay',0,0,2*W,'bay',height=2,mode=15,prop=(y,))
    s.draw('windD_high',T(x-.02,y-.39)@S(.41-.105*a-.125*b,-.41+.105*a+.125*b,1)@Z(164+16*t),'salt',mode=3,second='Bay',prop=(.7,))
    s.flat('Bay',x+.064,y,.32+.19*k+2.4*b,'light',height=.019+.004*b,mode=17)

def sequence(s,f):
    if f<3647:orbit(s,f)
    elif f<3693:projector(s,f)
    elif f<3718:unseal(s,f)
    elif f<3767:antiphon(s,f)
    else:levitate(s,f)

if __name__=='__main__':run(sequence)
