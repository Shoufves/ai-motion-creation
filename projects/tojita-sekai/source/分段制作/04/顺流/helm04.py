"""Camera and print cues for the final crest. All timing in absolute 30 fps frames."""
from press import T, Z, S, cut, soft, out, roll, sin, pi
from finale04 import reed, counterprint
from riptide import trough
from imprint import blade

def paper(s,f):
    # The split is carried through the print. Only the foil turns over.
    t=cut(f,4446,4473)
    a=out(f,4445.66,4453,2.3)
    b=out(f,4455.18,4462,2.5)
    c=out(f,4459.52,4466,2)
    d=roll(f,4466,4473,1.8)
    travel=.22*a+.43*b+.57*c+.38*t+1.27*d
    tilt=-22.+9.*a+6.*b-6.*d
    x=.11-.58*a-.22*b-.29*t
    y=.064+.004*a+.061*b+.12*t
    w=1.82-.57*a-.19*b-.08*t
    s.start('051946')
    s.bg('Bay','ultra',x=-.73+.69*t,y=-.61+.21*t,angle=tilt*.39,size=1.07)
    s.sheet(True)
    leaves=[(1,4.9,1.62,-1.31,1.62,-1.12,'Chasm','pole',0),
            (-1,5.1,1.28,-1.53,1.87,.82,'Bay','sea',0),
            (1,5.4,.62,.05,.46,.61,'morning','sky',3),
            (-1,5.9,.57,-.65,1.13,-.47,'vapor','jade2',0),
            (-1,3.4,.18,.23,.48,-.71,'Azure','royal',1),
            (1,4.2,.33,.58,.66,.56,'citadel','saffron',1),
            (1,4.7,.085,1.67,.26,-1.18,'citadel','milk',1),
            (-1,3.9,.12,1.2,.83,-.89,'brine','sea',1)]
    for i,(sg,L,r,z,ay,dz,name,p,mode) in enumerate(leaves):
        j=soft(f,4447+1.17*i,4455+1.17*i)
        beat=soft(f,4456+1.48*i,4461+1.48*i)
        peel=(.22+.14*(i%4))*(j+1.36*beat)*(1.+1.48*d)
        origin=(x+.24*w+.034*i+peel*.275,y+sg*(.063+.087*peel),z)
        blade(s,origin,(L*.89,sg*(ay*1.45+peel*.39),dz*1.61),
              (r,sg*(.37+.31*sin(i*3.)+.67*beat),-sg*.88,-.55+.48*sin(i)),
              (sg*(24+33*i-146*beat+13*c),sg*(96-24*i-47*b-54*beat+39*d),tilt),
              p,name,mode,travel*.26+.62*i,i)
    s.sheet()
    m=T(x,y)@Z(tilt)
    s.draw('broadside',m@T(.02,-.018)@S(w*.54,w*.243),'051041')
    s.draw('broadside',m@S(w*.5,w*.225),'porcelain',mode=50,prop=(.077+.46*d,))
    s.draw('clasp',m@S(w*.5,w*.225),'pollen')
    s.sheet(True)
    for i,sg in enumerate((1,-1,1)):
        v=cut(f,[4446,4453,4461][i],[4454,4460,4472][i])
        if v<=0 or v>=1:continue
        edge=-3.+v**1.38*4.6
        blade(s,(edge,sg*(.18+.71*v),1.16),(1.83,.88*sg,1.35),
              (.58*sg,-.34*sg,.6,1.1),(42,-97+204*v,tilt-8),['pole','jade','sea'][i],
              ['vapor','Bay','morning'][i],i,.42*i+v,i+19)
    s.sheet()

def rig(f):
    # At the fourth beat the lens has cleared both crests. The water still rolls.
    first=soft(f,5332,5365)
    back=soft(f,5359,5369)
    left=out(f,5372.78,5383,2.)
    coast=soft(f,5378,5395)
    vault=soft(f,5385,5395)
    over=soft(f,5394.6,5404)
    through=out(f,5403.4,5411,2)
    far=roll(f,5406,5417,2)
    px=-5.72+3.48*first+1.41*back-1.64*left-2.99*coast+.78*over+2.83*through-2.87*far
    py=2.55+1.22*first+.85*back-.86*left-.68*coast+1.21*vault+1.13*over-.8*through-1.34*far
    pz=-16.52+1.68*first-7.08*back+5.63*left+3.57*coast+5.55*over+12.83*through+18.8*far
    turn=28.-17.1*first-12.31*back+10.6*left+11.4*coast-4.7*over-21.6*through-13.8*far
    look=-8.41+4.46*first+7.45*back+3.34*left+2.98*coast-1.86*vault-.55*over+4.7*through+1.66*far
    cant=-13.+10.2*first-2.*back+7.83*left+10.2*coast-5.8*over-10.1*through-3.4*far
    focal=1.51+.08*first-.19*back+.032*left+.05*coast-.19*over+.18*through+.06*far
    return dict(place=(px,py,pz,0.),optic=(focal,turn,look,cant),
                aim=(.06-.09*left,.017-.08*first+.093*back,0.,0.))

