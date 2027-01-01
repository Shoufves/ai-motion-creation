from blue import *
from functools import lru_cache
from math import sin,pi
from figure import s

with (ROOT/'分段制作/歌词时间轴/全曲逐行.csv').open(encoding='utf-8-sig') as fh:
    lyrics={int(k['原文行']):(int(k['起帧30fps']),k['原文'].rstrip('，。')) for k in csv.DictReader(fh)}
assert [lyrics[i][0] for i in range(3,13)]==[954,1144,1493,1566,1846,2158,2434,2739,2992,3346]
navy=(9,20,76);blue=(11,61,180);white=(252,251,244);rose=(236,105,142)
empty=bytes(1600*900*4)
def old(f,wh):
    if f>=1055:return bytes(wh[0]*wh[1]*4)
    import caption
    mask=np.frombuffer(caption.typeset(f,0,True),'u1').reshape(900,1600)
    a=np.empty((wh[1],wh[0],4),'u1');a[:,:,:3]=[6,12,75]
    a[:,:,3]=cv.resize(mask,wh)*(1.-s(1025,1055,f))
    return a.tobytes()
def compose(f):
    from press import block
    a=None
    def e(x,y):return s(x,y,f)
    def put(ch,x,y,w,h=None,col=navy,t=1.,reveal=1.,dir=0):
        nonlocal a
        if t<=.001 or reveal<=0:return
        if a is None:a=Image.new('RGBA',(1600,900))
        w,h=round(w),round(h or w)
        m=block(ch,w,h,'Bold' if min(w,h)<60 else 'Regular')
        l,u,r,d=(0,0,w,h)
        if dir==0:r=round(w*reveal)
        if dir==1:u=round(h*(1-reveal))
        if dir==2:l=round(w*(1-reveal))
        if dir==3:d=round(h*reveal)
        if r<=l or d<=u:return
        glyph=m.crop((l,u,r,d))
        if t<1:glyph=glyph.point(lambda v:round(v*t))
        sprite=Image.new('RGBA',glyph.size,col)
        sprite.putalpha(glyph)
        a.alpha_composite(sprite,(round(x)+l,round(y)+u))
    def row(text,x,y,w,gap,col,t=1.,show=1.,vertical=False):
        for i,ch in enumerate(text):
            off=i*gap
            z=.71 if ch in 'っゃゅょ' else 1
            put(ch,x+(off if not vertical else 0),y+(off if vertical else 0)+w*(1-z),w*z,w*z,col,t,max(0,min(1,show*len(text)-i)),3 if vertical else 0)
    if 1144<=f<1259:
        a1=1-e(1235,1255)
        row('ほころび',127,190,63,85,navy,a1,e(1143,1174))
        row('から',382,276,44,64,navy,a1*e(1174,1187))
    if 1259<=f<1329:
        t=1-e(1319,1329)
        row('空の',120,127,54,68,white,t*e(1258,1267))
        put('割',103,222,218,223,white,t,e(1263,1275),1)
        put('れ',350,356,72,79,white,t*e(1274,1281))
        put('目',458,251,126,183,white,t,e(1275,1289),3)
    if 1493<=f<1561:
        k=1-e(1545,1561)
        put('歩',109,93,198,213,navy,k,e(1492,1505),1)
        put('き',339,227,55,67,navy,k*e(1503,1510))
        put('出',429,177,111,119,navy,k,e(1505,1517),3)
        row('して',572,230,52,62,navy,k*e(1516,1526))
    if 1653<=f<1745:
        k=e(1653,1662)*(1-e(1720,1745))
        row('どこへ',1011,177,66,86,navy,k,e(1653,1670))
    if 1773<=f<1841:
        k=e(1773,1785)*(1-e(1822,1841))
        put('道',1241,173,205,215,navy,k,e(1774,1790),1)
    if 1866<=f<1947:
        k=1-e(1925,1947)
        row('そっと',125,38,51,61,navy,k,e(1866,1882))
    if 2010<=f<2112:
        k=e(2010,2023)*(1-e(2081,2112))
        row('まだ',178,90,53,66,white,k)
        put('進',331,38,121,125,white,k,e(2018,2034),3)
        row('もう',493,89,48,65,white,k,e(2031,2048))
    if 2158<=f<2308:
        k=e(2200,2212)*(1-e(2280,2308))
        x=560+38*(1-e(2158,2222))
        put('短',x,348,114,121,navy,k,e(2197,2215),1)
        row('くて',x+136,419,46,58,navy,k*e(2211,2222))
        put('長',x+287,353,179,107,navy,k,e(2218,2231))
        row('い',x+481,417,47,55,navy,k*e(2231,2240))
        row('ような',x+104,492,43,57,navy,k,e(2233,2247))
        put('旅',x+295,479,98,106,navy,k*e(2240,2250))
        put('路',x+407,483,107,100,navy,k*e(2244,2255))
    if 2360<=f<2426:
        k=e(2360,2372)*(1-e(2404,2426))
        row('終わる時に',195,157,61,74,navy,k,e(2362,2387),True)
    if 2434<=f<2557:
        k=1-e(2535,2557)
        row('その瞳に',518,210,52,64,white,k,e(2434,2463))
        row('迷路の外の',520,303,45,53,white,k,e(2467,2493))
        put('青',809,215,338,387,white,k,e(2485,2505),3)
        put('を',1176,530,63,68,white,k*e(2506,2516))
    if 2606<=f<2664:
        k=1-e(2652,2664)
        row('見せられるのなら',735,697,52,66,navy,k,e(2606,2626))
    if 2739<=f<2866:
        k=e(2739,2750)*(1-e(2846,2866))
        put('壁',1161,96,227,224,white,k,e(2739,2758),3)
        row('をまとう',1408,276,41,54,white,k,e(2758,2776),True)
        row('世界で',1216,379,61,75,white,k,e(2782,2809),True)
    if 2874<=f<2967:
        k=1-e(2951,2967)
        put('崖',155,165,178,185,white,k,e(2874,2891),1)
        row('の囲む',355,286,51,65,white,k,e(2890,2905))
        row('世界で',161,385,58,72,white,k,e(2907,2923))
    if 2992<=f<3112:
        k=1-e(3093,3112)
        row('この',178,205,60,80,white,k,e(2992,3006))
        row('身体',363,97,176,201,white,k,e(3006,3027))
        row('が朽ちても',803,201,59,71,white,k,e(3026,3055))
    if 3120<=f<3203:
        k=1-e(3182,3200)
        row('きっと',322,114,48,62,white,k,e(3120,3132))
        put('出',314,212,294,275,white,k,e(3131,3146),1)
        # The opening itself completes the word, even with the type pass disabled.
        row('を探すよ',1451,277,54,72,white,k,e(3144,3162),True)
    return a.tobytes() if a else empty
