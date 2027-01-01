"""One crease in the firmament, alternately a stroke, a horizon and an eyelid."""
from fold import (T,S,X,Y,Z,cut,soft,out,roll,rad,cos,sin,pi,sky,moon,disk,orbit,
                  spark,veil,heavens,series,NAVY,ULTRA,COLD,MINT,OPAL,SKY,LACE,
                  ROSE,CAP,NEG,GILT,INK,WHITE,RED,SURF,CREAM)
from chant import gate,stellar,tide
from astrolabe import iris

NIGHT='030925 071545 122e6a 3864a1'
MILK='80bbe7 c9eeff f4ffff fffff6'
FUCHSIA='48154c bb145a ff578b fff5ea'

def filament(s,x,y,x2,y2,color,width=.002):
    from math import atan2,degrees,hypot
    s.flat('flat',.5*(x+x2),.5*(y+y2),hypot(x2-x,y2-y),color,
           degrees(atan2(y2-y,x2-x)),height=width)

def fold_edge(s,start,tilt,arc):
    s.flat('ether',0,0,32/9,NIGHT,height=2.,mode=30,second='morning',prop=(start,tilt,arc))

def negative(s,f):
    x,y,size=stellar(f)
    w,(gx,gy),beat,dive=gate(f)
    a,b,c,d,e=(out(f,n-.42,n+12,2.9) for n in (7440,7454,7467,7480,7493))
    launch=roll(f,7511,7524,2.45)
    t=cut(f,7440,7524)
    sky(s,f,NIGHT,x,y,-18+14*b,.85)
    # An off-axis section of the vault. The first highlight is the gap inside 'day'.
    px,py=2.72-1.35*a-.32*b+.47*d,.19-.11*c
    r=.5+.34*a+.31*b-.24*c+.29*e+1.27*launch
    orbit(s,px,py,r*1.46,14+19*b,39,.025,COLD,phase=78,span=207,thick=True)
    orbit(s,px,py,r*1.59,13+19*b,39,.004,SURF,phase=66,span=178)
    moon(s,px,py,.96*r,-9-57*t,-.36,'030a26 0c2155 276ac8 9de9ff')
    moon(s,px,py,.969*r,-4-39*t,-.91+.23*c,FUCHSIA,True)
    orbit(s,px,py,r*1.05,21,9,.007,WHITE,phase=192-88*c,span=68+42*b)
    s.flat('citadel',px+.2,py-1.42+.27*c-.65*launch,3.66,COLD,13-32*t)
    veil(s,f,1.73+.92*launch,-1.32+.49*b,2.61,MINT,23-17*d)
    veil(s,f,-1.62,-1.47+.28*a-.34*launch,2.66,ULTRA,13.)
    for i in range(11):
        angle=rad(80+12.7*i+5.5*d+8.3*t)
        rho=r*(1.122+.075*cos(1.78*i))
        if f>=7454+i%3*2:
            spark(s,px+cos(angle)*rho,py+sin(angle)*rho,
                  (.063 if i in (2,8) else .026),[WHITE,RED,SURF][i%3],13.*t)
    sx=x-.005*size
    sy=y+.335*size
    lx,ly=sx+.01,.1+(sy-.12)*a
    ty=y-.38*size
    filament(s,sx-.69*size,ly,sx+.83*size,ly,'77b8dd',.002)
    if f>=7467:
        filament(s,x-.683*size,ty,x+(.7+.72*c)*size,ty,SURF,.003)
        filament(s,x-.34*size,ty-.026,x+(.28+.78*c)*size,ty-.026,RED,.002)
        ly=ly+(ty-ly)*c
        lx+=.25*c
    if f>=7480:
        forward=soft(f,7479,7500)
        lx+=(gx-lx)*forward
        ly+=(gy-ly)*forward
        filament(s,x+.46*size,ty,lx,ly,RED,.0034)
    if f<7500:
        spark(s,lx,ly,.108-.06*a+.026*c,RED if c>.16 else SURF,0.,1.22)
        spark(s,lx,ly,.092-.056*a+.021*c,CREAM,0.,1.22)
    else:
        r=w*.054
        disk(s,gx,gy,r,RED)
        if f>=7517:
            unfold=out(f,7516.6,7524,2.)
            iris(s,T(gx,gy)@Z(32)@Y(13)@X(11)@S(r*1.79*unfold),0.,.38,[ROSE,MINT,COLD,ROSE])
        spark(s,gx,gy,r*.83,CREAM,-7)

