"""TS02 / Headwind 04.3. Vocal cues and the dew collector. All frame numbers are absolute, stop is exclusive."""
from pathlib import Path
import os,sys,tempfile,time
HERE=Path(__file__).resolve().parent
OUT=Path("production/02/Final04_3")
assert HERE.parts[-3:]==('分段制作','02','正式04_3')
assert OUT.resolve()==OUT and OUT.parts[-3:]==('TojitaSekai_Production','02','Final04_3')
V42=HERE.with_name("正式04_2")
V41=HERE.with_name('正式04_1')
V4=HERE.with_name('正式04')
V3=HERE.with_name('正式03')
BASE=HERE.with_name('正式02')
ORIGINAL=OUT.with_name('Final02')/'Art'
ART,WORK,FILM,REV=[OUT/x for x in ('Art','Work','Film','Review')]
for path in (ART,WORK,FILM,REV):
    assert path.resolve().parent==OUT
    path.mkdir(parents=True,exist_ok=True)
sys.dont_write_bytecode=True
def open_asset(name):
    folder=OUT.with_name('Final04')/'Art' if name in ('Depth','Hull','Spine','Mist') else OUT.with_name('Final03')/'Art' if name in ('Engine','Cascade','Aquifer','Orchard','Fountain') else ORIGINAL
    return Image.open(folder/(name+'.png'))
sys.path.insert(0,str(HERE.with_name('验证E')))
import door as E
from door import gl,np,cv,Image,ImageDraw,ImageFont,studio,blue,lookout,ExitStack
for name in ('TMP','TMPDIR','TEMP'):os.environ[name]=str(WORK)
tempfile.tempdir=str(WORK)
assert Path(E.__file__).resolve()==HERE.with_name('验证E')/'door.py'
assert Path(studio.__file__).resolve()==HERE.with_name('正式01')/'studio.py'
assert Path(blue.__file__).resolve()==HERE.with_name('正式01')/'blue.py'
blue.WORK=E.WORK=studio.WORK=WORK
blue.D=OUT
blue.REVIEW=REV
sys.path.insert(0,str(V4))
sys.path.insert(0,str(HERE))
import score
assert Path(score.__file__).resolve()==HERE/'score.py'
E.words=score.first
old_read=E.read
def read_plate(root,name):
    if root==E.HERE and name in ('seam','door','perform','projection','landing') and (V4/(name+'.glsl')).exists():
        return old_read(V4,name)
    return old_read(root,name)
E.read=read_plate
def open_sky():
    from breeze import Breeze
    previous=blue.SRC
    blue.SRC=V4
    try:camera=blue.first()
    finally:blue.SRC=previous
    camera.art=Breeze()
    return camera
E.opening=open_sky
legacy_fragment=E.fragment
def face(scale):
    glsl=legacy_fragment(scale)
    if scale:return glsl
    target='ink=texture(typeMap,uv);'
    assert target in glsl
    return glsl.replace(target,target+'''
 if(f>=1440.&&f<1472.)ink.rgb=mix(ink.rgb,paper,cut(-2.,2.,sweepLine(p)));
''')
E.fragment=face
class Opening(E.Camera):
    def __init__(self,w,start):
        super().__init__(w,start)
        a=open_asset('Hull').convert('RGB')
        tx=self.ctx.texture(a.size,3,a.tobytes())
        tx.repeat_x=tx.repeat_y=False
        tx.build_mipmaps()
        tx.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
        self.p['ceramic'].value=len(self.slots)
        self.slots.append(tx)
from functools import lru_cache

def read(name):
    root=BASE if name in {'snowlight','iris'} else V3 if name in {'windkey','aerie','lever'} else V41 if name=='lane' else V42 if name=='gulf' else HERE if name in {'garden','machinery','soar','surface','return','ocean'} else V4
    return E.read(root,name)+'\n'
