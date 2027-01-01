"""B / The photosensitive sky. Nine independent composition studies, not motion output."""
from press import *

NIGHT="#060c4b"
LAPIS="#193594"
PALE="#ceddef"
SILVER="#f8f7f1"
RAILB=['0a154e','fbf9f1','203a94','b7cade','091448','4f689d','ff7787',
       'fffcf7','738dc8','273f83','6bbdad']

@lru_cache(maxsize=1)
def stem():
    im=np.float32(load("Stem").convert("RGB"))
    r,g,b=im.transpose(2,0,1)
    spill=np.minimum(r,b)-g
    a=np.clip((245-spill)/203,0,1)
    out=np.clip((im-np.array([255,0,255])*(1.-a[:,:,None]))/np.maximum(.03,a[:,:,None]),0,255)
    out[:,:,0]=np.minimum(out[:,:,0],np.maximum(out[:,:,1]+125.,0.))
    out[:,:,2]=np.minimum(out[:,:,2],np.maximum(out[:,:,1]+69.,0.))
    return Image.fromarray(np.uint8(np.dstack((out,a*255))))

def rose(x,y,s):
    return lift(stem(),(531,546),x,y,s)

def origin(tip=1463):
    p=source('Lens')
    # Retouch the baked-in two-car stand-in, then project the same three-car model on the bridge.
    a=stencil([(1296,455),(1381,430),(1409,424),(1448,429),(1456,460),(1298,498)])
    a=a.filter(ImageFilter.GaussianBlur(2.0))
    bg=p.crop((1297,381,1457,405))
    p.paste(bg.resize((160,98),NEAR),(1297,401),a.crop((1297,401,1457,499)))
    ImageDraw.Draw(p).line((1295,498,1459,459),fill="#c3c9df",width=2)
    t=railway(73,.02,.045,45,rail.point(rail.run(73)-15,0,1.7),lens=2.5,roll=0,palette=RAILB,cars_only=True)
    t=t.crop(t.getbbox()).resize((359,37),NEAR)
    col=ink(t,"#abb5d0","#e6e6ef")
    col.putalpha(t.getchannel('A'))
    col=col.rotate(13.5,Image.Resampling.BICUBIC,expand=True)
    v=Image.new("RGBA",SIZE)
    v.paste(col,(tip-col.width,round(461-(tip-1445)*.238-28)))
    alpha=np.array(v.getchannel("A"))
    alpha[:,:1044]=0
    alpha[:,1073:1169]=0
    alpha[:,1229:1291]=0
    alpha[:,1562:]=0
    p.paste(v,(0,0),Image.fromarray(alpha))
    s=rose(495,523,.408)
    d=ImageDraw.Draw(p)
    d.line((343,683,284,736,212,860,137,912),NIGHT,6)
    pasted(p,s,(0,0))
    return p

def circle(x,y,r):
    buf=mask()
    ImageDraw.Draw(buf).ellipse((x-r,y-r,x+r,y+r),fill=255)
    return buf

def floorplan():
    a=ink(source('district'),NIGHT,"#7d94ca",12,245)
    b=ink(source("district"),"#b1bbca",PAPER,42,251)
    arc=circle(1260,317,722)
    im=Image.composite(b,a,arc)
    t=train_rgb(512,.22,1.5707,104,-5,0,0,.17,RAILB)
    # Keep the lettering aligned with the projected buffer at the end of the railway.
    xstop=np.max(np.where(np.asarray(t)[:,:,3]>185)[1])
    white=ink(source("district"),"#dce3ea","#f8f8f3")
    im.paste(white,(0,0),stencil([(xstop+25,0),(W,0),(W,H),(xstop+25,H)]))
    d=ImageDraw.Draw(im)
    d.rectangle((xstop+14,0,xstop+30,H),fill=NIGHT)
    d.rectangle((xstop+8,0,xstop+12,H),fill=PINK)
    im.paste(t,(0,0),t)
    glyph(im,"作",xstop+61,84,117,125,NIGHT)
    glyph(im,"り",xstop+211,114,47,93,NIGHT)
    line(im,"ものの",xstop+294,141,57,15,NIGHT)
    glyph(im,"壁",xstop+43,272,519,449,NIGHT)
    return im

