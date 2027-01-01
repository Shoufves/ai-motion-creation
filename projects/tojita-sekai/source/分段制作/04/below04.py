"""A section of the split sea, then the opening seen from underneath."""
from press import ROOT, T, S, Z, cut, out, roll, soft, sin
from silvers import sight
from pelagic import bed, register
from prism04 import quartz
from imprint import blade


def core(s, m, w, h):
    s.draw('broadside', m @ T(.002, -.08*h) @ S(w * 1.07, h * 1.21), '061145')
    s.draw('broadside', m @ S(w, h), 'f5ffff')
    s.draw('clasp', m @ S(w, h), 'pollen')


def plate(s, name):
    if name not in s.passes:
        s.passes[name] = s.c.program(vertex_shader=(ROOT/'dioptre.vert').read_text(encoding='utf8'),
                                     fragment_shader=(ROOT/(name+'.frag')).read_text(encoding='utf8'))


def shell(s, f):
    if f < 4657:
        t = cut(f, 4631, 4657)
        a, b, c = out(f, 4630.7, 4639, 2), out(f, 4639, 4645), out(f, 4648, 4653, 3)
        x, y = 1.24 - 1.46*a - .64*b - .73*t, .17 - .1*a + .09*b + .29*c
        tilt = -9. + 3.6*a + 5.*b + 4.*c
        u = bed(s, f, (0., -2., -12.), (1.49, 0., 0., tilt), (0., 0.), int(f >= 4648), x, y, .32*t)
        u['action'] = (x, y, .21*t, 1.)
        register(s, u, (4.71 - 1.84*a + .46*t, -6.49 + 1.61*a + 1.13*b, 1., .88),
                 (53. + 13*c, -21. + 18*b, 31.*t))
        s.sheet()
        m = Z(tilt) @ T(x, y + .067 - .052*x + .053*sin(2.56*x + (f-4631)*.066)) @ Z(-3.)
        s.draw('brine', m @ S(1.5, .028 + .016*b) @ T(1, 0), '97c6ff 36d0d4 f3ffed ffffff')
        core(s, m, .112, .039)
        return
    t = cut(f, 4657, 4701)
    a, b = out(f, 4656.65, 4662), out(f, 4668, 4674)
    c, d, e = out(f, 4679.1, 4685), out(f, 4682.85, 4688, 2), out(f, 4692.1, 4697)
    loc = (-3.6 + 2.3*a + 2.9*t, -1. - t, -12. + 5.6*a + 1.7*t)
    view = sight(loc, (1.2, .7, .45), 1.38, -3. + 8.*a + 14.*t)
    u = bed(s, f, loc, view, (-.18, .12), 2 if f < 4679 else 3, -4., .0,
            .22*a + .29*b + .19*c + .24*e + .19*t)
    if f >= 4683:
        u['action'] = (-4., .0, .27*d + .52*e, 1.)
    register(s, u, (1.2, 0., .45 - .57*roll(f, 4696, 4701, 2), 1.),
             (47. + 23*t, 24. - 16*t, 38. - 46*t))
    if 4663 <= f < 4675:
        j = cut(f, 4663, 4674)
        blade(s, (-3.8 + 6.8*j**1.16, 1.8, 1.26), (.86, -3.85, .32),
              (.33, .24, -.51, .81), (27. - 42*j, 26., 12.), 'porcelain', 'Bay', 1, j, 1)
    s.sheet()


def leaf(s, f):
    t = cut(f, 4701, 4728)
    a, b = out(f, 4700.6, 4707, 2), out(f, 4713.8, 4719)
    z = -6.4 + 15.5*t + 7.8*a + 4.9*b
    k = z + 1.4 + 2.61*a
    view = (1.62 - .16*a, 2. - 5.*t, 8. - 5.1*t, 12. - 18.*t)
    u = bed(s, f, (-.38 + .44*t, -.57 - .23*t, z), view, (.1, -.13), 2, -3., 0., k)
    if f >= 4727:
        s.sheet()
        j = cut(f, 4727, 4772)
        stab = sum(out(f, start-.2, start+2.7, 2.5) for start in (4754, 4758, 4762, 4767))
        pre = out(f, 4740.72, 4745, 2.5) + out(f, 4747., 4751, 2)
        plate(s, 'folded')
        s.custom('folded', uniforms=dict(strike=(j, pre, stab, -.55 + .23*j + .36*stab)),
                 spire='citadel', print0='Chasm', mist='morning', foil='@Foil')
        s.sheet(True)
        echo = cut(f, 4727, 4748)
        u.update(phase=4, place=(.06, -.8, z + echo*6.66, 4631.), action=(0., 0., k + echo*16., 0.))
    if f < 4748:
        for m, pos in enumerate((1., 5., 8.2, 9.8, 13., 17.1, 21.2, 23., 24.2, 27.2, 29.4, 31., 31.8, 32.7)):
            if pos + 3 < z:
                continue
            u['hinge'] = (m, pos, (-1.)**m, (.88, 1.42, 2., 1.43)[m % 4])
            s.custom('tunnel', 20, 120, u, foil='@Foil', litho='Bay', art='Depth')
    s.sheet()
    if f < 4735:
        p = out(f, 4700.9, 4709, 2)
        q = out(f, 4718.85, 4726, 3)
        w = .39 - .21*p + .17*q
        m = T(1.23 - 1.54*p - .49*t - 1.86*q, .13 - .26*p + .14*q) @ Z(-6 + 11*t)
        s.draw('brine', m @ T(.08, 0) @ S(2., w*.21) @ T(1, 0), '0e246f 3086ef 71ffee ffffff')
        core(s, m, w, w*.34)


