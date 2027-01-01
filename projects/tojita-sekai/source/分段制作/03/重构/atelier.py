"""Perspective stage. Coordinates in half-heights, origin at centre, y up."""
from inks import *
import moderngl as gl
from functools import lru_cache
import argparse,subprocess,os
import imageio_ffmpeg

HERE=Path(__file__).resolve().parent
W=16/9
pi=math.pi
rad=math.radians
sin,cos=math.sin,math.cos
def cut(f,a,b):return min(1.,max(0.,(f-a)/(b-a)))
def soft(f,a,b):
    x=cut(f,a,b)
    return x*x*(3-2*x)
def out(f,a,b,n=4):
    return 1-(1-cut(f,a,b))**n
def roll(f,a,b,n=4):
    return cut(f,a,b)**n
def T(x=0,y=0,z=0):
    m=np.eye(4);m[:3,3]=(x,y,z)
    return m
def S(x=1,y=None,z=None):
    return np.diag([x,x if y==None else y,x if z==None else z,1.])
def Z(a=0):
    c,s=cos(rad(a)),sin(rad(a));return np.array(((c,-s,0,0),(s,c,0,0),(0,0,1,0),(0,0,0,1)))
def X(a=0):
    c,s=cos(rad(a)),sin(rad(a));return np.array(((1,0,0,0),(0,c,-s,0),(0,s,c,0),(0,0,0,1)))
def Y(a=0):
    c,s=cos(rad(a)),sin(rad(a));return np.array(((c,0,s,0),(0,1,0,0),(-s,0,c,0),(0,0,0,1)))
def screen(x,y,z=0):
    d=1.-z*.25
    return T(x*d,y*d,z)@S(d)
def ink(s):return tuple((rgb(s)/255.).tolist())
pal={
    'jade':'06152b 007882 66ebc6 fff4c0',
    'sea':'07102f 054ab6 12dce4 fffdeb',
    'salt':'051942 457dc0 a2eee8 fff8df',
    'bay':'091136 1641a2 85c9f7 fffcde',
    'ultra':'070925 1624af 5574ff d8fff7',
    'rose':'200e35 e11850 ff7484 ffe2ac',
    'sun':'300821 f74b32 ffba14 fff7ac',
    'lemon':'241328 ef7416 ffe73d fffbc1',
    'lilac':'1a0e3c 5c23ad b390f5 ffd8ec',
    'noir':'060c22 0b193e 1a43a4 6eaadb',
    'light':'8ed6ee e8f8ef fff9e4 fffcf7',
    'warm':'a2445d ffb48d ffe7b8 fff5dc',
    'white':'05102a 495473 efebd8 fffff5',
    'flame':'300b23 cf005e ff4510 fff040',
    'ink':'040d2b 092085 27c9e7 fbf8da',
    'peach':'601634 fe6c61 ffbda1 fff2ce',
    'jade2':'072549 008589 cbe945 fff7cb',
    'dusk':'131047 331683 e14883 ffbc50',
    'negative':'fff7da ffcf5a 082888 060a1e',
    'chine':'ffefd2 e8876a c5093f 260727',
    'chalk':'fffadd 56eae3 0758cb 05183b',
    'soot':'fff4ce 48547d 0b1127 040919',
    'deep':'080e2b 091441 112473 074ecc',
    'cel':'060917 101831 233064 646e8f'
}
@lru_cache(None)
def colors(p):
    s=pal.get(p,p).split()
    return tuple(ink(c) for c in s) if len(s)==4 else (ink(s[0]),)*4

