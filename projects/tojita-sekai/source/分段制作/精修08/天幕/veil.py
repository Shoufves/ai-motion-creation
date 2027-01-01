"""Two independent revisions. All frame ranges refer to song time, start inclusive."""
import argparse
import os
import subprocess
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
SEG = HERE.parents[1]
ROOT = SEG.parent
FIVE = SEG / '05'
V = FIVE / '变奏'
R = SEG / '06' / '失重'
BASE = Path('production')
OUT = BASE / 'Refine08/Veil'
FILM = BASE / '完整版/Tojita_Sekai.mp4'
WAV = ROOT / 'PV/edit/Tojita_Sekai.wav'
RANGES = {'Orbit05': (6090, 6159, 6317, 6360), 'Vault06': (6960, 6990, 7230, 7260)}
sys.path[:0] = [str(ROOT / 'PV/runtime'), str(R), str(R.parent / '天折'), str(V)]
os.environ['OPENBLAS_NUM_THREADS'] = '1'
import av
import cv2 as cv
import imageio_ffmpeg as ff
import numpy as np
cv.setNumThreads(2)


def read(path):
    return path.read_text(encoding='utf-8')


def revise(src, changes):
    for old, new in changes:
        if src.count(old) != 1:
            raise ValueError('Unexpected source revision at ' + old)
        src = src.replace(old, new)
    return src


def register(stage, name, frag, vert=None):
    stage.passes[name] = stage.c.program(vertex_shader=vert or read(FIVE / 'plane05.vert'),
                                         fragment_shader=frag)


def orbit(s):
    import alignment
    import zenith05 as zen
    alignment.register(s)
    ink = read(FIVE / 'zen_ink.glsl')
    def prep(path):
        return read(path).replace('//ink', ink)
    # Narrow each arm around a bright enamel spine. Separate the two tones
    # at the vanishing point instead of depositing a dense cloud of pixels.
    reg = revise(prep(FIVE / 'zen_stars.vert'), [
        ('2.64+.82*sin(5.*t)+1.36*sharp', '1.87+.52*sin(5.*t)+.76*sharp'),
        ('(.013+.04*e*e)', '(.034+.082*e*e)'),
        ('.16+abs(offset)*.32', '.087+abs(offset)*.18'),
        ('1.37*a', '.76*a'),
        ('point*=.79;', 'point*=.96;'),
        ('.138+.65*pow(e,4.)', '.183+.694*pow(e,3.)'),
        ('w*=1.+.33*sharp;', 'w*=(1.+.26*sharp)*(1.-.25*smoothstep(43.,119.,z-clock.x));'),
    ])
    stars = revise(prep(V / 'day_stars.frag'), [
        ('q>.71?accent:q>.35?ice:cobalt', 'q>.8?accent:q>.52?ice:cobalt'),
        ('mix(c,silk,.54*smoothstep(37.,96.,distance0))',
         'mix(c,mix(silk,ice,.33),.61*smoothstep(26.,72.,distance0))'),
    ])
    register(s, 'zen_stars', stars, reg)
    sky = revise(prep(V / 'day_sky.frag'), [
        ('float rim0=abs(arc)+.37*stip;',
         '''float rim0=abs(arc)+.12*(stip-.6)+.13;
        field=mix(ice,silk,.09+.17*cloud0+.077*wood.g);'''),
        ('col=mix(mix(ink,cobalt,.91*stip),field,smoothstep(.24,.71,rim0));',
         '''vec3 pigment=mix(mix(ink,cobalt,.76),silk,.045+.33*stip);
        float breathing=.47+.53*smoothstep(.12,1.5,r);
        col=mix(field,pigment,breathing*(1.-smoothstep(.13,.59,rim0)));
        col=mix(col,silk,.32*exp(-440.*pow(abs(rim0-.563),2.)));'''),
        ('if(moon<.01+.061*stip)', 'if(moon<.01+.018*stip)'),
        ('if(moon<-.28&&cloud0>.52)col=ice;', 'if(moon<-.28)col=mix(col,ice,.62);'),
    ])
    register(s, 'zen_sky', sky, prep(FIVE / 'zen_plane.vert'))
    stop = revise(prep(FIVE / 'zen_stop.frag'), [
        ('if(u>edge)col=', '''vec3 ground=k<0.?mix(cobalt,silk,.89):mix(mint,silk,.65);
        if(abs(k)>2.5)col=mix(ground,ice,.7+.29*col.g);
        else if(abs(k)>1.5)col=mix(ground,ice,.27+.66*col.g);
        else col=mix(col,k<0.?ink:cobalt,.74);
        if(u>edge)col='''),
        ('mix(col,midnight,.51+.35*t)', 'mix(col,abs(k)<1.5?midnight:ice,.57+.31*t)'),
    ])
    register(s, 'zen_stop', stop, prep(FIVE / 'zen_plane.vert'))
    plate = revise(read(V / 'sidereal.frag'), [
        ('c=mark(c,shadow*mark0,shade);',
         '''float outer=s(1.2,3.5,column);
    vec3 skyInk=signx<0.?mix(blue,pale,.59):mix(mint,blue,.22);
    vec3 veil=mix(skyInk,paper,.12+.83*shade.g);
    vec3 inner=mix(mix(blue,deep,.89),mix(blue,deep,.2),shade.g);
    shade=column>1.5?mix(veil,paper,.55*outer):mix(inner,accent,.37*shade.r+.08*shade.b);
    c=mark(c,shadow*mark0,shade);'''),
        ('line(edge-.432,.01)*mark0,accent', 'line(edge-.432,.007)*mark0,mix(accent,blue,.38*outer)'),
        ('*lift,phase==2.?blue:paper', '*lift,outer>.49?blue:paper'),
        ('*lift,phase==1.?deep:accent', '*lift,outer>.49?paper:accent'),
    ])
    register(s, 'sidereal', plate)
    ingress = revise(read(V / 'ingress.frag'), [
        ('float feather=(v-', 'if(section>1) continue;\n        float feather=(v-'),
        ('float signet=section', '''if(section>1)strip=mix(strip,side<0.?blue:night,.36);
        float signet=section'''),
    ])
    register(s, 'ingress', ingress)
    orig = zen.paint
    def paint(stage, name, params, nx=1, ny=1, strips=False):
        if params.get('mode', 0) >= 4 and name in ('stars', 'rain'):
            n = ((37, 4700, 972, 154)[params['group']] if name == 'stars'
                 else (232, 71)[params['layer']])
            params = dict(params, count=float(n))
            ny = n * 2
        orig(stage, name, params, nx, ny, strips)
    zen.paint = paint


