"""Parallax: all intervals are absolute, half-open and at 30 frames/s."""
from pathlib import Path
import os,sys,subprocess,time,math
import numpy as np
here=Path(__file__).resolve().parent
root=here.parents[2]
home=Path('production/07/Parallax')
old=home.parent/'Prism'
art=home/'Art'
work=home/'Work'
review=home/'Review'
film=home/'Film'
wav=root/'PV/edit/Tojita_Sekai.wav'
prev=old/'Review/06_to_07_Prism.mp4'
sys.path[:0]=[str(root/'PV/runtime'),str(here.parent/'返照')]
for key in ('TMP','TEMP','TMPDIR'): os.environ[key]=str(work)
import cv2 as cv
import av,moderngl as gl,imageio_ffmpeg
from PIL import Image,ImageFont,ImageDraw
FF=[imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-xerror','-nostdin','-n']
VTX="""#version 330
out vec2 uv;
void main(){
    uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);
    gl_Position=vec4(uv*2.-1.,0.,1.);
}
"""
def rgba(path):
    p=np.array(Image.open(path).convert("RGBA"))
    p[:,:,:3]=((p[:,:,:3].astype('uint16')*p[:,:,3:4]+127)//255).astype('uint8')
    return p
def rgb(path):
    return np.array(Image.open(path).convert("RGB"))
def decode(video,start,first,last,w=1920,fmt='rgb24'):
    with av.open(str(video)) as c:
        stream=c.streams.video[0]
        stream.thread_count=4
        stream.thread_type='AUTO'
        c.seek(round((first-start)/30/stream.time_base),stream=stream)
        for frame in c.decode(stream):
            f=start+round(frame.time*30)
            if f<first: continue
            if f>=last: break
            a=frame.to_ndarray(format=fmt)
            if a.shape[1]!=w:a=cv.resize(a,(w,w*9//16),interpolation=cv.INTER_AREA)
            yield f,a
def layer(base,fg):
    k=fg[:,:,3:4].astype('uint16')
    return ((base*(255-k)+fg[:,:,:3]*k+127)//255).astype('uint8')
class Plate:
    def __init__(self,w,context=None):
        self.w=w;self.h=w*9//16
        self.c=c=context or gl.create_standalone_context(require=330)
        self.target=c.simple_framebuffer((w,self.h),components=4)
        self.target.use()
        self.tex={};self.passes={}
    def upload(self,name,arr,repeat=False,mip=True):
        if arr.ndim==2:arr=arr[:,:,None]
        h,w,d=arr.shape
        t=self.c.texture((w,h),d,arr.tobytes(),alignment=1)
        t.repeat_x=t.repeat_y=repeat
        if mip:t.build_mipmaps()
        t.filter=(gl.LINEAR_MIPMAP_LINEAR if mip else gl.LINEAR,gl.LINEAR)
        self.tex[name]=t
    def run(self,name,frag,**kwargs):
        if name not in self.passes:
            p=self.c.program(vertex_shader=VTX,fragment_shader=frag)
            self.passes[name]=p,self.c.vertex_array(p,[])
        p,va=self.passes[name]
        unit=0
        for key,tx in self.tex.items():
            if key in p:
                tx.use(unit)
                p[key].value=unit
                unit+=1
        for key,v in kwargs.items():
            if key in p:p[key].value=v
        va.render(vertices=3)
    def read(self,n=3):
        return np.frombuffer(self.target.read(components=n,alignment=1),np.uint8).reshape(self.h,self.w,n)
def output(path,w,begin,end,frames,crf=13,keys=()):
    assert not path.exists(),path
    start=time.perf_counter()
    args=[*FF,'-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{w*9//16}','-framerate','30','-i','pipe:0','-i',str(wav),'-map','0:v','-map','1:a','-af',f'atrim=start_sample={begin*1470}:end_sample={end*1470},asetpts=PTS-STARTPTS','-c:a','aac','-b:a','320k','-vf','scale=out_color_matrix=bt709:in_range=full:out_range=limited,format=yuv420p','-c:v','libx264','-threads','6','-preset','veryfast','-crf',str(crf),'-g','60','-forced-idr','1','-x264-params','open-gop=0','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-video_track_timescale','90000','-movie_timescale','90000']
    keys=[str((k-begin)/30) for k in keys if begin<k<end]
    if keys:args+=['-force_key_frames',','.join(keys)]
    temp=work/(path.stem+'.encoding.mp4')
    with subprocess.Popen([*args,str(temp)],stdin=subprocess.PIPE) as p:
        count=0
        for f,a in frames:
            assert f==begin+count and a.shape==(w*9//16,w,3) and a.dtype==np.uint8,(f,count,a.shape)
            p.stdin.write(a.tobytes())
            count+=1
            if count%50==0:print(f,round(time.perf_counter()-start,2),flush=True)
        assert count==end-begin
    assert p.returncode==0
    if path.exists(): raise FileExistsError(path)
    temp.rename(path)
    print(path,flush=True)
def board(tag,cells,w=416,columns=4):
    tiles=[]
    for f,a in cells:
        b=cv.resize(a,(w,w*9//16),interpolation=cv.INTER_AREA)
        for c,k in [((0,0,24),3),((255,255,255),1)]:cv.putText(b,str(f),(6,20),0,.55,c,k,cv.LINE_AA)
        tiles.append(b)
    while len(tiles)%columns:tiles.append(tiles[-1]*0)
    Image.fromarray(np.vstack([np.hstack(tiles[k:k+columns]) for k in range(0,len(tiles),columns)])).save(review/(tag+'.jpg'),quality=96,subsampling=0)
