"""Retain the printed sheet outside the local eye drawing."""
from press import *

def bez(pts):
    a,b,c,d = np.array(pts, float)
    t = np.linspace(0,1,161)[:,None]
    return (1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t**2*c+t**3*d

def bpose():
    eye=load("B3").convert("RGB")
    assert eye.size==(1672,941)
    x0,y0 = 430,150
    section = eye.crop((x0,y0,x0+300,y0+180))
    s=4
    buf = section.resize((300*s,180*s),NEAR)
    y,x=np.mgrid[0:180*s,0:300*s].astype("f")/s
    # Expand the exposed iris slightly toward the nose bridge. Keep the right limbus still.
    dx=14*np.exp(-((x-152)/52)**2-((y-96)/41)**6)
    dy=-8*np.exp(-((x-161)/78)**4-((y-57)/46)**4)
    mat=cv2.remap(np.asarray(buf),(x+dx)*s,(y+dy)*s,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    # Original painted pupil, before the proposed new gaze.
    pm=(((x-203)**2+(y-93)**2)<120)
    mat[pm]=mat[pm.nonzero()[0],pm.nonzero()[1]-22*s]
    base=Image.fromarray(mat)
    left=bez([(44,115),(72,89),(174,35),(223,61)])
    right=bez([(223,61),(239,71),(246,89),(250,101)])
    lower=bez([(250,101),(208,64),(133,96),(44,115)])
    pts=np.vstack([left,right,lower])
    poly=Image.new("L",base.size)
    ImageDraw.Draw(poly).polygon([tuple(p*s)for p in pts],fill=255)
    a=(np.asarray(poly).astype("f")/255.)*np.clip((mat.min(axis=2).astype("f")-55)/60,0,1)
    col=np.array([82,111,186],float)
    mat=np.uint8(mat*(1-a[...,None]*.48)+col[None,None,:]*(a[...,None]*.48))
    iris=(((x-210)-.33*(y-86))/4.7)**2+((y-86)/8.2)**2<1.
    mat[iris]=[19,42,96]
    out=Image.fromarray(mat).resize(section.size,NEAR)
    eye.paste(out,(x0,y0))
    return eye

def apose():
    im=load('A3').convert('RGB')
    a=np.asarray(im).copy()
    y,x=np.mgrid[:im.height,:im.width].astype('f')
    for x0,y0,x1,y1 in [(795,239,802,253),(1184,247,1188,265)]:
        pm=(x-x0)**2+(y-y0)**2<43
        a[pm]=a[pm.nonzero()[0]+12,pm.nonzero()[1]]
        d=np.hypot((x-x1+.29*(y-y1))/6.,(y-y1)/9.5)
        t=np.clip(1.10-d,0,.21)[...,None]/.21
        a=np.uint8(a*(1.-t)+np.array([14,33,91])[None,None,:]*t)
    # Upper lid relaxes and interrupts the iris, instead of a startled fixed stare.
    dy=-17*np.exp(-((x-822)/80)**4-((y-215)/41)**4)-16*np.exp(-((x-1190)/89)**4-((y-225)/43)**4)
    return Image.fromarray(cv2.remap(a,x,y+dy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT))

if __name__=="__main__":
    apose().save(ART/"A3_eye.png")
    orig=load("B3")
    rev=bpose()
    rev.save(ART/"B3_eye.png")
    check=Image.new("RGB",(1660,836),"#141939")
    for i,p in enumerate([orig,rev]):
        check.paste(p.resize((820,462),NEAR),(6+i*827,6))
        check.paste(p.crop((332,134,742,313)).resize((820,358),NEAR),(6+i*827,472))
    check.save(ART/"B3_compare.jpg",quality=96,subsampling=0)
