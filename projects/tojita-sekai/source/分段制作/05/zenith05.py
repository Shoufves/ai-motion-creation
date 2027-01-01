"""Through the star: absolute frames, 30 fps. Each page has its own depth clock."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
if __name__ == '__main__' or 'current04' not in sys.modules:
    sys.path.insert(0, str(HERE.parent/'04'/'顺流'))
from current04 import CurrentPress
from press import at, cut, soft, out, roll, sin, cos, pi

REVIEW = Path('production/05/Review')
PAPER = dict(foil='@Foil', cloud='morning', cuttings='Chasm', marble='gallery')


def paint(s, name, params, nx=1, ny=1, strips=False):
    key = 'zen_' + name
    if key not in s.passes:
        common = (HERE/'zen_ink.glsl').read_text(encoding='utf8')
        def src(ext):
            path = HERE/(key + '.' + ext)
            if not path.exists() and ext == 'vert':
                path = HERE/'zen_plane.vert'
            return path.read_text(encoding='utf8').replace('//ink', common)
        s.passes[key] = s.c.program(vertex_shader=src('vert'), fragment_shader=src('frag'))
    s.custom(key, nx, ny, params, strips, image='proof', **PAPER)


def cutnotes(f, seq, duration=4):
    return sum(out(f, n-.22, n+duration, 2.55) for n in seq)


def heavens(s, params, flecks=0):
    s.start('030d38')
    paint(s, 'sky', params)
    if flecks:
        trail(s, params, flecks, 0)


def trail(s, u, count, layer):
    paint(s, 'rain', dict(u, layer=layer, count=float(count)), 2, count*2, True)


def eclipse(s, f):
    # The last body is precisely on axis: change from perspective to a print
    # at the instant its disc centres on the distant light.
    t = cut(f, 6036, 6071)
    j = cut(f, 6071, 6106)
    n = cutnotes(f, [6075.57, 6079.54, 6084.24, 6093.94, 6099.67], 2.8)
    a = out(f, 6035.85, 6048, 2.65)
    b = roll(f, 6046, 6071, 1.65)
    z = 11.5*a + 14*t + 11*b
    axis = (-.04+.12*a+.13*t-.21*b-.055*n, .24+.111*a-.229*t+.016*n)
    bank = -.155 + .246*a + .08*t - .1*b - .044*n
    u = dict(clock=(z, t, j, n), aim=(*axis, bank, 0.), mode=0)
    if f >= 6071:
        u.update(mode=1)
    heavens(s, u, 840 if f < 6071 else 360)
    if f < 6071:
        for index, (x, y, depth, radius, angle) in enumerate([
            (0., 0., 46., 3.05, -.29), (-8., 7., 43.5, 2.4, .28),
            (6.8, -4.8, 40., 3.4, -.35), (-7.1, -4., 36., 6.3, .72),
            (4.5, 3.9, 32.6, 2.1, -.03), (1.5, -1.9, 30., .93, -.72),
            (8.3, -3.3, 26.2, 6.55, -.33), (-2.7, 1.6, 22.9, 1.9, .08),
            (-4.5, -4., 19.6, 3.04, -.54), (2.3, .7, 17.5, 1.07, .46),
            (1.2, 3.7, 14.7, 1.76, -.7), (-7.5, -3.4, 11.9, 6.38, .4),
            (3.7, -1.6, 8.65, 2.64, .63), (-2.6, 2.55, 6.7, 1.5, .29)
        ]):
            d = depth - z
            if d < .16:
                continue
            if index:
                radius *= (.64 if index%3 == 2 else .87)
            size = 1.58*radius/d
            px = x + (1-t)*sin(t*5.6)*.89*bool(index)
            py = y + (1-t)*cos(t*2.4)*.72*bool(index)
            if max(abs(px)*1.58/d-1.9, abs(py)*1.58/d-1.2) > size*2.06:
                continue
            paint(s, 'disc', dict(u, globe=(px/radius, py/radius, size, angle),
                                   part=(float(index), 0., 0., 0.)))
    else:
        open0 = out(f, 6070.9, 6075, 3)
        thrust = roll(f, 6097, 6106, 3.3)
        for i in (3, -3, 2, -2, 1, -1, 0):
            v = abs(i)
            if v and v > n + .15:
                continue
            turn = min(1., max(0., n - v + 1))
            spread = turn*(.41+.041*n+.19*j)
            size = (.512+.104*open0+.016*n-.055*v)*(1.+1.64*thrust)
            px = spread*i*(1.+3.2*thrust)
            py = .051*i*i*turn-.078*i
            paint(s, 'disc', dict(u, globe=(px/size, py/size, size, -.29+.09*n),
                                   part=(float(i), open0, n, thrust)))
    if f < 6071:
        trail(s, u, 139, 1)
        if f < 6044:
            w = .132+1.27*(1.-out(f, 6036., 6044, 2.82))
            flare(s, u, w, w*1.55, -.21+.06*a, .765, .011)


def flare(s, u, width, height, ang, burn, length):
    paint(s, 'flare', dict(u, light=(width, height, ang, burn), chord=length))


def fracture(s, f):
    # The pale spark takes the entire field. Beyond it the coloured contours
    # of the preceding eclipse are the folded, mirrored edges of the cut.
    t = cut(f, 6106, 6141)
    j = cut(f, 6141, 6176)
    hit = out(f, 6140.9, 6146, 3)
    notes = cutnotes(f, [6154, 6158.5, 6161.5, 6164.5, 6170.3], 2.45)
    z = 14.*out(f, 6105.6, 6114, 2.5)+31*t+11*roll(f, 6119, 6141, 2.1)
    z += 3.54*hit + 2.1*j + 1.16*notes
    a = out(f, 6105.82, 6118, 2.6)
    b = soft(f, 6111, 6142)
    c = roll(f, 6167, 6176, 1.85)
    x = -.275+.414*a+.067*b-.08*hit-.028*notes
    y = .205+.201*a-.212*b-.041*hit+.021*notes
    tilt = -.15+.094*a+.2*b+.094*hit-.048*notes
    u = dict(clock=(z, t, j, notes), aim=(x, y, tilt, hit), mode=2 if f<6141 else 3)
    if f >= 6153:
        constellation(s, f)
        s.pull()
    heavens(s, u, 1020)
    s.sheet(True)
    for set_id, count in enumerate((81, 39, 25)):
        paint(s, 'leaves', dict(u, row=set_id, count=float(count)), 74, 2*count, True)
    s.sheet()
    trail(s, u, 155, 1)
    hot = 1.-out(f, 6105.9, 6113, 2.3)
    w = .48+.18*b+.28*hot+.16*hit+1.35*c
    w *= 1.-.52*sin(pi*t)
    h = .93+.27*b+.67*hot+.073*notes-.26*sin(pi*t)+2.75*c
    flare(s, u, w, h, -.12+.17*b-.14*hit+.042*notes, .72+.13*hit+.31*hot, .025+.12*c)


def constellation(s, f):
    # A pair of foreshortened stellar arms. The last chord unrolls the
    # underside into a second, much wider sky.
    t = cut(f, 6176, 6211)
    j = cut(f, 6211, 6247)
    a = out(f, 6175.7, 6185, 2.3)
    b = out(f, 6210.92, 6216, 2.3)
    n = cutnotes(f, [6220, 6224, 6227, 6231, 6235.4, 6237.5, 6241.8, 6243.8], 2.25)
    voice = out(f, 6237.65, 6246, 1.73)
    k = cut(f, 6247, 6317)
    swell = out(f, 6246.59, 6255, 2.75)
    call = out(f, 6272.76, 6276, 2.3)
    chord = out(f, 6281.55, 6293, 2.25)
    answer = out(f, 6299.1, 6308, 1.87)
    dive = roll(f, 6304, 6317, 2.4)
    z = 12.*a+21.*t+6.*t*t+2.6*b+.71*n+.95*j
    dyad = cutnotes(f, [6255, 6264], 5.7)
    z += 8.1*swell+13.*k+3.31*dyad+4.6*call+10.8*chord+5.9*answer+10.8*dive
    x = -.04-.23*a+.16*t+.115*b+.176*voice+.16*swell-.3*chord-.05*dive
    y = .25+.15*a-.192*t-.144*b-.15*voice+.168*swell+.136*chord+.055*dive
    tilt = -.27+.18*a+.28*t-.16*b-.061*n+.23*voice+.4*swell-.23*chord-.025*answer
    u = dict(clock=(z, t, j, n), aim=(x, y, tilt, b),
             mode=4 if f < 6211 else 5 if f < 6247 else 6,
             fold=(k, swell, call, chord), rim=(voice, answer, dive, a))
    heavens(s, u, 780)
    for group, count in enumerate((58, 24000, 2600, 680)):
        paint(s, 'stars', dict(u, group=group, count=float(count)), 132 if group==0 else 1, count*2, True)
    if 6176 <= f < 6211:
        s.sheet(True)
        for i, burst in enumerate((6175.73, 6189.08, 6202.28)):
            d = f-burst
            if -.5 <= d < 14.5:
                paint(s, 'tide', dict(u, phase=(i, d/14., -1. if i == 1 else 1., z)), 96, 68*2, True)
        s.sheet()
    if 6247 <= f < 6305:
        for index, onset in enumerate((6247, 6255, 6264, 6273, 6282, 6299)):
            jolt = cut(f, onset-.19, onset+(17 if index != 5 else 6))
            if 0. < jolt < 1.:
                paint(s, 'wind', dict(u, beat=(index, jolt, dyad, call)), 131, 86, True)
    if f >= 6247:
        trail(s, u, 170, 1)
    if 6211 <= f < 6247:
        s.pull()
        paint(s, 'stop', u)
    if f >= 6281:
        w = .076+.195*chord+.049*answer+.37*dive
        flare(s, u, w, 1.82*w, .25-.19*dive, .83, .012)


def route(s, f):
    if 6036 <= f < 6106:
        eclipse(s, f)
    elif 6106 <= f < 6176:
        fracture(s, f)
    elif 6176 <= f < 6317:
        constellation(s, f)
    else:
        raise ValueError(f)


if __name__ == '__main__':
    REVIEW.mkdir(parents=True, exist_ok=True)
    at.LOOK = REVIEW
    at.run(route, stage_type=CurrentPress)
