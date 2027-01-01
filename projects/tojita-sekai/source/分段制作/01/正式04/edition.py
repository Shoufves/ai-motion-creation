"""A / Reprinted weather. A contact sheet built from the city, train and cloud plates."""
from press import *

INKA="#132861"
VERM="#ed452e"
WHITE="#faf9f7"
COBALT="#1436cf"
RAILA=["102262","fcfaf6","173cdd","c2cced","142e9c","9cabdf","f4543e",
       "fffefb","3e62ea","2744bd","b2c7db"]

def perforate(x, width, tilt, period=57, bite=19, edge=1):
    y,u=np.mgrid[:H,:W]
    d=u-x-tilt*y
    step=np.mod(y+tilt*(u-x),period)<period/2
    t=np.minimum(d-bite*step*(edge<0),width-d-bite*step*(edge>0))
    return Image.fromarray(np.uint8(np.clip(t+.5,0,1)*255))

def window():
    # The glass, not the horizon outside, carries the printed sky.
    p=source("Carriage")
    lab=np.float32(p)
    win=np.uint8((lab[:,:,2]-lab[:,:,0]>60)&(lab[:,:,0]<80))
    c,l,stats,_=cv2.connectedComponentsWithStats(win,connectivity=8)
    train=cloud()
    m=mask()
    for i in range(1,c):
        x,y,w,h,n=stats[i]
        if n<1200 or y>475 or h<67:
            continue
        a=cv2.morphologyEx(np.uint8(l==i),cv2.MORPH_CLOSE,np.ones((7,7),'uint8'))
        contours=cv2.findContours(a,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0]
        tmp=np.zeros_like(a)
        cv2.drawContours(tmp,contours,-1,255,cv2.FILLED)
        m=ImageChops.lighter(m,Image.fromarray(tmp))
    # Keep each pane's hand-painted outline. A single new cloud will be registered in every window.
    m=ImageChops.lighter(m,stencil([(0,0),(745,0),(951,111),(963,491),(411,561),(0,605)]))
    m=ImageChops.lighter(m,stencil([(1107,277),(1255,383),(1264,471),(1108,501)]))
    m=ImageChops.lighter(m,stencil([(1361,444),(1395,455),(1397,480),(1363,478)]))
    p.paste(COBALT,(0,0,W,H),m)
    for x,y,w,h in [(0,0,1031,692),(1081,257,223,277),(1350,407,79,93)]:
        r=ink(train,COBALT,WHITE,122,203).resize((w,h),NEAR)
        p.paste(r,(x,y),m.crop((x,y,x+w,y+h)))
    return p

def departure():
    y,x=np.mgrid[:H,:W]
    p=city()
    low=Image.fromarray(np.uint8(np.clip((y-498)/70,0,1)*255))
    solid(p,"#f2f2f4",low)
    shade=perforate(1190,232,-.39,64,27)
    p.paste(ink(p,INKA,COBALT),(0,0),shade)
    t=train_rgb(204,-.04,.076,48,4,0,4.4,-.135,RAILA)
    pasted(p,t,(0,0))
    leaf=lift(load("petal0"),(298,232),445,388,.122)
    pasted(p,leaf,(0,0))
    return p

def mapprint():
    t=train_rgb(344,.81,1.55,84,-10,0,2,.29,RAILA)
    b=source("district")
    a=ink(b,"#8293ac","#f7f6f3")
    m=ink(b,INKA,"#788ddf")
    p=Image.composite(m,a,perforate(452,320,-.362,34,12))
    d=ImageDraw.Draw(p)
    d.polygon([(982,0),(W,0),(W,466),(815,466)],fill=PAPER)
    glyph(p,"大",983,68,184,200,INKA)
    glyph(p,"地",1180,68,203,202,INKA)
    glyph(p,"の",1412,209,54,58,INKA)
    glyph(p,"端",1193,298,169,123,INKA)
    glyph(p,"に",1381,355,55,53,INKA)
    d.line((1172,283,1580,283),fill=VERM,width=2)
    pasted(p,t,(0,0))
    return p

