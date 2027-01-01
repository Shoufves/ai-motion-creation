"""04: follow the blow through the water, not a new camera on every hit."""
from press import ROOT, cut, out, roll, soft
from silvers import lines, sight
from chart04 import domain


def strike(s, f, loc, view, offset, phase):
    if 'soundboard' not in s.passes:
        header = (ROOT / 'shale.glsl').read_text(encoding='utf8')
        def source(ext):
            return (ROOT / ('soundboard.' + ext)).read_text(encoding='utf8').replace('//common', header)
        s.passes['soundboard'] = s.c.program(vertex_shader=source('vert'), fragment_shader=source('frag'))
    s.sheet(True)
    for hit, start in enumerate((4561, 4574, 4587, 4597, 4605, 4613, 4616, 4618, 4620, 4622, 4624)):
        age = f - start
        if not 0 <= age < (11 if hit >= 5 else 28):
            continue
        for side in (-1., 1.):
            if (hit == 0 and side > 0) or (hit == 1 and side < 0):
                continue
            if hit == 2:
                age -= min(4, max(0, age - 5))
            crest = out(age, -.42, 7 if hit < 5 else 3.7, 2.75)
            decay = (1. - soft(age, 9, 26)) * (1. - soft(f, 4623, 4629))
            size = (.87, 1.08, 1.17, .83, .51)[hit] if hit < 5 else .22
            if side < 0:
                size *= .78
            if decay <= .01:
                continue
            s.custom('soundboard', 196, 42,
                     dict(optic=view, place=(*loc, 0.), aim=(*offset, 0., 0.), phase=phase,
                          action=(age, side, size * decay, crest), slab=hit),
                     foil='@Foil', litho='crest', city='Chasm')
    s.sheet()


def marker(s, f):
    if f < 4517:
        from imprint import coda
        t = cut(f, 4490, 4517)
        settle = out(f, 4491, 4506, 3)
        loc = (-2.1 + 2.42 * settle, 1.85 - .96 * settle, -3.25 - 5.21 * settle + .62 * t)
        view = sight(loc, (.08, 2.61, .0), 2.17 - .24 * settle, 18. - 9. * settle)
        lines(s, f, loc, view, (-.16, -.08), phase=2 if f < 4508 else 1, wind=.32, solo=1)
        if f < 4499:
            coda(s, f)
        return
    if f < 4561:
        # Travel under the harp just once. The far ceramic fork stays on the same bearing.
        t = cut(f, 4517, 4561)
        a = out(f, 4516.7, 4524, 2.55)
        b = out(f, 4538.7, 4546, 2.5)
        c = out(f, 4551.6, 4559, 2.3)
        z = -.42 + 33.5 * t + 6.2 * a + 7.2 * b + 4.3 * c
        loc = (-1.14 + .65 * a - .26 * b - 2.54 * c, .64 + .65 * t + .31 * b, z)
        view = sight(loc, (-4., 6.4, 59.4), 1.56 + .15 * a - .12 * b, 8. - 11. * t)
        lines(s, f, loc, view, (-.11, .02), phase=1 if 4539 <= f < 4543 else 0, wind=1.4)
        return
    # Three separate attacks share the waterline and the pivot at the base of the fork.
    t = (min(f, 4592) - 4561 + max(0, min(f, 4609) - 4596)) / 44
    settle = out(f, 4560.8, 4565, 3)
    reach = out(f, 4596.8, 4604, 3)
    drop = .39 * soft(f, 4604, 4609) + .61 * soft(f, 4612.7, 4630)
    heel = soft(f, 4620, 4630)
    loc = (-.85 + 1.58 * t + .89 * heel, 2.1 - .58 * settle + .18 * t - 1.62 * drop,
           -7.76 + .83 * t + .83 * reach + 1.97 * drop + .83 * heel)
    view = sight(loc, (.08 - .23 * drop, 2.34 - .09 * t - 2.21 * drop, 1.47 * heel),
                 1.87 - .12 * settle + .14 * t - .21 * drop, -3. + 7. * t - 13. * drop)
    offset = (-.11 - .14 * drop, -.07 + .18 * drop)
    phase = 1 if f < 4574 else 2 if f < 4587 else 3 if f < 4597 else 0
    lines(s, f, loc, view, offset, phase=phase, wind=.58 + .58 * reach, solo=1)
    strike(s, f, loc, view, offset, phase)


def islands(s, f):
    # Stay with the tip of the V while the view opens from water level to a chart.
    a = out(f, 5192.7, 5199, 3)
    b = out(f, 5201.55, 5206, 2)
    c = out(f, 5210.6, 5217, 2)
    d = out(f, 5219., 5228, 2.4)
    e = soft(f, 5220, 5241)
    g = out(f, 5240.76, 5249, 2.7)
    h = out(f, 5245.53, 5251, 2)
    j = roll(f, 5251, 5259, 2.2)
    k = 30. - 1.91 * (f - 5193) - 7. * c - 3. * d - 6. * h
    loc = (k + 1.61 - .52 * a - 4.7 * c - 8. * d + 23. * e + 18. * g,
           1.52 + .47 * a - .39 * b + 2.64 * c + 14. * d + 57. * e + 42. * g + 30. * h - 17. * j,
           -5.1 - 4.4 * a - 1.1 * b - 12. * c - 19. * d + 15. * e - 14. * g - 18. * h)
    target = (k + 1.02 + 4. * c + 6. * d + 4. * e + 12. * g + 6. * h, .68 + 2.4 * d, .0)
    angle = -3. + 7. * a + 4. * c + 5. * e - 9. * g + 5. * j
    phase = 0 if f < 5226 else 2 if f < 5241 else 1 if f < 5252 else 3
    domain(s, f, loc, target, 1.79 - .23 * c - .26 * e - .1 * g, angle,
           (-.28 + .13 * c - .18 * g - .22 * j, -.07 + .14 * d - .09 * e - .13 * g - .18 * j), k,
           .33 + .39 * a + .36 * b + .31 * c - .21 * e + .31 * h + .39 * j,
           phase, size=1.69 + .71 * e, haze=72 + 28 * d + 79 * e + 52 * g)


def route(s, f):
    if 4490 <= f < 4631:
        marker(s, f)
    elif 4631 <= f < 4912:
        from below04 import waterline
        waterline(s, f)
    elif 5193 <= f < 5259:
        islands(s, f)
    else:
        from curvesea import route as base
        base(s, f)


if __name__ == '__main__':
    from bend04 import render
    render(route)
