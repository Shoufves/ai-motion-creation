"""The fourth phrase opens a gap, then compresses its entire scale into one point."""
from fold import (S,T,X,Y,Z,cut,soft,out,roll,rad,cos,sin,pi,sky,moon,disk,orbit,
                  spark,veil,heavens,series,NAVY,ULTRA,COLD,MINT,OPAL,SKY,LACE,
                  ROSE,CAP,NEG,GILT,INK,WHITE,RED,SURF,CREAM,second)
from astrolabe import iris

def slipcase(s):
    if getattr(s,'printed',False):return
    frame=s.frame
    s.frame=7791
    second(s,7791)
    s.pull()
    s.frame=frame
    s.printed=True

def split(f):
    a,b,h,k=(out(f,n-.5,n+10,2.4) for n in [7805,7818,7831,7838])
    return a,b,h,k,.012*soft(f,7791,7799)+.11*a+.63*b+1.18*h+1.06*k

def fissure(s,f):
    slipcase(s)
    a,b,h,k,gap=split(f)
    q=cut(f,7792,7845)
    x=.196-.1*b-.096*h
    y=-.008+.046*a-.038*h
    angle=-24+8*b+4*h+12*k
    sky(s,f,NAVY,x,y,angle,.9-.2*q)
    radius=.16+.06*a+.34*b+.71*h+.76*k
    # A positive/negative pair: the wall on the inside, the same ground print on its reverse.
    disk(s,x,y,radius,COLD,'morning',angle=11*q-21)
    moon(s,x,y,.83*radius,-84+42*q,-.21+.59*h,ROSE,True)
    s.flat('@dawn',x,y,radius*1.24,LACE,-55*q)
    star=.037+.097*a+.179*b+.15*h-.37*k
    spark(s,x,y,star,WHITE,angle,1.69)
    spark(s,x,y,star*.34,RED,angle+45,1.69)
    for side in (-1,1):
        # The blue teeth of the broken shell peel off the edge in different directions.
        mid=T(x,y)@Z(angle+(180 if side<0 else 0))
        dist=.21+.31*a+.28*b+.34*h+.44*k
        size=2.38+1.96*q
        s.draw('citadel',mid@T(dist+.41,0)@Z(90)@S(.5*size,.83),MINT if side>0 else LACE)
        for i in range(3):
            base=mid@T(dist+.19*i,.19*side*i)@Y(15+10*i)
            r=2.34+.51*i
            s.draw(['@Glaze','district','morning'][i],base@T(r,0)@Z(180),
                   [ROSE,ULTRA,MINT][i] if side>0 else [MINT,LACE,ROSE][i],3,
                   (-.97,1.94,r,.095+.069*i),(.43,.048,0.,0.),mode=5,prop=(.35,))
        if f>=7805:
            scale=.67+.23*b+.13*h
            s.draw('bloom',mid@T(dist+.05,side*(.89-.29*h))@Z(97+side*13*k)@S(scale,.56*scale),ROSE if side>0 else OPAL)
    if f>=7826:
        from tension import fold_edge
        onset=out(f,7825.5,7832,2.1)
        drift=soft(f,7832,7849)
        fold_edge(s,1.44-.862*onset+.35*drift,-.386,.17)
    for side in (-1,1):
        s.flat('district',0,0,32/9,ULTRA if side<0 else ROSE,height=2.,mode=17,
               second='proof',prop=(side,gap,a))
    if f>=7831:
        for side in (-1,1):
            orbit(s,x,y,.94+.36*h+.43*k,-39+61*k,58*side,.009,SKY if side>0 else ROSE,
                  phase=174+90*side+37*h,span=146,thick=True)

