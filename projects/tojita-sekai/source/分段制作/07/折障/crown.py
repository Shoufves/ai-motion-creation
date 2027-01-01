from press import *

def palm(s,f):
    # Catching the falling mark returns the branch to the hand; this time the fingers don't close.
    a=out(f,B[32]-.5,B[33],2.5)
    b=out(f,B[33]-.5,B[34],2.2)
    c=soft(f,B[34],B[36])
    wind=run(f,32,4)
    x=.45-.31*a-.21*b+.08*c
    y=.094-.11*a-.23*b-1.6*c
    sky(s,f,DUSK,x,y,-14*a,.92)
    veil(s,f,1.23,1.19-.79*c,3.54,MINT,194)
    veil(s,f,-1.4,-.92-.31*b,3.21,ULTRA,6)
    g=T(x,y)@Z(23-26*a+11*b)
    m=g@T(0,-.38-.44*b)@S(2.65-1.23*a,1.6-.74*a,1.)@T(-.3,-.148)
    s.draw('turn2',T(.01,.015)@m,OPAL)
    s.draw('turn2',m,'040923 122654 468ebe b6ffff',mode=19,second='@Filament',prop=(x,y))
    for side in (-1,1):
        mm=g@Z(180*(side>0))@T(0,-.1+2.23*a)
        s.draw('@Glaze',mm@T(0,1.31)@S(3.21,.33,1),OPAL)
        s.draw('flat',mm@T(0,.96)@S(3.21,.022,1),ROSE)
    if f>=B[33]:
        for j in range(7):
            h=out(f,B[33]+j*.91,B[35]+j*.27,1.7)
            q=T(x,y)@Z((j-3)*20*h+11*c)
            s.draw('@Bolt',q@T(0,1.37*h)@S(.91*h,1.41*h,1),[MINT,OPAL,ROSE][j%3])
        g=T(x,y)@Z(-16+33*c)
        for j in range(5):
            h=out(f,B[33]+j*1.04,B[35]+j*.7,2.2)
            q=g@Z((j-2)*16*(1.-c))
            s.draw('Spine',q@T(0,1.42*h+.52*c)@S(.47*h,1.52*h+.54*c,1),[MINT,MORNING,SAKURA,OPAL,COLD][j])
    petal(s,x,y,1.11-.43*a-.21*b,-386-63*a-19*b,-8-49*b,.38,True)
    s.flying=(0.,.09*c,.049*hit(f),.044*a)
    s.pivot=x,y

def route(s,f):
    if f<B[36]:palm(s,f)
    elif f<B[48]:
        from fane import lift
        lift(s,f)
    else:
        from wind import route as close
        close(s,f)
