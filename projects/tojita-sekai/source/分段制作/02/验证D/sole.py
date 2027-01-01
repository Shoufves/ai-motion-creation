"""Two fittings, exact same stance, camera and lighting. Shoes shared with the walk."""
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'PV/runtime'))
import cv2 as cv, numpy as np
from PIL import Image,ImageFont,ImageDraw,ImageFilter,ImageOps
from functools import lru_cache
D=Path('production/02/Final01')
A=D/'Art'
R=D/'Review'
W=D/'Work/JointD'
W.mkdir(exist_ok=True,parents=True)
L=Image.Resampling.LANCZOS
@lru_cache(None)
def stock(tag):
    return Image.open(A/(tag+'.png')).convert('RGBA')
def tint(im,v):
    a=np.array(im)
    a[:,:,:3]=np.clip(a[:,:,:3]*np.array(v),0,255).astype('u1')
    return Image.fromarray(a)
@lru_cache(None)
def pair(mode):
    # registration: ankle x=150; floor y=536, sock origin y=0
    x=274 if mode=='A' else 1013
    shoe=stock('windD_foot').crop((x-150,410,x+366,946))
    if mode=='A':
        a=np.array(shoe)
        z=np.clip((206.-np.arange(a.shape[0]))/84.,0.,1.)[:,None,None]
        a[:,:,:3]=np.uint8(a[:,:,:3]*(1.-.36*z)+np.array([195,181,207])*.36*z)
        shoe=Image.fromarray(a)
    return shoe
def custom(mode):
    a=stock('windD_quiet').copy()
    a.paste((0,0,0,0),(0,1363,a.width,a.height))
    for x,ground,s in [(656,1509,.349),(501,1518,.365)]:
        piece=pair(mode)
        w,h=round(piece.width*s),round(piece.height*s)
        spr=piece.resize((w,h),L)
        b=np.array(spr)
        b[:,:,3]=(b[:,:,3]*np.clip((np.arange(h)[:,None]-18)/13,0,1)).astype('uint8')
        a.alpha_composite(Image.fromarray(b),(round(x-150*s),ground-h))
    return a
def valley(w,h,y):
    im=stock('whitebowl').convert('RGB')
    im=ImageOps.fit(im,(w,h),L,centering=(.01,.19))
    a=np.float32(im)
    Y,X=np.indices((h,w),dtype='f')
    sky=1-np.clip((Y-y+142)/224,0,1)
    a=a*(1.-sky[:,:,None]*.27)+np.array([39,68,139])*sky[:,:,None]*.27
    ground=Y-y-.056*X
    z=cv.resize(np.array(stock('breach').convert('L')),(w,h),interpolation=cv.INTER_AREA)
    b=np.array([207.,218.,242.])+(.083*(z.astype('f')-130))[:,:,None]
    b=b+(np.clip(.36-.001*ground,0,.68)*47.)[:,:,None]
    b+=(np.clip((Y-.39*X-h*.035)*.017,0,1)*-26)[:,:,None]
    a=np.where((ground+.025*z>0)[:,:,None],b,a)
    return Image.fromarray(np.uint8(np.clip(a,0,255))).convert('RGBA')
def cast(base,pts,n=6,a=99):
    layer=Image.new('RGBA',base.size)
    ImageDraw.Draw(layer).polygon(pts,fill=(46,56,109,a))
    base.alpha_composite(layer.filter(ImageFilter.GaussianBlur(n)))
def low(mode):
    im=valley(1272,762,176)
    for x,y,s in [(243,535,.73),(658,635,.925)]:
        cast(im,[(x-82*s,y-4),(x+295*s,y-2),(x-18,y+114),(x-594,y+107)],11,78)
        for l,r in ((-99,-13),(101,312)):
            cast(im,[(x+l*s-12,y-5),(x+r*s,y-6),(x+r*s-4,y+7),(x+l*s-27,y+4)],5,163)
        leg=Image.new('RGBA',(516,996))
        xo=274 if mode=='A' else 1013
        leg.alpha_composite(stock('windD_foot').crop((xo-150,0,xo+366,946)),(0,50))
        if s<.8:leg=tint(leg,(.77,.8,.91))
        leg=leg.resize((round(516*s),round(996*s)),L)
        im.alpha_composite(leg,(round(x-150*s),y-leg.height))
    return im
def stage(mode):
    im=valley(750,1000,709)
    cel=custom(mode)
    cast(im,[(321,898),(515,891),(288,954),(-169,968),(-71,938)],5,88)
    for x,y in ((340,898),(424,893)):cast(im,[(x-14,y-3),(x+68,y-3),(x+54,y+5),(x-25,y+6)],2,133)
    im.alpha_composite(cel.resize((557,835),L),(72,73))
    return im
def picture():
    sheet=Image.new('RGB',(1840,1210),'#edf0f6')
    pen=ImageDraw.Draw(sheet)
    def title(s,xy,z=22):pen.text(xy,s,font=ImageFont.truetype('fonts/msyh.ttc',z),fill='#202955')
    def box(im,x,y,w,h):
        sheet.paste(im.resize((w,h),L).convert('RGB'),(x,y))
    ref=Image.open(ROOT/'local-input/cover.jpg').convert('RGB')
    upright=ref.rotate(-21,center=(896,984),resample=Image.Resampling.BICUBIC)
    title('02     /     D        雪台    ·    两种包脚轮廓', (32,17),33)
    title('专辑封面   /   顺时针 21° 观察', (32,89),22)
    box(ref.crop((766,769,1026,1206)),32,132,190,320)
    box(upright.crop((740,773,1000,1210)),225,132,190,320)
    box(upright.crop((853,1063,951,1172)),32,464,383,426)
    box(ref,32,907,268,268)
    for i,t in enumerate(('A','B')):
        y=91+i*553
        title(t+('     贴踝短靴    /    靴口与浅紫腿色相接，窄腰块跟' if not i else '     高口礼鞋    /    踝下收口，深藕紫弧形跟'),(455,y),25)
        lo=low(t);stage1=stage(t)
        lo.convert('RGB').save(W/('fit_'+t+'_low.png'))
        stage1.convert('RGB').save(W/('fit_'+t+'_body.png'))
        box(lo,455,y+47,809,485)
        box(stage1,1275,y+47,364,485)
        box(stage1.crop((194,466,619,976)),1651,y+319,175,210)
        box(stage1,1651,y+47,175,233)
    sheet.save(R/'ShoeD.jpg',quality=97,subsampling=0)
if __name__=='__main__':picture()
