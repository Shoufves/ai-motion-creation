"""Moving type in camera coordinates. Word entries are performance cues, not syllable metadata."""
from press import *
import json

CUES=json.loads((OLD/'cues.json').read_text(encoding='utf-8-sig'))[:3]
assert [x['frame'] for x in CUES]==[293,578,954]
assert [x['text'] for x in CUES]==['大地の端に作りものの壁','その先にはただ終わりが広がってると','ずっと信じていた']


def typeset(f,stop=0,master=False):
    buf=mask()
    e=lambda a,b:rail.ease(a,b,f)
    def put(ch,x,y,w,h,k=1.,clip=(0.,0.,1.,1.),weight=None):
        if k<=0:return
        w,h=max(1,round(w)),max(1,round(h))
        p=block(ch,w,h,weight or ('Bold' if min(w,h)<55 else 'Regular'))
        l,t,r,b=[round(s*q) for s,q in zip(clip,[w,h,w,h])]
        if r<=l or b<=t:return
        stroke=p.crop((l,t,r,b))
        if k<1:stroke=stroke.point(lambda n:round(n*k))
        buf.paste(stroke,(round(x)+l,round(y)+t))
    def rule(x,y,end,h=2):
        if end>x:ImageDraw.Draw(buf).line((round(x),round(y),round(end),round(y)),255,h)

    if 293<=f<430:
        k=e(292,305)
        rule(121,295,121+346*k)
        put('大',78,84+18*(1-k),191,187,k,(0,1.-k,1,1))
        put('地',277,74,205,208,1.,(0,1.-e(306,316),.36,1))
        put('地',277,74,205,208,1.,(.36,1.-e(311,323),1,1))
        put('の',117,327,47,41,e(324,331))
        put('端',193,306,113,104,1.,(0,0,e(332,347),1))
        put('に',330,353,46,44,e(350,357))
    if 441<=f<=571:
        # Move the press with the end of the actual deck, not a guessed screen coordinate.
        x=stop+95.*(1.-e(430,475)) if master else stop
        k=e(442,450) if master else e(443,455)
        put('作',x+61,84+41*(1-k),117,125,k,(0,1-k,1,1))
        put('り',x+211,114,47,93,e(455,462))
        for i,t in enumerate('ものの'):
            q=e(459+6*i,467+6*i)
            put(t,x+294+73*i,141,57,57,q,(0,0,q,1))
        a=e(489,504)
        b=e(501,518)
        put('壁',x+43,272,519,449,1.,(0,0,a,.63))
        put('壁',x+43,272,519,449,1.,(0,.63,b,1))
    if 578<=f<697:
        put('そ',871,359,52,52,e(577,583))
        put('の',935,359,52,52,e(585,591))
        d=e(599,614)
        put('先',1032,234+28*(1-d),187,209,1.,(0,0,1,d))
        for i,ch in enumerate('には'):
            put(ch,1254+73*i,354,50,50,e(617+8*i,626+8*i))
    if 720<=f<802:
        for i,ch in enumerate('ただ'):
            put(ch,1059+47*i,167,35,35,e(722+8*i,730+8*i))
        put('終',1183,111,106,120,1.,(0,1-e(748,756),.383,1))
        put('終',1183,111,106,120,1.,(.383,0,1,e(750,759)))
        for i,ch in enumerate('わりが'):
            k=e(759+5*i,765+5*i)
            put(ch,1321+53*i,171+10*(1-k),34,34,k)
    if 802<=f<953:
        spread=e(861,895)
        h=e(801,816)
        # At first the word fits on a single lobe. The shadow then prints it at poster size.
        put('広',144-4*spread,166-4*spread,147+263*spread,122+142*spread,h,(0,0,h,1))
        for i,ch in enumerate('がってると'):
            q=e(818+7*i,825+7*i)
            x=315+63*i+(288+123*i)*spread
            small=ch=='っ'
            w=(44+47*spread)*(.70 if small else 1.)
            height=(44+48*spread)*(.58 if small else 1.)
            put(ch,x+(18 if small else 0),278+130*spread-height,w,height,q)
    if f>=954:
        put('ず',344,212,41,41,e(953,962))
        put('っ',400,231,32,23,e(961,968))
        put('と',454,212,41,41,e(966,974))
        put('信',523,144,151,149,1.,(0,1-e(970,980),.315,1))
        put('信',523,144,151,149,1.,(.315,0,1,e(975,988)))
        for i,ch in enumerate('じていた'):
            put(ch,704+63*i,216,41,41,e(982+6*i,990+6*i))
    return buf.tobytes()
