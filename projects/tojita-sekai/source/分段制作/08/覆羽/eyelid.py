"""An ink drawing for the shut eye; the same curve is the animated occlusion edge."""
import numpy as np
import cv2 as cv

def rim(x):
    v=(x-978.)/752.
    return 646.-203.*v**2-62.*v+25.*v**3

def atlas():
    s=2
    ink,crease,silver,engrave=[np.zeros((1080*s,1920*s),np.uint8) for i in range(4)]
    def silhouette(canvas,pts,value=255):
        cv.fillPoly(canvas,[np.round(s*pts).astype(np.int32)],int(value),cv.LINE_AA)
    def sweep(canvas,coords,width,tail=1.7,head=.32,tone=255):
        t=np.linspace(0.,1.,110)[:,None]
        a,b,c,d=np.array(coords)
        curve=(1.-t)**3*a+3.*(1.-t)**2*t*b+3.*(1.-t)*t*t*c+t**3*d
        normal=np.gradient(curve,axis=0)[:,::-1]*[1.,-1.]
        shape=(1.-t)**tail*t**head
        offset=normal/np.linalg.norm(normal,axis=1)[:,None]*width*.5*shape/shape.max()
        silhouette(canvas,np.r_[curve+offset,(curve-offset)[::-1]],tone)
    x=np.linspace(211,1746,1000)
    u=(x-211.)/1535.
    width=76.*np.sin(np.pi*u)**.72*(.14+.98*u)+32.*np.exp(-((u-.858)/.117)**2)
    silhouette(ink,np.r_[np.c_[x,rim(x)-.46*width],np.c_[x,rim(x)+.54*width][::-1]])
    sweep(ink,[(211,rim(211)),(372,490),(522,624),(747,663)],5,2.,.47)
    # Sparse inner hairs, the outer corner held under tension, tips swept out.
    hairs=[(421,11,48,6),(481,19,40,4),(559,10,49,7),(674,23,66,12),
           (717,19,36,6),(826,27,78,12),(891,48,85,17),(938,42,63,8),
           (993,72,91,22),(1063,90,112,27),(1087,71,83,8),(1125,61,59,10),
           (1163,95,79,18),(1220,124,103,27),(1276,99,71,13),(1303,121,69,9),
           (1349,155,76,28),(1402,181,100,35),(1452,146,47,11),(1487,189,48,25),
           (1522,178,19,14),(1542,210,34,10),(1592,180,5,23)]
    for i,(x,dx,dy,r) in enumerate(hairs):
        y=rim(x)
        sweep(ink,[(x-9,y-15),(x+dx*.13,y+dy*.8+4),(x+dx*.67,y+dy*.95+7),(x+dx,y+dy)],r,1.48+(i%3)*.3,.56)
    sweep(ink,[(1357,559),(1482,528),(1686,457),(1811,348)],49,1.37,.69)
    sweep(ink,[(1436,526),(1601,447),(1764,331),(1818,226)],26,2.1,.31)
    sweep(ink,[(1551,479),(1714,423),(1767,377),(1831,365)],13,1.2,.2)
    sweep(ink,[(1226,600),(1434,608),(1546,541),(1598,584)],13)
    sweep(ink,[(256,510),(347,635),(471,678),(552,661)],2.5,1.,1.)
    # Crease and small fold immediately over the roots.
    sweep(crease,[(330,431),(478,476),(838,592),(1149,516)],4.8,1.44,.92)
    sweep(crease,[(708,506),(1140,564),(1504,405),(1615,227)],9,1.77,1.)
    sweep(crease,[(880,497),(1093,500),(1244,454),(1388,396)],2.4)
    sweep(crease,[(1251,504),(1437,451),(1549,362),(1667,267)],4.7,1.,1.)
    sweep(crease,[(238,504),(331,563),(455,572),(563,577)],3.2)
    sweep(crease,[(473,670),(603,742),(735,761),(844,776)],3,2.,1.,159)
    sweep(crease,[(1173,764),(1380,689),(1359,692),(1385,683)],2.3,1.,1.,159)
    sweep(silver,[(464,603),(668,660),(805,677),(982,657)],3,1.15,.9)
    sweep(silver,[(1340,556),(1473,498),(1551,457),(1644,392)],6,1.2,.7)
    sweep(silver,[(1046,620),(1211,588),(1273,594),(1402,536)],7,1.,1.)
    for j in range(16):
        x=1042+j*31
        y=rim(x)-11
        sweep(engrave,[(x,y+4),(x+11,y+16),(x+38,y+7),(x+47,y+16)],2.+j%4,1.,1.,128+j*6)
    return cv.merge([ink,crease,silver,engrave])
