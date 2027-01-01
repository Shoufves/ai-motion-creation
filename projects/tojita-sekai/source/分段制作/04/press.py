"""04 | Original mix and frame numbers at 30 fps. Only review output is enabled."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
OLD=ROOT.parent/'03'/'重构'
sys.path.insert(0,str(OLD))
import atelier as at
from atelier import gl,np,cv,T,X,Y,Z,S,W,rad,cut,soft,out,roll,sin,cos,pi,ink
from milkglass import Ice
from release import after,porcelain
import av

HOME=Path('production/04')
LOOK=HOME/'Review'
ART=HOME/'Art'
WORK=HOME/'Work'
for folder in (ART,LOOK,WORK):
    folder.mkdir(parents=True,exist_ok=True)
at.LOOK=LOOK
SOURCE=HOME.parent/'03/Recast/Film/TS03_Anchorage.mp4'

def run(draw):
    at.run(draw,stage_type=Press)

class Press(Ice):
    def __init__(self,w):
        super().__init__(w)
        self.passes={}
        self.grids={}
        self.previous=None
        self.last=None

    def prelude(self,f):
        if not 4260<=f<4320:raise ValueError(f)
        if self.previous is None:
            self.previous=av.open(str(SOURCE))
            self.stream=self.previous.streams.video[0]
        if self.last!=f-1:
            self.previous.seek(round((f-3450)/30/self.stream.time_base),stream=self.stream)
            self.frames=self.previous.decode(self.stream)
        for image in self.frames:
            n=round(image.pts*image.time_base*30)+3450
            if n<f:continue
            if n!=f:raise ValueError((f,n))
            self.last=n
            a=image.to_ndarray(format='rgb24')
            if a.shape[1]!=self.dims[0]:a=cv.resize(a,self.dims,interpolation=cv.INTER_AREA)
            self.sample=a
            return
        raise EOFError(f)

    def finish(self):
        if self.frame<4320:return self.sample
        return super().finish()

    def custom(self,program,nx=1,ny=1,uniforms=None,strips=False,**images):
        if program not in self.passes:
            text=lambda suffix:(ROOT/(program+'.'+suffix)).read_text(encoding='utf8')
            header=text('glsl') if (ROOT/(program+'.glsl')).is_file() else ''
            if program in ('tunnel','shelf','shell','plume','facet','reach','scape','bowstring','needle','loom','surge','narrows','swell','breakers'):
                header=(ROOT/'shale.glsl').read_text(encoding='utf8')+header
            self.passes[program]=self.c.program(vertex_shader=text('vert').replace('//common',header),
                                            fragment_shader=text('frag').replace('//common',header))
        P=self.passes[program]
        key=(program,nx,ny,strips)
        if key not in self.grids:
            x,y=np.meshgrid(np.linspace(0,1,nx+1),np.linspace(0,1,ny+1))
            base=np.arange(x.size,dtype='i').reshape(x.shape)[:-1,:-1].ravel()
            if isinstance(strips,tuple):
                step=strips[0]
                base=base.reshape((-1,step*2,nx))[:,:step,:].ravel()
            elif strips=='columns':base=base.reshape((ny,nx))[:,::2].ravel()
            elif strips:base=base.reshape((ny,nx))[::2].ravel()
            indices=(base[:,None]+np.int32([0,1,nx+1,1,nx+2,nx+1])).astype('i')
            self.grids[key]=self.c.vertex_array(P,[(self.c.buffer(np.stack((x,y),-1).astype('f')),'2f','st')],self.c.buffer(indices))
        for k,v in dict(f=self.frame,**(uniforms or {})).items():
            if k in P:P[k].value=v
        for i,(k,name) in enumerate(images.items()):
            if k in P:
                self.tex(name).use(i)
                P[k].value=i
        self.grids[key].render()

    def tex(self,name):
        if name.startswith('@') and name not in self.texture:
            a=at.read(ART/(name[1:]+'.png'))
            h,w=a.shape[:2]
            self.asp[name]=w/h
            tex=self.c.texture((w,h),4,a.tobytes())
            tex.build_mipmaps()
            tex.anisotropy=8
            self.texture[name]=tex
        return super().tex(name)
