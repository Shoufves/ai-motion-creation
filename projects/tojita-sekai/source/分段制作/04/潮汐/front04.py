"""Tide / side elevation, cut water, loaded strings. Frame numbers are absolute."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
for folder in (HERE.parent, HERE.parent/'顺流'):
    if str(folder) not in sys.path:
        sys.path.insert(0, str(folder))

from press import HOME, T, S, Z, W, at, cut, soft, out, roll, sin, cos, pi, rad, porcelain


def plate(s, name, params, **layers):
    tag = 'front_' + name
    if tag not in s.passes:
        def source(file):
            return (HERE / ('front_' + file)).read_text(encoding='utf8')
        frag = source(name + '.frag').replace('//common', source('ink.glsl'))
        s.passes[tag] = s.c.program(vertex_shader=source('screen.vert'), fragment_shader=frag)
    s.start('05143f')
    s.custom(tag, uniforms=params, foil='@Foil', bay='Bay', **layers)


def strikes(f, times, span=4., power=2.):
    return [out(f, k-.35, k+span, power) for k in times]


def vessel(s, x, y, w, angle, sheen, rise=.0):
    m = T(x, y) @ Z(angle) @ S(w * .5, w * .225)
    s.draw('broadside', m @ T(.007, -.022) @ S(1.036, 1.089), '041243')
    if rise > 0:
        s.draw('broadside', m @ T(.048, rise) @ S(1., .96), '1bf1cd')
    s.draw('broadside', m, 'porcelain', mode=50, prop=(sheen,))
    s.draw('clasp', m, 'pollen')


def calm(s, f):
    # Cut to the patch of water on the left of F4319. Reflection trails the hull.
    t = cut(f, 4320, 4350)
    marks = strikes(f, (4335, 4338, 4341, 4344, 4347), 1.8, 1.6)
    ink = sum(marks)
    x = 2.62 - 2.28*t
    y = .152 + .024*sin(pi*t)
    w = 2.56 + .21*t
    rot = 3.8 - 2.65*t
    s.start('faffff')
    s.flat('BayRaw', 2.26+.136*t, -.411, 8.98, 'salt', height=5.05,
           mode=27, prop=(.21+.22*t,))
    a = T(x+.065, -.59+.025*t) @ Z(-rot) @ S(.502*w, -.18*w)
    s.draw('broadside', a, '275398 658fe6 89cafa b3ecff', mode=22, second='Bay')
    s.draw('clasp', a, '992679 ce4a97 dc82ae f3bdcd', mode=22, second='Bay')
    for i, k in enumerate(marks):
        if not k:
            continue
        z = cut(f, 4334+3*i, 4353+3*i)
        s.draw('brine', T(x-.81+.27*i+.3*z, -.27-.051*i)
               @ S((.47+.29*z)*k, .009+.007*k) @ T(1,0), 'milk')
    porcelain(s, T(x,y) @ Z(rot), w, .055 + .174*ink, tail=.82)


def ruled(s, f):
    a, b = strikes(f, (4350, 4359), 4.3, 2.3)
    close = soft(f, 4362, 4366)
    lift = out(f, 4366.72, 4376, 2.7)
    t = cut(f, 4350, 4376)
    flow = .6*a + .93*b + 1.48*t + .53*lift
    plate(s, 'rule', dict(state=(a,b,close,lift), speed=flow),
          sky='BayRaw', hull='broadside', clasp='clasp', foam='morning',
          city='citadel', curl='breakwater')
    if lift > 0.:
        vessel(s, .76-1.25*lift-.1*t, .11-.169*lift, .88+.34*lift,
               -1.7*lift, .74-.48*lift, .18*(1.-lift))


def water(s, f):
    a, b, c, d = strikes(f, (4376,4398,4402,4420), 7., 2.65)
    e, g, h, i = strikes(f, (4429,4433,4438,4442), 3.5, 2.2)
    j, k, l, m = strikes(f, (4446,4456,4460,4466), 5.5, 2.4)
    t = cut(f,4376,4473)
    acc = (.42*a+.27*b+.5*c+.29*d+.1*e+.15*g+.1*h+.12*i+
           .62*j+.32*k+.34*l+.41*m)
    advance = 2.4*t + acc
    # The wave banks into a curl. Its negative space carries the porcelain through.
    x = -.59-.44*a+.42*b+.45*c-.21*d-.18*e-.29*g+.16*h+.08*i-.25*j-.2*k-.18*l+.02*m
    y = -.059+.27*a+.09*b-.56*c+.18*d+.13*e+.19*g-.15*h-.11*i+.13*j+.07*k+.08*l+.10*m
    angle = -1.7-14*a+4*b+38*c-27*d-11*e-14*g+8*h+12*i-4*j+8*k-7*l-4*m
    w = 1.22-.69*a+.16*b+.18*c-.47*d+.21*e+.48*g+.36*h+.53*i-.76*j-.12*k-.12*l-.065*m
    coast = soft(f,4380,4398)-soft(f,4398,4407)
    sweep = soft(f,4406,4420)-soft(f,4420,4429)
    x += .29*coast-.35*sweep+.27*l
    y += -.15*coast-.095*sweep+.075*m
    angle += 8.*coast-9.*sweep
    w += .14*coast-.35*sweep
    snare = max(0., (1.-soft(f,4398,4407))*b, (1.-soft(f,4433,4441))*g,
                (1.-soft(f,4456,4462))*k)
    curl = .22*a+.58*b+.29*c-.09*d-.22*e-.31*g-.20*h-.18*i-.09*j
    open_ = .14+.52*a-.18*b+.76*c-.3*d+.42*e-.44*g+.14*h+.24*i-.74*j+.48*k-.42*l-.47*m
    shade = 0 if f < 4398 else 1 if f < 4420 else 2 if f < 4446 else 3
    if shade == 2:
        plate(s,'inverse',dict(hub=(x,y,rad(angle),w), rolls=(advance,curl,open_,snare),
                               beat=(e,g,h,i), fall=d),
              bank='citadel', foam='morning', bend='breakwater', cliffs='Chasm')
    else:
        plate(s,'water',dict(hub=(x,y,rad(angle),w), rolls=(advance,curl,open_,snare),
                             stage=shade, release=(j,k,l,m), call=(a,b,c,d)),
              bank='citadel', foam='morning', bend='breakwater', cliffs='Chasm', rays='brine')
    vessel(s,x,y,w,angle,.08+.62*snare+.147*sin(t*13.)**2,.13*snare)
    for start, end, side, scale in ((4383,4395,-1.,.48),(4404,4416,1.,1.05),
                                     (4454,4462,-1.,.64),(4460,4468,1.,.83)):
        if start <= f < end:
            s.pull()
            plate(s,'skim',dict(nearby=(cut(f,start,end),side,scale,advance)),
                  film='proof', osier='breakwater', cliffs='vapor')


def bridge(s, f):
    a,b,c,d,e = strikes(f,(5030,5035,5039,5043,5047),4.1,2.15)
    g,h,i,j,k,l,m,n,o,p = strikes(f,(5053,5062,5070,5079,5088,5092,5097,5101,5105,5116),5.5,2.5)
    t = cut(f,5030,5123)
    # The first five strikes load a single chord. Its upper end recoils before
    # its lower end; the released strings then become the ribs of the tunnel.
    load = (b+c+d+e)*.25
    walk = soft(f,5030,5053)
    run = soft(f,5054,5070)
    coast = soft(f,5070,5105)
    thrust = (.31*a+.13*b+.12*c+.11*d+.19*e+.63*g+.34*h+.61*i+.73*j+
              .42*k+.28*l+.31*m+.45*n+.81*o+.63*p)
    drag = .16*(1.-g)*load
    x = .89-.61*a-.31*walk-.44*load-.59*g+.41*h+.43*run+.21*i-.18*j-.29*k-.14*l+.17*m+.08*n
    y = -.09+.18*a-.18*walk-.14*load+.33*g+.12*h-.44*run+.03*i+.22*j+.21*k-.07*l-.19*m-.13*n
    w = .58+.33*a+.36*load-.48*g-.27*h-.13*run-.09*i-.08*j+.12*k+.21*l+.28*m+.14*n
    angle = -23+12*a+11*walk+8*load-17*g+6*h-8*run-16*i-16*j+11*k+15*l+10*m+11*n
    arpeggio = 1.4*t+thrust
    if f < 5070:
        # The broad-band attacks fall between the bass strokes. The upper and
        # lower films unload separately; they must not inherit the camera move.
        up = out(f,5034.46,5037.65,2.33)
        down = out(f,5038.39,5041.15,2.45)
        snap = out(f,5041.18,5043.7,2.42)
        fold = out(f,5045.47,5048.51,2.42)
        strike = (up*(1.-.82*snap-.18*fold),down*(1.-fold),
                  snap*(1.-soft(f,5045.6,5049.3)),fold*(1.-soft(f,5048,5053)))
        plate(s,'chord',dict(hub=(x,y,rad(angle),w), rolls=(arpeggio,load,g,h),
                             beat=(b,c,d,e), lift=(walk,run,a,t), bow=strike),
              cliffs='plinth', bank='citadel', foam='morning', bend='breakwater')
        vessel(s,x,y,w,angle,.13+.43*e-.28*g,drag)
        if f < 5037 or 5059 <= f < 5068:
            s.pull()
            plate(s,'reed',dict(nearby=(cut(f,5030,5037),cut(f,5059,5068),g,arpeggio)),
                  film='proof', cliffs='Chasm')
    else:
        leave = soft(f,5104,5122)
        x += (-.392-x)*leave
        y += (-.452-y)*leave
        plate(s,'turn',dict(hub=(x,y,rad(angle),w), rolls=(arpeggio,coast,o,p),
                            beat=(i,j,k,l), sweep=(m,n,leave,cut(f,5070,5123))),
              cliffs='Chasm', shore='vapor', bank='citadel', foam='morning')
        if f < 5116:
            vessel(s,x-.08*leave,y,w*(1.-soft(f,5103,5116)*.93),
                   angle,.084+.15*j+.25*l)


def route(s, f):
    if 4320 <= f < 4350:
        calm(s, f)
    elif 4350 <= f < 4376:
        ruled(s, f)
    elif 4376 <= f < 4473:
        water(s, f)
    elif 5030 <= f < 5123:
        bridge(s, f)
    else:
        raise ValueError(f)


if __name__ == '__main__':
    import current04

    def adjacent(s, f):
        if f < 4320:
            s.prelude(f)
        elif 4320 <= f < 4473 or 5030 <= f < 5123:
            route(s, f)
        else:
            current04.route(s, f)

    at.LOOK = HOME/'Tide'/'Front'
    at.LOOK.mkdir(exist_ok=True, parents=True)
    at.run(adjacent, stage_type=current04.CurrentPress)
