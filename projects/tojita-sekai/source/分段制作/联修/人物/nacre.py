"""Refine08 | 06 and 07 optical replacements. Frames use full song coordinates."""
from pathlib import Path
import os
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
SEG = HERE.parents[1]
ROOT = SEG.parent
OUT = Path('production/Refine08/Portrait')
BASE = OUT.parents[1]
FULL = BASE / '完整版/Tojita_Sekai.mp4'
WAV = ROOT / 'PV/edit/Tojita_Sekai.wav'
OUT.mkdir(exist_ok=True, parents=True)
sys.path[:0] = [str(ROOT/'PV/runtime'), str(SEG/'精修08'/'天幕'), str(SEG/'07'/'回光C')]
os.environ['OPENBLAS_NUM_THREADS'] = '1'
import numpy as np
import cv2 as cv
import av
from PIL import Image, ImageDraw
import imageio_ffmpeg

cv.setNumThreads(2)
sys.path.insert(1, str(HERE))


def tmp():
    for k in ('TEMP', 'TMP', 'TMPDIR'):
        os.environ[k] = str(OUT)


def keyframes(first, last):
    with av.open(str(FULL)) as mov:
        video = mov.streams.video[0]
        video.thread_count = 3
        mov.seek(int(first/30/video.time_base), stream=video)
        nxt = first
        for frame in mov.decode(video):
            idx = round(30*frame.time)
            if idx < first:
                continue
            if idx >= last:
                break
            assert idx == nxt
            yield idx, frame
            nxt += 1
        assert nxt == last


def back():
    import veil
    from pressure import Arc
    from vault import vault
    from shoulder import draw
    tmp()
    cel = OUT/'Nape.png'
    draw(cel)
    stage = Arc(1920,1080)
    stage.materials['!Nape'] = cel
    old = stage.tex('!LeewardTorso')
    new = stage.tex('!Nape')
    layers = dict(stage.passes)
    vault(stage)
    sky = stage.passes['rift']
    stage.passes.update(layers)
    if 'rift' not in layers:
        del stage.passes['rift']
    initial = None

    def render(f, replace):
        nonlocal initial
        if ('rift' in stage.passes and
                (stage.passes['rift'] is sky) != (f >= 6990)):
            # A grid captures its program on construction, so retire the
            # sky VAO as well as swapping programs at Frost06's in-point.
            for key in tuple(stage.grids):
                if key[0] == 'rift':
                    stage.grids.pop(key).release()
        if f >= 6990:
            stage.passes['rift'] = sky
        elif initial:
            stage.passes['rift'] = initial
        stage.texture['!LeewardTorso'] = new if replace else old
        frame = stage.render(f)
        if f < 6990:
            initial = stage.passes['rift']
        return frame
    return stage.c, render


def refined(face):
    from breath import replace1
    # Work in head coordinates; do not alter the screen-space hair animation.
    face = replace1(face, 'vec3 hair=texture(portrait,p/1254.,-.49).rgb;', '''
    vec2 cheek=p-vec2(633.,0.);
    float jaw=smoothstep(680.,867.,y)*(1.-smoothstep(962.,1040.,y));
    float taper=(1.-smoothstep(233.,375.,u));
    vec2 ink=p;
    ink.x+=cheek.x*.047*jaw*taper;
    float chin=max(0.,1.-abs(ink.x-633.)/203.);
    float recover=6.2*chin+20.5*pow(chin,2.4)-5.5*exp(-sq((ink.x-633.)/51.));
    ink.y-=recover*smoothstep(852.,960.,y);
    vec3 hair=texture(portrait,ink/1254.,-.49).rgb;''')
    # Resting lids: taper the inner corners, slightly lower the upper line,
    # replace the concentric catchlight with a single off-centre reflection.
    face = replace1(face, 'float x=(m.x-323.)/216.;', 'float x=(m.x-326.)/220.;')
    face = replace1(face, 'float upper=622.-33.*fan', 'float upper=620.+6.*x-30.*fan')
    face = replace1(face, 'float lower=621.+50.*fan+2.2*x;', 'float lower=621.+46.*fan+4.8*x;')
    face = replace1(face, 'float by=mix(622.-33.', 'float by=mix(620.+6.*b-30.')
    face = replace1(face, 'float tp=mix(7.4,3.6,shut)*a;', 'float tp=mix(6.75,3.6,shut)*a*(1.13-.26*x);')
    face = replace1(face, 'float dist=length(g);', 'g.y+=2.3;float dist=length(g*vec2(1.03,.922));')
    face = replace1(face, 'line(dist-18.,1.97)*.78+line(dist-40.,.97)*smoothstep(8.,35.,g.y)*.46',
      'line(dist-21.,1.35)*(.44+.4*smoothstep(-9.,15.,g.y))+line(dist-40.,.96)*smoothstep(15.,32.,g.y)*.45')
    face = replace1(face, 'length(g-vec2(3.,-2.))', 'length(g-vec2(11.*sign(p.x-633.),-12.))')
    face = replace1(face, 'float y0=p.y-853.', 'float y0=p.y-859.')
    return face


