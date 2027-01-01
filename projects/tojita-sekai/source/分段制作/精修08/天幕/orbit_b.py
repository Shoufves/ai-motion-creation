"""B keeps the original clocks and press. Replace only the two spiral passages."""
import veil
from veil import read, revise, register, HERE, V, FIVE

original = veil.orbit


def install(s):
    import zenith05 as zen
    original(s)
    first = zen.paint
    ink = read(FIVE/'zen_ink.glsl')
    def src(path):
        return read(path).replace('//ink', ink)
    flat = src(FIVE/'zen_plane.vert')
    register(s, 'zen_braid', src(HERE/'braid.frag'), src(HERE/'braid.vert'))
    register(s, 'zen_north', src(HERE/'north.frag'), flat)
    register(s, 'zen_zenith', src(HERE/'zenith.frag'), flat)
    for name, start, repl in [
        ('tide', 'if(b>.91){', 'if(b>.91){discard;'),
        ('wind', 'float x=local.x,y=local.y;', 'float x=local.x,y=local.y; if(edge.y<.61)discard;')]:
        edits=[(start,repl)]
        if name=='wind':
            edits += [('if(edge.x<.31&&fract(x*58.)<.4)discard;',
                       'if(edge.x<.18 && fract(x*19.)<.32)discard;')]
        frag=revise(src(FIVE/f'zen_{name}.frag'),edits)
        register(s,'zen_'+name,frag,src(FIVE/f'zen_{name}.vert'))
    def paint(stage, name, p, nx=1, ny=1, strips=False):
        if p.get('mode',0) >= 4:
            if name == 'sky':
                return first(stage, 'zenith', p)
            if name == 'stars':
                if p['group'] == 0:
                    stage.sheet(True)
                    first(stage, 'braid', p, 258, 16*2, True)
                    stage.sheet()
                    if p['mode']!=5 and stage.frame < 6282:
                        first(stage,'north',p)
                return
        return first(stage, name, p, nx, ny, strips)
    zen.paint = paint


base_engine = veil.engine


def oversampled(zone, width, plain):
    if zone != 'Orbit05':
        raise ValueError(zone)
    if width != 1920:
        return base_engine(zone, width, plain)
    render = base_engine(zone, 2880, plain)
    return lambda f: veil.cv.resize(render(f), (1920,1080), interpolation=veil.cv.INTER_AREA)


if __name__ == '__main__':
    veil.orbit = install
    veil.engine = oversampled
    veil.main()
