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
import door
carry=door.words
def first(f):
    if not 1341<=f<1456:return carry(f)
    return paint(f)
def paint(f):
    img=None
    if 1341<=f<1456:img=Image.frombytes('RGBA',(1600,900),carry(f))
    def put(s,x,y,h,start,dwell,end,color=paper,gap=None,vertical=False,offset=(0,0),width=None):
        nonlocal img
        if not start<=f<end:return
        a=ease(start-1,start+7,f)
        b=ease(dwell,end,f)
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
    lift=round(313*ease(1370,1413,f))
    put('を',557,392,55,1341,1368,1382,blue)
    put('見',141,489-lift,115,1358,1416,1432,blue,offset=(0,9))
    put('つけた',282,540-lift,61,1372,1425,1440,blue,gap=73)
    put('時',507,486-lift,138,1398,1433,1456,blue,offset=(-23,0))
    # A road that looks continuous in plan opens into two blind ends.
    put('ど',101,131,352,1575,1625,1647,width=301,offset=(-62,0))
    put('こ',462,296,211,1586,1632,1650,offset=(0,-49))
    put('へ',729,441,237,1594,1639,1653,width=310,offset=(81,0))
    put('導',82,86,274,1637,1701,1715,offset=(0,58))
    put('いて',381,257,81,1655,1711,1726,gap=98)
    put('いる',380,362,81,1671,1719,1737,gap=98)
    put('のか',439,486,109,1694,1732,1748,gap=143,offset=(0,27))
    put('ぐちゃ',82,197,112,1741,1800,1818,gap=121,offset=(31,0))
    put('ぐちゃ',178,332,112,1753,1804,1820,gap=121,offset=(0,-64))
    put('の',331,491,77,1772,1811,1825)
    put('道',438,462,219,1780,1828,1846,offset=(67,-25))
    put('そっと',687,113,86,1844,1903,1922,blue,gap=106,offset=(0,-28))
    put('手',723,215,159,1878,1932,1947,blue,offset=(-39,0))
    put('引かれる',81,86,87,1913,1973,1988,blue,gap=111,offset=(0,25))
    put('限',127,214,158,1955,1997,2009,blue,offset=(53,0))
    put('り',309,295,68,1968,1997,2011,blue)
    put('まだ',1031,143,79,2004,2062,2080,blue,gap=106)
    put('進',1078,268,212,2036,2114,2130,blue,offset=(0,49))
    put('もう',1311,407,78,2065,2120,2134,blue,gap=89,offset=(-46,0))
    # A two-line impression crosses the cut into the garden.
    put('短',113,149,212,2156,2259,2272,blue,width=172,offset=(18,0))
    put('くて',302,277,78,2182,2259,2272,blue,gap=88,offset=(0,9))
    put('長',216,399,218,2213,2278,2294,blue,width=354,offset=(-51,0))
    put('いような',289,638,57,2235,2278,2294,blue,gap=76,offset=(34,0))
    put('旅',899,136,221,2271,2359,2372,blue,offset=(0,-34))
    put('路',1146,143,208,2282,2359,2372,blue,offset=(32,0))
    put('が',1383,270,75,2298,2359,2372,blue)
    put('終',984,391,165,2321,2398,2412,blue,offset=(0,29))
    put('わる',1165,489,61,2336,2398,2412,blue,gap=76)
    put('時',1273,600,153,2371,2414,2434,blue,offset=(-27,0))
    put('に',1445,694,53,2384,2414,2434,blue)
    put('その',505,282,54,2435,2493,2507,paper,gap=95,offset=(0,18))
    put('瞳',677,344,197,2452,2499,2511,paper,width=201,offset=(0,-34))
    put('に',921,486,54,2475,2499,2511,paper)
    put('迷路',110,41,138,2504,2568,2585,blue,gap=179,offset=(-31,0))
    put('の',456,112,56,2535,2577,2590,blue)
    put('外',332,381,153,2542,2577,2590,blue,offset=(0,-24))
    put('の',511,462,61,2561,2581,2595,blue)
    # In the sky the particles stay with the trailing stroke, the new line holds still.
    rail=round(915-226*ease(2622,2684,f))
    put('を',rail-54,286,57,2611,2665,2682,offset=(0,19))
    put('見',rail+12,194,132,2623,2699,2716,offset=(29,0))
    put('せられる',rail+167,257,59,2639,2702,2718,gap=69)
    put('のなら',785,361,76,2674,2720,2737,gap=98,offset=(0,-21))
    put('をまとう',1334,65,52,2753,2814,2830,gap=63,vertical=True,offset=(0,25))
    put('世界で',1327,349,70,2800,2847,2862,gap=79,vertical=True,offset=(0,19))
    put('の囲む',1187,569,64,2894,2943,2964,blue,gap=66,offset=(12,0))
    put('世界で',1181,686,76,2940,2987,3004,blue,gap=91,offset=(19,0))
    # A shared register across the change of scale at the cliff.
    put('この',780,119,60,2990,3059,3071,gap=79,offset=(-31,0))
    put('身体',777,225,154,3012,3088,3109,gap=176,offset=(0,26))
    put('が',1138,299,69,3042,3089,3110)
    put('朽',787,412,152,3062,3132,3146,offset=(36,0))
    put('ちても',969,503,61,3087,3136,3150,gap=73,offset=(0,14))
    put('きっと',92,83,58,3142,3188,3201,gap=83,offset=(25,-9))
    put('を探すよ',943,181,63,3257,3304,3321,blue,gap=83,offset=(24,0))
    # Last breath on an unbroken horizon. The reflection outlives the type.
    put('声',84,107,158,3346,3421,3439,blue,offset=(0,35))
    put('尽',266,118,122,3362,3425,3441,blue,offset=(32,0))
    put('きる',411,178,62,3378,3426,3441,blue,gap=84)
    put('日',325,301,148,3394,3432,3449,blue,offset=(0,31))
    put('まで',504,371,64,3408,3433,3449,blue,gap=90)
    return img.tobytes() if img else empty
