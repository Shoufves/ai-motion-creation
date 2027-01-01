"""04 / Tide. Global frame numbers. F5474 is a musical entrance ahead of the file split."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
VARY = HERE.parents[1]/'05'/'变奏'
sys.path[:0] = [str(VARY), str(HERE.parent/'顺流')]
from variation import Variation, tide
from current04 import CurrentPress, route as original
from press import at, HOME, cut, soft, out, roll, sin, pi

DIR = HOME/'Tide'
LOOK, WORK, FILM = [DIR/p for p in ('Review', 'Work', 'Film')]
for folder in LOOK, WORK, FILM:
    folder.mkdir(parents=True, exist_ok=True)

class TidePress(Variation):
    prelude = CurrentPress.prelude
    finish = CurrentPress.finish

    def custom(self, program, nx=1, ny=1, uniforms=None, strips=False, **images):
        if program not in self.passes and (HERE/(program+'.frag')).exists():
            def src(ext):
                p = HERE/(program+'.'+ext)
                if not p.is_file() and ext=='vert':
                    p = HERE/'water.vert'
                return p.read_text(encoding='utf8').replace('//ink', (HERE/'water.glsl').read_text(encoding='utf8'))
            self.passes[program] = self.c.program(vertex_shader=src('vert'),fragment_shader=src('frag'))
        super().custom(program, nx, ny, uniforms, strips, **images)


def exposure(f):
    def pulse(a, n=6, power=2.4):
        return out(f,a-.36,a+n,power)
    a,b,c,d,e = [pulse(k) for k in (5317,5322,5326,5334,5343)]
    # Each step belongs to a crest, not the camera. Leave air between the two tips.
    side = soft(f,5317,5334)
    lift = .084+.056*b+.075*c+.105*d+.367*soft(f,5333,5364)
    lift += .078*e+.093*pulse(5351)+.070*pulse(5360)+.042*soft(f,5361,5369)
    spread = .045*sin((f-5318)*.183)*(1.-soft(f,5351,5368))
    seal = out(f,5372.65,5376,1.45)
    left = (lift+spread)*(1.-seal)+seal
    right = (lift-spread)*(1.-seal)+seal
    # The lens stays still through the first space-fold. Counter-motion on the horizon.
    jerk = pulse(5381)+pulse(5386,4)+pulse(5395)+pulse(5403)
    warp = .29*seal+.31*soft(f,5377,5395)+.17*pulse(5386,6)+.23*pulse(5395,8)
    facets = sum(pulse(k,3) for k in (5417,5421,5426,5430,5435))
    burn = roll(f,5439,5467,2.5)
    focus = soft(f,5440,5476)
    speed = .021*(f-5317)+.18*a+.16*c+.35*d+.26*e+.13*pulse(5351)
    speed += .16*seal+.14*jerk+.113*facets+.26*pulse(5443,9)+.44*focus+2.34*burn
    # Screen units are half-heights. No perspective compensation on the rim itself.
    radius = .85-.13*side-.033*e+.021*seal+.022*pulse(5403)+.008*facets
    radius += .083*pulse(5443,5)+.18*soft(f,5447,5461)+1.72*burn
    x = .14*(1.-side)
    handoff = soft(f,5434,5445)
    y = .106*(1.-side)+.014+handoff*(.226+.11*sin(.070*(f-5490)))
    return dict(aperture=(x,y,radius,warp), crown=(left,right,speed,seal),
                optic=(jerk,facets,burn,focus), beat=(a,b,c,d))

def curvature(s,f):
    u = exposure(f)
    if f<5327:
        original(s,f)
        s.pull()
    if f>=5443:
        tide(s,f)
        s.pull()
    s.start('071447')
    s.custom('bight',uniforms=u,sky='BayRaw',cliff='citadel',paper='@Foil',
             cotton='bank',etched='spill',az='Azure',brush='brine',roller='breakwater',
             tower='pipes',guide='proof',petals='petal0',rays='iris')

    if 5330<=f<5467:
        for hand in (-1.,1.):
            for ply,count,nx,ny in [(0,6,137,13),(2,9,98,10),(1,218,13,1)]:
                if ply==2 and not 5371<=f<5453:continue
                s.custom('rill',nx,count*ny*2,dict(u,ply=ply,count=float(count),hand=hand),
                         (ny,),paper='@Foil',brush='brine',cliff='citadel')

    if 5373<=f<5463:
        s.pull()
        s.custom('telescope',uniforms=u,guide='proof',paper='@Foil',rays='iris',petals='petal0')

def route(s,f):
    if f<4320:
        s.prelude(f)
    elif 4320<=f<4473 or 5030<=f<5123:
        from front04 import route as front
        front(s,f)
    elif 5317<=f<5474:
        curvature(s,f)
    elif 5474<=f<5490:
        tide(s,f)
    elif f>=5490:
        from variation import route as next_part
        next_part(s,f)
    else:
        original(s,f)

if __name__=='__main__':
    final = '--film' in sys.argv
    if final:
        sys.argv.remove('--film')
    at.LOOK = FILM if final else LOOK
    at.run(route,review=final,stage_type=TidePress)
