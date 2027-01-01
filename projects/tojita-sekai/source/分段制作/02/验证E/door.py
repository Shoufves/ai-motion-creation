"""E proof plates. Full song clock, never overwrites video."""
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
A,OLD=[HERE.with_name(x) for x in ('正式01','验证D')]
sys.path[1:1]=[str(A),str(OLD)]
import blue
blue.SRC=HERE
blue.WORK=blue.REVIEW/'E_Work'
from blue import *
import lookout,studio,moderngl as gl
import lettering,sole
from functools import lru_cache
from press import cloud,source,block

def opening():
    from breeze import Breeze
    blue.SRC=OLD
    try:cam=first()
    finally:blue.SRC=HERE
    cam.art=Breeze()
    return cam

def actor():
    a=np.asarray(Image.open(REVIEW/'E_Film.png').convert('RGB'),np.float32)
    assert a.shape[:2]==(809,1942)
    r,g,b=a.transpose(2,0,1)
    spill=g-(r*.39+b*.61)
    alpha=np.clip(1-(spill-5)/217.,0,1)
    # Chroma-aware soft matte, including the very light strands.
    alpha[spill>213]=0
    rgb=a/np.maximum(.04,alpha[:,:,None])
    rgb[:,:,1]=np.minimum(rgb[:,:,1],rgb[:,:,0]*.49+rgb[:,:,2]*.51+1.5)
    rgb[:,:,0]*=.974
    out=Image.fromarray(np.uint8(np.clip(np.dstack((rgb,alpha*255))+.5,0,255)))
    return out

def words(f):
    if f<1493:return lettering.paint(f)
    if f>=1557:return lettering.typography.empty
    im=Image.new('RGBA',(1600,900))
    for txt,x,y,h,step,start in [('歩',68,57,171,0,1493),('き',237,139,64,0,1500),
                                 ('出',310,79,128,0,1505),('して',439,137,54,59,1514)]:
        if f<start:continue
        for j,k in enumerate(txt):
            m=block(k,h,h,'Bold' if h<90 else 'Regular')
            op=np.clip((f-start+1)/4.,0,1)*np.clip((1557-f-(1514-start)*.35)/6.,0,1)
            if op<1:m=m.point(lambda l:round(l*op))
            im.paste((14,32,93),(x+step*j,y+round((1-op)*14)),m)
    return im.tobytes()

def read(root,file):
    return (root/(file+'.glsl')).read_text(encoding='utf8')

def fragment(scale):
    main=read(A,'margin').split('vec3 figureAt(')[0]
    main+='\nuniform sampler2D hinge,bowl,flight,plume,city,organ;\n'
    main+=read(OLD,'slip')+'\n'
    main+=read(OLD,'runoff').split('vec3 airD')[0]+'\n'
    main+=read(HERE,'perform')+'\n'
    if scale:
        main+=read(HERE,'range')
    else:
        plaza=read(OLD,'plaza')
        # Omit the old lower walk, leaving the single notched edge and the gulf.
        area=plaza.split(' // Broad walk')[0]+' vec2 side=apron'+plaza.split(' vec2 side=apron')[1].split(' // Shear')[0]
        area=area.replace('return crop(eyeArt,t/1254.);','vec4 col=crop(eyeArt,t/1254.); col.rgb=mix(col.rgb,vec3(.861,.873,.949)*col.a,.64*cut(1030.,1091.,t.y)); return col;')
        area+=read(HERE,'projection')+' float phase='+plaza.split(' float phase=')[1]
        main+='vec3 enamel'+read(OLD,'runoff').split('vec3 enamel')[1].split('vec3 apertureD')[0]
        main+=read(HERE,'seam')+area+read(HERE,'landing')+read(HERE,'door')
    main+="""
void main(){
 vec2 p=uv*plate;
 vec3 c=scene(p);
 float g=.026*dust(floor(p)+mod(floor(f/3.),31.));
 ink=texture(typeMap,uv);
 clean=vec4(c+g,1.);
 color=vec4(mix(c,ink.rgb,ink.a)+g,1.);
}
"""
    return main

