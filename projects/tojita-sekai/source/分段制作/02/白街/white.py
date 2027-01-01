"""White Street: isolated 30 fps insert. Render in absolute song frames."""
from pathlib import Path
import argparse
import csv
from functools import lru_cache
import sys
import subprocess
from time import perf_counter

SRC = Path(__file__).resolve().parent
ROOT = SRC.parents[2]
BASE = Path("production")
D = BASE / "02/WhiteStreet"
ART, WORK, REVIEW = [D / x for x in ("Art", "Work", "Review")]
OLD = BASE / "02/Final01"
PLATE = BASE / "02/Final05/Film/Opening.mp4"
EMPTY = BASE / "02/Final04_3/Film/TS02_Headwind_v04_3_clean.mp4"
WAVE = ROOT / "PV/edit/Tojita_Sekai.wav"
sys.path[0:0] = [str(ROOT / "PV/runtime"), str(SRC)]
import cv2 as cv
import av
import imageio_ffmpeg
import moderngl as gl
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
from plate_in import StreetTake

DRONE = D / "Drone/Sharp"

V = """#version 330
out vec2 uv;
void main(){
 uv=vec2((gl_VertexID << 1)&2,gl_VertexID&2);
 gl_Position=vec4(uv*2.-1.,0.,1.);
}
"""
def read(name):
    return (SRC / name).read_text(encoding="utf8")

with (SRC.parent / "正式04_3/时序核对提案.csv").open(encoding="utf-8-sig") as fd:
    TABLE = {int(r['组']):r for r in csv.DictReader(fd)}

def ease(a,b,v):
    t = max(0.,min(1.,(v-a)/(b-a)))
    return t*t*(3-2*t)

@lru_cache(64)
def letter(c,w,h,bold):
    tag="Bold" if bold else "Regular"
    font=ImageFont.truetype(str(BASE / "01/Final03/Film/fonts" / ("NotoSerifJP-"+tag+".otf")),512)
    mask=Image.new("L",(640,800))
    ImageDraw.Draw(mask).text((320,315),c,font=font,anchor="mm",fill=255)
    return mask.crop(mask.getbbox()).resize((w,h), Image.Resampling.LANCZOS)

NAVY=(10,31,91)
MILK=(255,254,244)
# Position and duration of the pull-off are separate from the sung onset.
GROUPS={
    12:(68,57,171,0,6,0,14),13:(237,139,64,0,6,0,14),
    14:(310,79,128,0,6,0,14),15:(439,137,54,59,6,0,14),
    16:(115,101,263,0,19,-44,0),17:(391,209,135,0,17,0,-26),
    18:(524,221,118,0,16,30,0),
    19:(690,627,198,0,13,0,24),20:(908,654,68,82,14,0,11),
    21:(908,750,68,82,15,0,12),22:(1085,712,86,98,13,0,11),
    23:(663,179,88,104,15,15,0),24:(634,316,95,111,16,0,-18),
    25:(704,462,65,0,6,0,0),26:(792,444,184,0,4,29,-18),
    27:(687,113,86,106,19,0,-28)
}
def captions(f,only=None):
    layer=Image.new("RGBA",(1600,900))
    for n,(x,y,h,step,fade,dx,dy) in GROUPS.items():
        if only is not None and only!=n: continue
        row=TABLE[n]
        lo,full,hi=(int(row[t]) for t in ('拟入场门F','拟落定F','拟退净F'))
        if not lo <= f < hi:continue
        a=ease(lo-1,full,f)
        if n==26: a=1.-(1.-a)**2
        b=ease(hi-fade,hi,f)
        op=a*(1.-b)
        off=a+b-1
        col=MILK if 16<=n<=18 else NAVY
        if n<=15:
            col=(14,32,93)
            op=min(1.,(f-lo+1)/(full-lo+1))*min(1.,(hi-f)/6)
            off=1.-op
        for j,ch in enumerate(row['字组']):
            glyph=letter(ch,{16:242,18:154}.get(n,h),h,h<72 or n==22 or (n<=15 and h<90))
            if op<1.:glyph=glyph.point(lambda z:round(z*op))
            retreat=ease(1634,1651,f) if n==18 else 0.
            slip=0.
            if 19<=n<=22:
                slip=170.-144*ease(1651,1677,f)+111*ease(1684,1700,f)-371*ease(1709,1732,f)
                slip+=430*ease(1749,1763,f)
            if n==23:slip=34*ease(1779,1797,f)
            layer.paste((*col,255),(round(x+step*j+dx*off-63*retreat-slip),round(y+dy*off-28*retreat)),glyph)
    return layer

def actor():
    a=np.array(Image.open(OLD/'Review/E_Film.png').convert('RGB'),np.float32)
    r,g,b=a.transpose(2,0,1)
    spill=g-(r*.39+b*.61)
    alpha=np.clip(1-(spill-5)/217.,0,1)
    alpha[spill>213]=0
    rgb=a/np.maximum(.04,alpha[:,:,None])
    rgb[:,:,1]=np.minimum(rgb[:,:,1],rgb[:,:,0]*.49+rgb[:,:,2]*.51+1.5)
    rgb[:,:,0]*=.974
    return Image.fromarray(np.uint8(np.clip(np.dstack((rgb,alpha*255))+.5,0,255)))