class Stage:
    def plate_source(self,name):
        return (HERE/name).read_text(encoding='utf8')

    def __init__(self,w):
        self.dims=(w,w*9//16)
        c=self.c=gl.create_standalone_context(require=330)
        self.fbo=c.framebuffer([c.renderbuffer(self.dims,components=4,samples=4)],c.depth_renderbuffer(self.dims,samples=4))
        self.out=c.simple_framebuffer(self.dims,components=4)
        self.proof=c.texture(self.dims,4)
        self.capture=c.framebuffer([self.proof])
        self.proof.repeat_x=False
        self.proof.repeat_y=False
        self.prog=c.program(vertex_shader=(HERE/'plate.vert').read_text(),fragment_shader=self.plate_source('plate.frag'))
        self.V={}
        self.texture={}
        self.asp={}
        self.cache={}
        self.prog['ink']=0;self.prog['second']=1
        self.prog['aspect']=W
        self.fbo.use()
        self.prog['dims']=self.dims
        self.c.depth_func='<='
        self.sheet()
    def sheet(self,spatial=False):
        if spatial:self.c.enable(gl.DEPTH_TEST)
        else:self.c.disable(gl.DEPTH_TEST)
    def start(self,bg):
        self.fbo.use()
        self.sheet()
        self.fbo.clear(*ink(bg),1,depth=1)
    def finish(self):
        self.c.copy_framebuffer(self.out,self.fbo)
        return np.frombuffer(self.out.read(components=3,alignment=1),np.uint8).reshape(self.dims[::-1]+(3,))[::-1].copy()
    def pull(self):
        self.c.copy_framebuffer(self.capture,self.fbo)
        self.fbo.use()
    def mesh(self,nx,ny):
        if (nx,ny) not in self.V:
            x,y=np.meshgrid(np.linspace(0,1,nx+1),np.linspace(0,1,ny+1))
            i=np.arange(x.size,dtype='i').reshape(x.shape)[:-1,:-1].flatten()
            j=np.stack([i,i+1,i+nx+1,i+1,i+nx+2,i+nx+1],axis=1).astype('i')
            buf=self.c.buffer(np.stack([x,y],axis=-1).astype('f'))
            self.V[nx,ny]=self.c.vertex_array(self.prog,[(buf,'2f','st')],self.c.buffer(j))
        return self.V[nx,ny]
    def tex(self,name):
        if name=='proof':return self.proof
        if name not in self.texture:
            if name=='flat': im=np.full((2,2,4),255,np.uint8)
            else:im=read(ART/(name+'.png'))
            h,w=im.shape[:2]
            self.asp[name]=w/h
            t=self.c.texture((w,h),4,im.tobytes())
            t.repeat_x=False;t.repeat_y=False
            t.build_mipmaps()
            t.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
            t.anisotropy=6
            self.texture[name]=t
        return self.texture[name]
    def draw(self,name,t,palette,kind=0,a=(),b=(),mode=0,prop=(),fx=(0,1),second='flat'):
        if name=='Drift':
            kind=11
        self.tex(name).use(0);self.tex(second).use(1)
        g=self.prog
        g['frame']=self.frame
        for k,col in zip(('dark','mid','pale','glint'),colors(palette)):
            g[k].value=col
        g['kind']=kind;g['mode']=mode
        g['m'].write(np.ascontiguousarray(t.T,dtype='f'))
        for k,v in [('a',a),('b',b),('prop',prop),('fx',fx)]:
            g[k].value=(*v,0,0,0,0)[:4]
        self.mesh(*[(1,1),(48,40),(3,26),(96,6),(23,32),(80,12),(138,12),(151,12),(126,7),(16,18),(9,34),(48,52),(63,86),(56,111),(201,8)][kind]).render()
    def flat(self,name,x,y,width,palette,angle=0,offset=(.5,.5),height=None,**kw):
        self.tex(name)
        h=width/self.asp[name] if height is None else height
        self.draw(name,T(x,y)@Z(angle)@S(width*.5,h*.5,1.)@T(1-2*offset[0],2*offset[1]-1),palette,**kw)
    def bg(self,name,palette,angle=0,x=0,y=0,size=1.,**kw):
        self.tex(name)
        asp=self.asp[name]; s,c=abs(sin(rad(angle))),abs(cos(rad(angle)))
        w=2*max((W+abs(x))*c+(1+abs(y))*s,((W+abs(x))*s+(1+abs(y))*c)*asp)
        self.flat(name,x,y,w*size,palette,angle,**kw)
    def disc(self,x,y,r,palette,**kw):
        self.flat('flat',x,y,r*2,palette,mode=7,**kw)
    def blade(self,name,x,y,rx,ry,angle,palette,**kw):
        self.flat(name,x,y,2*rx,palette,angle=angle,height=2*ry,mode=6,**kw)

def run(story,review=False,stage_type=Stage):
    p=argparse.ArgumentParser()
    p.add_argument('out')
    p.add_argument('-w',type=int,default=960)
    p.add_argument('-g',type=int,default=3)
    p.add_argument('-f',type=int,nargs='+')
    p.add_argument('-m',type=int,nargs=2)
    p.add_argument('-k',type=int,default=0)
    args=p.parse_args()
    s=stage_type(args.w)
    if args.f:
        l=[]
        for f in args.f:
            s.frame=f;story(s,f); a=s.finish()
            if len(args.f)==1 or args.k:put(LOOK/(args.out+'_F%d.png'%f),a)
            b=cv.resize(a,(448,252),interpolation=cv.INTER_AREA)
            cv.putText(b,str(f),(8,239),0,.49,(0,0,0),3,cv.LINE_AA)
            cv.putText(b,str(f),(8,239),0,.49,(255,255,245),1,cv.LINE_AA)
            l.append(b)
        if len(l)>1:
            while len(l)%args.g:l.append(0*l[0])
            put(LOOK/(args.out+'.jpg'),np.vstack([np.hstack(l[i:i+args.g]) for i in range(0,len(l),args.g)]))
    if args.m:
        start,end=args.m
        target=LOOK/(args.out+'.mp4')
        if target.exists():raise FileExistsError(target)
        mix=BASE/'PV/edit/Tojita_Sekai.wav'
        cmd=[imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-nostdin','-f','rawvideo','-pix_fmt','rgb24','-s','%dx%d'%s.dims,'-framerate','30','-i','pipe:0','-i',str(mix),'-filter:a','atrim=start_sample=%d:end_sample=%d,asetpts=PTS-STARTPTS'%(1470*start,1470*end),'-c:v','libx264','-preset','fast','-crf','13','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k','-movflags','+faststart','-n',str(target)]
        if review:
            cmd[cmd.index('-preset')+1]='medium'
            cmd[cmd.index('-crf')+1]='11'
            if start<3450<end:
                cmd[-1:-1]=['-g','120','-force_key_frames',f'expr:eq(n,{3450-start})',
                            '-forced-idr','1','-x264-params','open-gop=0']
        with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
            for f in range(start,end):
                s.frame=f;story(s,f)
                proc.stdin.write(s.finish().tobytes())
                if not (f-start)%40:print(f,flush=True)
            proc.stdin.close()
            if proc.wait():raise RuntimeError(proc.returncode)
        print(target)
