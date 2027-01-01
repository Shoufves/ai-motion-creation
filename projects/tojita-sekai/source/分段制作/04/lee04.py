"""The opening pressure wave, in the same coordinates as the near breakers."""
from press import ROOT, Press, out


class LeePress(Press):
    def custom(self, program, nx=1, ny=1, uniforms=None, strips=False, **images):
        super().custom(program, nx, ny, uniforms, strips, **images)
        if program != 'bore' or uniforms['part'] != 0:
            return
        f = self.frame
        if not (4359 <= f < 4367 or 4376 <= f < 4398 or 4420 <= f < 4446):
            return
        if 'lee' not in self.passes:
            projection = (ROOT / 'bore.glsl').read_text(encoding='utf8')
            def source(ext):
                return (ROOT / ('lee.' + ext)).read_text(encoding='utf8').replace('//common', projection)
            self.passes['lee'] = self.c.program(vertex_shader=source('vert'), fragment_shader=source('frag'))
        if f < 4367:
            pressure = (1., out(f, 4358, 4364, 2), 0., 0.)
        elif f < 4398:
            pressure = (out(f, 4375.6, 4380, 3), out(f, 4384.4, 4390, 2), out(f, 4392, 4397, 2), 1.)
        else:
            pressure = (out(f, 4419.8, 4425, 3), out(f, 4428.8, 4433, 2), out(f, 4437, 4442, 3), 2.)
        for group in range(1 if f < 4367 else 2):
            super().custom('lee', 320, 84 if not group else 30,
                           dict(uniforms, impulse=pressure, stratum=group),
                           foil='@Foil', relief='Chasm', skyline='citadel')


if __name__ == '__main__':
    from riptide import route
    from press import at
    at.run(route, stage_type=LeePress)