def flick(s,f):
    a,b,c,d=[out(f,n-.39,n+4,2.4) for n in [7564,7568,7572,7577]]
    x,y=-.16-.47*a-.21*b-.08*c+.07*d,.028
    sky(s,f,NIGHT,x,y,-12,.6)
    r=.098+.26*a+.11*b+.094*c+.14*d
    s.flat('district',x,y,2*r,MINT,9-27*a+13*c,height=2*r,mode=24,
           second='crest',prop=(.4-.9*b,-.07-.23*c))
    for side in (-1,1):
        m=T(x,y)@Z(180*(side<0))
        dist=.098+.18*a+.127*b+.075*c+.13*d
        s.draw('crest',m@T(.04,-dist-.514)@Z(4)@S(2.42,.66),MINT if side<0 else ULTRA)
        s.draw('pipes',m@T(1.15,-dist-.54)@Z(-3)@S(2.33,.55),CAP if side<0 else COLD)
        filament(s,-1.78,side*dist,-.2+.87*c,side*dist,RED if side<0 else SURF,.003)
    orbit(s,x,y,r*1.59,9-18*b,61+21*d,.015,ROSE,phase=171-35*c,span=167,thick=True)
    spark(s,x,y,.115+.19*d,CREAM,7.,1.07)
    spark(s,x,y,.062+.057*d,RED,-35.,1.)
    if f<7574:
        fold_edge(s,.07+2.14*soft(f,7564,7574),-.23,.19)

def stave(s,f):
    # A continuous strip of engraved sky between two opposed banks, not a sequence of tunnels.
    strikes=[7581,7594,7607,7621,7634,7638,7642,7647,7651,7664,7678,7691]
    a,b,c,d,e,g,h,j,u,v,w,l=(out(f,n-.45,n+(4 if 7634<=n<7651 else 10),2.8) for n in strikes)
    r=(f-7581)/123.
    travel=.66*a+.57*b+.83*c+1.12*d+.32*g+.43*h+.7*j+.87*u+1.14*v+1.29*w+1.31*l+1.45*r
    x=-.85+.94*a+.24*c-.26*d
    y=0.
    reverse=7634<=f<7651
    sky(s,f,MILK if reverse else NIGHT,x,y,-14+19*b-21*d,.81)
    theta=15*a-32*b+19*c-6*d+4*e-20*u+29*v-9*w
    aperture=.63-.14*b+.32*c-.31*d+.076*e+.117*g+.091*h+.194*j-.36*u+.13*v-.26*w-.44*l
    for side in [-1,1]:
        base=T(x,y)@Z(theta+(180 if side<0 else 0))
        for i in range(3):
            distance=aperture+i*.255
            m=base@T(.33*side,.0)
            vein=(LACE,COLD,ROSE)[i] if side>0 else (ULTRA,MINT,OPAL)[i]
            if reverse:vein=(COLD,MINT,LACE)[i]
            if f>=7651 and side<0:vein=(ROSE,ULTRA,MINT)[i]
            speed=travel*(.78+i*.43)*side
            s.flat('citadel',0,0,32/9,vein,height=2.,mode=27,second='district',
                   prop=(rad(theta),distance,side,speed),fx=(i,x,1.-w,l))
        if 7594<=f<7678:
            # The left and right banks are separate impressions of the same inverted city.
            depth=.105+.81*roll(f,7594,7618,1.34)+.25*u
            slant=(18-22*c+14*d-13*h+21*u)*side
            p=base@T(2.42-.88*b+.48*c-.63*d+.69*e+.84*v,-.11*side)@Z(-84+slant)
            s.draw('pipes',p@X(21+25*v)@Y(side*(12.-14.*d))@S(2.33,.48*depth),
                   ROSE if side>0 else COLD)
            s.draw('brine',p@T(0.,.21*depth)@S(2.19,.041),MINT if side<0 else FUCHSIA)
    if f<7678:
        # One point tracing the changing radius of the curve.
        angle=rad(125-78*a-112*b-98*c-65*d-58*e-66*j-79*v)
        ox=x+.114
        rr=.81+.53*a+.27*b-.41*d+.46*u+.73*v
        orbit(s,ox,0,rr,theta,42,.006,INK if reverse else SURF,phase=11-54*d,span=309)
        spark(s,ox+rr*cos(angle),.71*rr*sin(angle),.118,RED,theta)
    else:
        sy=-.59+.55*l
        filament(s,-1.78,sy,1.78,sy,WHITE,.006)
        spark(s,-1.58+1.776*l,sy,.062,RED)
    if f>=7691:
        q=out(f,7690.55,7704,1.84)
        s.flat('morning',0.,0.,32/9,MILK,height=2,mode=28,prop=(q,))

