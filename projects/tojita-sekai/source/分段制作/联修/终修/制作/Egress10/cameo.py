"""Separable, pinned flower plates and the five interiors of the light."""
from base import *
import shutil
A=C/'Art'
def read(name):
    return cv2.imread(str(A/(name+'.png')),-1)
def cut(name,u,v):
    a=read(name)
    if a.ndim==3:a=cv2.cvtColor(a,cv2.COLOR_BGRA2RGBA if a.shape[-1]==4 else cv2.COLOR_BGR2RGB)
    b=cv2.remap(a,(a.shape[1]*u).astype('f'),(a.shape[0]*v).astype('f'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    return b.astype('f')/255
def ramp(a,b,x):
    t=np.clip((x-a)/(b-a),0.,1.)
    return t*t*(3.-2*t)
def mix(a,b,t):return a+(b-a)*t[...,None]
def make():
    if not (A/'Front.png').exists():
        shutil.copyfile(ROOT/'generated_images/image-2026-12-31_16-38-44.png',A/'Front.png')
    n=1600
    v,u=np.mgrid[0:n,0:n].astype('f')/n
    x=(u-.495)*2.11
    y=(v-.504)*2.11
    r=np.hypot(x,y)
    phi=(np.rad2deg(np.arctan2(x,-y))+360)%360
    bloom=cut('Bloom',u,v)
    # The clefts change direction near the root; each mask reaches the actual notch.
    div=np.digitize(phi,[38.8,111.3,182.2,253.,322.7])%5
    alpha=ramp(.18,.74,bloom[:,:,0])
    layers=np.zeros((n,n,4),'B')
    for i in range(4):
        seg=(div==i).astype('B')
        rim=cv2.dilate(seg,np.ones((8,8),'B'))
        layers[:,:,i]=np.uint8(255*alpha*rim)
    assert cv2.imwrite(str(A/'Veins.png'),cv2.cvtColor(layers,cv2.COLOR_RGBA2BGRA))
    milk=np.array([1.,.966,.86],'f')
    night=np.array([.019,.076,.227],'f')
    blue=np.array([.04,.305,.58],'f')
    teal=np.array([.255,.777,.793],'f')
    dawn=np.array([1.,.435,.536],'f')
    sun=np.array([1.,.746,.32],'f')
    # Underpainting: anatomical veins, a shoreline shared across five plates.
    fiber=bloom[:,:,1]-cv2.GaussianBlur(bloom[:,:,1],(0,0),2.7)
    base=mix(dawn,milk,ramp(-.42,.20,x-y*.28))
    base=mix(base,milk,.27*ramp(.93,.46,r))
    image=base.copy()
    delta=cut('Taiga',.43+x*.69-y*.19,.51+y*.57)
    detail=cut('Basins',u*.66+.11,v*.59+.09)
    iris=cut('iris',u,v)
    # The light crosses one viable gap in the broken overhead city.
    arches=cut('Spindles',.34+.67*x,.512+(y+.614)*1.19+.26*x*x)
    coast=ramp(.145,.195,detail[:,:,0])
    ocean=mix(night,blue,ramp(.19,.48,detail[:,:,1]))
    o=mix(ocean,base,coast)
    o=mix(o,milk,.67*ramp(.52,.79,detail[:,:,1]))
    image=mix(image,o,ramp(.33,.49,r)*ramp(.914,.77,r))
    eye=cut('Front',.48+.83*x+.36*y,.51-.49*y)
    for j in range(5):
        a=np.deg2rad(j*72.+2.)
        X=x*np.cos(a)+y*np.sin(a)
        Y=x*np.sin(a)-y*np.cos(a)
        line=Y-.475-.157*np.sin(4*X+a)+.39*X*X-fiber*.23
        ink=ramp(-.015,.021,line)*ramp(.374,.27,line)
        if j==0:
            stem=mix(milk,teal,ramp(-.2,.4,X))
            shadow=mix(night,blue,ramp(.46,.83,Y))
            motif=mix(shadow,stem,ramp(.06,.95,arches[:,:,3])*.96)
            motif=mix(motif,milk,ramp(.86,.96,arches[:,:,1])*arches[:,:,3])
            ink=np.maximum(ink,ramp(.72,.84,Y)*ramp(.97,.85,Y))
        if j==1:
            swirl=cut('Front',.41-X*.45+.31*Y,.85-.89*Y)
            motif=mix(mix(night,blue,ramp(.24,.77,Y)),milk,ramp(.005,.55,swirl[:,:,1]+.23*iris[:,:,0]))
            island=cut('Colonnade',.488+.51*X,.24+Y*.51)
            motif=mix(motif,sun,island[:,:,3])
        if j==2:
            channel=cut('Taiga',.44-.94*X,.96-Y*.83)
            motif=mix(blue,milk,ramp(.12,.78,channel[:,:,0]))
            motif=mix(motif,teal,ramp(.75,.42,channel[:,:,1])*.6)
        if j==3:
            chain=cut('Colonnade',.31+.34*X,.24+.35*Y)
            motif=mix(night,dawn,ramp(.17,.42,detail[:,:,0]))
            motif=mix(motif,milk,chain[:,:,3])
            motif=mix(motif,milk,ramp(.59,.83,detail[:,:,1]))
        if j==4:
            wake=cut('morning',.48+X*.94,.95-Y*.78)
            motif=mix(blue,dawn,ramp(.26,.75,Y))
            motif=mix(motif,milk,wake[:,:,3])
            motif=mix(motif,night,ramp(.73,.98,delta[:,:,0])*.72)
        ink=np.maximum(ink,.84*ramp(.5,.84,Y)*ramp(.954,.78,Y))
        ink*=ramp(.49,.14,np.abs(X))*ramp(.27,.43,Y)
        soft=cv2.GaussianBlur((div==j).astype('f'),(0,0),21.)
        image=mix(image,motif,ink*soft)
        image=mix(image,milk,soft*ramp(.009,.002,np.abs(line+.018))*ramp(.3,.46,Y)*ramp(.4,.19,np.abs(X)))
    # Seams become veins. Preserve the painted stigma and the incised tips.
    image=mix(image,mix(milk,sun,ramp(.4,.9,r)),ramp(.032,.145,fiber)*ramp(.19,.4,r))
    image=mix(image,bloom,1.-ramp(.206,.36,r))
    image+=.22*(bloom[:,:,1]-.66)[:,:,None]*ramp(.36,.56,r)[:,:,None]
    image+=fiber[:,:,None]*.92
    # One ink channel crosses several lobes without a straight sector boundary.
    path=np.zeros((n,n,3),'B')
    nodes=np.array([[-.564,.415],[-.651,.268],[-.647,-.049],[-.526,-.267],[-.404,-.49],[-.042,-.655],[.243,-.465],[.47,-.315],[.749,-.486],[.768,-.188]])
    for j in range(3):
        a,b,c,d=nodes[3*j:3*j+4]
        t=np.linspace(0,1,254)[:,None]
        p=a*(1-t)**3+3*b*(1-t)**2*t+3*c*(1-t)*t*t+d*t**3
        q=np.rint((p/2.11+[.495,.504])*n).astype('i')
        for h in range(len(q)-1):
            v=round((h+253*j)/759*252)+1
            cv2.line(path,q[h],q[h+1],(v,255,0),4,16)
    path[:,:,2]=np.uint8(np.clip(cv2.GaussianBlur(path[:,:,1].astype('f'),(0,0),8.2)*3,0,255))
    save(A/'LightRail.png',path)
    image=mix(image,milk,path[:,:,1]/480.)
    save(A/'Cameo.png',np.uint8(255*np.clip(image,0,1)*alpha[:,:,None]))
if __name__=='__main__':make()