def tower(s,f):
    hits=[7844,7853,7862,7875,7888,7902]
    a,b,h,j,k,n=(out(f,t-.53,t+(7 if t<7862 else 11),2.65) for t in hits)
    u=cut(f,7844,7902)
    run=a*.32+b*.17+h*1.29+j*1.63+k*1.33+.59*u
    x,y=.02-.335*h+.44*j-.155*k,.13*a-.28*h+.29*j
    tilt=3-28*a+16*b+35*h+23*j-46*k
    sky(s,f,CAP if f<7875 else ULTRA,x,y,tilt,.81)
    for side in (-1,1):
        veil(s,f,side*(1.4+.38*sin(run)),side*.75,3.58,OPAL if f>=7875 else COLD,tilt+180*(side>0))
    arc=.76+.082*a-.31*h+.13*j-.29*k
    moon(s,x,y,arc,13-54*u,-.64-.19*k,ROSE)
    heavens(s,x,y,arc*1.2,28*run,.15,OPAL)
    # Walk *across* the vaulted ribs, progressively occluding the previous one.
    for i in range(8,-1,-1):
        z=i*.61+.61-run
        d=.24+1.69/(1.7+max(-1.44,z))
        for side in (-1,1):
            r=side*(-1 if i%2 else 1)
            w=.18+.087*d
            pos=(d-.27)*side
            direction=tilt+7*i+8*side*sin(.91*i+run)
            xp=x+pos*cos(rad(direction))
            yp=y+pos*sin(rad(direction))
            angle=rad(-direction+180*(side<0))
            if abs(pos)>2.95:continue
            col=(COLD,ULTRA,ROSE,MINT,SKY,ULTRA,ROSE)[(i+int(r))%7]
            bg=['Chasm','morning','district','Hull','fresco','district'][i%6]
            s.flat(bg,0,0,32/9,col,height=2,mode=18,
                   prop=(xp,yp,angle,w),second='@Glaze')
            if i%2==0:
                m=T(xp,yp)@Z(direction)@Z(180*(side<0))
                s.draw('Spine',m@T(.098,-.36*side)@Z(41)@S(.17*d,.32*d),LACE if side<0 else OPAL)
    # The carrier travels along the divide, in negative space rather than a new exterior shot.
    size=.29+.13*b+.21*h+.57*j+.64*k
    m=T(x,y)@Z(tilt-82+5*h)
    for side in (-1,1):
        s.draw('@Filament',m@T(.68*size,side*.12*size)@Z(9*side),ROSE if side>0 else MINT,3,
               (-.188,.376,2.35*size,.031*size),(.02,.01,0.,0.),mode=5,prop=(.62,))
    s.draw('brine',m@T(.49*size,0)@S(.81*size,.094*size),OPAL)
    s.draw('broadside',m@S(size*.5,size*.225),LACE)
    s.draw('clasp',m@S(size*.5,size*.225),ROSE)
    spark(s,x-.053*size,y+.076*size,.085,WHITE,tilt,1.3)
    if f>=7853:
        sight(s,f,True)
    else:
        from tension import fold_edge
        fold_edge(s,.578+.35*soft(f,7832,7849)+.045*soft(f,7848,7855),-.386,.17)

def sight(s,f,live=False):
    # A fixed eye in the upper sky. The travelling architecture is confined to its iris.
    t=out(f,7852.5,7864,2.84)
    a,b,c=(out(f,n-.53,n+10,2.3) for n in [7862,7875,7888])
    shut=[out(f,n-.48,n+5,2.12) for n in (7902,7915,7923,7928,7932,7937,7941)]
    u=sum(shut)/7.
    pressure=.33*shut[0]+.17*shut[1]+.13*shut[2]+.1*shut[3]+.09*shut[4]+.08*shut[5]+.1*shut[6]
    # The letter at the right has its own line of sky; nothing moves underneath it.
    px=.04-.674*t-.11*a+.208*b-.095*c+.671*pressure
    py=.14-.093*t+.093*a-.19*b+.125*c-.037*pressure
    width=2.7-1.82*t-.131*a+.166*b-.127*c+.083*pressure
    angle=15-24*t+15*a-14*b+12*c-4*pressure
    if live:
        s.snapshot('$vault')
    else:
        sky(s,f,ULTRA,px,py,angle,.72)
        r=.762+.49*pressure
        for sign in [-1,1]:
            m=T(px,py)@Z(180*(sign>0)+angle)
            s.draw('citadel',m@T(.78*sign*(1.-u),-.94+.58*u)@S(2.45,1.13),ROSE if sign>0 else MINT)
        s.flat('district',px,py,r*2,ROSE,angle-46*u,height=r*2,mode=24,second='morning',prop=(.67*u,.21-u))
        s.snapshot('$vault')
    axis=T(px,py)@Z(angle)
    lid=axis@S(width,width*(.94+.19*a-.295*b+.112*c)*(1.-.94*pressure))
    ir=width*(.762+.16*a-.29*b+.126*c+.43*pressure)
    core=axis@T(-.032*t-.118*a+.17*b-.019*c,.02)
    s.draw('iris',core@Z(13+78*t-61*a-27*b+64*c+18*u)@S(ir),
           MINT if f<7888 else FOCUS,mode=25,prop=(.44-.84*b+.48*c-.516*u,))
    pupil=ir*(.28+.29*t-.22*a+.139*b+.064*c-.48*pressure)
    s.draw('iris',core@S(pupil),INK,mode=23,second='$vault')
    s.draw('@spark',core@Z(19-19*t)@S(.076+.043*b+.037*u,.13+.056*b+.14*u),CREAM)
    s.draw('@spark',core@T(ir*.32,ir*.43)@Z(27)@S(.046+.026*c),WHITE)
    s.snapshot('$cornea')
    sky(s,f,NIGHTF,px,py,angle,.68)
    s.flat('crest',-1.41-.29*u,-1.29+.27*a-.18*c,3.82,MINT,11.)
    s.flat('citadel',-.92+.35*b-.63*u,1.42-.35*t+.22*u,4.5,LACE,186.)
    for sign in [-1,1]:
        pos=axis@Z(180*(sign<0))
        p=pos@T(-.69+.38*b,1.47-.38*a+.32*b-.32*c+.38*pressure)
        s.draw('crest',p@Z(187)@S(1.91,.72),ROSE if sign>0 else COLD)
    s.draw('eyeWhite',lid@S(2,1),WHITE,mode=23,second='$cornea')
    s.draw('lids',T(-.014,-.016)@lid@S(2,1),RED)
    s.draw('lids',T(.002,.006)@lid@S(2,1),SURF)
    s.draw('lids',lid@S(2,1),INK)
    for side in [-1,1]:
        d=.69-.58*pressure
        arc=T(px,py)@Z(angle+180*(side<0))
        s.draw('@Glaze',arc@T(-.07,-2.4-d),MINT if side<0 else ROSE,3,
               (.75,1.68,2.49+.04*a,.028+.021*pressure),(.04,.0,.05,.19),mode=5,prop=(.45,))
    if f>=7902:
        # Successively closer images of the same lid; each beat removes an interval of sky.
        for i,beat in enumerate(shut):
            if beat<=0.:continue
            for sign in (-1,1):
                arc=axis@Z(180*(sign<0))
                d=(.57+.12*i)*(1.-.77*beat)*(.89-.66*u)
                s.draw('@Filament',arc@T(0.,-4.1-d),[ULTRA,MINT,ROSE,OPAL][i%4],3,
                       (1.09,.965,4.1,.019+.012*beat),(.03,.014,.13,.11),mode=5,prop=(.67,))
        spark(s,px,py,.068+.121*pressure,CREAM,0.,1.29-.68*pressure)
    s.snapshot('$inkwell')
    s.flat('ether',0.,0.,32/9,NIGHTF,height=2.,mode=31,second='$inkwell',
           prop=(.807+1.37*pressure,-.071-.53*pressure,.04))

