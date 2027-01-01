"""Folded underside of the sky. Progress values follow individual attacks, not a tempo grid."""
from math import sin,exp
from upwell05 import out,cut,soft,roll,cast,hits

def inside(s,f):
    s.start('030833')
    if f<7230:
        # One turn of the near return; the tower tips pass behind the luminous edge.
        a=out(f,7159.65,7176,3.24)
        b=soft(f,7163,7229)
        h=hits(f,(7169,7177,7186,7195,7204,7213,7221),4.4,2.03)
        pos=(-.934+.242*a+.268*b,.279-.198*a+.067*b)
        twist=.222+.119*a-.23*b
        gap=.54+.39*a-.206*b
        u=dict(motion=(a,b,h*.142857,cut(f,7160,7230)),focus=(*pos,gap,twist))
        cast(s,'inturn',u,engraved='gallery',cap='citadel',fine='pipes',dust='crest',face='Hull')
    else:
        # Two folds close at different distances, revealing the fracture from the back.
        t=cut(f,7230,7397)
        rim=out(f,7229.62,7253,2.83)
        keel=hits(f,(7243,7256,7269,7276,7283,7300,7313,7327,7331,7340),5.1,2.4)
        cinch=out(f,7369.6,7384,3.5)
        kick=out(f,7396.6,7412,3.2)
        final=roll(f,7422.8,7443,1.64)
        falling=soft(f,7345,7397)
        aperture=.64-.096*rim-.12*t-.013*keel-.125*cinch-.125*kick-.036*final
        x=-.421+.17*rim+.164*t+.087*falling
        y=.158+.062*rim-.068*t-.052*falling
        lean=.134+.086*rim-.13*t-.069*cinch-.021*kick
        depth=.12*rim+.29*t+.029*keel+.09*cinch+.066*kick+.119*final
        veil=.112*rim+.251*t+.147*falling+.21*cinch+.182*kick+.166*final
        u=dict(motion=(depth,veil,cinch,kick),focus=(x,y,aperture,lean),
               breath=(rim,t,keel*.1,final))
        cast(s,'crease',u,engraved='gallery',cap='citadel',inner='Chasm',dust='crest',face='Hull',farwall='Valley')