def beneath(s, f):
    a = out(f, 4771.9, 4776)
    b = out(f, 4788.8, 4793)
    c = out(f, 4797.67, 4802)
    d = out(f, 4819.5, 4825, 2)
    h = out(f, 4832.6, 4837)
    echo = sum(out(f, k-.16, k+2.63, 3) for k in (4803.7, 4807.1, 4809.9, 4813.1, 4816.1))
    lead = 1.09 - .25*a - 1.84*cut(f, 4776, 4788.) - .28*b - .77*c - .049*echo
    tilt = -18 + 5*a + 5*b + 6*c + .85*echo - 16*d - 2*h
    speed = 7.6*(f-4772)/140 + .7*b + .97*d + .48*h
    width = .356 + .196*b + .1*c + .073*echo
    zoom = 1.09 - .25*a + .11*b - .31*c - .037*echo + .31*d + .11*h
    phase = 0 if f < 4789 else 1 if f < 4798 else 0 if f < 4820 else 2 if f < 4824 else 1
    s.start('001349')
    s.custom('keel', uniforms=dict(glass=(-.18*b+.44*c-.47*d, -.12+.31*a-.21*b+.11*d, tilt, zoom),
             swell=(lead, width, .0, speed), cut=(phase, .86*d, 0., 0.)),
             foil='@Foil', sky='BayRaw', residue='gallery', coral='citadel')
    if f < 4798:
        return
    s.pull()
    s.sheet(True)
    for i, start in enumerate((4798, 4804, 4807, 4810, 4813, 4816, 4820, 4824, 4829, 4833)):
        j = cut(f, start, start+11-i%3)
        if 0 < j < 1:
            pos = (-2.85+j*6.1, (-1)**i*(1.03-j*.51), 1.1+1.9*j, .06+.12*sin(2.47*i))
            quartz(s, pos, (2.78, .39, .21, .13), (188*j+7*i, 42.-92*j, 19.+13.*i, 1.-(i%2)*.73))
    s.sheet()


def vitreous(s, f):
    plate(s, 'vitreous')
    t = cut(f, 4838, 4912)
    approach = out(f, 4837.71, 4845, 2)
    song = soft(f, 4844, 4856)
    lip = out(f, 4854.1, 4860, 2)
    cut0 = out(f, 4867.7, 4874, 2.2)
    chips = sum(out(f, a-.11, a+3.7, 2) for a in (4876.6, 4881.1, 4886, 4890.7, 4894.9, 4899.3))
    lift = out(f, 4902.68, 4912, 2.2)
    x = .21 - .59*approach - .13*song - .32*lip - .13*cut0 - .17*t + .96*lift
    y = -.07 + .062*approach + .15*song - .23*cut0 - .46*lift
    scale = .86 + .21*approach + .33*song + .18*lip + .25*cut0 + .087*chips + .29*lift
    angle = -17. + 9.*approach + 3.*song + 7.*cut0 + 2.2*chips + 1.5*lift
    s.start('031139')
    s.custom('vitreous', uniforms=dict(eye=(x, y, scale, angle), flash=(cut0, chips, lift, song)),
             cloud='morning', shore='citadel', metal='Chasm', foil='@Foil')
    w = .24 - .094*song + .1*lift
    core(s, T(x, y) @ Z(angle-4), w, .41*w)
    s.pull()
    s.sheet(True)
    # The clear interval belongs to the voice. Each later tooth breaks off the same rim.
    for i, start in enumerate((4833, 4836, 4839, 4842, 4845, 4868, 4876, 4881, 4886, 4891, 4895, 4899)):
        v = cut(f, start, start + (11 if i < 5 else 15))
        if not 0 < v < 1:
            continue
        side = (-1.)**i
        pos = (-1.96+4.16*v, .07+side*(.59+1.05*v), .54+1.34*v, .13*side)
        quartz(s, pos, (2.21, .183, .221, .24), (108*v+17*i, -24.+37*v, angle+side*(14.+19*v), .71))
    s.sheet()


def waterline(s, f):
    if f < 4701:
        shell(s, f)
    elif f < 4772:
        leaf(s, f)
    elif f < 4838:
        beneath(s, f)
    else:
        vitreous(s, f)
