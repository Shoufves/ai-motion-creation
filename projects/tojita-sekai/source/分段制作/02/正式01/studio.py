from blue import *
import steps
import moderngl as gl
from PIL import ImageOps
from functools import lru_cache
from contextlib import ExitStack
from math import sin,cos,pi
import typography

def keyshoe():
    x=np.array(Image.open(ART/'shoe.png').convert('RGB')).astype('f4')
    bg=np.median(x[:100,:110],axis=(0,1))
    a=1.-np.clip((x[:,:,1]-.54*x[:,:,0]-.46*x[:,:,2]-6.)/max(1.,bg[1]-.54*bg[0]-.46*bg[2]-8),0.,1.)
    x=np.clip((x-bg*(1.-a[:,:,None]))/np.maximum(.02,a[:,:,None]),0,255)
    x[:,:,1]=np.minimum(x[:,:,1],.5*(x[:,:,0]+x[:,:,2])+2.)
    return Image.fromarray(np.uint8(np.dstack([x,255*a])))

def assets():
    from press import source,cloud,load
    import sunlight
    valley=source('Valley')
    valley.putalpha(sunlight.valley_mask())
    # Include the cloud pigment, not a crop of the encoded end frame.
    return dict(mural=cloud(),gorge=Image.open(ART/'krea2_turbo_20771.png'),
        turnPic=Image.open(ART/'turn.png'),crater=Image.open(ART/'caldera.png'),water=Image.open(ART/'sea.png'),
        cliff=Image.open(ART/'breach.png'),shoe=keyshoe(),eyeArt=sunlight.face_paper(),
        terrace=valley,far=source('pillars'),snow=source('basin'),
        flower=load('bloom'),chamber=source('arcade'),stem=sunlight.stem())

class Camera:
    def __init__(self,w,early):
        import lookout
        self.prev=first() if early else None
        self.ctx=ctx=self.prev.ctx if early else gl.create_standalone_context(require=330)
        self.walk=steps.Walk()
        self.wh=(w,w*9//16)
        src='\n'.join((SRC/(name+'.glsl')).read_text(encoding='utf8') for name in ['margin','slip','dawn','roads','passage','return','out'])
        self.p=p=ctx.program(vertex_shader=lookout.sunlight.VERT,fragment_shader=src)
        self.vao=ctx.vertex_array(p,[])
        self.slots=[]
        def tex(k,sz,n,data=None,mips=False):
            if k not in p:return
            obj=ctx.texture(sz,n,data)
            obj.repeat_x=obj.repeat_y=False
            if mips:obj.build_mipmaps()
            obj.filter=(gl.LINEAR_MIPMAP_LINEAR if mips else gl.LINEAR,gl.LINEAR)
            p[k].value=len(self.slots);self.slots.append(obj)
            return obj
        for name,im in assets().items():
            if name!='terrace':im=im.convert('RGBa' if im.mode=='RGBA' else 'RGB')
            tex(name,im.size,len(im.getbands()),im.tobytes(),True)
        self.actor=tex('actor',(800,800),4)
        self.caption=tex('typeMap',(1600,900),4)
        self.fb=ctx.framebuffer([ctx.texture(self.wh,4) for k in range(3)])
        self.inFirst=False
    def draw(self,f,variant='both'):
        assert 930<=f<3450
        if f<1144:
            a=self.prev
            if not self.inFirst:
                for i,t in enumerate(a.textures):t.use(i)
                self.inFirst=True
            def previous(on):
                a.p['subtitles'].value=on
                a.ink=__import__('caption').typeset if on else None
                ar=a.draw(f)
                if self.wh[0]==1920:return ar
                return cv.resize(np.frombuffer(ar,np.uint8).reshape(1080,1920,4),self.wh,interpolation=cv.INTER_AREA).tobytes()
            dirty=previous(True)
            if variant=='type':return dirty,None,None
            clean=previous(False) if f<1056 else dirty
            return dirty,clean,typography.old(f,self.wh)
        self.inFirst=False
        p=self.p
        p['f'].value=float(f)
        if self.actor and ((1493<=f<2158) or (2739<=f<3432)):
            pic,params=self.walk.render(f)
            self.actor.write(pic)
            self.actor.build_mipmaps()
            self.actor.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
            for k,t in [('travel',params[0]),('cycle',params[1]),('steps',params[2:])]:
                if k in p:p[k].value=t
        self.caption.write(typography.compose(f))
        for i,t in enumerate(self.slots):t.use(i)
        self.fb.use();self.vao.render(vertices=3)
        def fetch(i):return self.fb.read(attachment=i,components=4,alignment=1)
        return fetch(0),fetch(1) if variant!='type' else None,fetch(2) if variant=='layers' else None

def pipe(stack,file,wh,a,b,quality=15):
    if file.exists():raise FileExistsError(file)
    source=WAV if (a,b)==(1020,3450) else MIX
    args=[ff.get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-n','-f','rawvideo','-pix_fmt','rgba',
        '-s','%dx%d'%wh,'-r','30','-i','pipe:0','-ss',str(a/30 if source==MIX else 0),'-t',str((b-a)/30),'-i',str(source),
        '-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','veryfast',
        '-threads','5','-crf',str(quality),'-c:a','aac','-b:a','320k','-colorspace','bt709','-color_primaries','bt709',
        '-color_trc','bt709','-movflags','+faststart',str(file)]
    return stack.enter_context(subprocess.Popen(args,stdin=subprocess.PIPE))

def run(args):
    if args[0] in ['proof','collect','book','audit']:
        import check
        return check.run(args)
    mode,tag,width,*frames=args
    assert tag.isidentifier()
    w=int(width)
    frames=list(map(int,frames))
    c=Camera(w,min(frames)<1144)
    if mode=='board':
        grid=[]
        for i in frames:
            x,y,z=c.draw(i)
            for k,ar in [('',x),('_clean',y)]:
                im=Image.frombytes('RGBA',c.wh,ar).convert('RGB')
                im.save(REVIEW/f'{tag}{k}_F{i}.png',compress_level=1)
                if not k:grid.append(im.resize((448,252),Image.Resampling.LANCZOS))
        cols=min(3,len(grid));board=Image.new('RGB',(cols*448,252*((len(grid)+cols-1)//cols)))
        for j,im in enumerate(grid):board.paste(im,(448*(j%cols),252*(j//cols)))
        board.save(REVIEW/(tag+'.jpg'),quality=94)
        return
    assert mode in ('test','both','film')
    a,b=frames
    final=mode=='film'
    if final:assert (w,a,b)==(1920,1020,3450)
    outdir=FILM if final else REVIEW
    start=time.monotonic()
    with ExitStack() as stack:
        pipes=[pipe(stack,outdir/(tag+n+'.mp4'),c.wh,a,b,13 if final else 15) for n in ([''] if mode=='test' else ['','_clean'])]
        if final:
            inkdir=D/'Ink'/tag
            inkdir.mkdir(parents=True,exist_ok=False)
        for i in range(a,b):
            result=c.draw(i,'layers' if final else ('type' if mode=='test' else 'both'))
            for handle,img in zip(pipes,result):handle.stdin.write(img)
            if final:
                buf=np.frombuffer(result[2],np.uint8).reshape(c.wh[1],w,4)
                assert cv.imwrite(str(inkdir/f'{i:04d}.png'),cv.cvtColor(buf,cv.COLOR_RGBA2BGRA),[16,2])
            if (i-a)%120==0:print(i,'seconds',round(time.monotonic()-start,1),flush=True)
        for h in pipes:h.stdin.close()
        for h in pipes:assert h.wait()==0
    print(tag,b-a,'frames',flush=True)
