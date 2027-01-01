"""Render absolute frame tests or the original-audio audition. No implicit old outputs."""
import sys
from pathlib import Path
SRC=Path(__file__).resolve().parent
ROOT=SRC.parents[1]
sys.path.insert(0,str(ROOT/'PV/runtime'))
import moderngl as gl
import numpy as np
from PIL import Image,ImageDraw,ImageFont
import imageio_ffmpeg
from scipy.io import wavfile
import subprocess,argparse,time
from basin import plume,basin
from porcelain import ship
from quay import causeway,shell_mount,chamber,threshold
from flight import course,camera
D=Path('production')
OUT=D/'03'
AUDIO=ROOT/'PV/edit/Tojita_Sekai.wav'
def check():
    if not D.is_dir() or OUT.resolve().parent!=D.resolve() or OUT.drive.upper()!='D:':
        raise ValueError(OUT)
    for a in ['Review','Work','Film','Art']:
        (OUT/a).mkdir(exist_ok=True,parents=True)
        if (OUT/a).resolve().parent!=OUT.resolve():raise ValueError(a)
def path(name,ext):
    if not name.isascii() or not name.replace('_','').isalnum():raise ValueError(name)
    return OUT/'Review'/(name+ext)
def program(ctx,vert,frag):
    def code(name):
        x=(SRC/name).read_text('utf8') if name!='sun.frag' else 'void main(){}'
        if name=='solid.frag':
            x=(SRC/'cabin.glsl').read_text('utf8')+'\n'+x
        if name=='print.frag':
            x=(SRC/'pressure.glsl').read_text('utf8')+'\n'+x
        return '#version 330\n'+(SRC/'palette.glsl').read_text('utf8')+'\n'+x
    return ctx.program(vertex_shader=code(vert),fragment_shader=code(frag))
def put(prog,**kw):
    for name,value in kw.items():
        if name not in prog:continue
        if isinstance(value,np.ndarray):
            prog[name].write(np.ascontiguousarray(value.T,dtype='f4'))
        else: prog[name].value=value

