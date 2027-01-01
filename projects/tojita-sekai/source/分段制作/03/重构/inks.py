"""Cut plates for the two Recast motion studies. All sources local, D: output only."""
from pathlib import Path
import sys
import math
import numpy as np
BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE/'PV/runtime'))
import cv2 as cv

R = Path('production')
D = R/'03/Recast'
ART = D/'Art'
LOOK = D/'Review'
TMP = D/'Work'
for folder in (ART,LOOK,TMP):
    folder.mkdir(parents=True, exist_ok=True)

def read(src):
    im=cv.imdecode(np.fromfile(src,dtype='uint8'),-1)
    if im is None:raise IOError(src)
    if im.ndim==2:return cv.cvtColor(im,cv.COLOR_GRAY2RGBA)
    return cv.cvtColor(im,cv.COLOR_BGRA2RGBA if im.shape[2]==4 else cv.COLOR_BGR2RGBA)

def put(path,a):
    opt=[cv.IMWRITE_JPEG_QUALITY,96] if path.suffix=='.jpg' else [cv.IMWRITE_PNG_COMPRESSION,3]
    cv.imencode(path.suffix,cv.cvtColor(a,cv.COLOR_RGBA2BGRA if a.shape[2]==4 else cv.COLOR_RGB2BGR),opt)[1].tofile(path)

def stow(name,a):
    put(ART/(name+'.png'),np.uint8(np.clip(a,0,255)))

def rgb(s):
    return np.array(list(bytes.fromhex(s)),np.float32)

def grad(x,stops):
    x=np.clip(x*(len(stops)-1),0,len(stops)-1.00001)
    i=np.int32(x)
    a=np.array([rgb(c) for c in stops])
    return a[i]+(a[i+1]-a[i])*(x-i)[:,:,None]

def lum(img):
    return cv.cvtColor(img,cv.COLOR_RGBA2GRAY).astype(np.float32)/255

def field(H,W,h,w,rand):
    return cv.resize(rand.standard_normal((h,w)).astype('f4'),(W,H),interpolation=cv.INTER_CUBIC)

def stipple(l,x,y,d=6,rot=0.35):
    u=(x*np.cos(rot)+y*np.sin(rot))*(6.283/d)
    v=(x*np.sin(rot)-y*np.cos(rot))*(6.283/d)
    return np.clip((l-.5)*4+.5+.95*np.cos(u)+.95*np.sin(v),0,1)

def prep():
    addr={'a':'01/Final03/Film/Art/','b':'01/Final04/Art/','c':'02/Final01/Art/','d':'02/Final02/Art/','e':'02/Final04/Art/'}
    names='a:turn0 turn1 turn2 bloom lift back morning citadel district basin,b:Lens Valley B3_clear,c:windD_high,d:Azure Bay Chasm Decision Thread,e:Depth Spine Hull'
    for group in names.split(','):
        g,ids=group.split(':')
        for name in ids.split():
            a=read(R/addr[g]/(name+'.png'))
            h,w=a.shape[:2]
            y,x=np.indices((h,w),np.float32)
            l=lum(a)
            if name=='citadel':
                rr,gg,bb=a[:,:,:3].transpose(2,0,1).astype('f')
                alpha=1-np.clip((np.minimum(rr,bb)-gg-76)/112,0,1)
                a[:,:,3]=np.uint8(255*alpha)
                a[:,:,0]=np.minimum(a[:,:,0],gg+26)
                l=lum(a)
            # Engrave only secondary values. Keep the original contour and ink brush.
            low=cv.GaussianBlur(l,(0,0),3)
            edge=l-low
            dark=np.minimum(1,2*np.maximum(low-l,0))
            normal=l+edge*.7
            if name.startswith('turn'): normal=(normal-.048)*4.1
            if name in ('windD_high','Decision','Thread','back','lift'):
                normal=(l-.21)*1.44+.65*edge
            if name in ('Chasm','citadel','basin','district','B3_clear','Hull'):
                normal=(normal-.39)*1.72+.33
            if name=='morning':normal=(normal-.42)*2.05
            if name=='Bay':normal=(normal-.33)*1.72
            if name=='Depth':normal=(normal-.21)*1.94
            if name=='bloom':normal=(normal-.1)*1.18
            l=np.clip(normal,0,1)
            dots=stipple(l,x,y,6.2,-.52)
            line=np.clip((.5+np.sin((x*.975+y*.4)*1.1)*.36+.2*np.sin(x*.015+y*.012))-l,0,1)
            sep=l*.73+dots*.27-line*.19-dark*.6
            if name.startswith('turn'):
                sep=.15*l+.16*dots+np.floor(l*4)*.17
            stow(name,np.dstack((np.clip(sep*255,0,255),l*255,255*(.7*dots+.3*l),a[:,:,3])))