NIGHTF='040b26 08194a 13326b 285998'
FOCUS='230931 ac1854 f85591 fff6ed'

DRUMS=[7945,7950,7958,7963,7967,7970,7973,7976,7979,7982,7985,7988,7991,7993,7997,7999,8003]
def benediction(s,f):
    # All of the reflected skies fold into the gap over her unclosed palm.
    t=cut(f,7945,8005)
    notes=[out(f,k-.48,k+2.67,1.9) for k in DRUMS]
    c=sum(notes)/len(notes)
    bang=out(f,8005,8009)
    x,y=.042+.038*c,.038+.096*c
    sky(s,f,NAVY if f<8005 else CAP,x,y,-15*c,1.04)
    scale=1.3-.75*c
    phi=-11+7*t
    if f<8005:
        for side in (-1,1):
            veil(s,f,side*(1.4+.9*c),side*(.91+.5*c),3.37,ULTRA if side<0 else COLD,phi+180*(side>0))
        series(s,f,7943,24,(x,y),scale*1.03,phi*4)
        s.sheet(True)
        root=T(x,y,-.05)@Z(phi+52*c)@X(23-23*c)@S(scale)
        for i,beat in enumerate(notes):
            p=root@Z(360*i/17.)@T(0,.64+.64*(1-beat),-.02*i)@X(-21+14*beat)
            m=p@Z(52+34*beat)@S(1.14-.64*beat,.42-.27*beat)
            s.draw('broadside',m,[LACE,ROSE,MINT,ULTRA][i%4])
            s.draw('clasp',m,ROSE)
        s.sheet(False)
        orbit(s,x,y,.65*scale,phi,51-39*c,.038,ROSE,phase=112*c,span=290,thick=True)
        r=.54*(1.-.92*c)
        moon(s,x,y,r,118*c,-.62,LACE)
        s.flat('@dawn',x,y,2.12*r,MINT,-55*c)
    else:
        for sign in (-1,1):
            veil(s,f,sign*1.73,sign*(1.38-.065*bang),3.08,CAP,180*(sign>0))
        orbit(s,x,y-.22,2.36,-5,81,.009,OPAL,phase=193,span=166)
    hand_w=3.55-.43*t
    angle=4+6*t
    palm_y=y-.427-.08*(1-t)
    m=T(x,palm_y)@Z(angle)@S(.5*hand_w,.5*hand_w*615/1024)@T(1-2*.65,2*.426-1)
    if f<8005:
        s.draw('turn2',T(-.014*(1-c),-.012)@m,RED)
    s.draw('turn2',T(.0,.007)@m,OPAL)
    s.draw('turn2',m,'040923 122654 468ebe b6ffff',mode=19,second='@Filament',prop=(x,y))
    pulse=max((1-abs(f-k)/2.5 for k in DRUMS),default=0.)
    radius=(.159-.112*c)*(1+.39*max(0,pulse)) if f<8005 else .098-.02*bang
    spark(s,x,y,radius*1.53,RED if f<8005 else SURF,7*phi,.96)
    spark(s,x,y,radius,WHITE,0,1.88)
    spark(s,x,y,radius*.65,CREAM,45,1.35)
    if f>=8005:
        spark(s,x,y,.035,CREAM,45,1.13)

def close(s,f):
    if f<7844:fissure(s,f)
    elif f<7902:tower(s,f)
    elif f<7945:sight(s,f)
    else:benediction(s,f)