def commute():
    # The train is viewed from a second viaduct; the remote service road is below it.
    p=city()
    y,x=np.mgrid[:H,:W]
    m=Image.fromarray(np.uint8(255*np.clip((y-506)/64,0,1)*np.clip((x-859)/146,0,1)))
    p.paste(ImageOps.mirror(city()),(0,0),m)
    fog=Image.fromarray(np.uint8(np.clip((y-499)/260,0,1)*203))
    p.paste(SILVER,(0,0,W,H),fog)
    t=train_rgb(288,-.34,.19,78,-24,0,10,-.075,RAILB)
    c=tonal(p,NIGHT,"#445c9c",.85,48,252)
    # Each opening in the foreground becomes a sliver of light on the train.
    shade=stencil([(0,0),(668,0),(228,H),(0,H)])
    p.paste(c,(0,0),shade.filter(ImageFilter.GaussianBlur(1.5)))
    for left,w in [(892,155),(1157,96),(1324,56)]:
        slat=stencil([(left,0),(left+w,0),(left+w-441,H),(left-441,H)])
        haze=Image.fromarray(np.uint8(255*np.clip((y-120)/940,0.,1.)))
        a=ImageChops.multiply(slat,haze).filter(ImageFilter.GaussianBlur(3))
        p.paste(c,(0,0),a)
        col=ink(t,NIGHT,"#7f96d8",0,255)
        t.paste(col,(0,0),ImageChops.multiply(slat,t.getchannel("A")))
    glyph(p,"大",78,84,191,187,PAPER)
    glyph(p,"地",277,74,205,208,PAPER)
    glyph(p,"の",117,327,47,41,PAPER)
    glyph(p,"端",193,306,113,104,PAPER)
    glyph(p,"に",330,353,46,44,PAPER)
    ImageDraw.Draw(p).line((121,295,467,295),PAPER,2)
    pasted(p,t,(0,0))
    return p

def wheel():
    p=blank("#dee4ed")
    p.paste(city(),(0,0),Image.fromarray(np.uint8(np.clip((553-np.mgrid[:H,:W][0])/87,0.,1.)*255)))
    t=train_rgb(217,-.30,-.1,10,-6.2,0,1.1,.08,RAILB)
    pasted(p,t,(0,0))
    lit=ink(p,"#112365",PAPER,16,208)
    dark=ink(p,NIGHT,"#4863a2",10,230)
    aperture=stencil([(98,0),(891,0),(1323,H),(293,H)])
    p=Image.composite(lit,dark,aperture)
    petal=load("petal1")
    pasted(p,petal.rotate(11,expand=True),(519,447),(148,83))
    return p

def beacon():
    p=source("Beam")
    # Partial penumbra diverges from the same source as the cone.
    shadow=stencil([(420,494),(W,128),(W,504),(420,549)])
    solid(p,"#15318b",shadow.point(lambda z:z*.4))
    body=rose(423,527,.111)
    d=ImageDraw.Draw(p)
    d.line((381,571,365,612,400,660,397,740),NIGHT,width=3)
    d.polygon([(390,647),(365,639),(384,662),(400,663)],fill=NIGHT)
    d.polygon([(398,719),(411,688),(434,683),(422,705)],fill=NIGHT)
    pasted(p,body,(0,0))
    line(p,"その",871,359,52,12,NIGHT)
    glyph(p,"先",1032,234,187,209,NIGHT)
    line(p,"には",1254,354,50,23,NIGHT)
    return p