class Camera(studio.Camera):
    def __init__(self,w,start):
        scale=start>=2040
        self.prev=opening() if start<1144 else None
        self.inFirst=False
        self.ctx=ct=self.prev.ctx if self.prev else gl.create_standalone_context(require=330)
        self.wh=(w,w*9//16)
        self.sample=2 if scale else 1
        main=fragment(scale)
        self.p=p=ct.program(vertex_shader=lookout.sunlight.VERT,fragment_shader=main)
        self.vao=ct.vertex_array(p,[])
        self.slots=[]
        def add(k,im,levels=True):
            if k not in p:return
            if k!='terrace':im=im.convert('RGBa' if 'A' in im.mode else 'RGB')
            tex=ct.texture(im.size,len(im.getbands()),im.tobytes())
            tex.repeat_x=tex.repeat_y=False
            if levels:
                tex.build_mipmaps()
                tex.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
            p[k].value=len(self.slots)
            self.slots.append(tex)
            return tex
        for k,im in dict(mural=cloud(),cliff=Image.open(ART/'breach.png'),actor=actor(),
               eyeArt=sole.stock('windD_high'),flight=sole.stock('windD_beyond').convert('RGB'),
               plume=sole.stock('windD_spindrift').convert('L').crop((201,379,1486,544)),
               hinge=sole.stock('backplate'),bowl=sole.stock('whitebowl'),
               city=Image.open(REVIEW/'E_Basin.png'),organ=Image.open(REVIEW/'E_Organ.png')).items():add(k,im)
        self.caption=add('typeMap',Image.new('RGBA',(1600,900)),False)
        self.fb=ct.framebuffer([ct.texture(tuple(self.sample*x for x in self.wh),4) for i in range(3)])
        self.scale=scale

    def render(self,f):
        if f<1144:return super().draw(f)[:2]
        self.inFirst=False
        self.p['f'].value=float(f)
        if not self.scale:self.caption.write(words(f))
        for i,t in enumerate(self.slots):t.use(i)
        self.fb.use()
        self.vao.render(vertices=3)
        if self.scale:
            data=self.fb.read(attachment=1,components=4,alignment=1)
            rgba=np.frombuffer(data,'u1').reshape(self.wh[1]*2,self.wh[0]*2,4)
            reduced=cv.resize(rgba,self.wh,interpolation=cv.INTER_AREA).tobytes()
            return reduced,reduced
        return tuple(self.fb.read(attachment=i,components=4,alignment=1) for i in range(2))

def run(args):
    WORK.mkdir(exist_ok=True,parents=True)
    if args[0]=='audit':
        import review
        return review.test(*args[1:])
    mode,tag,w,*frames=args
    assert tag.isidentifier()
    frames=list(map(int,frames))
    assert (min(frames)>=930 and max(frames)<=1680) or (min(frames)>=2040 and max(frames)<=2280)
    c=Camera(int(w),min(frames))
    if mode=='board':
        grid=[]
        for f in frames:
            for i,data in enumerate(c.render(f)):
                im=Image.frombytes('RGBA',c.wh,data).convert('RGB')
                k=tag+('_clean' if i else '')
                im.save(REVIEW/f'{k}_F{f}.png',compress_level=2)
                if i==0:
                    t=im.resize((470,264),Image.Resampling.LANCZOS)
                    ImageDraw.Draw(t).text((6,242),str(f),fill='white',stroke_width=2,stroke_fill='#132a54')
                    grid.append(t)
        board=Image.new('RGB',(1410,264*((len(grid)+2)//3)),'#cfd9ec')
        for i,im in enumerate(grid):board.paste(im,(470*(i%3),264*(i//3)))
        board.save(REVIEW/(tag+'.jpg'),quality=96,subsampling=0)
        return
    lo,hi=frames
    sides={'both':[(0,''),(1,'_clean')],'clean':[(1,'_clean')],'test':[(0,'')]}[mode]
    with ExitStack() as stack:
        pipes=[studio.pipe(stack,REVIEW/(tag+s+'.mp4'),c.wh,lo,hi,13) for j,s in sides]
        t=time.monotonic()
        for f in range(lo,hi):
            images=c.render(f)
            for h,(j,_) in zip(pipes,sides):h.stdin.write(images[j])
            if (f-lo)%120==0:print(f,time.monotonic()-t,flush=True)
        for h in pipes:h.stdin.close()
        for h in pipes:assert h.wait()==0
    print('Ready',tag,hi-lo)
if __name__=='__main__':run(sys.argv[1:])