def water():
    from ripple import Lines, whiteface, turn, source
    from breath import replace1
    tmp()
    stage = Lines(1920)
    old, old_mesh = stage.person, stage.sculpt
    new = stage.c.program(vertex_shader=turn.read('profile.vert'), fragment_shader=refined(whiteface()))
    new_mesh = turn.face_mesh(stage.c,new)
    new['portrait'] = 0
    original = stage.src
    prism = (HERE/'prism.glsl').read_text(encoding='utf8')
    shine = replace1(original, source('corona.glsl'), prism)
    shine = replace1(shine, 's(8259.,8265.)*exp(-max(.0,frame-8265.)*.117)',
                           's(8259.,8260.)*exp(-max(.0,frame-8260.)*.16)')
    shine = replace1(shine, 'body+=corona(p,frame,rough);', '''
    float age=max(0.,frame-8260.);
    float colour=s(8259.,8260.)*exp(-.208*age);
    body+=corona(p,frame,rough);
    body+=ref*exp(-abs(y)*52.-abs(d.x)*3.)*.44*colour;''')
    def render(f, replace):
        stage.person, stage.sculpt = (new,new_mesh) if replace else (old,old_mesh)
        stage.src = shine if replace else original
        stage.draw(f)
        stage.run('light' if replace else 'nadir', stage.src, frame=float(f), kind=0)
        return stage.read(3)
    return stage.c, render


def trail():
    from breath import Spark, source, replace1
    from studio import VTX
    tmp()
    stage = Spark(1920)
    _,_,_,shader=stage.sources()
    edited = replace1(shader,source('corona.glsl'),(HERE/'prism.glsl').read_text(encoding='utf8'))
    old=(stage.lens,stage.finish)
    p=stage.c.program(vertex_shader=VTX,fragment_shader=edited)
    for i,k in enumerate(stage.tex):
        if k in p:p[k]=i
    p['pic']=14
    p['vel']=15
    new=(p,stage.c.vertex_array(p,[]))
    def render(f, replace):
        stage.lens,stage.finish=new if replace else old
        return stage.render(f)
    return stage.c, render


def preview(zone, label, frames):
    ctx, render = globals()[zone]()
    try:
        for f in frames:
            print(f, flush=True)
            a = render(f, True)
            Image.fromarray(a).save(OUT/f'{label}_{f}.png', compress_level=2)
            if zone != 'trail':
                b = render(f,False)
                crop = {'back':(530,565,1380,1080),'water':(530,154,1390,930)}[zone]
                if f>=7050 and f<7160:
                    crop=(0,420,840,1080)
                lo,up,hi,down=crop
                image = np.hstack([k[up:down,lo:hi] for k in (b,a)])
                Image.fromarray(image).save(OUT/f'{label}_{f}_compare.jpg',quality=97,subsampling=0)
    finally:
        ctx.release()


if __name__ == '__main__':
    zone,label,*frames=sys.argv[1:]
    assert zone in ('back','water','trail') and label.isidentifier()
    preview(zone,label,list(map(int,frames)))
