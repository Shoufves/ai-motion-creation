"""Negative and colour print. All of the strokes on the messenger are static.
Blender background is exposed BEFORE the held foreground. No light key on the machine."""
from site07 import *
import chime
from functools import lru_cache
cv.setNumThreads(5)
def gaussian(a,k):
    return cv.GaussianBlur(a,(0,0),k)
def sat(a):return np.clip(a,0.,1.)
def wash(a,b,m):return a+(b-a)*m[...,None]
def ink(c):return np.array(c,'f')

class Emulsion:
    def __init__(self,tag='Amber',garden='Maywind',frame=None):
        self.garden=garden
        path=TEMP/(tag+'Body.png') if frame is None else TEMP/tag/f'{frame}.png'
        fig=np.array(Image.open(path)).astype('f')
        h,w=fig.shape[:2]
        y,x=np.mgrid[:h,:w].astype('f')
        rand=np.random.default_rng(502)
        def field(a,b):
            s=rand.normal(0,1.,(round(h/b),round(w/a))).astype('f')
            return cv.resize(s,(w,h),interpolation=cv.INTER_CUBIC)
        self.tooth=field(2.3,2.4)*.56+field(1.22,1.22)*.44
        self.sweep=.53*field(5,9)+.26*field(17,29)+.21*field(2,3)
        self.wet=field(19,38)
        under=field(4,6)*.38+field(2,3)*.23+.39*self.sweep
        self.sx=x+1.08*under
        self.sy=y+1.17*(.69*field(4,6)+.31*self.tooth)
        self.near=sat((y-543)/410)
        self.sun=sat(1.-((x-421.)/649.)**2-((y-537.)/761.)**2)
        a=fig[:,:,3]/255.
        col=fig[:,:,:3]
        # Reconstruct colours right up to the outside edge. Blur in
        # premultiplied space so the in-focus enamel has no black fringe.
        m=gaussian(a,1.21)
        c=gaussian(col*a[:,:,None],1.21)/np.maximum(.0004,m[:,:,None])
        soft=gaussian(c,3.2)
        # In the varnish some edges are warm and lifted, others are unpainted.
        r,g,b=cv.split(c)
        warm=sat((r-b-5)/88.)*sat((r-g+10)/38.)
        st=.4*self.sweep+.6*self.wet
        mid=sat((g-30)/104.)*sat((227.-g)/78.)
        c=wash(c,soft,sat(.22+st*.13)*.84)
        c+=ink([4,23,0])*warm[:,:,None]
        c=wash(c,ink([96,81,136]),.295*sat(1.-g/160.)**1.4)
        c=wash(c,ink([157,124,156]),warm*mid*sat(.55+st*.37)*.25)
        c+=ink([.9,.97,1.12])*(self.sweep*5.28+self.tooth*4.36)[:,:,None]
        tooth=gaussian(soft[:,:,1],1.)-soft[:,:,1]
        # Scrubbed-out flecks of old nickel on load-bearing edges.
        ridges=sat((c[:,:,1]-gaussian(c[:,:,1],6.)-7.)/29.)
        c=wash(c,ink([255,220,123]),sat(self.sweep*.94+.34)*ridges*.62*warm)
        c=wash(c,ink([128,111,133]),sat(self.wet+.64*self.tooth-1.48)*.46*warm)
        c=wash(c,ink([249,215,202]),.075+.114*self.near+.057*self.sun)
        rim=gaussian(m,9.1)
        softedge=sat((m-rim)*1.96)
        c=wash(c,ink([255,232,162]),softedge*(.32+.24*self.sun))
        c+=ink([23,12,7])*(.9*self.sun+.32*sat((g-138.)/72.))[:,:,None]
        plate=np.dstack((c*m[:,:,None],m))
        plate=cv.remap(plate,self.sx,self.sy,cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
        self.alpha=sat(plate[:,:,3:4])
        self.held=plate[:,:,:3]
        self.canvas=gaussian(self.tooth,.47)*4.6+1.73*self.sweep
    def print(self,f):
        im=rgb(TEMP/self.garden/f'{f}.png').astype('f')
        roughed=cv.remap(im,self.sx,self.sy,cv.INTER_CUBIC,borderMode=cv.BORDER_REPLICATE)
        far=gaussian(roughed,2.4)
        near=gaussian(roughed,1.04)
        bg=wash(far,near,self.near)
        bg+=ink([1.,1.,.98])*(self.canvas[:,:,None])
        bg=wash(bg,ink([246,214,234]),.114+sat((self.sweep+.28)*.11)*.22)
        bg+=ink([24,14,6])*self.sun[:,:,None]
        bg=wash(bg,ink([255,245,228]),self.near**2*.27)
        return np.clip(np.rint(bg*(1-self.alpha)+self.held),0,255).astype('uint8')

class Contact(chime.Vessel):
    def __init__(self,w,ctx):
        super().__init__(w,ctx)
        self.gift=Emulsion()
        self.frag=self.frag.replace('if(f>=9399.&&f<9432.)c=ruins(px);','')
        start=self.frag.index('    if(f>=9432.&&f<9469.){',self.frag.index('void main()'))
        end=self.frag.index('    if(f>=9399.&&f<9503.)',start)
        self.frag=self.frag[:start]+'    if(f>=9399.&&f<9503.) c=texture(sky,uv).rgb;\n'+self.frag[end:]
    def content(self,f):
        if f<9432:return rgb(TEMP/'Melt'/f'{f}.png')
        if f<9469:return rgb(TEMP/'Sundial'/f'{f}.png')
        return self.gift.print(f)
    def compose(self,f,im,controls=0):
        if 9399<=f<9503:
            im=self.content(f)
            if self.w!=1920:im=cv.resize(im,(self.w,self.h),interpolation=cv.INTER_AREA)
        return super().compose(f,im,controls)

class Quartet(chime.force.Flight):
    def __init__(self,w):
        super().__init__(w)
        self.mix=Contact(w,self.c)
        self.held_sky=None
    def render(self,f):
        if f<9399:return super().render(f)
        if f>=9503 and self.held_sky is None:
            # Read the raw last sky without the hand, letterbox or poem.
            self.target.use()
            self.buff.use(14);self.flow.use(15)
            for i,tx in enumerate(self.tex.values()):tx.use(i)
            import reprise
            self.held_sky=reprise.Finish.render(self,9398)
        return self.mix.compose(f,self.held_sky)

def proofs(tag,frames):
    box=Contact(1920,None)
    tiles=[]
    for f in frames:
        name=REV/f'{tag}_{f}.png'
        assert not name.is_file(),name
        shot=box.compose(f,None)
        Image.fromarray(shot).save(name,compress_level=3)
        tiles.append((f,shot))
    sheet(tag,tiles,344,min(2,len(tiles)))
if __name__=='__main__':
    if sys.argv[1]=='proof':proofs(sys.argv[2],list(map(int,sys.argv[3:])))
    else:sample(Quartet)
