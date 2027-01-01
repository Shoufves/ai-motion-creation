"""Word groups follow the sung phrases, not synthetic per-kana timing."""
from door import block,Image,np
from functools import lru_cache
blue=(11,30,93)
paper=(255,253,242)
empty=bytes(1600*900*4)
def ease(a,b,v):
    t=max(0.,min(1.,(v-a)/(b-a)))
    return t*t*(3-2*t)
@lru_cache(128)
def letter(c,w,h):return block(c,w,h,'Bold' if h<72 else 'Regular')
@lru_cache(1)
def atlas():
    im=Image.new('L',(2560,512))
    for i,k in enumerate('青壁崖口出'):im.paste(letter(k,500,500),(6+512*i,6))
    return im
from pathlib import Path
import csv
with Path(__file__).resolve().parent.with_name('正式04_3').joinpath('时序核对提案.csv').open(encoding='utf-8-sig') as stream:
    timetable={int(t['组']):t for t in csv.DictReader(stream)}
assert len(timetable)==77
def cue(i):
    t=timetable[i]
    start,full,end=(int(t[k]) for k in ('拟入场门F','拟落定F','拟退净F'))
    # Release the last kana on the breath, before the wall's bottom stroke.
    return start,full,2724 if i==57 else end

def first(f):
    if f<1152 or f>=1571:return empty
    if 1362<=f<1493:return paint(f)
    return passage(f).tobytes()
def passage(f):
    im=Image.new('RGBA',(1600,900))
    def e(a,b):return ease(a,b,f)

    def stamp(word,x,y,h,space,col,vis=1.,gate=-500.,top=False,width=None):
        if vis<=0:return
        for i,ch in enumerate(word):
            w=width or h
            l=round(x+i*space)
            a=block(ch,w,h,'Bold' if h<=56 or (f>=1493 and h<90) else 'Regular')
            if gate>-499.:
                xx=np.arange(w)+l
                yy=np.arange(h)[:,None]+y
                side=xx+.299*yy if not top else yy+.074*xx
                mat=np.clip(.5+(side-gate)/5.,0.,1.)
                a=Image.fromarray((np.asarray(a)*mat).astype('u1'))
            if vis<1.:a=a.point(lambda v:round(v*vis))
            im.paste(col,(l,round(y)),a)
    ink=(6,17,71);milk=(255,254,244)
    if f<1259:
        # A row travels with the cloud bank, leaves in two whole breaths.
        u=e(1144,1170)
        v=e(1206,1238)
        x=123-31*u-68*v
        y=359-42*u-43*v
        stamp('ほころび',x,y,76,97,ink,e(1151,1164)*(1-e(1220,1234)))
        stamp('から',x+244,y+111+21*(1-e(1203,1220)),53,66,ink,e(1203,1220)*(1-e(1234,1246)))
    elif f<1385:
        x=102-15*e(1330,1379)
        c=milk if f<1330 else ink
        lift=23*(1-e(1284,1295))
        out=59+524*e(1368,1381)
        stamp('空の',x+13,172+lift,56,73,c,e(1284,1295),out,True)
        stamp('割',x,261,206,0,c,1.,max(out,502-253*e(1325,1340)),True,202)
        stamp('れ',x+218,379,78,0,c,e(1342,1352),out,True)
        stamp('目',x+319,289,166,0,c,e(1349,1360),out,True,122)
    elif f>=1493:
        for i,x,y,h,step in [(12,68,57,171,0),(13,237,139,64,0),(14,310,79,128,0),(15,439,137,54,59)]:
            start,full,end=cue(i)
            op=np.clip((f-start+1)/(full-start+1),0.,1.)*np.clip((end-f)/6.,0.,1.)
            stamp(timetable[i]['字组'],x,y+round((1-op)*14),h,step,(14,32,93),op)
    return im