def incise(s,f):
    # Each tap cuts a different depth into a single diagonal.
    t=cut(f,5259,5299)
    a=out(f,5258.7,5265,2.75)
    b=out(f,5263.73,5269,2)
    c=out(f,5271.67,5278,2.75)
    d=out(f,5280.55,5286,2.6)
    e=out(f,5289.27,5295,2.15)
    g=roll(f,5291,5299,2.6)
    x=-.515-.23*t-.095*a-.11*b-.26*c-.37*d-.66*e-1.4*g
    y=-.253+.15*a+.055*b+.18*c+.13*d-.165*e-.5*g
    ang=24.-6.*a-5.*b-8.*c-6.*d+4.*e+10.*g
    scale=.58+.32*a+.32*b+.33*c+.23*d+.27*e+.64*g
    kick=.26+.14*a+.19*b+.16*c+.28*d+.24*e-.52*g
    speed=.63*t+.14*a+.22*b+.46*c+.25*d+.27*e+.28*g
    u,z,p=1.,9.,0.
    for n,(start,end) in enumerate(((5258,5266),(5280,5286),(5290,5296))):
        if start<=f<end:
            m=cut(f,start,end)
            u=(-1.)**n;z=-2.67+5.71*m;p=.21*sin(m*pi)
    phase=0 if f<5272 else 1 if f<5281 else 2 if f<5290 else 4
    s.start('092593')
    s.own('narrows')
    s.custom('narrows',uniforms=dict(shift=(x,y,scale,ang),thrust=(speed,kick,.37*c-.19*g,.48*d+.66*e),
             pulse=(u,z,p,0.),phase=phase),city='Chasm',city2='basin',litho='Azure',art='citadel',foil='@Foil')
    tr=T(x,y)@Z(ang)@S(scale)
    s.draw('broadside',tr@S(.275,.106),'061350')
    s.draw('broadside',tr@T(.006,.003)@S(.266,.094),'white',mode=50,prop=(.17,))
    s.draw('clasp',tr@T(.006,.003)@S(.266,.094),'pollen')

def leaf(s,f):
    t=cut(f,5299,5334)
    a=out(f,5298.6,5306,2.5)
    b=out(f,5308.91,5314,2.5)
    c=out(f,5317.74,5321,2.5)
    d=out(f,5322.1,5327,3)
    e=out(f,5328.7,5334,2)
    side=.82-.38*a-.43*b-.38*c-.21*d-.31*e
    lift=.17-.28*a-.18*b-.23*c-.075*d+.11*e
    zoom=2.56+.31*a+.46*b+.29*c+.27*d+.62*e
    angle=13.-12*a-8*b-3*c+2*d+5*e
    yaw=16.-23*a-9*b-6*c-3*d
    pitch=-27+15*a+4*b-6*d+2*e
    depth=-.46+.22*b+.15*c+.31*d
    scale=.47+.05*a+.18*b+.045*c-.105*d+.13*e
    curl=.27+.18*t+.32*b+.15*c+.14*d+.28*e
    phase=4 if f<5309 else 3 if f<5318 else 1 if f<5323 else 2
    s.start('0728ac')
    s.bg('ether','ultra' if phase==4 else 'royal',size=1.31,angle=.55*angle)
    s.sheet(True)
    reed(s,f,(side,lift),zoom,angle,yaw,pitch,depth,scale,curl,phase,.41,t*1.31,-.21+.31*t)
    s.sheet()

def surface(s,f):
    a=out(f,5416.66,5421,2.6)
    b=out(f,5420.8,5426,2.1)
    c=out(f,5425.82,5430,2.1)
    d=out(f,5430.12,5435,2.7)
    e=out(f,5434.45,5440,2.)
    t=cut(f,5417,5443)
    lens=(1.46+.35*a+.58*b+.16*d+.11*e,16.+8.*a+6.*b+2.*c+4.*e,
          -72.+14.*a+13.*b+7.*c+5.*d+4.*e,-12.+10.*a+6.*b+5.*c+4.*d)
    focus=(1.61,-.19-.076*a-.15*b-.13*d,-.25+.14*a+.08*b+.11*c-.12*d)
    trough(s,f,lens,focus,120.+.82*(f-5417),.76+.18*t+.21*b+.39*c-.52*e,2,
           bank=11+22*a+12*b-4.*c-28.*d,tilt=-4.+8*a-5*b,height=.297,power=1.29)
    counterprint(s,1 if f<5421 else 0 if f<5426 else 2 if f<5435 else 3,.11)

def reveal(s,f):
    # Over the lip and out to sea, without orbiting back to the starting side.
    t=cut(f,5443,5474)
    a=out(f,5442.64,5450,2.45)
    b=soft(f,5446,5457)
    c=soft(f,5454,5471)
    lens=(2.68+2.57*a+2.18*b-3.01*c,35.+7.*a+9.*b-41*c,
          -28.+13.*a+12.*b+15.*c,13.+4.*a-5.*b-19.*c)
    focus=(1.72,-.45+.1*a+.16*b-.23*c,-.21+.255*a-.27*b+.125*c)
    trough(s,f,lens,focus,146.+1.17*(f-5443)+2.73*a+2.16*c,1.22-.36*b+.46*c,
           0,bank=8.+11.*a+7*b-44*c,tilt=-3+4*b,height=.424,power=1.27)
    counterprint(s,0 if f<5453 else 1 if f<5460 else 3,.07+.21*t)
