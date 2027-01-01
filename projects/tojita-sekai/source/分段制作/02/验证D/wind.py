"""Joint D. A new hinge, wind study and the first step only."""
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
A=HERE.with_name('正式01')
sys.path.insert(1,str(A))
import blue
blue.SRC=HERE
blue.WORK=blue.D/'Work/JointD'
from blue import *
import lookout,studio,moderngl as gl
import lettering
from functools import lru_cache

@lru_cache(None)
def stock():
    from press import source,cloud
    import sunlight
    valley=source('Valley')
    valley.putalpha(sunlight.valley_mask())
    import sole
    a=dict(mural=cloud(),terrace=valley,cliff=Image.open(ART/'breach.png'),
           turnPic=sole.custom('A'), eyeArt=sole.stock('windD_high'),
           flight=sole.stock('windD_beyond').convert('RGB'),
           plume=sole.stock('windD_spindrift').convert('L').crop((201,379,1486,544)),
           hinge=sole.stock('backplate'),bowl=sole.stock('whitebowl'),
           crater=source('pillars'))
    return a

class DShot(studio.Camera):
    def __init__(self,w,start):
        self.prev=first() if start<1144 else None
        self.inFirst=False
        self.ctx=ct=self.prev.ctx if self.prev else gl.create_standalone_context(require=330)
        self.wh=(w,w*9//16)
        assert 930<=start<1590
        main=(A/'margin.glsl').read_text(encoding='utf8').split('vec3 figureAt(')[0]
        main+='\nuniform sampler2D hinge,bowl,flight,plume;\nuniform vec4 seat,feet;\n'
        key=['slip','runoff','plaza','look','quay']
        main+='\n'.join((HERE/(k+'.glsl')).read_text(encoding='utf8') for k in key)
        main+="""
void main(){
 vec2 p=uv*plate;
 vec3 c=scene(p);
 float g=.029*dust(floor(p)+mod(floor(f/3.),31.));
 ink=texture(typeMap,uv);
 clean=vec4(c+g,1.);
 color=vec4(mix(c,ink.rgb,ink.a)+g,1.);
}
"""
        self.p=p=ct.program(vertex_shader=lookout.sunlight.VERT,fragment_shader=main)
        self.vao=ct.vertex_array(p,[])
        self.slots=[]
        def add(k,im,levels):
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
        for k,im in stock().items():add(k,im,True)
        self.actor=add('actor',Image.new('RGBA',(1024,1024)),True)
        self.caption=add('typeMap',Image.new('RGBA',(1600,900)),False)
        self.fb=ct.framebuffer([ct.texture(self.wh,4) for i in range(3)])
    def render(self,f):
        if f<1144:return super().draw(f)[:2]
        self.inFirst=False
        self.p['f'].value=f
        if self.actor and f>=1493:
            import weight
            pixel,base,contacts=weight.perform(f)
            if "optics" in self.p:
                self.p["optics"].value=weight.optics(f)
                lifts=[]
                for j in range(2):
                    sx,sy,angle=weight.shoe(f,j)
                    lifts.append(max(0.,weight.support(sx+weight.TOE/700.)-sy))
                self.p["rolls"].value=[weight.shoe(f,j)[2] for j in range(2)]
                self.p["lifted"].value=lifts
            self.actor.write(pixel)
            self.actor.build_mipmaps()
            for k,v in [('feet',contacts),('seat',base)]:
                if k in self.p:self.p[k].value=v
        self.caption.write(lettering.paint(f))
        for i,t in enumerate(self.slots):t.use(i)
        self.fb.use()
        self.vao.render(vertices=3)
        return tuple(self.fb.read(attachment=i,components=4,alignment=1) for i in range(2))

def go(args):
    init()
    WORK.mkdir(exist_ok=True,parents=True)
    if args[0]=='audit':
        import measure
        return measure.run(args[1:])
    mode,tag,w,*frames=args
    assert tag.isidentifier()
    frames=[int(k) for k in frames]
    camera=DShot(int(w),min(frames))
    if mode=='board':
        assert all(930<=k<1590 for k in frames)
        frames_out=[]
        for f in frames:
            for side,data in zip(['','_clean'],camera.render(f)):
                im=Image.frombytes('RGBA',camera.wh,data).convert('RGB')
                out=REVIEW/f'{tag}{side}_F{f}.png'
                im.save(out,compress_level=2)
                if not side:
                    tile=im.resize((448,252),Image.Resampling.LANCZOS)
                    ImageDraw.Draw(tile).text((4,234),str(f),fill='white',stroke_width=1,stroke_fill='#142349')
                    frames_out.append(tile)
        board=Image.new('RGB',(1344,252*((len(frames)+2)//3)),'#d9deee')
        for i,im in enumerate(frames_out):board.paste(im,(448*(i%3),252*(i//3)))
        board.save(REVIEW/(tag+'.jpg'),quality=95,subsampling=0)
        return
    lo,hi=frames
    assert 930<=lo<hi<=1590
    assert mode in ['both','clean']
    sides=['','_clean'] if mode=='both' else ['_clean']
    with ExitStack() as stack:
        pipes=[studio.pipe(stack,REVIEW/(tag+s+'.mp4'),camera.wh,lo,hi,13) for s in sides]
        start=time.monotonic()
        for f in range(lo,hi):
            x,y=camera.render(f)
            for h,side in zip(pipes,sides):h.stdin.write(y if side else x)
            if (f-lo)%120==0:print(f,time.monotonic()-start,flush=True)
        for h in pipes:h.stdin.close()
        for h in pipes:assert h.wait()==0
    print('Ready',tag,hi-lo)
if __name__=='__main__':go(sys.argv[1:])