def petal(key):
    H,W=1760,1440
    rand=np.random.default_rng(847+key)
    y,x=np.indices((H,W),np.float32)
    s=(H-1-y)/H
    t=(x-W/2)/(W/2)
    fiber=field(H,W,28,184,rand)
    mottle=field(H,W,14,18,rand)
    small=field(H,W,117,138,rand)
    dust=field(H,W,570,450,rand)
    # Primary veins fork into short reverse-facing capillaries.
    veins=np.zeros((H,W),np.uint8)
    lace=np.zeros_like(veins)
    def vein(a,b,weight,color,drift,order,end_shift):
        k=np.linspace(0,1,max(8,int((b[1]-a[1])*150)))
        u=a[0]+(b[0]-a[0])*k+np.sin(np.pi*k)*drift
        v=a[1]+(b[1]-a[1])*k+end_shift*np.sin(np.pi*k*2)
        u+=.003*(1+order)*np.sin(33*v+12*a[0])
        path=np.stack([(u+1)*(W/2),H*(1-v)],1)
        for j in range(4):
            part=path[j*(len(k)-1)//4:(j+1)*(len(k)-1)//4+1].astype('i')
            cv.polylines(veins if not order else lace,[part],False,int(color*(1-j*.08)),max(1,int(weight*(1-j*.22))),cv.LINE_AA)
        if order<2 and b[1]-a[1]>.06:
            for _ in range(17 if order==0 else 4):
                j=int(rand.uniform(.08,.96)*len(k))
                d=rand.uniform(.055,.21)*(.41 if order else 1)
                q=rand.choice([-1,1])
                vein((u[j],v[j]),(u[j]+q*d*.5,v[j]+d*.81),weight*.39,rand.uniform(90,230),q*d*rand.uniform(.09,.22),order+1,rand.uniform(-.003,.003))
    for i in range(-9,10):
        pos=i/9
        vein((pos*.53,.0),(pos+rand.uniform(-.038,.038),rand.uniform(.84,1.06)),rand.uniform(3,7),rand.uniform(155,250),pos*rand.uniform(.08,.22),0,.006*pos)
    arc=t+.27*(1-s)*t+.017*np.sin(11*s+t*8)
    striae=.5+.5*np.sin(240*arc+2*fiber+1.7*np.sin(28*arc))
    base=.22+.66*s**.69+.08*np.cos(17*t+4*s+key)+.046*mottle+.03*fiber+.018*small
    throat=(s<.28+.18*np.cos(4.8*t+key)+.034*mottle+.06*np.sin(32*t+3*s)).astype('f')
    ink=base-.31*throat-.12*striae*(1-s)-.15*(lace/255)-.31*(veins/255)
    rim=.988-.024*np.cos(t*19+key)-.005*fiber-.002*dust-.05*(1-np.exp(-abs(t*1.8)))**2
    rim-=.046*np.exp(-125*(t-.2*np.sin(key))**2)
    edge=np.minimum((rim-s)*H,(1-abs(t)-.005*fiber-.003*small-.014*np.sin(21*s+key))*W*.5)
    a=np.clip(edge,0,1)
    for _ in range(14):
        u=rand.uniform(-.9,.9)
        b=rand.uniform(.015,.097)
        a*=np.clip((np.abs(t-u-.11*(s-1))-.035*(s-(.97-b)))*400,0,1)
    ink=np.where(edge<12,.025,np.where(edge<19,.97,ink))
    ink+=.031*dust-.19*(striae>.9)*np.clip(.9-s,0,.7)
    dots=stipple(np.clip(ink,0,1),x,y,6.5)
    stow('petal'+str(key),255*np.dstack([.77*ink+.23*dots,ink,np.maximum(veins/255,lace/255),a]))

def filament():
    h,w=1440,264
    y,x=np.indices((h,w),np.float32)
    rng=np.random.default_rng(404)
    t=1-y/h
    u=(x-w*.5)/(w*.5)
    head=1.-np.hypot(u/.74,(t-.91)/.085)
    fleck=field(h,w,530,97,rng)
    edge=np.maximum(.076+.063*(1-t)-abs(u),head+.06*fleck)
    ink=.43+.45*np.sin(19*u+1.5*np.sin(t*30))
    ink=np.where(head>-.15,.7+.32*fleck-.3*abs(u)+.20*np.cos(9*u+3*t),ink)
    stow('anther',255*np.dstack([np.where(edge<.034,.05,ink),ink,ink,np.clip(120*edge,0,1)]))

if __name__=='__main__':
    prep()
    for k in range(3):petal(k)
    filament()