def waterline(s,f):
    a,b,c,d,e,h=(out(f,n-.45,n+10,2.55) for n in (7704,7721,7735,7748,7761,7783))
    x,y,size=tide(f)
    sky(s,f,MILK,0,.02,0,.83)
    position=.41+.41*a+.34*b-.64*c+.47*d-.46*e
    r=.08+.31*a+.31*b+.19*c-.21*d-.23*e-.41*h
    spin=3+12*a-6*b-21*c+18*d+24*e
    center=.196+.39*a+.27*b-.36*c+.22*d-.52*e
    if r>.011:
        s.flat('district',center,0.,r*2,'07235e 197ab1 86eafa fffff6',spin,
               height=r*2,mode=24,second='crest',prop=(.66-.77*c,-.45+.39*b+.18*d))
        orbit(s,center,0.,r*1.32,spin,66,.017,ROSE,phase=107-28*d,span=192,thick=True)
        orbit(s,center,0.,r*1.045,0,0,.004,ULTRA,phase=-60+41*e,span=211)
    for side in [-1,1]:
        rim=T(.196,0)@Z(180*(side<0))
        v=.84+.17*a-.21*c+.19*d+.17*h
        s.draw('citadel',rim@T(.35+side*position,v+.35)@Z(174+side*5*d)@S(2.26,.655),
               ULTRA if side<0 else COLD)
        if side>0:
            s.draw('crest',rim@T(1.28+.18*d,v+.25)@Z(183)@S(1.76,.69),MINT)
    line=-.548-.146*b+.161*c-.069*e-.197*h
    s.flat('district',0.,0.,32/9,'052052 1566b6 7ccedc f8fffe',height=2.,mode=29,second='morning',
           prop=(line,.07*a+.059*b+.063*c+.053*d,.056+.09*b+.073*c-.081*e,spin*.04))
    ypos=y-size*.29
    filament(s,-1.78,ypos,.11,ypos,'3882ab',.0025)
    filament(s,.196,-.008,1.78,-.008,'164c96',.0038)
    if f>=7761:
        flake=[out(f,k-.47,k+3.51,2.) for k in (7761,7769,7774,7779,7783,7787)]
        z,bb,cc,dd,hh,ww=flake
        length=.33*z+.16*bb+.13*cc+.12*dd+.34*hh+.28*ww
        s.flat('flat',0,0,32/9,'184b92 c13c7d 224398 f22565',height=2.,mode=20,
               prop=(length,.34*cc+.49*hh,.28*dd+.24*hh,z*.23+cc*.28+ww*.49))
        for sign in (-1,1):
            pt=.85*length*sign
            spark(s,.196-pt*.411,-.008+pt,.053+.014*cc,RED,-22.,1.86)
    spark(s,.196,-.008,.064+.045*e-.075*h,RED,0.,1.31)