def engine(zone, width, plain):
    from pressure import Arc
    stage = Arc(width, width * 9 // 16)
    print('Renderer:', stage.c.info['GL_RENDERER'], stage.dims, flush=True)
    if zone == 'Orbit05':
        from sidereal05 import expose
        if not plain:
            orbit(stage)
        def render(f):
            stage.frame = f
            expose(stage, f)
            return stage.finish()
        return render
    if not plain:
        from vault import vault
        vault(stage)
    return stage.render


def original(a, b, width):
    with av.open(str(FILM)) as movie:
        v = movie.streams.video[0]
        v.thread_count = 3
        movie.seek(int(a / 30 / v.time_base), stream=v)
        target = a
        for frame in movie.decode(v):
            idx = round(frame.time * 30)
            if idx < a:
                continue
            if idx == b:
                break
            assert idx == target
            target += 1
            rgb = frame.to_ndarray(format='rgb24')
            yield rgb if width == 1920 else cv.resize(rgb, (width, width * 9 // 16), interpolation=cv.INTER_AREA)
        assert target == b


def movie(args, render):
    a, start, stop, b = RANGES[args.zone]
    w, h = args.width, args.width * 9 // 16
    out = OUT / (args.label + '.mp4')
    keys = ','.join(str((n-a)/30) for n in (start, stop))
    cmd = [ff.get_ffmpeg_exe(), '-nostdin', '-v', 'error', '-n', '-f', 'rawvideo',
           '-pixel_format', 'rgb24', '-video_size', f'{w}x{h}', '-framerate', '30', '-i', '-',
           '-i', str(WAV), '-af', f'atrim=start_sample={a*1470}:end_sample={b*1470},asetpts=PTS-STARTPTS',
           '-c:a', 'aac', '-b:a', '384k', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-threads:v', '4',
           '-crf', '11', '-preset', 'medium', '-force_key_frames', keys, '-forced-idr', '1',
           '-g', '60', '-x264-params', 'open-gop=0', '-movie_timescale', '44100',
           '-video_track_timescale', '90000', '-movflags', '+faststart', str(out)]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as enc:
        for lo, hi in ((a,start), (start,stop), (stop,b)):
            seq = (render(f) for f in range(lo,hi)) if lo == start else original(lo,hi,w)
            for f, rgb in enumerate(seq, lo):
                if f % 30 == 0:
                    print(f, flush=True)
                assert rgb.shape == (h,w,3) and rgb.dtype == np.uint8
                enc.stdin.write(rgb.tobytes())
                if args.wait:
                    time.sleep(args.wait)
        enc.stdin.close()
        if enc.wait():
            raise RuntimeError(enc.returncode)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('zone', choices=tuple(RANGES))
    ap.add_argument('label')
    ap.add_argument('-w', '--width', type=int, default=1920)
    ap.add_argument('-f', '--frames', nargs='+', type=int)
    ap.add_argument('--plain', action='store_true')
    ap.add_argument('--wait', type=float, default=.032)
    args = ap.parse_args()
    assert args.label.replace('_','').isalnum() and args.width % 32 == 0
    OUT.mkdir(parents=True, exist_ok=True)
    render = engine(args.zone, args.width, args.plain)
    if args.frames:
        for f in args.frames:
            image = render(f)
            cv.imencode('.png', image[:,:,::-1])[1].tofile(OUT / f'{args.label}_{f}.png')
            time.sleep(args.wait)
    else:
        movie(args, render)

if __name__ == '__main__':
    main()
