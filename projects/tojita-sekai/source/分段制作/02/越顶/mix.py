"""Overhead turn, from the last two pylons to the outstretched hand. Absolute song frames."""
from pathlib import Path
import os
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE.with_name(p)) for p in ('白街', '正式04_3')]
import white as street
import headwind as hand
from white import Image, ImageDraw, cv, np, gl, ease

OUT = street.D.with_name('Overhead')
WORK, REVIEW, TAKE = (OUT / x for x in ('Work','Review','Drone/Sharp'))
for folder in (WORK, REVIEW):
    folder.mkdir(exist_ok=True, parents=True)
for var in ('TMP','TEMP','TMPDIR'):
    os.environ[var] = str(WORK)
tempfile.tempdir = str(WORK)
FIRST, IN, RETURN, END = 1740, 1788, 1874, 2046
old_shader = hand.shader
old_paint = hand.score.paint
groups = street.GROUPS.copy()

def paint(f):
    if f >= 1846:
        return old_paint(f)
    shift = ease(1796,1819,f)
    off = ease(1834,1846,f)
    street.GROUPS = dict(groups)
    for n in (23,24):
        x,y,*etc = groups[n]
        street.GROUPS[n] = (x-459*shift,y-72*shift,*etc)
    street.GROUPS[25] = (230,397,65,0,6,0,0)
    street.GROUPS[26] = (312+58*off,380-36*off,184,0,6,16,-12)
    return street.captions(f).tobytes()

def shader(kind):
    src = old_shader(kind)
    common = street.read('shared.glsl')
    petal = common.split('// A rooted')[0] + common[common.index('vec2 path('):common.index('// Track in')]
    petal += street.read('flight.glsl').split('vec3 scene(')[0]
    view = (HERE/'move.glsl').read_text(encoding='utf8')
    head = petal + view + '''
vec3 carrier(vec2 p){
 if(f<1813.)return windblown(p,texture(streetPlate,uv).rgb);
'''
    cam = '''
 vec2 pivot0=axle,offset;
 float span0=sz,roll0=roll;
 framing(f,axle,sz,roll,offset);
 vec2 hub=vec2(.789,-.743);
'''
    actor = '''
 if(f<1874.){
    if(f<1845.)c=arcSky(p,c);
    vec3 baseSky=c;
    c=vec3(0.);
    int count=f<1836.?32:(f<1867.?20:1);
    float exposure=mix(.39,.315,e(1835.,1846.));
    float sub=.5+.76*dust(gl_FragCoord.xy);
    for(int sampleId=0;sampleId<count;sampleId++){
        float t=f+exposure*((float(sampleId)+sub)/float(count)-.5);
        c+=markAt(baseSky,p,t,pivot0,span0,roll0);
    }
    c/=float(count);
    if(f<1820.)c=windblown(p,c);
 }
 float x=-.164;'''
    for key,code in [
          ('vec3 carrier(vec2 p){',head),
          (' vec2 hub=vec2(.789,-.743);',cam),
          (' float x=-.164;',actor),
          ('if(f<1961.)c=catchWind(c,p,at,size,roll);','if(f<1874.){} else if(f<1961.)c=catchWind(c,p,at,size,roll);'),
          ('if(z>0.)c=vane','if(f>=1874. && z>0.)c=vane'),
          ('vec2 gustAt=at+', 'vec2 gustAt=at+offset+'),
          ('c=mix(c,paper,w*(1.', 'c=mix(c,paper,w*e(1851.,1865.)*(1.'),
          ('tuneInk(p,c,type);','if(f>=1846.)tuneInk(p,c,type);'),
          ('float g=.026*dust', 'float g=.026*e(1818.,1845.)*dust')]:
        assert src.count(key)==1,key
        src = src.replace(key,code)
    return src