def skies():
    files=[BASE/f'01/{sub}/morning.png' for sub in ('Final04/art','Final03/Film/art')]
    im=ImageOps.fit(Image.open(next(p for p in files if p.exists())).convert('RGB'),(1600,900),
                    method=Image.Resampling.LANCZOS)
    return Image.blend(im,ImageOps.colorize(im.convert('L'),'#042bc4','#fffef8',blackpoint=62,whitepoint=237),.76)

def fragment(view):
    src=read('../正式01/margin.glsl').split('vec3 figureAt(')[0]
    src+=read('shared.glsl')
    if view=='seat':
        src+='uniform sampler2D organ,plume;\n'
        src+=read('../验证D/runoff.glsl').split('vec3 airD')[0]
        src+=read('../正式04/perform.glsl')
        src+=read('seat.glsl')
        doors=read('../正式04/door.glsl').split('float sweepLine')[0]
        assert 'vec3 next=abyss(p);' in doors
        src+=doors.replace('vec3 next=abyss(p);','vec3 next=bench(p);')
        src+='vec3 scene(vec2 p){return f<1575. ? doors(p) : bench(p);}\n'
    if view=='walk':src+=read('walk.glsl')
    if view=='wind':src+=read('../正式04/vane.glsl')+read('wind.glsl')
    if view=='flight':
        src+=read('../正式04/vane.glsl')+read('wind.glsl').split('vec3 scene(')[0]+read('flight.glsl')
    return src+"""
void main(){
 vec3 c=scene(uv*plate);
 ink=texture(typeMap,uv);
 float grain=GRAIN*dust(floor(uv*plate)+mod(floor(f/3.),31.));
 clean=vec4(c+grain,1.);
 color=vec4(mix(c,ink.rgb,ink.a)+grain,1.);
}
""".replace('GRAIN','0.' if view=='flight' else '.016')

def elements(view):
    items={'petalArt':ART/'Flake.png'}
    if view=='seat':
        items.update(rootArt=ART/'Bloom.png',basePic=ART/'StillBase.png',actor=actor(),
                     cliff=OLD/'Art/breach.png',organ=OLD/'Review/E_Organ.png',
                     plume=Image.open(OLD/'Art/windD_spindrift.png').convert('L').crop((201,379,1486,544)))
    elif view=='walk':
        items.update(rootArt=ART/'Bloom.png',basePic=WORK/'Blocks.png',arcade=WORK/'Arcade.png',
                     clump=ART/'Wayside.png',linden=WORK/'Linden.png',flowerbed=WORK/'Bed.png')
    elif view=='flight':
        items.update(mural=skies())
    else:
        items.update(basePic=WORK/'Vault.png',mural=skies(),overhang=WORK/'Canopy.png')
    return items

