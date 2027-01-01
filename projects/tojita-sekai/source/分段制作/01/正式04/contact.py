"""B746: rebuild clean skin under the original illustration, then cast one shared rose."""
from botanical import *
from gaze import bez

def unprint():
    face=source("B3_eye")
    poly=stencil([(0,255),(386,255),(417,300),(630,320),(748,406),(774,528),
                  (835,650),(835,698),(758,689),(685,710),(556,722),(481,849),
                  (306,944),(-10,929)])
    poly=poly.filter(ImageFilter.GaussianBlur(3))
    tile=np.asarray(face)[273:461,673:795].copy()
    tile=tile[24:136,:]
    paper=Image.fromarray(np.tile(tile,(9,14,1))[:H,:W])
    strokes=[
        ((16,255),(2,273),(-8,296),(-21,303),.9),
        ((67,255),(49,293),(24,329),(-9,362),.8),
        ((174,255),(113,348),(29,445),(-6,471),1.55),
        ((194,255),(116,340),(41,430),(-5,466),1.14),
        ((273,255),(218,370),(162,476),(-8,634),1.4),
        ((280,255),(260,343),(93,558),(21,633),.91),
        ((336,255),(288,490),(193,705),(27,896),1.24),
        ((355,255),(326,405),(251,547),(170,722),1.46),
        ((416,787),(380,907),(344,942),(301,968),.95)
    ]
    layer=Image.new("L",(4*905,4*H))
    d=ImageDraw.Draw(layer)
    for *p,width in strokes:
        pts=bez(p)
        for j,(a,b) in enumerate(zip(pts,pts[1:])):
            d.line([tuple(a*4),tuple(b*4)],fill=197 if width<1.0 else 228,
                   width=max(1,round(4*width*(1-.7*(j/160)**2))))
    m=layer.resize((905,H),NEAR)
    paper.paste("#172855",(0,0,905,H),m)
    face.paste(paper,(0,0),poly)
    return face

def cast(face,x0=73,y0=727,scale=1.22,degrees=3.1):
    # One perspective-independent print, small refraction at the part in the hair.
    y,x=np.mgrid[:H,:W].astype("f")
    shell=(x-331+.38*(y-301))
    u=x+7*np.exp(-((shell+4)/13)**2)+35*np.maximum((x-695)/195,0)**2
    v=y+18*np.exp(-((shell+13)/21)**2)-27*np.maximum((x-718)/228,0)**2
    a=degrees*pi/180
    srcu=(cos(a)*(u-x0)+sin(a)*(v-y0))/scale+531
    srcv=(-sin(a)*(u-x0)+cos(a)*(v-y0))/scale+546
    src=np.asarray(stem())
    coeff=src[:,:,3].astype("f")*.0039215686
    # Keep vein detail and the small individual stamens in transmission.
    r,g,b=src[:,:,:3].astype("f").transpose(2,0,1)
    gold=np.clip((g-b-18)/63.,0,1)
    coeff*=np.clip(1.-.49*gold-.08*(g-120)/128,.0,1.)
    for j in range(22):
        th=j*2.399
        pt=(531+round((22+9*(j%3))*cos(th)),546+round((22+9*(j%3))*sin(th)))
        cv2.line(coeff,(531,546),pt,.60,2,cv2.LINE_AA)
        cv2.circle(coeff,pt,2,.49,-1)
    field=cv2.remap(coeff,srcu,srcv,cv2.INTER_LINEAR)
    noise=np.random.default_rng(745)
    rough=noise.normal(0.,1.1,field.shape).astype("f")
    field=cv2.remap(field,x+rough,y+rough*.8,cv2.INTER_LINEAR)
    field=cv2.GaussianBlur(field,(0,0),1.12)
    field=np.clip(field,0,1)*(1.-np.clip((x-801)/122,0,1))
    color=np.float32(face)
    cool=np.array([.114,.202,.432])
    density=.85+.14*np.exp(-((y-670)/251)**2)
    lit=color*(1.-(1.-cool)*(density*field)[:,:,None])
    lit+=rough[:,:,None]*5.9*field[:,:,None]
    return Image.fromarray(np.uint8(np.clip(lit,0,255))),Image.fromarray(np.uint8(255*field))

if __name__=="__main__":
    clear=unprint()
    clear.save(ART/"B3_clear.png")
    fresh,shadow=cast(clear)
    fresh.save(ART/"B3_contact.png")
    shadow.save(ART/"B3_shadow.png")
    contact=Image.new("RGB",(1600,900))
    for i,p in enumerate([source("B3_eye"),fresh,clear,cast(clear,55,704,1.19,-.2)[0]]):
        contact.paste(p.resize((800,450),NEAR),((i%2)*800,(i//2)*450))
    contact.save(ART/"B3_shadow_compare.jpg",quality=95,subsampling=0)
