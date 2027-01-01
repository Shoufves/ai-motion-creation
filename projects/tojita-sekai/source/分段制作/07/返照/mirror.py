"""07 / Reflected light. Every time here is an absolute 30 fps frame."""
from pathlib import Path
import sys
import subprocess
from math import sin, cos, pi
import time
import numpy as np

HERE=Path(__file__).resolve().parent
BASE=HERE.parents[2]
sys.path.insert(0,str(BASE/'PV/runtime'))
import av
import moderngl as gl
import cv2 as cv
from PIL import Image,ImageDraw,ImageFont
import imageio_ffmpeg

PROD=Path('production')
HOME=PROD/'07/Prism'
ART=HOME/'Art'
WORK=HOME/'Work'
REV=HOME/'Review'
FILM=HOME/'Film'
for d in (WORK,REV,FILM): d.mkdir(exist_ok=True,parents=True)
MASTER=BASE/'PV/edit/Tojita_Sekai.wav'
BACK=PROD/'06/Fold/Film/TS06_Caesura.mp4'
FONTS=PROD/'01/Final03/Film/fonts'
FF=[imageio_ffmpeg.get_ffmpeg_exe(),'-nostdin','-hide_banner','-loglevel','error','-xerror','-n']
START,PUNCH,STOP=8010,8283,9420
VTX="""#version 330
out vec2 uv;
void main() {
    uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);
    gl_Position=vec4(uv*2.-1.,0.,1.);
}"""

def last():
    with av.open(str(BACK)) as c:
        v=c.streams.video[0]
        c.seek(int(37.92/v.time_base),stream=v)
        return next(f for f in c.decode(v) if f.pts==1139*3000).to_ndarray(format='rgb24')

def drawings():
    yield 'palm',last()
    for name in ['sun','ocean','bay']:
        yield name,np.asarray(Image.open(ART/(name+'.png')).convert('RGB'))
    cloud=np.array(Image.open(ART/'clouds.png').convert('RGBA'))
    cloud[:,:,:3]=np.rint(cloud[:,:,:3]*cloud[:,:,3:4].astype('f')/255).astype('uint8')
    yield 'clouds',cloud
    # Separate lips and eyelashes from the fine hair so they can act independently.
    hair=255-np.array(Image.open(ART/'breath.png').convert('L'))
    eyes=np.zeros_like(hair)
    eyes[487:574,390:653]=hair[487:574,390:653]
    eyes[511:619,849:1146]=hair[511:619,849:1146]
    hair-=eyes
    hair[799:860,684:813]=0
    lines=lambda a: cv.addWeighted(a,.78,cv.dilate(a,np.ones((3,3),np.uint8)),.33,0)
    yield 'portrait',np.dstack([lines(hair),lines(eyes),cv.GaussianBlur(hair,(0,0),3.8)])
    # The blue plate is etched separately: highlights and mechanical contours.
    rgb=np.asarray(Image.open(ART/'bay.png'))
    gray=cv.cvtColor(rgb,cv.COLOR_RGB2GRAY)
    line=cv.Canny(gray,58,111)
    grain=np.random.default_rng(78).integers(0,256,gray.shape,np.uint8)
    yield 'etch',np.dstack([line,grain,gray])
    yield 'types',characters()