class Press:
    def __init__(self,width=1920,take=None):
        self.ctx=gl.create_standalone_context(require=330)
        self.wh=(width,width*9//16)
        self.fb=self.ctx.framebuffer([self.ctx.texture(self.wh,4) for _ in range(2)])
        self.scenes={}
        self.take=take
        self.images=iter(take) if take is not None else None
        self.last=None
    def setup(self,view):
        ctx=self.ctx
        prog=ctx.program(vertex_shader=V,fragment_shader=fragment(view))
        textures=[]
        for k,path in elements(view).items():
            if k not in prog:continue
            im=Image.open(path) if isinstance(path,Path) else path
            im=im.convert('RGBa' if 'A' in im.mode else ('L' if im.mode=='L' else 'RGB'))
            tex=ctx.texture(im.size,len(im.getbands()),im.tobytes(),alignment=1)
            tex.repeat_x=tex.repeat_y=False
            tex.build_mipmaps()
            tex.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
            prog[k].value=len(textures)
            textures.append(tex)
        if view=='flight':
            prog['streetPlate'].value=len(textures)
            self.film=ctx.texture((1920,1080),3)
            self.film.repeat_x=self.film.repeat_y=False
            textures.append(self.film)
        prog['typeMap'].value=len(textures)
        textures.append(ctx.texture((1600,900),4))
        self.scenes[view]=(prog,ctx.vertex_array(prog,[]),textures)
    def frame(self,f):
        assert 1530<=f<1846
        view='seat' if f<1650 else 'flight'
        if view=='flight' and self.take is None:raise ValueError('Missing Blender street plate')
        if view not in self.scenes:self.setup(view)
        prog,vao,textures=self.scenes[view]
        if view=='flight':
            target=f
            if self.last is not None and target<self.last:
                self.images=iter(self.take)
                self.last=None
            if self.last!=target:
                for stamp,pixels in self.images:
                    if stamp==target:
                        self.film.write(pixels)
                        self.last=stamp
                        break
                if self.last!=target:raise ValueError(f'Missing F{target}')
                if target==self.take.end-1 and next(self.images,None) is not None:
                    raise ValueError('Unexpected frame after last plate')
        prog['f'].value=float(f)
        textures[-1].write(captions(f).tobytes())
        for i,t in enumerate(textures):t.use(i)
        self.fb.use()
        vao.render(vertices=3)
        return tuple(self.fb.read(components=3,alignment=1,attachment=i) for i in range(2))

def decode(path,first,a,b):
    with av.open(str(path)) as v:
        vs=v.streams.video[0]
        vs.thread_type='AUTO'
        v.seek(round((a-first)/30/vs.time_base),stream=vs)
        for frame in v.decode(vs):
            f=round(frame.time*30)+first
            if f<a:continue
            if f>=b:break
            yield f,frame.to_rgb(src_colorspace=1).to_ndarray().tobytes()

def board(tag,w,frames,**options):
    cam=Press(w,**options)
    grid=Image.new("RGB",(1440,270*((len(frames)+2)//3)),(180,190,220))
    for i,f in enumerate(frames):
        for j,data in enumerate(cam.frame(f)):
            im=Image.frombytes("RGB",cam.wh,data)
            if w>=1280:im.save(REVIEW/(tag+("_clean" if j else "")+f"_{f}.png"),compress_level=2)
            if j:continue
            im=im.resize((480,270),Image.Resampling.LANCZOS)
            ImageDraw.Draw(im).text((7,245),str(f),fill="white",stroke_width=2,stroke_fill="#151f56")
            grid.paste(im,(i%3*480,i//3*270))
    grid.save(REVIEW/(tag+'.jpg'),quality=96,subsampling=0)
    print(REVIEW/(tag+'.jpg'))

def encode(path,lo,hi):
    audio=f'atrim=start_sample={lo*1470}:end_sample={hi*1470},asetpts=PTS-STARTPTS'
    cmd=[imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-n','-f','rawvideo','-s','1920x1080',
         '-pix_fmt','rgb24','-r','30','-i','pipe:0','-i',str(WAVE),'-map','0:v','-map','1:a',
         '-af',audio,'-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p',
         '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264',
         '-crf','14','-preset','veryfast','-threads','5','-forced-idr','1',
         '-force_key_frames',f'expr:eq(n,{1530-lo})+eq(n,{1846-lo})','-video_track_timescale','90000',
         '-c:a','aac','-b:a','320k','-movflags','+faststart',
         str(path)]
    return subprocess.Popen(cmd,stdin=subprocess.PIPE)

def render(tag,lo,hi,**options):
    from threshold import entry
    assert 1470<=lo<=1530 and 1846<=hi<=1960
    paths=[WORK/(tag+k+'.mp4') for k in ('','_clean')]
    assert not any(p.exists() or (REVIEW/p.name).exists() for p in paths)
    cam=Press(**options)
    start=perf_counter()
    jobs=[encode(path,lo,hi) for path in paths]
    try:
        for a,b in ((lo,1530),(1530,1846),(1846,hi)):
            if a==b:continue
            pair=[decode(p,r,a,b) for p,r in ((PLATE,0),(EMPTY,1020))] if a!=1530 else None
            for f in range(a,b):
                if pair:
                    batch=[]
                    for source in pair:
                        n,data=next(source)
                        assert n==f
                        batch.append(data)
                else:batch=cam.frame(f)
                if 1530<=f<1539:batch=entry(f,batch)
                for job,frame in zip(jobs,batch):job.stdin.write(frame)
                if f%60==0:print(f,round(perf_counter()-start,2),flush=True)
    finally:
        for j in jobs:j.stdin.close()
        results=[j.wait() for j in jobs]
    assert results==[0,0]
    for p in paths:
        p.rename(REVIEW/p.name)
        print(REVIEW/p.name,lo,hi)

def cli():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('action',choices=('probe','board','render'))
    ap.add_argument('tag',nargs='?',default='Check')
    ap.add_argument('frames',nargs='*',type=int)
    ap.add_argument('--street',type=Path,nargs='?',const=DRONE,default=DRONE,
                    help='Full take, F1650 through F1845. Default: Drone/Sharp')
    ap.add_argument('--out',type=int,default=1846,choices=(1846,))
    ap.add_argument('--origin',type=int,help='image number corresponding to F1650')
    args=ap.parse_args()
    if not args.tag.isidentifier():ap.error('Use a simple name without folders')
    take=StreetTake(args.street,args.out,args.origin)
    if args.action=='probe':
        for f,frame in take:
            if len(frame)!=1920*1080*3:raise ValueError(f'F{f}: RGB buffer size')
        print(take.path,take.shape,'F[1650,%d)'%take.end,take.end-1650,'frames, decoded')
        return
    for folder in (WORK,REVIEW):folder.mkdir(exist_ok=True,parents=True)
    if args.action=='board':
        if len(args.frames)<2:ap.error('board TAG WIDTH F1 F2 ...')
        board(args.tag,args.frames[0],args.frames[1:],take=take)
    else:
        if len(args.frames)!=2:ap.error('render TAG LO HI')
        render(args.tag,*args.frames,take=take)

if __name__=="__main__":cli()