def relief():
    # A single cut in the plate becomes a cut in the big printed character.
    p=ink(source('district'),INKA,"#4366c4",62,241)
    tile=ink(cloud(),COBALT,WHITE,124,230)
    for x,y in [(114,-548),(-57,130),(-238,808)]:
        a=tile.resize((1000,625),NEAR)
        p.paste(a,(x,y))
    edge=perforate(1052,1400,-.283,60,24,-1)
    solid(p,PAPER,edge)
    glyph(p,"作",1081,124,145,143,INKA)
    glyph(p,"り",1247,164,45,91,INKA)
    line(p,"ものの",1328,197,58,12,INKA)
    glyph(p,"壁",970,326,542,451,INKA)
    d=ImageDraw.Draw(p)
    d.line((952,294,1549,294),fill=VERM,width=3)
    return p

def printer():
    p=source("Press")
    d=ImageDraw.Draw(p)
    d.line((0,866,882,866),fill=INKA,width=4)
    heroine(p,508,867,117)
    line(p,"その",1322,394,42,10,INKA)
    glyph(p,"先",1313,461,196,179,INKA)
    line(p,"には",1417,666,41,14,INKA)
    return p

def back():
    p=source("Backlight")
    glyph(p,"た",973,461,99,101,INKA)
    glyph(p,"だ",1112,460,101,105,INKA)
    return p

def eyes():
    p=source("A3_eye")
    glyph(p,"終",86,453,284,251,INKA)
    line(p,"わりが",382,632,60,14,INKA)
    ImageDraw.Draw(p).line((67,606,588,606),fill=VERM,width=2)
    return p

def runout():
    p=blank(COBALT)
    t=cloud()
    for i,x in enumerate([-434,172,778,1384]):
        band=perforate(x,448,-.31,40,14,-1)
        q=blank(COBALT)
        c=t.crop((492,0,1330,900)).resize((838,1220),NEAR)
        q.paste(c,(x-312,-263+i*76))
        p.paste(q,(0,0),band)
    a=mask()
    glyph(a,"広",58,167,509,412,255)
    for i,ch in enumerate("がってると"):
        h=72 if ch=="っ" else 104
        glyph(a,ch,632+181*i,558-h,110 if ch!="っ" else 80,h,255)
    colors=blank(PAPER)
    colors.paste(INKA,(0,0,W,H),p.convert("L").point(lambda v:255 if v>=144 else 0))
    p.paste(colors,(0,0),a)
    return p

def end():
    p=blank()
    y,x=np.mgrid[:H,:W]
    city_plate=city()
    city_plate=ImageOps.mirror(city_plate.crop((0,0,1590,575))).resize((1700,626),NEAR)
    p.paste(city_plate,(0,352))
    alpha=Image.fromarray(np.uint8(np.clip((y-363)/118,0,1)*255))
    p=Image.composite(p,blank(),alpha)
    # All skies, but not the city, have advanced one register.
    t=cloud()
    cut=stencil([(0,0),(W,0),(W,493),(0,242)])
    p.paste(t,(0,0),cut)
    rule=perforate(1171,201,-.28,42,20)
    p.paste(ink(p,INKA,COBALT),(0,0),rule)
    ground(p,[(-20,825),(801,825),(801,880),(65,901),(-20,918)],True)
    heroine(p,701,826,182)
    line(p,"ずっと",159,466,56,8,INKA)
    glyph(p,"信",365,389,216,205,INKA)
    line(p,"じていた",588,499,51,17,INKA)
    return p

def nine():
    return [(60,window()),(211,departure()),(360,mapprint()),(504,relief()),(628,printer()),
            (709,back()),(773,eyes()),(883,runout()),(1016,end())]

if __name__=="__main__":
    sheet("A",nine())
