"""Re-expose the original glyphs. Their register, font and the underlying shots are unchanged."""
from binding import *
from press import block,mask,rail
from breeze import Breeze

def typeset(f,stop=0,master=True,boxes=None):
    buf=mask()
    def e(a,b):return rail.ease(a,b,f)
    def put(i,ch,x,y,w,h,k=1.,clip=(0.,0.,1.,1.)):
        w,h=max(1,round(w)),max(1,round(h))
        if boxes is not None:boxes[i]=(ch,round(x),round(y),w,h)
        if k<=0:return
        p=block(ch,w,h,'Bold' if min(w,h)<55 else 'Regular')
        l,t,r,b=[round(s*q) for s,q in zip(clip,[w,h,w,h])]
        if r<=l or b<=t:return
        stroke=p.crop((l,t,r,b))
        if k<1:stroke=stroke.point(lambda n:round(n*k))
        buf.paste(stroke,(round(x)+l,round(y)+t))
    if 305<=f<430:
        k=e(305,317)
        if k:ImageDraw.Draw(buf).line((121,295,round(121+346*k),295),255,2)
        put(1,'大',78,84+18*(1-k),191,187,k,(0,1-k,1,1))
        put(2,'地',277,74,205,208,1.,(0,1-e(327,334),.36,1))
        put(2,'地',277,74,205,208,1.,(.36,1-e(330,338),1,1))
        put(3,'の',117,327,47,41,e(341,348))
        put(4,'端',193,306,113,104,1.,(0,0,e(352,363),1))
        put(5,'に',330,353,46,44,e(376,383))
    if 441<=f<=555:
        x=stop+95.*(1.-e(430,475))
        k=e(444,453)
        put(6,'作',x+61,84+41*(1-k),117,125,k,(0,1-k,1,1))
        put(7,'り',x+211,114,47,93,e(481,488))
        for i,(ch,t) in enumerate(zip('ものの',[497,505,511])):
            q=e(t-5,t+3)
            put(i+8,ch,x+294+73*i,141,57,57,q,(0,0,q,1))
        put(11,'壁',x+43,272,519,449,1.,(0,0,e(512,521),.63))
        put(11,'壁',x+43,272,519,449,1.,(0,.63,e(515,524),1))
    if 585<=f<690:
        put(12,'そ',871,359,52,52,e(585,593))
        put(13,'の',935,359,52,52,e(610,617))
        d=e(618,629)
        put(14,'先',1032,234+28*(1-d),187,209,1.,(0,0,1,d))
        for i,(ch,t) in enumerate(zip('には',[650,659])):
            put(i+15,ch,1254+73*i,354,50,50,e(t-4,t+3))
    if 727<=f<815:
        hold=1-e(805,815)
        for i,(ch,t) in enumerate(zip('ただ',[732,756])):
            put(i+17,ch,1059+47*i,167,35,35,e(t-4,t+3)*hold)
        put(19,'終',1183,111,106,120,hold,(0,1-e(759,766),.383,1))
        put(19,'終',1183,111,106,120,hold,(.383,0,1,e(762,770)))
        for i,(ch,t) in enumerate(zip('わりが',[779,786,794])):
            k=e(t-3,t+3)
            put(i+20,ch,1321+53*i,171+10*(1-k),34,34,k*hold)
    if 797<=f<938:
        spread=e(861,895)
        h=e(797,808)
        put(23,'広',144-4*spread,166-4*spread,147+263*spread,122+142*spread,h,(0,0,h,1))
        for i,(ch,t) in enumerate(zip('がってると',[824,840,849,862,874])):
            q=e(t-4,t+4)
            x=315+63*i+(288+123*i)*spread
            small=ch=='っ'
            w=(44+47*spread)*(.70 if small else 1.)
            height=(44+48*spread)*(.58 if small else 1.)
            put(24+i,ch,x+(18 if small else 0),278+130*spread-height,w,height,q)
    if 938<=f<1086:
        put(29,'ず',344,212,41,41,e(938,946))
        put(30,'っ',400,231,32,23,e(948,954))
        put(31,'と',454,212,41,41,e(954,960))
        put(32,'信',523,144,151,149,1.,(0,1-e(959,965),.315,1))
        put(32,'信',523,144,151,149,1.,(.315,0,1,e(962,970)))
        for i,(ch,t) in enumerate(zip('じていた',[991,1003,1010,1016])):
            put(i+33,ch,704+63*i,216,41,41,e(t-3,t+4))
    return buf.tobytes()

def camera():
    # Assemble into Final05/Work only. The earlier .glsl files are read-only sources.
    assert lookout.beam.MOTION==WORK
    lookout.assemble()
    target=WORK/'sunprint.glsl'
    s=target.read_text(encoding='utf8')
    seam=(PART2/'正式04/slip.glsl').read_text(encoding='utf8')
    for a,b in [
        ('vec3 projectedSky(',seam+'\nvec3 projectedSky('),
        ('normal=mix(normal,restored,clear);','normal=mix(normal,restored,clear); if(f>1048.)normal=slip(p,normal);'),
        ('ink*exit*float(f>=710.)','ink*float(f>=710.)'),
        ('if(f>=802. && f<954.)','if(f>=797. && f<938.)'),
        ('e(922.,949.)','e(916.,938.)'),
        ('e(928.,951.)','e(914.,938.)'),
        ('rgb=mix(rgb,color,ink*retire);','if(f<815. && p.x>1000.)color=p.x>1300.?paper:(p.x<1170.?dark:mix(dark,paper,cut(.46,.54,shape)));\n   rgb=mix(rgb,color,ink*retire);'),
        ('}else if(f>=954.){\n   rgb=mix(rgb,dark,ink);','}else if(f>=938.){\n   rgb=mix(rgb,dark,ink*(1.-e(1056.,1086.)));')]:
        assert s.count(a)==1,a
        s=s.replace(a,b)
    target.write_text(s,encoding='utf8')
    cam=lookout.Camera(True)
    cam.art=Breeze()
    cam.ink=typeset
    return cam

if __name__=='__main__':
    c=camera()
    clip('Breath05B',264,1125,((c.draw(f),) for f in range(264,1125)))
