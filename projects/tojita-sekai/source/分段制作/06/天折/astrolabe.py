"""The first bloom, seen from above the vault. Flowers turn into ribs of the sky."""
from fold import (S,T,X,Y,Z,cut,soft,out,roll,rad,cos,sin,pi,sky,moon,disk,orbit,
                  spark,veil,heavens,series,NAVY,ULTRA,COLD,MINT,OPAL,SKY,LACE,
                  ROSE,CAP,NEG,GILT,INK,WHITE,RED,SURF,CREAM)

def iris(s,m,angle,k,col):
    for j in range(2):
        for i in range(9 if not j else 6):
            a=angle+40*i if not j else angle+60*i+15
            p=i+j*12
            phi=.19+.78*(1.-k)-.078*cos(p*3.74)+.14*j
            m0=m@Z(a)@Y(12+3*sin(p))
            length=(1.035-.32*j)*(.95+.11*sin(p*4.1))
            s.draw('petal'+str(p%3),m0,col[(i+2*j)%len(col)],1,
                  (length,.256+.08*j,phi,p*1.93),(-.16+.13*sin(p*4.3),.062*j),fx=(.06,1.04))
    for i in range(18):
        s.draw('anther',m@Z(angle+20*i),[OPAL,ROSE,MINT][i%3],2,(.17+.03*sin(i),.21+.08*k,.14,i),(.052,.24))

def astrolabe(s,f):
    q=out(f,7523.5,7535,2.6)
    v=out(f,7536.6,7547,3)
    e=out(f,7549.6,7562,2.7)
    k=.38+.38*q+.24*v
    from chant import gate
    _,(x,y),_,_=gate(f)
    x+=-.61*v-.11*e
    y+=-.193*v+.102*e
    a=32-16*q-6*v-27*e
    radius=.41+.65*q+.21*v-.12*e
    sky(s,f,NAVY,x,y,a,.95-.25*v)
    veil(s,f,-1.52,-1.24+.42*q,2.87,MINT,19.)
    veil(s,f,1.51+1.35*v,1.09-.24*q,3.18,ULTRA,191.)
    root=T(x,y,.08+.19*v-.23*e)@Z(a+18*e)@Y(13-47*q+20*v+14*e)@X(11+31*v+45*e)
    series(s,f,7523,24,(x,y),1.48+.11*q,a)
    s.sheet(True)
    for i,(scale,tilt,thick) in enumerate(((1.56,39,.145),(1.32,-29,.116),(1.69,-5,.044))):
        r=radius*scale
        base=root@X(tilt*(1-e))@Z(a*(1+i)-94*v+83*e)
        for j in range(3):
            shade=([COLD,ROSE,MINT],[MINT,LACE,ULTRA],[ROSE,COLD,OPAL])[i][j]
            s.draw(['@Glaze','district','@Filament'][i],base,shade,3,
                   (rad(120*j),rad(117),r,thick*radius),(.03,.05,.03,.17),mode=9)
    iris(s,root@S(radius),-12*q-28*v,k,[ROSE,MINT,COLD,ROSE] if f<7550 else [MINT,ULTRA,OPAL,COLD])
    s.sheet(False)
    extent=max(.094,radius*(1.-e))
    s.flat('@dawn',x,y,1.02*extent,SKY,a+32*v,height=1.02*extent*(1-.54*v))
    disk(s,x,y,.119*extent,RED)
    spark(s,x,y,.22*extent+.14*e,CREAM,a-80*e,1.+1.8*e)
    if f>=7537:
        orbit(s,x,y,1.88+.1*v,27-25*e,72+11*e,.048,COLD,phase=194+25*v,span=144,thick=True)
    if f>=7550:
        orbit(s,x,y,1.86,7-6*e,84+3*e,.066,MINT,phase=200+3*e,span=146,thick=True)
    if f>=7533:
        from tension import fold_edge
        reveal=out(f,7532.4,7538,1.85)
        fold_edge(s,2.43-1.61*reveal-.79*soft(f,7548,7567),.12-.35*e,.23-.032*v)

def passage(s,f):
    from tension import flick,stave
    if f<7564:astrolabe(s,f)
    elif f<7581:flick(s,f)
    else:stave(s,f)