def characters():
    size=480
    atlas=Image.new('L',(size*3,size*2))
    draw=ImageDraw.Draw(atlas)
    for i,ch in enumerate('偽の空が覆う'):
        face=ImageFont.truetype(str(FONTS/('NotoSerifJP-Bold.otf' if i%2==0 else 'NotoSerifJP-Regular.otf')),424)
        a,b,r,d=draw.textbbox((0,0),ch,font=face)
        draw.text((size*(i%3+.5)-(a+r)/2,size*(i//3+.5)-(b+d)/2),ch,font=face,fill=255)
    return np.array(atlas)[:,:,None]

class Mirror:
    def __init__(self,w):
        self.w=w
        self.h=w*9//16
        self.ctx=c=gl.create_standalone_context(require=330)
        self.target=c.simple_framebuffer((self.w,self.h),components=4)
        self.target.use()
        self.prog=c.program(vertex_shader=VTX,fragment_shader=(HERE/'mirror.frag').read_text(encoding='utf8'))
        self.vao=c.vertex_array(self.prog,[])
        self.images=[]
        for unit,(name,im) in enumerate(drawings()):
            if name not in self.prog: continue
            h,w,n=im.shape
            tex=c.texture((w,h),n,im.tobytes(),alignment=1)
            tex.repeat_x=tex.repeat_y=False
            tex.build_mipmaps()
            tex.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
            tex.use(unit)
            self.images.append(tex)
            self.prog[name].value=unit

    def shot(self,f,kind=0):
        self.prog['frame'].value=float(f)
        self.prog['kind'].value=kind
        self.vao.render(vertices=3)
        n=4 if kind==2 else 3
        return np.frombuffer(self.target.read(components=n,alignment=1),np.uint8).reshape(self.h,self.w,n)

    def render(self,f,kind=0):
        # Shutter the physical camera only. The voice follows a different clock.
        samples=1
        if kind!=2 and (8051<=f<8074 or 8248<=f<8275):
            samples=12 if self.w>=1280 else 6
        if samples==1:return self.shot(f,kind)
        a=np.zeros((self.h,self.w,3),'uint16')
        for offset in np.linspace(-.24,.24,samples):
            a+=self.shot(f+offset,1)
        plate=((a+samples//2)//samples).astype('uint8')
        return mix_alpha(plate,self.shot(f,2)) if kind==0 and f<8075 else plate

def encode(w):
    return ['-c:v','libx264','-preset','medium' if w==1920 else 'veryfast','-crf','11' if w==1920 else '14',
            '-pix_fmt','yuv420p','-g','60','-x264-params','open-gop=0','-threads','8','-video_track_timescale','90000','-movie_timescale','90000']

def writer(path,w,alpha=False):
    fmt='rgba' if alpha else 'rgb24'
    options=['-c:v','png','-threads','4','-compression_level','3','-pix_fmt','rgba','-video_track_timescale','90000'] if alpha else encode(w)
    return subprocess.Popen([*FF,'-f','rawvideo','-pixel_format',fmt,'-video_size',f'{w}x{w*9//16}',
        '-framerate','30','-i','pipe:0','-an',*options,path],stdin=subprocess.PIPE)

def mix_alpha(im,fg):
    alpha=fg[:,:,3:4].astype('uint16')
    return ((im*(255-alpha)+fg[:,:,:3]*alpha+127)//255).astype('uint8')

def titles(w):
    with av.open(str(HOME/'Type/Title.mov')) as movie:
        stream=movie.streams.video[0]
        assert stream.frames==132 and stream.average_rate==30
        for i,fr in enumerate(movie.decode(stream)):
            assert round(fr.time*30)==i
            a=fr.to_ndarray(format='rgba')
            if w!=1920:a=cv.resize(a,(w,w*9//16),interpolation=cv.INTER_AREA)
            yield a

def make(tag,w,mode):
    m=Mirror(w)
    alpha=mode=='lyrics'
    path=WORK/(tag+('.mov' if alpha else '.mp4'))
    first,end=(8010,8075) if alpha else (START,PUNCH)
    ob=titles(w) if mode=='both' else None
    t=time.perf_counter()
    with writer(path,w,alpha) as pipe:
        for f in range(first,end):
            im=m.render(f,2 if alpha else int(mode=='clean'))
            if ob and 8064<=f<8196:im=mix_alpha(im,next(ob))
            pipe.stdin.write(im.tobytes())
            if (f-first)%40==0:print(f,'%.1f'%(time.perf_counter()-t),flush=True)
    if pipe.returncode:raise ValueError(path)
    print(path,flush=True)

def proofs(tag,frames,w=960):
    mirror=Mirror(w)
    cells=[]
    for f in frames:
        raw=mirror.render(f)
        if f in (8282,8275,8214,8039):Image.fromarray(raw).save(REV/f'{tag}{f}.png')
        p=cv.resize(raw,(368,207),interpolation=cv.INTER_AREA)
        for n,col in [(2,(6,9,40)),(1,(255,255,255))]:cv.putText(p,str(f),(6,19),0,.48,col,n)
        cells.append(p)
    while len(cells)%4:cells.append(cells[-1]*0)
    im=np.vstack([np.hstack(cells[k:k+4]) for k in range(0,len(cells),4)])
    Image.fromarray(im).save(REV/(tag+'.jpg'),quality=94)

if __name__=='__main__':
    mode,tag,*args=sys.argv[1:]
    if mode=='proof':
        proofs(tag,[int(f) for f in args] or [8010,8012,8015,8021,8027,8033,8039,8047,8051,8055,8059,8062,8065,8069,8073,8082,8099,8124,8143,8156,8170,8186,8200,8214,8225,8236,8248,8257,8266,8270,8275,8282])
    else:make(tag,int(args[0]),mode)