class Lens:
    def __init__(self,w):
        hand.shader = shader
        hand.score.paint = paint
        lens = self.lens = hand.Unit(w,'lever')
        for name, img in [('streetPlate',Image.new('RGB',(1920,1080))),
                          ('petalArt',Image.open(street.ART/'Flake.png').convert('RGBa'))]:
            tex = lens.ctx.texture(img.size,len(img.getbands()),img.tobytes(),alignment=1)
            tex.repeat_x = tex.repeat_y = False
            if name == 'streetPlate':
                self.wall = tex
            else:
                tex.build_mipmaps()
                tex.filter = (gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
            lens.p[name].value=len(lens.slots)
            lens.slots.append(tex)
        self.wh = lens.wh
    def frame(self,f):
        if f < 1845:
            with Image.open(TAKE/f'{f}.png') as image:
                self.wall.write(image.convert('RGB').tobytes())
        return tuple(cv.cvtColor(np.frombuffer(raw,'u1').reshape(self.wh[1],self.wh[0],4),
                                 cv.COLOR_RGBA2RGB).tobytes() for raw in self.lens.render(f))

def board(tag,w,frames):
    cam=Lens(w)
    grid=Image.new('RGB',(1440,270*((len(frames)+2)//3)),(207,217,238))
    for j,f in enumerate(frames):
        im=Image.frombytes('RGB',cam.wh,cam.frame(f)[0])
        if w>=1280:
            im.save(WORK/f'{tag}_{f}.png',compress_level=2)
        im=im.resize((480,270),Image.Resampling.LANCZOS)
        ImageDraw.Draw(im).text((8,246),str(f),fill='white',stroke_width=2,stroke_fill='#151f56')
        grid.paste(im,(j%3*480,j//3*270))
    grid.save(WORK/(tag+'.jpg'),quality=96,subsampling=0)
    print(WORK/(tag+'.jpg'))

def encode(path):
    audio=f'atrim=start_sample={FIRST*1470}:end_sample={END*1470},asetpts=PTS-STARTPTS'
    cmd=[street.imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-n','-f','rawvideo','-s','1920x1080',
         '-pix_fmt','rgb24','-r','30','-i','pipe:0','-i',str(street.WAVE),'-map','0:v','-map','1:a',
         '-af',audio,'-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p',
         '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264',
         '-crf','14','-preset','veryfast','-threads','5','-forced-idr','1',
         '-force_key_frames','expr:eq(n,48)+eq(n,267)','-video_track_timescale','90000',
         '-c:a','aac','-b:a','320k','-movflags','+faststart',str(path)]
    return subprocess.Popen(cmd,stdin=subprocess.PIPE)

def render(tag):
    paths=[WORK/(tag+s+'.mp4') for s in ('','_clean')]
    assert not any(p.exists() or (REVIEW/p.name).exists() for p in paths)
    cam=Lens(1920)
    jobs=[encode(p) for p in paths]
    try:
        for a,b in ((FIRST,IN),(IN,RETURN),(RETURN,END)):
            if a!=IN:
                clean,lo=(street.REVIEW/'WhiteStreet_Flight_clean.mp4',1500) if a==FIRST else (street.EMPTY,1020)
                old=[street.decode(path,start,a,b) for path,start in ((street.D/'Film/Opening.mp4',0),(clean,lo))]
            for f in range(a,b):
                if a==IN:
                    frames=cam.frame(f)
                else:
                    frames=[]
                    for dec in old:
                        n,raw=next(dec)
                        assert f==n
                        frames.append(raw)
                for job,frame in zip(jobs,frames):
                    job.stdin.write(frame)
                if f%30==0:
                    print(f,flush=True)
    finally:
        for job in jobs:job.stdin.close()
        results=[j.wait() for j in jobs]
    assert results==[0,0]
    for p in paths:
        p.rename(REVIEW/p.name)
        print(REVIEW/p.name,FIRST,END)

if __name__=='__main__':
    mode,tag,*args=sys.argv[1:]
    assert tag.isidentifier()
    if mode=='board':
        board(tag,int(args[0]),list(map(int,args[1:])))
    elif mode=='render':
        render(tag)
    else:
        raise ValueError(mode)
