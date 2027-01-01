"""Print the rigid 3D scene once. Broken gouache contours and aerial colour, no joint warps."""
from site07 import *

def pigment(img):
    h,w=img.shape[:2]
    y,x=np.mgrid[0:h,0:w].astype('f')
    gen=np.random.default_rng(3957)
    def field(u,v):
        c=gen.normal(0.,1.,(round(h/v),round(w/u))).astype('f')
        return cv.resize(c,(w,h),interpolation=cv.INTER_CUBIC)
    def blur(a,sigma):
        return cv.GaussianBlur(a,(0,0),sigma)
    def sat(a):return np.clip(a,0.,1.)
    a=img.astype('f')
    r,g,b=cv.split(a)
    model=sat((r-b-24.)/35.)*sat((b-g+108.)/34.+.4)
    mask=np.uint8(((b<162.)&(x>578.)&(x<1330.)&(y>166.))|((model>.4)&(abs(x-960.)<342.)))*255
    mask=cv.morphologyEx(mask,cv.MORPH_CLOSE,cv.getStructuringElement(cv.MORPH_ELLIPSE,(25,25)))
    main=blur(mask.astype('f')/255.,5.)*sat((342.-abs(x-960.))/119.)
    distant=1.-main
    tooth=.56*field(2,3)+.29*field(6,7)+.22*field(14,27)
    stain=field(58,34)
    v=.27+distant*.89
    # The pigment breaks at the edges of forms, not an animated displacement.
    pencil=cv.remap(a,x+v*(tooth+.62*field(3,2)),y+v*(.47*field(6,3)-.56*tooth),cv.INTER_CUBIC,borderMode=cv.BORDER_REFLECT)
    wet=blur(pencil,1.3)
    oblique=field(3,8)
    bg=distant*(.43+.32*sat(stain+.45))
    a=pencil+(wet-pencil)*bg[:,:,None]
    density=a-blur(a,2.12)
    a+=density*.26
    view=blur(a,15.)
    light=sat((view[:,:,0]-156.)/109.)
    milk=distant*(.035+.8*sat((y-592.)/934.)**.9+.16*light)
    sun=sat(1.-((x-437.)/552.)**2-((y-466.)/555.)**2)
    a+=(np.float32([255,236,244])-a)*milk[:,:,None]
    a+=np.float32([25,13,5])*sun[:,:,None]**1.7
    a+=np.float32([1.,1.,1.4])*(4.5*tooth+1.96*field(1.3,1.3)+1.9*stain+2.1*oblique)[:,:,None]
    a+=np.float32([8,4,13])*(.68+.3*tooth)[:,:,None]
    # Specks of unpainted paper near the illuminated crowns of the wildflowers.
    hi=sat((field(2,2)+.75*field(9,8)-1.72)*1.9)*sat((y-531.)/317.)*distant
    a+=(np.float32([255,251,225])-a)*hi[:,:,None]
    return np.clip(a,0,255).astype('uint8')

if __name__=='__main__':
    tag=sys.argv[1]
    src=REV/(tag+'B.png')
    out=ART/(tag+'.png')
    assert src.is_file() and not out.exists()
    Image.fromarray(pigment(rgb(src))).save(out)
