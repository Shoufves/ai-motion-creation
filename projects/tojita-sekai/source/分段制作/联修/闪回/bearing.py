"""First-person hand with five photo-guided curves and a rigid projection.
No photograph enters a render texture."""
import memories as M
from memories import np, cv, Image, OUT, PROD, studio
from functools import lru_cache
import sys

# Landmarks are in a 930 x 1240 view of the EXIF-correct reference.
# The two rolls on either side of the wrist carry the forearm into the frame.
outer=[
 -180,1580, -68,1420,122,1120,153,1021,
 181,935,189,898,196,814, 199,775,208,732,217,692,
 225,661,237,630,245,596, 251,573,255,563,263,552,
 276,533,279,500,297,487, 314,474,332,485,337,504,
 348,528,338,563,333,575, 327,596,322,617,325,641,
 345,624,370,594,392,580, 406,569,431,546,455,538,
 472,532,487,545,490,561,
 504,547,521,547,532,559, 542,572,538,589,522,603,
 539,606,547,623,541,641, 536,657,523,676,511,685,
 537,690,533,714,528,739, 525,758,523,776,516,790,
 506,809,496,832,489,841, 480,869,471,947,461,980,
 448,1038,425,1127,405,1158, 370,1224,335,1450,315,1580,
 210,1595,93,1594,-180,1580]
space=[
 450,776, 468,754,476,740,486,724,
 482,752,463,765,455,787, 451,786,450,780,450,776]
index=[
 325,642, 344,623,366,595,394,578,
 413,561,429,544,456,537, 476,531,490,547,492,562,
 490,582,460,595,442,614, 425,631,432,644,409,656,
 399,664,389,676,379,687, 362,666,345,665,325,642]
middle=[
 369,681, 403,651,453,592,490,560,
 520,533,555,571,528,597, 516,613,492,630,476,652,
 466,668,462,677,450,690, 430,708,423,717,409,730,
 396,716,387,702,369,681]
ring=[
 406,731,426,711,444,700,460,677,
 480,657,499,620,520,603,542,601,554,630,536,655,
 517,680,496,706,485,726,476,744,464,762,450,776,
 444,755,421,744,406,731]
pinky=[
 452,783,462,760,479,751,484,725,
 493,700,503,685,511,684,543,685,536,724,527,743,
 521,797,502,816,488,848,482,818,473,803,452,783]
near=[
 86,1216, 151,1096,182,953,196,820,
 199,776,209,727,217,692, 225,661,237,630,245,596,
 251,573,255,563,263,552,276,533,279,500,297,487,
 314,474,332,485,337,504,348,528,338,563,333,575,
 327,596,322,617,325,641,326,682,368,699,377,761,
 386,831,427,868,400,949,387,1015,337,1084,251,1123,
 187,1163,161,1199,86,1216]
# Rigid affine from wrist / thumb / index. No finger-specific warping.
poses={
 'B':((471,808),(.411,-.012,.012,.435),0.,(1.38,-3.,-286.),(481,711))
}
which='B'

def project(x,y):
    (cx,cy),(ax,ay,bx,by),_,_,_=poses[which]
    return cx+ax*(x-276.)+ay*(y-1080.), cy+bx*(x-276.)+by*(y-1080.)

def bez(coords):
    p=np.asarray(coords,'f').reshape(-1,2)
    h=np.concatenate((p[:-1:3,None,:],p[1:].reshape(-1,3,2)),axis=1)
    t=np.linspace(0.,1.,37)[:,None]
    mat=np.hstack(((1.-t)**3,3*t*(1.-t)**2,3*t*t*(1.-t),t**3))
    return np.matmul(mat,h).reshape(-1,2)

