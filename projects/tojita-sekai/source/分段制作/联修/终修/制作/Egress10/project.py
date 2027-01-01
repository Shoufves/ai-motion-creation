from base import *
from score import Choir
from line import revise
import moderngl as gl
import av
from imageio_ffmpeg import get_ffmpeg_exe
import subprocess, argparse, time
VERT="""#version 330
void main(){
    vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);
    gl_Position=vec4(p*2.0-1.0,0.,1.);
}"""
def temper(rgb,f):
    # Limit clusters of light, not fine bright strokes. Paper is neutral before the choir is struck.
    a=rgb[:,:,0]
    light=cv2.resize(a,(48,27),interpolation=cv2.INTER_AREA).astype('f')/255
    light=cv2.GaussianBlur(light,(9,7),1.92)
    pressure=np.clip((light-.19)/.38,0,1)
    limit=.36 if 11252<=f<11305 else (.24 if f>11431 else .18)
    pressure*=np.clip((.65-np.arange(27)/27.)/.13,0,1)[:,None]
    gain=cv2.resize(np.uint8(255*(1-limit*pressure)),a.shape[::-1],interpolation=cv2.INTER_LINEAR)
    rgb[:]=cv2.multiply(rgb,cv2.merge([gain,gain,gain]),scale=1/255)

class Stage:
    def __init__(self,w):
        self.w=w
        self.h=w*9//16
        revise()
        self.ch=Choir(w)
        self.ctx=gl.create_standalone_context(require=330)
        self.fbo=self.ctx.simple_framebuffer((w,self.h),components=3)
        self.fbo.use()
        self.images={}
        self.progs={}
        self.pitch=self.build('plasma.glsl',{'edge09':'Source/Relief','name09':'Source/Print','gate09':'Source/Into','solar':'Art/Plasma','scar':'Art/Crust','stellar':'Art/Parallax','bn':'Art/Mezzotint'})
    def build(self,name,maps,include=''):
        src=(S/'prelude.glsl').read_text('utf8')+include+(S/name).read_text('utf8')
        p=self.ctx.program(vertex_shader=VERT,fragment_shader=src)
        items=[]
        for symbol,key in maps.items():
            if symbol not in p:continue
            if key not in self.images:
                if key=='choir':
                    img=np.zeros((self.h,self.w),'B')
                    h=self.h-self.ch.dh-round(.021*self.w)
                    img[h:h+self.ch.dh]=self.ch.mask(11654)
                else:
                    img=cv2.imread(str(C/(key+'.png')),-1)
                    if img is None:raise FileNotFoundError(key)
                    if img.ndim==3:img=cv2.cvtColor(img,cv2.COLOR_BGRA2RGBA if img.shape[2]==4 else cv2.COLOR_BGR2RGB)
                tx=self.ctx.texture(img.shape[1::-1],img.shape[2] if img.ndim==3 else 1,img.tobytes())
                tx.build_mipmaps()
                tx.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
                tx.repeat_x=tx.repeat_y=symbol in ('bn','scar','stellar','etch')
                self.images[key]=tx
            p[symbol]=len(items)
            items.append(self.images[key])
        return p,self.ctx.vertex_array(p,[]),items
    def picture(self,f):
        key='pitch' if f<11655 else ('egress' if f<11936 else 'dawn')
        if key=='pitch':p,vao,items=self.pitch
        else:
            if key not in self.progs:
                from finale import scene
                self.progs[key]=scene(self,key)
            p,vao,items=self.progs[key]
        for i,tx in enumerate(items):tx.use(i)
        if 'W' in p:p['W']=float(self.w)
        p['f']=float(f)
        if 'voice' in p:
            t,x,d=max((q for q in self.ch.onsets if q[0]<=f),default=(-200,0.,1.))
            p['voice']=float(f-t),x,d
        vao.render(gl.TRIANGLES,vertices=3)
        im=np.frombuffer(self.fbo.read(components=3,alignment=1),np.uint8).reshape(self.h,self.w,3).copy()
        if f<11655:
            if 11093<=f<11646:temper(im,f)
            return self.ch.impress(im,f)
        return im
def previous(a,b,w):
    with av.open(str(FULL)) as clip:
        stream=clip.streams.video[0]
        stream.thread_count=4
        clip.seek(int((a/30)/stream.time_base),stream=stream)
        for frame in clip.decode(stream):
            f=round(frame.time*30)
            if f<a:continue
            if f>=b:break
            yield frame.reformat(width=w,height=w*9//16,format='rgb24',src_colorspace='ITU709').to_ndarray()
def sequence(a,b,w):
    if a<11071:yield from previous(a,min(11071,b),w)
    stage=Stage(w)
    for f in range(max(a,11071),b):
        yield stage.picture(f)
def output(a,b,w,name,frames,film=False,black_from=None):
    file=O/('Film' if film else 'Review')/(name+'.mp4')
    temp=C/'Tmp'/(name+'.mp4')
    if file.exists():raise FileExistsError(file)
    args=[get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-y','-f','rawvideo','-s',f'{w}x{w*9//16}','-pix_fmt','rgb24','-r','30','-i','-','-i',str(WAV),'-map','0:v','-map','1:a',
        '-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_inp,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',
        '-c:v','libx264','-preset','veryfast','-crf','14' if w==1920 else '15','-profile:v','high','-level:v','4.1','-threads','6','-maxrate','36M','-bufsize','12M','-force_key_frames',f'{max(0,11071-a)/30:.9f}','-x264-params','keyint=60:min-keyint=10:open-gop=0','-video_track_timescale','90000',
        '-af',f'atrim=start_sample={a*1470}:end_sample={b*1470},asetpts=PTS-STARTPTS','-ar','44100','-ac','2','-c:a','aac','-b:a','320k','-movflags','+faststart',str(temp)]
    if black_from is not None:
        assert a < black_from < b
        i=args.index('-force_key_frames')+1
        args[i]+=f',{(black_from-a)/30:.9f}'
    n=0
    with subprocess.Popen(args,stdin=subprocess.PIPE) as p:
        try:
            for frame in frames:
                assert frame.shape==(w*9//16,w,3)
                p.stdin.write(frame.tobytes())
                n+=1
        finally:p.stdin.close()
        assert p.wait()==0
    assert n==b-a,(n,b-a)
    import shutil
    shutil.move(str(temp),str(file))
    print(file,a,b,n)
def plate(w,frames,n=3,label='Plate'):
    s=Stage(w)
    ims=[]
    for f in frames:
        im=s.picture(f)
        save(C/'Proof'/f'{label}_{f}.png',im)
        for c,m in [(0,3),(255,1)]:cv2.putText(im,str(f),(4,20),0,.54,(c,c,c),m,16)
        ims.append(im)
    while len(ims)%n:ims.append(ims[0]*0)
    save(C/'Proof'/(label+'.jpg'),np.vstack([np.hstack(ims[i:i+n]) for i in range(0,len(ims),n)]))
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('name')
    ap.add_argument('--range',type=int,nargs=2,default=(11046,11234))
    ap.add_argument('-w',type=int,default=1280)
    ap.add_argument('--board',nargs='+',type=int)
    ap.add_argument('--film',action='store_true')
    ar=ap.parse_args()
    if ar.board:plate(ar.w,ar.board,label=ar.name)
    else:output(*ar.range,ar.w,ar.name,sequence(*ar.range,ar.w),ar.film)
