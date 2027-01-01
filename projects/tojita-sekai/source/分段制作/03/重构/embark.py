"""The surviving piece of ground is lifted into the cobalt recess."""
from meridian import *

def lift(s,m,f,sail,lock):
    # In platform space: support, enamel cover, reflection and contact over the same datum.
    s.draw('plinth',m@T(.018,-.032,-.041)@S(.48,.256),'cedar',mode=89)
    s.draw('district',m@S(.472,.263),'84103d e91839 ff5128 fffcca',mode=89)
    s.draw('plinth',m@T(-.011,0,.004)@S(.311,.181),'530d48 ab113b de142f ff7311',mode=89)
    root=m@T(-.014,-.015,.009)
    shadow=np.eye(4)
    shadow[0,1]=.51-.26*sail
    shadow[1,1]=-.21
    s.draw('windD_high',root@shadow@S(-.228,.228,1.)@T(-.012,.934),'510c46',mode=87,prop=(sail,))
    for x,y in ((.002,-.011),(-.035,.009)):
        s.draw('flat',root@T(x,y,.002)@Z(31)@S(.023,.012),'200b39',mode=7)
    fig=root@T(0,-.01,.021)@X(31.)@S(-.228,.228,1)@T(-.012,.95)
    s.draw('windD_high',fig,'04082b 161669 9dd6ea fffde6',mode=87,prop=(sail,1.,-1.+1.96*lock))

def wagon(s,f,close=0.):
    t=cut(f,3505,3554)
    strike=out(f,3505,3514,3)
    rush=roll(f,3512,3531,2)
    turn=soft(f,3527,3545)
    sweep=out(f,3531,3543,2)
    lock=soft(f,3542,3546)
    shade=soft(f,3547,3553)
    coil=roll(f,3544,3554,2)
    travel=4.63-.43*strike-2.23*rush-1.24*sweep-.55*soft(f,3530,3545)-.18*lock
    bank=-9-18*strike+17*rush+31*turn-31*coil+9*sin(t*pi*2)
    x=.923-.31*strike-.78*rush+.33*sweep-.19*coil
    y=.128-.24*strike-.21*rush+.12*sweep-.25*coil
    z=-.38-1.73*strike+1.82*rush+1.24*turn+1.37*coil+.52*close
    tilt=-28+19*strike-16*rush+21*sweep
    car=T(x,y,z)@Z(bank)@Y(-19*strike+29*rush-9*turn)@X(tilt)
    station=car@T(-travel,0)
    s.start('11144b')
    s.bg('gallery','07339a 008ec7 53e8ce fff6c1',angle=-13-23*strike+54*turn,x=.32*strike-.48*turn)
    s.flat('flume',1.79-.41*strike+1.05*turn,-.37-1.04*rush,3.9,'jade',angle=9+21*strike)
    s.flat('citadel',-.11-1.3*t,-1.44+.88*strike-.41*turn,6.4,'bay',angle=bank-8)
    s.sheet(True)
    # A continuous bent lip drops below the rail on the approach side.
    bed=station@T(-.56,-.041,-.5)
    s.draw('district',bed@Z(-16)@S(3.26,2.36),'royal',mode=2,prop=(.08,))
    s.draw('Spine',station@T(-.79,.14,-1.9)@Z(-9)@S(2.89,4.33),'ultra')
    s.draw('broadside',station@T(1.13,-.1,-.44)@Z(-5)@S(3.7,1.66),'061342 194ba1 c5d4df fffcee')
    for tex,col,width,offset,h,dz in [
        ('plinth','cedar',.71,0.,-.41,.19),('Hull','porcelain',.38,.22,-.21,.06),
        ('district','electrum',.07,-.29,-.26,-.11),('district','cedar',.18,-.51,-.27,-.14)]:
        s.draw(tex,bed,col,14,(2.91,width,offset,0),(h+.85,1.23,dz,.17),mode=90)
    s.draw('district',station@T(-.3,.06,-.264)@S(1.67,1.49),'shale',mode=2,prop=(.04,0.))
    s.draw('district',station@T(-.46,.11,-.241)@S(1.56,1.33),'electrum',mode=44,prop=(.31,-.09,.89,.16))
    for sign in (-1,1):
        s.draw('plinth',station@T(4.13,.198*sign,-.15)@S(4.19,.086),'deep',mode=88)
        s.draw('Hull',station@T(4.13,.218*sign,-.055)@S(4.19,.047),'porcelain',mode=88)
        for u in (1.26,2.48,2.7,4.8,5.31):
            s.draw('district',station@T(u,.242*sign,-.046)@Z(-9)@S(.077,.072),'cedar',mode=86)
    s.draw('fluting',station@T(4.15,0,-.111)@S(4.19,.158),'shale',mode=88)
    s.draw('flat',station@T(4.15,0,-.09)@S(4.19,.009),'ffdf88')
    # A negative matching the leading shoulder of the shoe, cut into the engraved floor.
    contact=soft(f,3530,3542)
    s.draw('Hull',station@T(-.112,0,-.043)@S(.788,.502),'porcelain',mode=89)
    s.draw('plinth',station@T(-.041,0,-.032)@S(.595,.393),'cedar',mode=89)
    s.draw('district',station@T(0,0,-.022)@S(.549,.327),'091342 101557 ea3224 fff09d',
           mode=89,prop=(1.,),fx=(.15*contact,.74+.52*contact))
    lift(s,car,f,rush,shade)
    # The large lock on the left turns over the carriage; its contour becomes the next print.
    for sign in (-1,1):
        k=soft(f,3545+sign,3554+sign)
        clear=.29*(1.-soft(f,3548,3552)) if sign<0 else 0.
        base=station@T(-.78+.41*k+.33*close,.17+sign*(.78-.41*k-.26*close+clear),.474+.096*sign)
        hinge=(-54+57*k) if sign>0 else (-9+12*k)
        m=base@Z((0 if sign>0 else 172)+sign*(26-21*k+11*close))@Y(hinge)
        s.draw('broadside',m@S(1.62,.729),'0f1035 34257b 469aba fff5bf' if sign>0 else '05123e 0e266c 3f87d9 ebffc8')
        s.draw('clasp',m@S(1.62,.729),'5a1352 b0093d f93129 fff392')
    s.sheet()

if __name__=='__main__':run(wagon)
