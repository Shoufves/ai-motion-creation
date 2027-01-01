"""TS02 / Headwater & Sounding. All intervals are zero-based at 30 fps."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OLD = ROOT / '分段制作' / '02'
OUT = Path('production/Refine08/Far')
WORK = OUT / 'Work'
FILM = OUT / 'Film'
REVIEW = OUT / 'Review'
MIX = ROOT / 'PV' / 'edit' / 'Tojita_Sekai.wav'
CUTS = {'Headwater': (2070, 2220), 'Sounding': (3195, 3450)}
for path in (WORK, FILM, REVIEW):
    assert path.resolve().parent == OUT
    path.mkdir(parents=True, exist_ok=True)
for name in ('TMP', 'TMPDIR', 'TEMP'):
    os.environ[name] = str(WORK)
for name in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[name] = '1'
tempfile.tempdir = str(WORK)
sys.dont_write_bytecode = True
sys.path[:0] = [str(ROOT / 'PV' / 'runtime'), str(OLD / '正式04_4'), str(OLD / '正式04_3')]
import imageio_ffmpeg
import tail
from tail import gl, np, cv, Image
from dew import Loom

tail.WORK = tail.E.WORK = tail.blue.WORK = tail.studio.WORK = WORK
tail.blue.D = OUT
tail.REV = tail.blue.REVIEW = REVIEW
for name in ('TMP', 'TMPDIR', 'TEMP'):
    os.environ[name] = str(WORK)
tempfile.tempdir = str(WORK)
cv.setNumThreads(2)
source = tail.read

def script(name):
    return (HERE / name).read_text(encoding='utf-8') + '\n'

def insert(s, a, b, replacement):
    i = s.index(a)
    j = s.index(b, i)
    return s[:i] + replacement + s[j:]

def override(name):
    shader = source(name)
    if name == 'ocean':
        shader = insert(shader, ' vec2 st=', ' vec3 c=texture(bay,k)', script('sounding.glsl'))
        shader = insert(shader, ' vec2 sea=', ' vec3 water=seaView', '''
 // The horizontal and vertical coordinates come from one orthogonal lens.
 vec2 sea=vec2(s.x+(touch.x-800.)/cos(roll)+800.,s.y+421.);
''')
    if name == 'shutter':
        shader = 'uniform sampler2D wheel;\n' + shader
        shader = insert(shader, ' // Corner and its return', ' float ridge=screen.y', '''
 vec4 gate=texture(wheel,uv);
 if(gate.a>0. && gate.a<buffer){
   c=gate.rgb;
   buffer=gate.a;
 }
''')
    return shader

tail.read = override

class Model:
    def __init__(self, ctx, size):
        from headwater import geometry
        self.ctx = ctx
        # Share the very same camera code as the old revolving wall.
        optics = source('shutter').split('vec3 carrier(vec2 p){')[1].split(' vec3 ray=')[0]
        optics = insert(optics, ' vec2 screen=turn', ' float focal=', '')
        vert = script('lens.vert').replace('// CAMERA', optics)
        self.p = ctx.program(vertex_shader=vert, fragment_shader=script('paint.frag'))
        self.va = ctx.vertex_array(self.p, [(ctx.buffer(geometry().tobytes()), '3f 3f 3f', 'xyz','axis','style')])
        self.map = ctx.texture(size, 4, dtype='f2')
        self.map.repeat_x = self.map.repeat_y = False
        self.map.filter = gl.NEAREST, gl.NEAREST
        self.fb = ctx.framebuffer([self.map], ctx.depth_renderbuffer(size))
        self.a = []
        for i, (slot, name) in enumerate([('enamel', 'Hull'), ('orchard', 'Aquifer'), ('pool', 'Bay'), ('stone', 'Chasm')]):
            if slot not in self.p:
                continue
            img = tail.registered(name).convert('RGBa') if name == 'Aquifer' else tail.art(name)
            tex = ctx.texture(img.size, len(img.getbands()), img.tobytes())
            tex.build_mipmaps()
            tex.repeat_x = tex.repeat_y = False
            tex.filter = gl.LINEAR_MIPMAP_LINEAR, gl.LINEAR
            self.p[slot].value = i
            self.a.append((i, tex))

    def draw(self, f):
        self.fb.use()
        self.fb.clear(0., 0., 0., 0., depth=1.)
        self.ctx.enable(gl.DEPTH_TEST)
        self.p['f'].value = float(f)
        for i, tex in self.a:
            tex.use(i)
        self.va.render()
        self.ctx.disable(gl.DEPTH_TEST)

class Unit(tail.Unit):
    def __init__(self, w, kind):
        super().__init__(w, kind)
        self.city = None
        if 'wheel' in self.p:
            self.city = Model(self.ctx, tuple(n*self.ss for n in self.wh))
            self.p['wheel'].value = len(self.slots)
            self.slots.append(self.city.map)

    def render(self, f):
        if self.city is not None:
            self.city.draw(f)
        return super().render(f)[0]

def render(w, frames):
    stage = None
    try:
        for f in frames:
            assert any(start <= f < end for start, end in CUTS.values())
            if stage is None or stage.kind != tail.unit(f):
                if stage is not None:
                    stage.ctx.release()
                    stage = None
                stage = Unit(w, tail.unit(f))
            yield f, stage.render(f)
    finally:
        if stage is not None:
            stage.ctx.release()

def export(w, name, suffix):
    a, b = CUTS[name]
    dest = FILM if w == 1920 else REVIEW
    assert suffix.isalnum()
    path = dest / f'{name}_{suffix}_F{a}-{b-1}.mp4'
    if path.exists():
        raise FileExistsError(path)
    args = [imageio_ffmpeg.get_ffmpeg_exe(), '-v','error','-n','-threads','2',
            '-f','rawvideo','-pix_fmt','rgba','-s',f'{w}x{w*9//16}','-r','30','-i','pipe:',
            '-i',str(MIX),'-map','0:v','-map','1:a','-af',
            f'atrim=start_sample={1470*a}:end_sample={1470*b},asetpts=PTS-STARTPTS',
            '-pix_fmt','yuv420p','-c:v','libx264','-threads','4','-preset','fast','-crf','12',
            '-video_track_timescale','90000','-c:a','aac','-b:a','320k','-movflags','+faststart',str(path)]
    t = time.monotonic()
    with subprocess.Popen(args, stdin=subprocess.PIPE) as pipe:
        for f, buf in render(w, range(a,b)):
            pipe.stdin.write(buf)
            if (f-a)%45 == 0:
                print(name, f, round(time.monotonic()-t, 2), flush=True)
        pipe.stdin.close()
        if pipe.wait():
            raise RuntimeError('ffmpeg failed')
    print(path, b-a, 'frames', round(time.monotonic()-t,2), flush=True)

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--width',type=int,default=1920)
    p.add_argument('--frames',type=int,nargs='+')
    p.add_argument('--film',choices=list(CUTS))
    p.add_argument('--suffix',default='A')
    args = p.parse_args()
    assert args.width%32 == 0
    if args.frames:
        for f, buf in render(args.width,args.frames):
            pic = Image.frombytes('RGBA',(args.width,args.width*9//16),buf).convert('RGB')
            pic.save(REVIEW/f'{args.suffix}_F{f}.png',compress_level=2)
    elif args.film:
        export(args.width,args.film,args.suffix)