@lru_cache
def paint(option):
    assert which==option
    w,h=896,856
    ox,oy=0,400
    y,x=np.mgrid[oy:oy+h,ox:ox+w].astype('f')
    def poly(path,blur=.48):
        xy=bez(path)
        q=np.stack(project(*xy.T),axis=1)
        aa=3
        a=np.zeros((h*aa,w*aa),'uint8')
        cv.fillPoly(a,[np.rint(aa*(q-(ox,oy))).astype('i')],255,cv.LINE_AA)
        m=cv.resize(a,(w,h),interpolation=cv.INTER_AREA).astype('f')/255.
        return cv.GaussianBlur(m,(0,0),blur)
    def wash(a,b,rx,ry,angle=0.):
        q,r=project(float(a),float(b))
        co,si=np.cos(np.deg2rad(angle)),np.sin(np.deg2rad(angle))
        t,v=x-q,y-r
        return np.exp(-((t*co+v*si)/rx)**2-((t*si-v*co)/ry)**2).astype('f')
    alpha=poly(outer)*(1.-poly(space))
    rng=np.random.default_rng(214)
    def grain(a,b):
        z=rng.normal(size=(b,a)).astype('f')
        return cv.resize(z,(w,h),interpolation=cv.INTER_CUBIC)
    fleck=.32*grain(190,302)+.29*grain(52,118)+.24*grain(19,31)+.30*grain(709,773)
    val=.15+.135*wash(381,885,122,82,-46)+.11*wash(197,1222,180,74,-57)
    light=.10+.205*wash(424,870,71,108,32)
    rim=.042*wash(346,773,104,112)
    def add(mask,p,q,k=0.):
        nonlocal val,light,rim
        val+=mask*p
        light+=mask*q
        rim+=mask*k
    def fold(curve,strength=.15):
        add(poly(curve,.65),-strength,-strength*.9)
    # Far to near: fingers wrap away from the camera. A fine shaded edge,
    # rather than a drawn border, separates overlapping finger pads.
    for digit,px,py,a,gain in [
      (pinky,508,745,-83,.48),(ring,497,680,-55,.52),
      (middle,467,635,-42,.53),(index,423,599,-36,.64)]:
        mask=poly(digit)
        center=wash(px,py,80,18,a)
        pad=wash(px+34,py-42,38,15,a)
        shadow=cv.GaussianBlur(mask,(0,0),5.)
        add((1.-mask)*shadow,-.27,-.32)
        add(mask,-.055,-.07)
        add(mask*center,gain*.53,gain*.72)
        add(mask*pad,gain*.21,gain*.36)
        side=cv.Sobel(cv.GaussianBlur(mask,(0,0),2.2),cv.CV_32F,0,1)
        add(mask*np.maximum(-side,0),-.108,-.141)
        add(mask*np.maximum(side,0),.051,.079,.077)
    fold([386,588,398,584,422,599,430,617,422,605,398,590,386,588])
    fold([424,557,439,560,452,569,459,584,447,570,440,564,424,557],.084)
    fold([410,637,424,645,442,658,449,669,440,654,426,643,410,637],.115)
    fold([456,684,476,689,486,697,490,717,483,702,474,692,456,684],.117)
    fold([474,757,486,758,497,763,511,783,498,770,491,762,474,757],.099)
    fold([462,586,478,589,485,595,492,606,483,598,475,592,462,586],.072)
    add(poly([360,677,385,708,394,724,421,738,448,755,446,781,488,812,
        458,801,440,767,421,751,396,731,375,714,360,677],2.),.09,.103)
    add(poly([382,782,410,826,473,857,460,907,442,862,410,860,382,782],2.2),-.122,-.137)
    add(wash(442,829,66,24,52),.089,.123)
    # The thenar is one rounded mass continuing into the near forearm.
    m=poly(near,1.55)
    release=np.clip((y-707.)/124.,0.,1.)
    m=m*(1.-release)+cv.GaussianBlur(m,(0,0),17.)*release
    shadow=cv.GaussianBlur(m,(0,0),11.)*(1.-m)
    add(shadow,-.16,-.145)
    add(m,.052,.063)
    add(m*wash(268,810,115,61,-63),.24,.36)
    add(m*wash(276,617,76,19,-72),.22,.36)
    add(m*wash(305,532,45,18,-62),.184,.26)
    add(m*wash(253,1078,115,43,-61),.077,.109)
    add(wash(129,1232,170,49,-59),.118,.141)
    add(m*wash(354,852,111,39,78),-.091,-.104)
    add(m*poly([215,718,244,674,268,666,286,597,295,566,324,546,337,509,
        338,532,323,556,319,564,296,594,311,645,269,674,
        247,693,231,701,215,718],3.),.107,.125,.029)
    add(m*poly([95,1164,181,997,210,782,260,743,249,785,228,833,232,860,
        223,917,160,1109,95,1164],4.),.083,.15,.024)
    add(m*poly([249,788,267,746,295,727,344,720,306,726,279,749,249,788],2.),.103,.119)
    fold([261,570,276,561,304,558,324,571,296,565,286,563,261,570],.079)
    fold([256,599,270,581,307,574,324,581,302,578,276,586,256,599],.11)
    add(wash(334,1080,101,45,-54),-.063,-.086)
    # Very soft lengthwise folds; there are no cuff rings.
    add(poly([207,1105,259,1094,297,1108,339,1177,298,1130,246,1113,207,1105],3.),-.069,-.075)
    add(poly([128,1467,211,1300,269,1225,268,1113,296,1220,239,1321,128,1467],4.5),-.083,-.066)
    dist=cv.distanceTransform((alpha>.5).astype('uint8'),cv.DIST_L2,5)
    nx,ny=cv.spatialGradient(np.uint8(cv.GaussianBlur(alpha,(0,0),2.6)*255))
    sky=np.clip(.48*nx/248.+ny/199.,0,1)
    rim+=np.exp(-(dist/3.45)**2)*(.74+.25*fleck)*sky
    add(np.exp(-(dist/2.8)**2)*(1.-sky),-.061,-.081)
    val+=.041*fleck
    light+=.051*fleck
    tex=np.clip(np.dstack((val,light,rim)),0.,1.)
    out=np.dstack((tex*alpha[:,:,None],alpha)).astype('f')
    dx=(x-ox+.44*fleck).astype('f')
    dy=(y-oy+.35*grain(107,145)).astype('f')
    out=cv.remap(out,dx,dy,cv.INTER_LINEAR)
    return np.uint8(255.*cv.GaussianBlur(out,(0,0),.43)+.5)