def registered(plate):
    a=open_asset(plate)
    if a.mode=='RGBA' and a.getextrema()[3][0]==0:
        x=np.array(a)
        x[:,:,3]=np.uint8(np.clip((x[:,:,3].astype(float)-21.)*1.11,0,255))
        return Image.fromarray(x)
    x=np.array(a.convert('RGB'),np.float32)
    r,g,b=x.transpose(2,0,1)
    spill=g-r*.43-b*.57
    alpha=np.clip(1.-(spill-6.)/218.,0,1.)
    alpha[spill>208]=0
    c=x/np.maximum(alpha[:,:,None],.01)
    c[:,:,1]=np.minimum(c[:,:,1],.5*(c[:,:,0]+c[:,:,2])+1.)
    return Image.fromarray(np.uint8(np.clip(np.dstack((c,alpha*255.))+.5,0,255)))
def art(name):return open_asset(name).convert('RGB')

def shader(kind):
    common=E.fragment(True).split('vec2 skyAddress(')[0]
    common+='\nuniform sampler2D spineMap,depthAtlas,hullMap,thread,azure,chasm,engine,cascade,rainMap,aquifer,orchard,fountain,reach,bay,inkFace;\n'
    if kind=='lane':code=read('vane')+read('lane')
    elif kind=='lever':code=read('vane')+read('windkey')+read('shutter')+read('lever')
    elif kind=='fly':code=read('vane')+read('windkey')+read('shutter')+read('iris')+read('aerie')+read('garden')+read('machinery')+read('soar')
    elif kind=='return':code=read('iris')+read('gulf').split('vec4 cliffLetter(')[0]+read('return')
    elif kind in ('ocean','harbor'):code=read('iris')+read('dock')+read('ocean')
    else:raise ValueError(kind)
    marks='''\nvec4 marks(vec2 p,vec3 c){return vec4(0.);}\n''' if 'vec4 marks(' not in code else ''
    return common+'float portEdge;\n'+read('snowlight')+code+marks+read('surface')+'''
void main(){
 vec2 p=uv*plate;
 portEdge=9.;
 vec3 c=scene(p);
 float g=.026*dust(floor(p)+mod(floor(f/3.),31.));
 vec4 type=texture(typeMap,uv);
 tuneInk(p,c,type);
 ink=type;
 clean=vec4(c+g,1.);
 vec4 stroke=marks(p,c);
 color=vec4(mix(mix(c,stroke.rgb,stroke.a),type.rgb,type.a)+g,1.);
}
'''

