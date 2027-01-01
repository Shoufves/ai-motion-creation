"""A closed carriage takes an impression of the shoreline. Absolute song frames."""
from embark import *

def shore(s,f,print_pass=0.):
    u=cut(f,3559,3595)
    r=out(f,3559,3578,2)
    north=out(f,3576,3583,3)
    south=out(f,3585,3591,2)
    snap=roll(f,3589,3596,3)
    ang=-13+22*r-29*north+14*south+19*snap
    x=-.22+.6*r-.39*north+.16*south
    y=.54-.67*r+.32*north-.31*south
    m=T(x,y)@Z(ang)
    s.start('fbec9e')
    s.bg('Azure','f79552 ffe38f fffdcd fffde4',angle=180+ang,x=-.34*u)
    s.draw('bank',m@T(.52-.77*u,-.24)@S(2.93,1.65),'light')
    s.draw('district',m@T(.04,.02)@Z(-6+12*u)@S(1.23-.38*north+.33*snap),
           'e01035 fc3e1e ffab04 fff996',mode=44,prop=(.32,.18,.88,.93))
    roof=m@T(.26-.63*r-.30*u-.37*print_pass,.08-.18*north-.063*snap-.27*print_pass)
    s.draw('citadel',roof@Z(181+3*u-9*print_pass)@S(3.51,1.975),
           '061437 272096 5853de 92ebef' if f<3604 else '9c1346 eb352a ffbe1b fff7a2')
    s.draw('Bay',m@T(0,-.107)@S(2.91,1.64),'sea',mode=9,prop=(.47,))
    s.draw('brine',m@T(.93-.9*u,-.09)@S(2.94,.16),'light')
    # A garden, carried over from the palm. Its hanging supports meet the next, lower arc.
    garden=m@T(-1.64+.56*r+.65*south+.5*snap-.66*print_pass,-.41+.27*u-.057*print_pass)
    s.draw('flume',garden@Z(-19*print_pass)@S(1.25,.703),'072749 168377 a9ce45 fffbac' if f<3604 else '073282 005bba 4beaff fff9d7')
    s.draw('pipes',m@T(-1.42+1.69*r-.19*u,1.73-.12*r-.36*north-.45*snap)@Z(180)@S(3.3,1.48),
           '080829 101160 007ca9 ffe6b6' if f<3586 else '510b44 b7085b ff2560 ffcd51')
    s.draw('gallery',m@T(.29,.75-.18*north)@S(3.61,2.09),'cedar',mode=44,prop=(.06,.31,.896,.97))
    if f<3572:
        # Split the porcelain along the latch itself, exposing the print beneath.
        a=soft(f,3558,3572)
        for sign in (-1.,1.):
            s.draw('flat',S(W,1),'white',mode=91,prop=(sign,2.13*a),second='proof')

def scaleprint(s,f):
    t=cut(f,3595,3621)
    j=out(f,3594,3603,2)
    k=out(f,3603,3612,3)
    h=soft(f,3611,3621)
    x=.22-.18*(1.-j)+.19*(j-k)
    y=-.15+.27*(1.-k)-.17*(1.-j)
    radius=.5+1.24*(1.-j)+.31*(1.-k)+.25*(1.-h)
    M=T(x,y)@Z(-9*(1.-j)+14*(j-k)-4*(1.-h))@S(radius)
    shore(s,f,.37*j+.63*k-.51*h)
    s.pull()
    s.bg('Depth','deep',angle=19-27*t,x=.18*(1.-h))
    s.flat('pipes',-1.09-.91*t,-1.11-.45*h,2.91,'cedar',angle=17-41*t)
    s.flat('bloom',2.07-.66*h,1.71-.59*h,2.34,'ultra',angle=-28+7*h)
    s.flat('bloom',-1.61+.45*h,-1.78+.62*h,2.88,'bay',angle=183-20*h)
    s.disc(x,y,radius+.02,'10deff')
    s.draw('Lens',M@Z(14*f/30.-62*(1.-h)),'negative',mode=6,prop=(.21,))
    s.draw('morning',M@Z(-8.)@S(.8),'bay',mode=6)
    s.draw('citadel',M@T(-.06+.11*t,.29+.87*h)@Z(180)@S(1.35,.76),'rose',
           mode=18,prop=(x,y,radius*.801),second='district')
    # The same index knuckle remains over the brightest sky; the cuff exits left.
    width=3.23+6.73*(1.-j)+2.27*(1.-k)+1.65*(1.-h)
    u=.10-1.81*(1.-j)-.39*(1.-h)
    v=.24+.31*(1.-k)+.11*(1.-h)
    angle=-6-17*(1.-j)+11*(j-k)+5*(k-h)
    key=T(u,v)@Z(angle)@S(width*.5,width*.5/s.asp['turn0'])@T(-.5,.06)
    s.draw('turn0',T(-.015,-.021)@key,'fd2757')
    s.draw('turn0',T(.012,.009)@key,'fcf2cb')
    s.draw('turn0',key,'light',mode=92,prop=(.34+.79*h,),second='proof')

def pressure(s,f):
    if f<3595:
        if f<3572:
            wagon(s,3553,1.)
            s.pull()
        shore(s,f)
    else:
        s.tex('turn0')
        scaleprint(s,f)

if __name__=='__main__':run(pressure)