def face():
    p=source('B3_eye')
    # Sightline and detached petal bracket a slender typeset after-image.
    line(p,"ただ",1059,167,35,12,SILVER)
    glyph(p,"終",1183,111,106,120,SILVER)
    line(p,"わりが",1321,171,34,19,SILVER)
    return p

def valley_mask():
    p=np.asarray(source("Valley"))
    # The matte follows the skyline, while the buttress and terrace remain in front.
    y,x=np.mgrid[:H,:W]
    a=np.clip((39.-p[:,:,0].astype("f"))/24.,0.,1.)
    a*=np.clip((782-y)/89.,0.,1.)
    a*=np.clip((x-48-.14*y)/4.,0.,1.)
    return Image.fromarray(np.uint8(a*255))

def expose(phase):
    base=source("Valley")
    sky=cloud()
    plate=valley_mask()
    y,x=np.mgrid[:H,:W]
    # The light and cast shadow are displaced only on the vertical corrugations of the wall.
    fold=np.zeros(SIZE[::-1],dtype='f')
    stops=[(483,515,-19),(832,929,62),(1318,1387,30)]
    line_x=x+.044*(800-y)
    for l,r,t in stops:
        fold+=np.clip((line_x-l)/1.4,0,1)*np.clip((r-line_x)/1.4,0,1)*t
    if phase==1:
        pan=rose(931,322,1.30)
        a=np.float32(pan.getchannel("A"))
        a=cv2.remap(a,(x+fold).astype('f'),(y-fold*.36).astype('f'),cv2.INTER_CUBIC)
        a=cv2.GaussianBlur(a,(0,0),2.6)
        flower=Image.fromarray(np.uint8(np.clip(a,0,255)))
        light=circle(1370,226,1123)
        surface=tonal(sky,"#879ddf","#fffdf9",.5)
        dark=ink(sky,"#020643","#193586",32,252)
        surface.paste(dark,(0,0),flower)
        light=light.filter(ImageFilter.GaussianBlur(5))
        matte=ImageChops.multiply(light,plate)
        base.paste(surface,(0,0),matte)
        for l,r,t in stops:
            track=stencil([(l-35,0),(r-35,0),(r+5,H),(l+5,H)])
            toned=tonal(base,NIGHT,"#839bd8",.61)
            base.paste(toned,(0,0),ImageChops.multiply(track,matte))
    else:
        if phase==2:
            sky=tonal(sky,"#113491","#f6faef",.40)
        else:
            sky=ink(sky,"#bfcee4","#f9f9f6",80,225)
        base.paste(sky,(0,0),plate)
        line(base,"ずっと",344,212,41,14,NIGHT)
        glyph(base,"信",523,144,151,149,NIGHT)
        line(base,"じていた",704,216,41,22,NIGHT)
    heroine(base,641,760,125)
    return base

def silverprint():
    p=ink(source('Valley'),"#f0eee4","#233665")
    shape=rose(1392,720,2.74)
    leaf=shape.getchannel("A")
    tint=ink(cloud(),NIGHT,"#344d92",116,250)
    p.paste(tint,(0,0),leaf)
    glyph(p,"広",140,162,410,264,NIGHT)
    split=blank(NIGHT)
    split.paste(SILVER,(0,0,W,H),leaf)
    hit=mask()
    for i,c in enumerate("がってると"):
        b=block(c,65,52,"Regular") if c=="っ" else block(c,91,92,"Regular")
        hit.paste(b,(603+186*i+(18 if c=="っ" else 0),408-b.height))
    p.paste(split,(0,0),hit)
    ImageDraw.Draw(p).line((414,445,1465,445),PINK,3)
    return p

def nine():
    return [(65,origin()),(217,wheel()),(357,commute()),(510,floorplan()),(642,beacon()),
            (746,face()),(829,expose(1)),(898,silverprint()),(1017,expose(2))]

if __name__=="__main__":
    sheet("B",nine())