def paint(f):
    img=passage(f) if 1362<=f<1385 else None
    def put(s,x,y,h,num,fade,color=paper,gap=None,vertical=False,offset=(0,0),width=None,gate=None):
        nonlocal img
        start,full,end=cue(num) if gate is None else gate
        if not start<=f<end:return
        a=ease(start-1,full,f)
        if num in (26,52):a=1.-(1.-a)**2
        b=ease(end-fade,end,f) if fade else 0.
        if img is None:img=Image.new('RGBA',(1600,900))
        dx,dy=offset
        for i,c in enumerate(s):
            m=letter(c,width or h,h)
            vis=a*(1-b)
            if vis<1:m=m.point(lambda p:round(p*vis))
            step=gap or int(h*1.17)
            tx=round(x+dx*(a+b-1)+(0 if vertical else i*step))
            ty=round(y+dy*(a+b-1)+(i*step if vertical else 0))
            img.paste(color,(tx,ty),m)
    # Carry the line from the slit to the snow, clear of the rotating shadow.
    lift=round(313*ease(1383,1422,f))
    put('を',557,392,55,8,9,blue)
    put('見',141,489-lift,115,9,16,blue,offset=(0,9))
    put('つけた',282,540-lift,61,10,15,blue,gap=73)
    put('時',507,486-lift,138,11,16,blue,offset=(-23,0))
    # A road that looks continuous in plan opens into two blind ends.
    put('ど',101,131,352,16,22,width=301,offset=(-62,0))
    put('こ',462,296,211,17,18,offset=(0,-49))
    put('へ',729,441,237,18,14,width=310,offset=(81,0))
    put('導',82,86,274,19,14,offset=(0,58))
    put('いて',381,257,81,20,15,gap=98)
    put('いる',380,362,81,21,18,gap=98)
    put('のか',439,486,109,22,16,gap=143,offset=(0,27))
    put('ぐちゃ',82,197,112,23,18,gap=121,offset=(31,0))
    put('ぐちゃ',178,332,112,24,16,gap=121,offset=(0,-64))
    put('の',331,491,77,25,6)
    put('道',438,462,219,26,4,offset=(67,-25))
    put('そっと',687,113,86,27,19,blue,gap=106,offset=(0,-28))
    put('手',723,215,159,28,15,blue,offset=(-39,0))
    put('引かれる',81,86,87,29,15,blue,gap=111,offset=(0,25))
    put('限',127,214,158,30,12,blue,offset=(53,0))
    put('り',309,295,68,31,8,blue)
    put('まだ',1031,143,79,32,18,blue,gap=106)
    put('進',1078,268,212,33,16,blue,offset=(0,49))
    put('もう',1311,407,78,34,14,blue,gap=89,offset=(-46,0))
    # A two-line impression crosses the cut into the garden.
    put('短',113,149,212,35,13,blue,width=172,offset=(18,0))
    put('くて',302,277,78,36,13,blue,gap=88,offset=(0,9))
    put('長',216,399,218,37,16,blue,width=354,offset=(-51,0))
    put('いような',289,638,57,38,16,blue,gap=76,offset=(34,0))
    put('旅',899,136,221,39,13,blue,offset=(0,-34))
    put('路',1146,143,208,40,13,blue,offset=(32,0))
    put('が',1383,270,75,41,13,blue)
    put('終',984,391,165,42,14,blue,offset=(0,29))
    put('わる',1165,489,61,43,14,blue,gap=76)
    put('時',1273,600,153,44,9,blue,offset=(-27,0))
    put('に',1445,694,53,45,7,blue)
    put('その',505,282,54,46,14,paper,gap=95,offset=(0,18))
    put('瞳',677,344,197,47,12,paper,width=201,offset=(0,-34))
    put('に',921,486,54,48,10,paper)
    put('迷路',110,41,138,49,17,blue,gap=179,offset=(-31,0))
    put('の',456,112,56,50,13,blue)
    put('外',332,381,153,51,13,blue,offset=(0,-24))
    put('の',511,462,61,52,5,blue)
    # In the sky the particles stay with the trailing stroke, the new line holds still.
    rail=round(915-226*ease(2622,2684,f))
    put('を',rail-54,286,57,54,17,offset=(0,19))
    put('見',rail+12,194,132,55,17,offset=(29,0))
    put('せられる',rail+167,257,59,56,16,gap=69)
    put('のなら',785,361,76,57,14,gap=98,offset=(0,-21))
    put('をまとう',1334,65,52,59,13,gap=63,vertical=True,offset=(0,25))
    put('世界で',1327,349,70,60,15,gap=79,vertical=True,offset=(0,19))
    put('の囲む',1187,569,64,62,21,blue,gap=66,offset=(12,0))
    put('世界で',1181,686,76,63,17,blue,gap=91,offset=(19,0))
    # A shared register across the change of scale at the cliff.
    put('この',780,119,60,64,12,gap=79,offset=(-31,0))
    put('身体',777,225,154,65,21,gap=176,offset=(0,26))
    put('が',1138,299,69,66,21)
    put('朽',787,412,152,67,14,offset=(36,0))
    put('ちても',969,503,61,68,11,gap=73,offset=(0,14))
    put('きっと',92,83,58,69,13,gap=83,offset=(25,-9))
    put('を探すよ',943,181,63,72,12,blue,gap=83,offset=(24,0))
    # Last breath on an unbroken horizon. The reflection outlives the type.
    put('声',84,107,158,73,18,blue,offset=(0,35))
    put('尽',266,118,122,74,16,blue,offset=(32,0))
    # Two compound groups keep their existing cells. Only the reveal times differ.
    put('き',411,178,62,75,15,blue)
    put('る',495,178,62,75,13,blue,gate=(3388,3395,3444))
    put('日',325,301,148,76,0,blue,offset=(0,31),gate=(3399,3406,3450))
    put('ま',504,371,64,77,0,blue,gate=(3416,3423,3450))
    put('で',594,371,64,77,0,blue,gate=(3434,3438,3450))
    return img.tobytes() if img else empty