class Unit:
    def __init__(self,w,kind):
        self.wh=(w,w*9//16)
        self.kind=kind
        self.ss=2 if w>=1280 and kind in ('lane','lever','fly','return','harbor') else 1
        self.ctx=c=gl.create_standalone_context(require=330)
        self.p=p=c.program(vertex_shader=lookout.sunlight.VERT,fragment_shader=shader(kind))
        self.va=c.vertex_array(p,[])
        self.slots=[]
        def put(k,a,mip=True):
            if k not in p:return
            if 'A' in a.mode:a=a.convert('RGBa')
            tx=c.texture(a.size,len(a.getbands()),a.tobytes())
            tx.repeat_x=tx.repeat_y=False
            if mip:
                tx.build_mipmaps()
                tx.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
            p[k].value=len(self.slots)
            self.slots.append(tx)
            return tx
        entries={'mural':E.cloud,'cliff':lambda:Image.open(E.ART/'breach.png'),
            'actor':E.actor,'plume':lambda:E.sole.stock('windD_spindrift').convert('L').crop((201,379,1486,544)),
            'hinge':lambda:E.sole.stock('backplate'),'bowl':lambda:E.sole.stock('whitebowl'),
            'city':lambda:Image.open(E.REVIEW/'E_Basin.png'),'organ':lambda:Image.open(E.REVIEW/'E_Organ.png'),
            'flight':lambda:E.sole.stock('windD_beyond').convert('RGB'),
            'spineMap':lambda:registered('Spine'),'depthAtlas':lambda:art('Depth'),'hullMap':lambda:art('Hull'),'thread':lambda:registered('Thread'),'azure':lambda:art('Azure'),'chasm':lambda:art('Chasm'),
            'engine':lambda:art('Engine'),'cascade':lambda:art('Cascade'),
            'aquifer':lambda:registered('Aquifer'),'orchard':lambda:art('Orchard'),'fountain':lambda:registered('Fountain'),'reach':lambda:registered('Decision'),
            'bay':lambda:art('Bay')}
        for name,source in entries.items():
            if name in p:put(name,source())
        self.rain=None
        if kind=='fly':
            from dew import Collector
            self.rain=Collector(c,tuple(n*self.ss for n in self.wh),open_asset)
            p['rainMap'].value=len(self.slots)
            self.slots.append(self.rain.map)
        self.lyric=put('typeMap',Image.new('RGBA',(1600,900)),False)
        self.title=put('inkFace',score.atlas(),True) if 'inkFace' in p else None
        self.fb=c.framebuffer([c.texture(tuple(n*self.ss for n in self.wh),4) for i in range(3)])
    def render(self,f):
        self.p['f'].value=float(f)
        if self.rain and 2161<=f<2268:self.rain.draw(f)
        self.lyric.write(score.paint(f))
        for i,t in enumerate(self.slots):t.use(i)
        self.fb.use()
        self.va.render(vertices=3)
        data=[]
        for j in range(2):
            raw=self.fb.read(attachment=j,components=4,alignment=1)
            if self.ss==2:
                raw=cv.resize(np.frombuffer(raw,'u1').reshape(self.wh[1]*2,self.wh[0]*2,4),self.wh,interpolation=cv.INTER_AREA).tobytes()
            data.append(raw)
        return data

def unit(f):
    if f<1575:return 'joint'
    if f<1846:return 'lane'
    if f<2144:return 'lever'
    if f<2739:return 'fly'
    if f<3028:return 'return'
    return 'ocean' if f<3300 else 'harbor'
def render(frames,w):
    kind=None
    for f in frames:
        assert 930<=f<3450
        if unit(f)!=kind:
            if kind is not None:
                camera.ctx.release()
                del camera
            kind=unit(f)
            print(kind,f,flush=True)
            camera=Opening(w,f) if kind in ('joint',) else Unit(w,kind)
        yield f,camera.render(f)

def board(tag,w,frames):
    tiles=[]
    for f,data in render(frames,w):
        for j,buf in enumerate(data):
            pic=Image.frombytes('RGBA',(w,w*9//16),buf).convert('RGB')
            suffix='_clean' if j else ''
            pic.save(REV/f'{tag}{suffix}_F{f}.png',compress_level=2)
            if j:continue
            a=pic.resize((480,270),Image.Resampling.LANCZOS)
            d=ImageDraw.Draw(a)
            d.text((5,244),'F'+str(f),font=ImageFont.truetype('fonts/consola.ttf',16),fill='white',stroke_width=2,stroke_fill='#122042')
            tiles.append(a)
    out=Image.new('RGB',(1440,270*((len(tiles)+2)//3)),'#1f2545')
    for i,a in enumerate(tiles):out.paste(a,(480*(i%3),270*(i//3)))
    out.save(REV/f'{tag}.jpg',quality=96,subsampling=0)

def export(tag,w,a,b,mode):
    assert 930<=a<b<=3450
    full=mode=='release'
    if full:assert (w,a,b)==(1920,930,3450) and tag=='TS02_Headwind_v04_3'
    paths=[(FILM/(tag+'.mp4'),1020,0),(FILM/(tag+'_clean.mp4'),1020,1),(FILM/(tag+'_join.mp4'),930,0)] if full else [(REV/(tag+'.mp4'),a,0)]
    assert not any(file.exists() for file,lo,i in paths)
    with ExitStack() as stack:
        pipes=[(studio.pipe(stack,file,(w,w*9//16),lo,b,13 if full else 16),lo,i) for file,lo,i in paths]
        t=time.monotonic()
        for f,data in render(range(a,b),w):
            for pipe,lo,i in pipes:
                if f>=lo:pipe.stdin.write(data[i])
            if (f-a)%240==0:print(f,round(time.monotonic()-t,2),flush=True)
        for pipe,lo,i in pipes:pipe.stdin.close()
        for pipe,lo,i in pipes:assert pipe.wait()==0
    print(tag,b-a,'done',flush=True)

def main(argv):
    mode,tag,*arg=argv
    assert tag.isidentifier()
    w,*frames=map(int,arg)
    if mode=='board':return board(tag,w,frames)
    assert mode in ('draft','release')
    export(tag,w,*frames,mode)
if __name__=='__main__':main(sys.argv[1:])
