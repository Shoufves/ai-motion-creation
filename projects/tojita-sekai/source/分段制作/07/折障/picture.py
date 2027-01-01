"""Printed as one woodcut. A fold is a projection of this image, not a slice from a wheel."""
from press import *

CINNABAR='3a0c42 a1094c ff214e ff6d61'
BLOOD='cb1444 e7294b fd5374 ffc7b1'
LAPIS='030d2c 061b67 154bc0 4ee4fe'
INDIGO='0a2050 1b4fb8 55c8ef edfbea'
DUSKWAVE='041034 0d277f 418fe4 f9f6e4'
GREENWAVE='041335 007688 48d7c3 eaffc9'
BLOSSOM='130e36 651147 fd1450 ffb3a0'
BONE='82a8bf d1ece7 fffbd9 fffdf1'
ALABASTER='fff5da'

def print_leaf(s):
    # A skyline engraved in the sky and its reflection in the lower waves.
    s.start(INK)
    s.bg('ether',LAPIS,13,x=.23,y=.12,size=1.17)
    s.flat('crest',-.83,.22,3.97,'090e2d 19268c 106fe4 1de0e6',186.)
    s.flat('crest',1.49,.12,3.85,'060d30 1b3693 2179f1 b2f9ff',-9.)
    x,y,r=-.19,.26,.492
    disk(s,x,y,r+.035,INK)
    disk(s,x,y,r+.018,ALABASTER)
    disk(s,x,y,r,CINNABAR,'@Glaze')
    for j in range(4):
        orbit(s,x,y,r+.117+j*.015,-11.,.0,.0023,ALABASTER,phase=34.+j*7.,span=200.-j*13)
    for side in (-1,1):
        # Fold an upside-down white city around the fan's upper arc.
        ang=side*34.
        m=T(0,-.74)@Z(ang)@T(.007,1.029)@Z(180.)
        s.draw('citadel',m@T(0,.017)@S(.976,.45,1),INK)
        s.draw('citadel',m@S(.976,.45,1),BONE)
        s.draw('citadel',m@T(.12,-.18)@S(1.09,.59,1),INDIGO)
        for j in range(2):
            offset=.13+.21*j
            mm=T(0,-.74)@Z(ang*1.61+side*6*j)@T(offset,1.105)@Z(180.)
            s.draw('citadel',mm@T(0,.008)@S(.77,.32,1),INK)
            s.draw('citadel',mm@S(.77,.32,1),BONE)
    # Lacquer sun and a single curled wave. The crest cuts into one edge of the print.
    for j in range(6):
        m=T(.27,.39-j*.047)@Z(5.)@T(-.78+.176*(j%4),0)
        s.draw('flat',m@S(.44-.048*j,.005+.004*(j%2),1),ALABASTER)
    m=T(.67,-.124)@Z(-9.)@S(1.14,.59,1)
    s.draw('roller_full',T(0,.014)@m,INK)
    s.draw('roller_full',m,ALABASTER)
    s.draw('roller_full',T(.01,-.018)@m,GREENWAVE)
    m=T(-.73,-.31)@Z(6.)@S(-.91,.54,1.)
    s.draw('roller_full',T(0,.017)@m,ALABASTER)
    s.draw('roller_full',m,DUSKWAVE)
    for j in range(3):
        orbit(s,.029,.176,.76+.14*j,-16.+j*6,78.-j*3,.005-.001*j,ALABASTER if j!=1 else ROUGE,phase=162.,span=232.)
    # Diagonal boughs cut across multiple panels. Avoid distributing one motif per fold.
    for j,(tx,ty,scale,a) in enumerate([(-1.03,-.17,.75,14.),(.91,-.29,-.66,7.),(-1.43,-.53,.58,-9.)]):
        m=T(tx,ty)@Z(a)@S(scale,.72*abs(scale),1)
        for px,py in ((.011,0.),(.0,.012),(-.01,0)):
            s.draw('bloom',T(px,py)@m,ALABASTER)
        s.draw('bloom',m,BLOSSOM if j!=2 else GREENWAVE)
    m=T(x+.011,y-.039)@Z(7.)
    s.draw('@spark',m@S(.203,.316,1.),INK)
    s.draw('@spark',m@S(.19,.303,1.),ALABASTER)
    # Inlaid star trails, restrained to the blue sky and sea.
    rng=np.random.default_rng(907)
    for i in range(37):
        d=rng.uniform(-1.37,1.37)
        t=rng.uniform(.48,1.37)
        xx,yy=t*sin(d),t*cos(d)-.74
        if (xx-x)**2+(yy-y)**2<r*r:continue
        v=rng.uniform(.013,.063)
        spark(s,xx,yy,v,ALABASTER if i%3 else SURF,i*14.,1.34)
    s.snapshot('$ceremony')
