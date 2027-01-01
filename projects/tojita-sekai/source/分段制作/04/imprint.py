"""Negative water portraits. Separate curved strips peel from the moving seam."""
from press import *
from milkglass import tint

def blade(s,start,end,form,angles,palette,tex,k,shift,i):
    rgb=at.colors(tint(s.frame,tex,palette))
    a=[rad(v) for v in angles]
    par=dict(base=(*start,shift),run=(*end,0),form=form,rot=(*a,2.47*i),face=k)
    par.update({'ink%d'%j:c for j,c in enumerate(rgb)})
    s.custom('leaf',134,19,par,foil='@Foil',print=tex)

def negative(s,f):
    # The two crests stop being borders: their obverse is an airborne print of the coast.
    if f<4402:return
    s.sheet(True)
    t=cut(f,4402,4420)
    drift=.066*(f-4402)
    for i in range(9):
        sg=(-1)**i
        j=i//2
        k=out(f,4401.5+2.25*j,4406.6+2.25*j,2)
        sweep=roll(f,4411+1.31*j,4418.4+1.31*j,2)
        if k<=0:continue
        a=(.41+j*.49)*(1.+.84*sweep)
        bx=-.1-.22*t+.38*sweep
        by=-.123-.25*t
        p=['pole','pollen','sea','cedar','ink','sun','peacock','jade','porcelain'][i]
        tip=(bx,by,-.24+.21*j)
        blade(s,tip,(sg*k*(a+1.16*sweep),k*(2.1+.17*j-1.65*sweep),.36+.17*j+2.63*sweep),
              ((.36 if j else .49)*k,.77*k,-1.16*k,-.28+.2*i),
              (49*sg+31,sg*(89+62*j-107*sweep),-6+8*t),p,
              ['Chasm','morning','vapor','plinth','district'][j],[0,3,1,0,1][j],drift*.38,i)
    s.sheet()

def leaves(s,f):
    t=cut(f,4446,4473)
    d=out(f,4445.6,4450,3)
    b=out(f,4455.1,4459.7,3)
    c=out(f,4459.3,4464.7,2)
    h=roll(f,4465,4473,2)
    slip=.37*d+.56*b+.45*c+.15*t+1.38*h
    theta=-31+43*d-31*b-14*c+51*h
    s.start('051946')
    s.bg('Bay','ultra',x=-.73+.69*t,y=-.61+.21*t,angle=theta*.39,size=1.07)
    w=2.24-1.23*d-.47*b+.23*c-.43*h
    x=.16-.98*d+.37*b+.19*c-.65*h
    y=.22-.12*d-.29*b+.33*c-.27*h
    s.sheet(True)
    leaves=[
     (1,4.9,1.62,-1.31,1.62,-1.12,'Chasm','pole',0),
     (-1,5.1,1.28,-1.53,1.87,.82,'Bay','sea',0),
     (1,5.4,.62,.05,.46,.61,'morning','sky',3),
     (-1,5.9,.57,-.65,1.13,-.47,'vapor','jade2',0),
     (-1,3.4,.18,.23,.48,-.71,'Azure','royal',1),
     (1,4.2,.33,.58,.66,.56,'citadel','saffron',1),
     (1,4.7,.085,1.67,.26,-1.18,'citadel','milk',1),
     (-1,3.9,.12,1.2,.83,-.89,'brine','sea',1)]
    for i,(sg,L,r,z,ay,dz,name,p,mode) in enumerate(leaves):
        travel=.1*(i%3)+.11*i
        j=soft(f,4447+1.17*i,4455+1.17*i)
        beat=soft(f,4456+1.56*i,4460+1.56*i)
        bias=sg*(.14+.086*j+.18*h)
        peel=(.18+.146*(i%4))*(j+1.36*beat)*(1.+1.58*h)
        origin=(x+.11*w+travel*.047+peel*.26,y+bias+.085*sg*peel,z)
        tilt=sg*(24+33*i-162*beat+33*c)
        blade(s,origin,(L*.89,sg*(ay*1.63+peel*.38),dz*1.61),
              (r,sg*(.37+.31*sin(i*3.)+.67*beat),-sg*.88,-.55+.48*sin(i)),
              (tilt,sg*(96-24*i-58*b-52*beat+92*h),theta),
              p,name,mode,slip*.26+.62*i,i)
    s.sheet()
    m=Z(theta)@T(x,y)
    s.draw('broadside',m@T(.02,-.018)@S(w*.54,w*.243),'051041')
    porcelain(s,m,w,.077+.46*h)
    s.sheet(True)
    for i,sg in enumerate((1,-1,1)):
        v=cut(f,[4446,4453,4461][i],[4454,4460,4472][i])
        if v<=0 or v>=1:continue
        edge=-3.+v**1.38*4.6
        blade(s,(edge,sg*(.18+.71*v),1.16),(1.83,.88*sg,1.35),
                (.58*sg,-.34*sg,.6,1.1),(42,-97+204*v,theta-8),['pole','jade','sea'][i],
                ['vapor','Bay','morning'][i],i,.42*i+v,i+19)
    s.sheet()

def coda(s,f):
    # The last four contacts print the edge of the white porcelain at successively greater scale.
    beat=sum(out(f,k-.48,k+2.35,3) for k in (4473,4477.3,4481.6,4486))
    t=cut(f,4473,4490)
    a=-11-6.2*beat+1.44*t
    x=-.98+.28*beat-.39*t
    y=.27-.092*beat
    w=.84+.36*beat**2
    if f<4490:
        s.start('051d4d')
        s.bg('Bay','sky',angle=a*.43,size=1.21)
    k=cut(f,4489,4499)
    x-=10.6*k**1.48
    a+=31*k
    w+=3.81*k
    s.sheet(True)
    for i in range(7):
        sg=(-1)**i
        j=i//2
        strength=out(f,4472.66+4.3*j,4476.38+4.3*j)
        if strength==0:continue
        blade(s,(x+.08*w,sg*(.11+.13*j)+y,-.87+.32*i),(5.7,.64*sg,1.4+1.4*k),
            (1.12/(1+.46*i),sg*(.27+.21*j)*strength,sg*.51,-.34+.08*i),
            (sg*(26+9*j),sg*(34+j*19-45*t),a+8),
            ['cedar','jade','sea','pollen','pole','porcelain','sky'][i],['vapor','Bay','Azure'][i%3],i%3,t+.36*j,7+i)
    s.sheet()
    m=Z(a)@T(x,y)@S(w*.5,.225*w)
    for i,col in enumerate(('0b1953','1054e8','00f1c1','ff3a91','f4ffff')):
        z=max(0.,min(1.,beat-i+.99))
        if z:s.draw('broadside',m@T(.1*(5-i),.09*sg*(4-i))@S(.28+.72*z),col)
    s.draw('broadside',m,'porcelain',mode=50,prop=(.21+.24*t,))
    s.draw('clasp',m,'pollen')