class Sea:
    def __init__(self,W,H):
        c=self.ctx=gl.create_standalone_context(require=330)
        self.clean=False
        self.w=W
        self.h=H
        self.size=(W,H)
        self.full=c.texture(self.size,4)
        self.flow=c.texture(self.size,4,dtype='f2')
        self.obj=c.texture(self.size,4)
        self.core=c.framebuffer([self.obj],c.depth_renderbuffer(self.size))
        self.ref=c.texture((W//2,H//2),4)
        self.depth=c.depth_texture((1536,1536))
        self.depth.compare_func=''
        self.lit=c.framebuffer([],self.depth)
        self.refl=c.framebuffer([self.ref],c.depth_renderbuffer(self.ref.size))
        self.scene=c.framebuffer([self.full,self.flow],c.depth_renderbuffer(self.size))
        self.result=c.framebuffer([c.texture(self.size,4)])
        self.assets={}
        for key,a,tex in [('bay','02/Final02','Bay'),('azure','02/Final02','Azure'),('chasm','02/Final02','Chasm'),
                          ('shell','02/Final04','Hull'),('spine','02/Final04','Spine'),('depthTex','02/Final04','Depth'),
                          ('petal','01/Final04','Stem'),('stencil','01/Final04','Press')]:
            pic=Image.open(D/a/'Art'/(tex+'.png')).convert('RGB')
            t=c.texture(pic.size,3,pic.tobytes())
            t.build_mipmaps()
            t.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
            self.assets[key]=t
        matte=Image.open(D/'02/Final02/Art/Thread.png').getchannel('A')
        self.assets['figure']=c.texture(matte.size,1,matte.tobytes())
        self.assets['figure'].build_mipmaps()
        from scipy.ndimage import maximum_filter
        around=maximum_filter(np.asarray(matte),size=(29,31))
        self.assets['around']=c.texture(matte.size,1,around.tobytes())
        self.assets['around'].build_mipmaps()
        from slip import registered
        imprint=registered('windD_quiet')
        self.assets['portrait']=c.texture(imprint.size,4,imprint.tobytes())
        self.assets['portrait'].build_mipmaps()
        self.assets.update(isolate=self.obj,reflection=self.ref,beauty=self.full,lightMap=self.depth,flow=self.flow)
        for j,T in enumerate(self.assets.values()):
            T.repeat_x=T.repeat_y=False
            T.use(j)
        self.geo=program(c,'solid.vert','solid.frag')
        self.sun=program(c,'sun.vert','sun.frag')
        self.sea=program(c,'page.vert','sea.frag')
        self.post=program(c,'page.vert','print.frag')
        self.passes=(self.geo,self.sun,self.sea,self.post)
        for prog in self.passes:
            put(prog,**{k:i for i,k in enumerate(self.assets)},wh=self.size)
        self.water=c.vertex_array(self.sea,[])
        self.page=c.vertex_array(self.post,[])
        self.va=[]
        for model in [np.vstack([basin(),causeway(),shell_mount()]),np.vstack([ship(),chamber()]),plume()]:
            data=c.buffer(model)
            self.va.append((c.vertex_array(self.geo,[(data,'3f 3f 2f 1f','P','N','UV','surface')]),
                            c.vertex_array(self.sun,[(data,'3f 20x 1f','P','surface')])))
        rail=c.buffer(threshold())
        self.ribs=(c.vertex_array(self.geo,[(rail,'3f 3f 2f 1f','P','N','UV','surface')]),
                   c.vertex_array(self.sun,[(rail,'3f 20x 1f','P','surface')]))
        self.ctx.enable_only(gl.NOTHING)
    def solids(self,shadow=False):
        self.ctx.enable(gl.DEPTH_TEST)
        if 3907<=self.f<3955:
            put(self.sun if shadow else self.geo,shipPass=False)
            self.ribs[int(shadow)].render(gl.TRIANGLES)
        for i,t in enumerate(self.va):
            if i==2 and self.f<3693:break
            if i==1 and not shadow and 3767<=self.f<3788 and not self.geo['flip'].value:break
            if shadow and i==2:break
            put(self.sun if shadow else self.geo,shipPass=i>0)
            if i==2:
                self.ctx.enable(gl.BLEND)
                self.ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
            t[int(shadow)].render(gl.TRIANGLES)
        self.ctx.disable(gl.BLEND)
        self.ctx.disable(gl.DEPTH_TEST)
    def render(self,f):
        if f<3450:
            from slip import previous
            if getattr(self,'cursor',-1)!=f:
                self.read=previous(f,self.size)
            self.cursor=f+1
            return next(self.read)
        self.f=f
        if f<3638:
            from slip import Dock
            if not hasattr(self,'dock'):self.dock=Dock(self.ctx,self.size)
            self.in_dock=True
            return self.dock.render(f,self.clean)
        if getattr(self,'in_dock',False):
            for j,T in enumerate(self.assets.values()):T.use(j)
            self.in_dock=False
        eye,rot,lens,O,R=camera(f)
        center=rot@(O+R@np.array([0.,1.426,.63])-eye)
        hub=lens[:2]+lens[2]*center[:2]/center[2]
        def project(s):
            q=rot@(O+R@s-eye)
            return lens[:2]+lens[2]*q[:2]/max(.1,q[2])
        put(self.post,lockPos=project(np.array([-1.274,0.,-1.456])),portPos=project(np.array([0.,.715,-.99])))
        shutter=.253 if f<4069. else .109 if f>=4283. else .296
        other,follow,optics,_,_=camera(f+shutter)
        for prog in self.passes:put(prog,nextEye=other,followRot=follow,nextLens=optics,velocity=course(f+shutter)-course(f),eye=eye,rot=rot,lens=lens,origin=O,pose=R,f=float(f),miles=float(course(f)),hub=hub)
        self.lit.use()
        self.lit.clear(depth=1.)
        self.solids(True)
        self.refl.use()
        self.refl.clear(0,0,0,0)
        put(self.geo,flip=True)
        self.solids()
        self.scene.use()
        self.scene.clear(0,0,0)
        self.water.render(gl.TRIANGLES,vertices=3)
        put(self.geo,flip=False)
        self.solids()
        if 3684<=f<3719 or 3767<=f<3788 or 3907<=f<3942:
            self.core.use()
            self.core.clear(0.,0.,0.,0.)
            put(self.geo,flip=3767<=f<3788,shipPass=True)
            self.ctx.enable(gl.DEPTH_TEST)
            self.va[1][0].render(gl.TRIANGLES)
            self.ctx.disable(gl.DEPTH_TEST)
        self.result.use()
        self.page.render(gl.TRIANGLES,vertices=3)
        return self.result.read(components=3,alignment=1)
    def frame(self,f):
        return Image.frombytes('RGB',self.size,self.render(f))
    def movie(self,args):
        target=path(args.name,'.mp4')
        a,b=args.range
        if args.film:
            if (a,b,self.w,self.h)!=(3450,4320,1920,1080) or self.clean or args.delivery or args.frames:
                raise ValueError('Film requires the native 03 frame range and type layer.')
            target=OUT/'Film'/target.name
        if not 3360<=a<b<=4320 or target.exists():raise ValueError((target,a,b))
        rate,sound=wavfile.read(AUDIO,mmap=True)
        if rate!=44100 or len(sound)<1470*b:
            raise ValueError('expected 44.1 kHz original full mix')
        W=args.delivery or self.w
        if W>self.w or W%32:raise ValueError(W)
        vf=f'scale={W}:{W*9//16}:flags=lanczos+accurate_rnd:out_color_matrix=bt709:out_range=tv,format=yuv420p'
        output=OUT/'Work'/(target.stem+'_encode.mp4')
        cmd=[imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-n','-f','rawvideo','-pix_fmt','rgb24',
             '-video_size',f'{self.w}x{self.h}','-framerate','30','-i','pipe:0','-i',str(AUDIO),
             '-map','0:v','-map','1:a','-af',f'atrim=start_sample={a*1470}:end_sample={b*1470},asetpts=N/SR/TB',
             '-vf',vf,'-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv',
             '-c:v','libx264','-preset','fast','-crf','14','-g','30','-threads','6','-c:a','aac','-b:a','320k',
             '-movflags','+faststart',str(output)]
        with subprocess.Popen(cmd,stdin=subprocess.PIPE) as mux:
            try:
                for f in range(a,b):
                    mux.stdin.write(self.render(f))
                    if (f-a)%60==0:print(f,round(time.time()-start,1),flush=True)
            finally:
                mux.stdin.close()
            if mux.wait()!=0:raise RuntimeError('encode failed')
        if target.exists(): raise FileExistsError(target)
        output.rename(target)
        print(target,f'[F{a},F{b})',flush=True)

    def still(self,args):
        ncol=min(len(args.frames),args.cols)
        w,h=args.tile,args.tile*9//16
        font=ImageFont.truetype('fonts/consola.ttf',15)
        res=Image.new('RGB',(w*ncol,(h+22)*((len(args.frames)+ncol-1)//ncol)),(14,23,51))
        draw=ImageDraw.Draw(res)
        for i,f in enumerate(args.frames):
            im=self.frame(f)
            if args.png:im.save(path(args.name+'_F'+str(f),'.png'))
            x,y=i%ncol*w,i//ncol*(h+22)
            res.paste(im.resize((w,h),Image.Resampling.LANCZOS),(x,y))
            draw.text((x+5,y+h+3),'F%d    %.3fs'%(f,f/30.),font=font,fill=(230,233,244))
        target=path(args.name,'.jpg')
        res.save(target,quality=95,subsampling=0)
        print(target,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('name')
    p.add_argument('frames',type=int,nargs='*')
    p.add_argument('--width',type=int,default=960)
    p.add_argument('--tile',type=int,default=448)
    p.add_argument('--cols',type=int,default=3)
    p.add_argument('--png',action='store_true')
    p.add_argument('--range',type=int,nargs=2)
    p.add_argument('--delivery',type=int)
    p.add_argument('--clean',action='store_true')
    p.add_argument('--film',action='store_true',help='Write the approved 03-only render in Film, never overwrite.')
    a=p.parse_args()
    if a.film and (a.name!='TS03_Tidal' or not a.range):p.error('Expected TS03_Tidal --range 3450 4320 --width 1920 --film')
    check()
    start=time.time()
    sea=Sea(a.width,a.width*9//16)
    sea.clean=a.clean
    if a.range:sea.movie(a)
    if a.frames:sea.still(a)
    print('seconds',round(time.time()-start,3))
