"""The last snare releases thirteen distinct sheets, followed by one untranslated breath."""
from press import *

ROLL=(9301.3,9303.5,9305.7,9307.9,9310.1,9312.3,9314.5,9316.7,9318.9,9321.1,9323.3,9325.5,9327.7)
ORDER=(6,5,7,4,8,3,9,2,10,1,11,0,12)

def shear(s,f):
    if f<9267:s.snapshot('$tower')
    if '$ceremony' not in s.texture:
        from picture import print_leaf
        print_leaf(s)
        s.ribs=s.c.program(vertex_shader=(HERE/'ribs.vert').read_text(),fragment_shader=(HERE/'shard.frag').read_text())
        s.mouth=s.c.vertex_array(s.ribs,[])
    a=out(f,9250,9265,2.11)
    b=soft(f,9257,9283)
    c=soft(f,9282,9301)
    d=soft(f,9300,9338)
    pulse=hit(f)
    x=.13-.41*a+.439*b-.2*c
    y=.05-.866*a+.011*b-.072*c-.45*out(f,9306,9335,1.38)
    # Track the red flower's projected heart until the ribs take its weight.
    hold=1.-soft(f,9258,9266)
    x+=hold*(-.049-.077*out(f,9250,9257,1.57)-x)
    y+=hold*(-.375+.052*out(f,9250,9259,2.)-y)
    phi=32.-54*a+31*b-11*c+1.12*pulse
    size=(.105+.891*a-.076*b+.104*c+.063*d)*(1.+.021*pulse)
    size*=1.-.186*(1.-soft(f,9260,9266))*a
    splay=.079+.48*a+.232*out(f,9266.5,9277,2.56)+.163*out(f,9275,9292,1.86)
    openings=tuple(out(f,ROLL[ORDER.index(j)]-.67,ROLL[ORDER.index(j)]+10.65,1.32) for j in range(13))
    nocturne(s,f,False)
    if f<9267:
        s.pull()
        s.print('eclipse',dict(photo='$tower',back='proof'),origin=(x,y),turn0=rad(phi),
                width=3.38*roll(f,9251,9266,2.21)-.12)
    s.tex('$ceremony').use(0)
    s.tex('@Glaze').use(1)
    s.ribs['print0']=0
    s.ribs['etched']=1
    s.ribs['joint']=(x,y)
    s.ribs['phi']=rad(phi)
    s.ribs['cue']=(-.26+.51*b-.26*c,c,size,-1.84+3.67*cut(f,9265,9291))
    s.ribs['splay']=splay
    s.ribs['step0']=openings
    s.mouth.render(vertices=12*13)
    # Mother-of-pearl pivot, physically independent of the petal that tears away on the wind.
    disk(s,x,y,.069*size,INK)
    disk(s,x,y,.055*size,CREAM)
    disk(s,x,y,.041*size,ROUGE)
    spark(s,x,y,.034*size,CREAM,phi)
    if f>=9294:
        departure=out(f,9294,9311,1.7)
        rise=out(f,9307,9324,2.21)
        dive=soft(f,9322,9337)
        px=.82-.51*departure-.51*rise+.37*dive
        py=-.185+.445*departure-.67*rise-.37*dive
        sz=.04+.28*departure-.04*rise
        petal(s,px,py,sz,47-81*departure+55*rise,55*sin(departure*4.7+rise*1.58),.31,True)
    s.pivot=x,y+.61
    s.flying=(.02*(1.-b),.028*d,.017*pulse+.035*d,.014*(1.-b))

def nocturne(s,f,present=True):
    a=out(f,9336.6,9357,2.7)
    b=soft(f,9353,9399)
    c=roll(f,9373,9399,2.2)
    d=cut(f,9399,9420)
    e=out(f,9407,9420,2.16)
    sweep=soft(f,9330,9346)
    turn=-16+8.1*a+28*b-39*c+2.18*d
    far=-.18+.13*a+.156*b
    s.start(WHITE)
    s.bg('Azure','4978ce 88c4f2 e2faff fff6f3',angle=turn*.48,x=.014-.054*d,y=.12*a,size=1.14)
    s.flat('crest',-.96+.22*b,-.84+.37*c+.04*d,3.62,OPAL,turn+2.)
    s.flat('crest',1.44-.26*b,.93-.17*c,3.32,PAPER,181+turn,fx=(.22,.91))
    distant=Z(turn)@T(-.25*b,-.74+far+.62*c)
    s.draw('citadel',distant@S(2.46,.689,1.),PAPER)
    s.draw('citadel',distant@T(.69,-.29)@S(2.92,.94,1.),MORNING)
    m=Z(turn)
    for j in range(2):
        x=j*1.12+1.28-a*.58-b*.61-.16*c
        y=-1.23+.37*j-.17*a+.23*b+.11*c
        g=m@T(x,y)
        s.draw('Spine',g@S(.13+.11*j,.78+.37*j,1),PAPER if j==1 else OPAL)
    s.draw('crest',m@T(-1.47,-1.13+.28*c)@S(1.31,.74,1.),OPAL)
    if f<9344:
        s.draw('crest',m@T(.42,-.71-1.63*sweep)@S(3.43,1.96,1.),OPAL)
    # Under the cantilever: drift right, then sweep the brackets back off to the left on the last bend.
    radius=1.72+1.89*a+1.71*b+1.51*c+.16*d
    x=-1.98-2.38*a+3.9*b-6.72*c-.13*d
    y=.34+.55*a-.22*b-.37*c-.05*d
    if f<9381:
        post=m@T(-1.59-1.41*a-.22*b,-.21)@S(1.32,2.9,1.)
        s.draw('Spine',post,DUSK)
    g=m@T(x,y)
    s.draw('flume',g@T(0,.038)@S(radius,radius*.64,1),PAPER)
    s.draw('flume',g@S(radius,radius*.64,1),SLATE)
    # The distant back of the wall is still inside the dome.
    if c>.01:
        m1=Z(turn-8)@T(3.15-1.49*c,.3-.2*d)
        s.draw('Spine',m1@T(-.017,.018)@S(.58,1.83,1),PAPER)
        s.draw('Spine',m1@S(.58,1.83,1),SLATE)
        s.draw('bloom',m1@T(-.24,.74)@S(.55,.39,1),MINT)
    if present:
        px=.17-.42*a+.49*b+.51*c-.15*d-.19*e
        py=-.78+1.03*a-.43*b+.59*c-.16*d-.07*e
        sz=.28-.091*a+.27*c-.06*d
        angle=21.-87*a-79*b-151*c-34*d-37*e
        petal(s,px,py,sz,angle,24.*sin(a*3.6+5.1*b+3.4*d),.31,True)
    s.pivot=.23,.14
    s.flying=(.18*c*(f<9399),.082*(1.-a),.18*(1.-a),.093*c*(f<9399))

def route(s,f):
    if f<9338:shear(s,f)
    else:nocturne(s,f)
