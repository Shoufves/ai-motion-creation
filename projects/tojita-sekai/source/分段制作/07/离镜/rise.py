"""07 / Rise. Absolute frame numbers, exclusive ends, original 44.1 kHz stereo."""
from pathlib import Path
import argparse
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
HOME = Path('production')
OUT = HOME/'07/Prism/Rise'
ART = HOME/'03/Recast/Art'
sys.path.insert(0, str(ROOT/'PV/runtime'))
import moderngl as gl
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont

A, B = 8283, 8845
FF = [imageio_ffmpeg.get_ffmpeg_exe(), '-nostdin', '-hide_banner', '-loglevel', 'error', '-xerror', '-n']
MIX = ROOT/'PV/edit/Tojita_Sekai.wav'
TEXTURES = {'ocean':'Bay', 'sky':'morning', 'cirrus':'Azure', 'town':'citadel',
            'street':'district', 'rim':'breakwater', 'cliff':'Chasm', 'kiln':'vapor',
            'slope':'plinth', 'bough':'bloom', 'brine':'brine', 'glass':'Spine'}


class Stage:
    def __init__(self, width):
        self.dim = (width, width*9//16)
        c = self.ctx = gl.create_standalone_context(require=330)
        self.screen = c.simple_framebuffer(self.dim, components=4)
        self.screen.use()
        self.tex, self.shaders = {}, {}
        self.quad = c.buffer(np.array([[-1,-1], [1,-1], [-1,1], [1,1]], 'f'))
        self.header = (HERE/'ground.glsl').read_text(encoding='utf8')

    def texture(self, name):
        if name not in self.tex:
            if name == 'harbour':
                path = ROOT/'generated_images/image-2026-12-28_17-12-31.png'
            else:
                path = HOME/'04/Art/Foil.png' if name == 'grain' else ART/(TEXTURES[name]+'.png')
            with Image.open(path) as img:
                rgba = img.convert('RGBA')
                t = self.ctx.texture(img.size, 4, rgba.tobytes())
            t.build_mipmaps()
            t.repeat_x = t.repeat_y = name == 'grain'
            t.filter = (gl.LINEAR_MIPMAP_LINEAR, gl.LINEAR)
            t.anisotropy = 4
            self.tex[name] = t
        return self.tex[name]

    def program(self, tag):
        if tag not in self.shaders:
            frag = (HERE/(tag+'.frag')).read_text(encoding='utf8')
            if '//loom' in frag:
                frag = frag.replace('//loom',(HERE/'loom.glsl').read_text(encoding='utf8'))
            v = '#version 330\nin vec2 xy;out vec2 pos;void main(){pos=xy*vec2(1.77777778,1.);gl_Position=vec4(xy,0.,1.);}'
            p = self.ctx.program(vertex_shader=v, fragment_shader=self.header+'\n'+frag)
            names = [k for k in (*TEXTURES,'grain','harbour') if k in p]
            imgs = [self.texture(k) for k in names]
            for j, k in enumerate(names):
                p[k] = j
            self.shaders[tag] = (self.ctx.vertex_array(p, [(self.quad, '2f','xy')]), p, imgs)
        return self.shaders[tag]

    def render(self, f):
        if not A <= f < B:
            raise ValueError(f)
        tag = ('hinge' if f < 8424 else 'shuttle' if f < 8565 else
               'press' if f < 8705 else 'shaft' if f < 8775 else 'lid')
        va, p, images = self.program(tag)
        for j, tex in enumerate(images):
            tex.use(j)
        p['f'] = float(f)
        va.render(gl.TRIANGLE_STRIP)
        return np.frombuffer(self.screen.read(components=3, alignment=1), np.uint8).reshape(self.dim[::-1]+(3,))[::-1].copy()


def encode(width, fast):
    return ['-c:v','libx264','-preset','veryfast' if fast else 'medium',
            '-crf','15' if fast else '11','-pix_fmt','yuv420p','-g','60',
            '-x264-params','open-gop=0','-threads','8','-video_track_timescale','90000']


def board(stage, name, frames, cols):
    size=(384,216)
    sheet=Image.new('RGB',(size[0]*cols, size[1]*((len(frames)+cols-1)//cols)))
    font=ImageFont.truetype('fonts/consola.ttf',15)
    draw=ImageDraw.Draw(sheet)
    for i,f in enumerate(frames):
        pic=Image.fromarray(stage.render(f))
        if len(frames)==1:
            pic.save(OUT/f'{name}_F{f}.png')
            return
        x,y=(i%cols)*size[0],(i//cols)*size[1]
        sheet.paste(pic.resize(size,Image.Resampling.LANCZOS),(x,y))
        draw.text((x+6,y+5),str(f),font=font,fill='white',stroke_width=2,stroke_fill='#040e32')
    sheet.save(OUT/(name+'.jpg'),quality=94)


def render(stage, name, start, end):
    w,h=stage.dim
    dst=OUT/(name+'.mp4')
    cmd=[*FF,'-f','rawvideo','-pixel_format','rgb24','-video_size',f'{w}x{h}',
         '-framerate','30','-i','pipe:0','-an',*encode(w,w<1920),dst]
    tic=time.perf_counter()
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as pipe:
        for f in range(start,end):
            pipe.stdin.write(stage.render(f).tobytes())
            if (f-start)%60==0:print(f,round(time.perf_counter()-tic,1),flush=True)
        pipe.stdin.close()
    if pipe.returncode:raise RuntimeError(pipe.returncode)
    subprocess.run([*FF,'-i',dst,'-i',MIX,'-map','0:v:0','-map','1:a:0','-c:v','copy',
                    '-video_track_timescale','90000','-filter:a',
                    f'atrim=start_sample={1470*start}:end_sample={1470*end},asetpts=PTS-STARTPTS',
                    '-c:a','aac','-b:a','448k','-aac_ms','0','-movie_timescale','44100',
                    '-movflags','+faststart',OUT/(name+'_Sound.mp4')],check=True)
    print(dst,round(time.perf_counter()-tic,2),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('name')
    p.add_argument('-w',type=int,default=960)
    p.add_argument('-f',type=int,nargs='+')
    p.add_argument('-g',type=int,default=3)
    p.add_argument('-m',type=int,nargs=2,default=[A,B])
    args=p.parse_args()
    if Path(args.name).name!=args.name:raise ValueError(args.name)
    OUT.mkdir(exist_ok=True,parents=True)
    s=Stage(args.w)
    if args.f:board(s,args.name,args.f,args.g)
    else:render(s,args.name,*args.m)