def shader(src):
    (wx,wy),_,_,_,(px,py)=poses[which]
    s=src.replace('(local-vec2(-192,480))/vec2(896,768)','(local-vec2(0,400))/vec2(896,856)')
    s=s.replace('local-vec2(391,749)',f'local-vec2({px+39},{py-21})')
    s=s.replace('22.+17.*hook+1.8*sin(.7*t),9.-13.*hook-1.9*gust',
                f'{px-319}.+9.*hook+1.8*sin(.7*t),{py-771}.-17.*hook-1.9*gust')
    s=s.replace('vec2 faceOn=', 'dim*=1.-.126*catchup;\n    vec2 faceOn=')
    s=s.replace('2.218-.239*gust','2.03-.239*gust')
    s=s.replace('turn(-2.139)','turn(-1.961)').replace('vec2(151.,119.)','vec2(133.,110.)')
    return s

class Receiver(M.Hand):
    def __init__(self,w,ctx):
        super().__init__(w,ctx)
        self.frag=shader(self.frag)
    def content(self,f):
        im=super().content(f)
        if f<9432:
            z,dx,dy=poses[which][3]
            m=np.asarray([[z,0.,dx],[0.,z,dy]],'f')
            im=cv.warpAffine(im,m,(1920,1080),flags=cv.INTER_LANCZOS4,borderMode=cv.BORDER_REFLECT_101)
            self.light(im)
        return im

class Release(M.Departure):
    def __init__(self,w):
        super().__init__(w)
        self.end=shader(self.end)

def test(name):
    global which
    sky=studio.rgb(PROD/'08/Art/Ante.png')
    cols=[]
    for opt in ('B',):
        which=opt
        a=Receiver(1920,None)
        cells=[]
        for f in (9431,9449,9494,9506):
            im=a.compose(f,sky if f>=9503 else None)
            Image.fromarray(im).save(OUT/'Review'/f'{name}_{opt}_{f}.png')
            cells.append(cv.resize(im,(832,468),interpolation=cv.INTER_AREA))
        a.c.release()
        cols.append(np.vstack((np.hstack(cells[:2]),np.hstack(cells[2:]))))
    Image.fromarray(np.hstack(cols)).save(OUT/'Review'/(name+'.jpg'),quality=96,subsampling=0)
    print(OUT/'Review'/(name+'.jpg'),flush=True)
    from PIL import ImageOps
    # Private, local comparison only: the reference never enters the shader.
    pic=ImageOps.exif_transpose(Image.open(M.ROOT/'local-input/hand.jpg')).resize((930,1240))
    ref=np.asarray(pic).copy()
    for path,tint in ((outer,(255,248,243)),(space,(255,248,243)),(near,(246,167,148)),
                      (index,(155,218,253)),(middle,(155,218,253)),(ring,(155,218,253)),
                      (pinky,(155,218,253))):
        cv.polylines(ref,[np.rint(bez(path)).astype('i')],True,tint,1,cv.LINE_AA)
    f=Image.open(OUT/'Review'/f'{name}_B_9494.png')
    main=np.asarray(f.crop((295,501,675,961)).resize((760,920)))
    left=cv.resize(ref[462:1240,:562],(665,920),interpolation=cv.INTER_CUBIC)
    Image.fromarray(np.hstack((left,main))).save(OUT/'Review'/(name+'_Match.png'))
    Image.fromarray(np.asarray(f)[451:1080,156:866]).resize((1200,1063)).save(OUT/'Review'/(name+'_Arm.png'))

if __name__=='__main__':
    mode,tag,*args=sys.argv[1:]
    assert tag.isidentifier()
    M.glove=lambda:paint(which)
    if mode=='test':
        test(tag)
    elif mode=='film':
        which=args[0]
        M.Hand=Receiver
        M.Departure=Release
        M.film(tag,9338,9557)
    else:
        raise ValueError(mode)
