"""A retained gesture. The same coordinates hold through all four sound cuts."""
from local07 import *
import reprise

CUTS=(9399,9432,9469,9503)
END=9538
CUE=(9399,9407,9432,9437,9443,9469,9478,9503,9515)
PHRASE='行く手のない世界で'
FIRST=BASE/'01/Final03/Film'
def glove():
    p=rgb(DECOR/'Hold.png').astype('f')
    a=np.clip((252.-p[:,:,0])/205.,0.,1.)
    p=p-255*(1.-a[:,:,None])
    return np.dstack((np.clip(p,0,255),255*a)).astype('uint8')

def letters():
    # Three levels of Ming type on a single hanging line, not four captions.
    widths=[98,63,94,55,64,61,104,105,74]
    ink=Image.new('RGBA',(3000,600))
    p=ImageDraw.Draw(ink)
    x=14
    for i,(ch,size) in enumerate(zip(PHRASE,widths)):
        font=ImageFont.truetype(str(FIRST/'fonts'/('NotoSerifJP-'+('Bold' if i in (0,2,6,7) else 'Regular')+'.otf')),size*4)
        a,b,c,d=p.textbbox((0,0),ch,font=font)
        x0=int(x+(4*size-c-a)*.5)
        p.text((x0,352-d+(28 if i==6 else 0)),ch,font=font,fill=(int(12+i*27),0,0,255))
        x+=size*4+6
    tex=np.array(ink).copy()
    tex[:,:,0]=np.clip(np.round(np.pad(np.array([int(12+i*27) for i in range(9)]).repeat((np.array(widths)*4+6)),(14,3000-14-4*sum(widths)-54),mode='edge')),0,255)
    return tex

def strokes():
    # The pink tie and real stems cross the fingertips. Preserve the sky in
    # the very narrow interstices between stems, not a silhouette hull.
    y,x=np.mgrid[0:941,0:1672]
    a=np.zeros_like(x,np.uint8)
    pts=[(553,336),(694,234),(884,270),(991,376),(951,492),(946,558),(836,538),
         (837,566),(836,591),(829,593),(881,634),(858,663),(932,746),(928,778),
         (906,772),(893,794),(884,778),(860,802),(831,809),(786,721),(772,702),(756,635),
         (737,653),(725,672),(721,659),(732,618),(745,583),(704,571),(658,551),(545,532)]
    cv.fillPoly(a,[np.int32(pts)],255,cv.LINE_AA)
    src=rgb(DECOR/'Offer.png').astype('f')
    r,g,b=src.transpose(2,0,1)
    leaves=np.clip((g-b-1)/17.,0,1)
    tie=np.clip((r-g-31.)/10.,0,1)*np.clip((r-b-10.)/21.,0,1)
    cover=np.maximum(leaves,tie)
    intact=((x<864)&(y<479))|((x<904)&(y<466)&(x>855))
    cover[intact]=1.
    tip=np.clip((g-b-6.)/18.,0,1)*np.clip((192.-g)/33.,0.,1.)
    cover=np.where(y>=654,tip,cover)
    a=a*cover
    return cv.GaussianBlur(a.astype('uint8'),(3,3),.49)

class Return(Plate):
    def __init__(self,w,ctx):
        super().__init__(w,ctx)
        self.upload('mitt',glove())
        self.upload('offer',rgb(DECOR/'Offer.png'))
        self.upload('stems',strokes())
        self.upload('lamp',rgb(BASE/'01/Final04/art/Lens.png'))
        self.upload('rose',rgba(FIRST/'art/bloom.png'))
        self.upload('walk',rgb(BASE/'02/WhiteStreet/Art/AvenueWild.png'))
        self.upload('weeds',rgba(BASE/'02/WhiteStreet/Art/Wayside.png'))
        self.upload('petal',rgba(FIRST/'art/petal0.png'))
        self.upload('lyric',letters())
        self.upload('sky',np.zeros((self.h,w,3),'uint8'),mip=False)
        self.frag=read('receipt.frag').replace('// VANE',read('../../02/正式04/vane.glsl'))
    def compose(self,f,im,controls=0):
        self.target.use()
        self.tex['sky'].write(im.tobytes())
        self.run('mem',self.frag,f=float(f),opts=controls)
        return self.read()
class Flight(reprise.Finish):
    def sources(self):
        v,g,a,h=super().sources()
        v=v.replace('if(kind==234.){','if(kind==234.){if(color.x<.5)return vec3(0.,-100000.,0.);')
        return v,g,a,h
    def __init__(self,w):
        super().__init__(w)
        self.mix=Return(w,self.c)
    def render(self,f):
        # Run the actual sky camera to the catch, not a scan of the pre-existing cut.
        self.target.use()
        self.buff.use(14);self.flow.use(15)
        for i,tx in enumerate(self.tex.values()):tx.use(i)
        sky=super().render(min(f,9398))
        return self.mix.compose(f,sky) if f>=9325 else sky

if __name__=='__main__':test07(Flight)
