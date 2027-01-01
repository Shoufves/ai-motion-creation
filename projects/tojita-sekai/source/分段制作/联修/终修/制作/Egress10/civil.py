"""The surviving lengths of the sky wall, drawn in the coordinates of Basins."""
from base import *
N=3072
scale=N/1254
plate=np.zeros((N,N,4),'B')
etch=np.zeros((N,N,3),'B')
rng=np.random.default_rng(605)
chalk=(245,252,251,255)
light=(177,224,242,255)
ink=(16,51,119,255)
sky=(69,151,203,255)
coral=(255,149,134,255)
def xy(p):
    return np.round(np.array(p)*scale).astype('i')
def line(p,w,c,canvas=plate):
    cv2.polylines(canvas,[xy(p)],False,c,max(1,round(w*scale)),16)
def surface(p,c,canvas=plate):
    cv2.fillPoly(canvas,[xy(p)],c,16)
def rail(p,w,run=0,offset=0):
    p=np.array(p)
    v=np.gradient(p,axis=0)
    v=v/np.maximum(.00001,np.linalg.norm(v,axis=1))[:,None]
    normal=np.c_[v[:,1],-v[:,0]]
    q=p-normal*w*.49
    h=np.array([2.7,6.])*w/6
    for j in range(0,len(q)-2,17):
        end=q[j]+h*2.8
        line([q[j],end],w*.63,ink)
        line([q[j]-normal[j]*.3,end-v[j]*w*.22],w*.18,light)
    surface([*q,*(q+h)[::-1]],ink)
    for j in range(0,len(q)-1,4):
        line([q[j],q[j]+h*.84],.39,sky)
    line(p,w+1.4,ink)
    line(p,w,chalk)
    line(p-normal*.29*w,w*.19,light)
    line(p,1.35,ink)
    line(p+normal*.235*w,.53,sky)
    for k in range(0,len(p)-5,9):
        line(p[k:k+4]+normal[k:k+4]*.375*w,.49,light)
        if k%36==0:line(p[k:k+5]-.23*normal[k:k+5]*w,.64,coral)
    for j in range(0,len(p)-9,22):
        line((p+normal*w*.32)[j:j+9],w*.18,ink)
        if j%66==0:
            line([p[j]-normal[j]*w*.66,p[j]+normal[j]*w*1.45],2.5,light)
            line([p[j],p[j]+normal[j]*w*1.53],.8,chalk)
    if run:
        for j in range(len(p)-1):
            stamp=int(np.clip(offset+run*j/len(p),1,254))
            line(p[j:j+2],1.83,(stamp,255,180),etch)
def dome(x,y,r,lo,hi,w):
    a=np.linspace(lo,hi,int((hi-lo)*r*.9))
    n=np.c_[np.cos(a),np.sin(a)]
    p=n*r+[x,y]
    rail(p,w)
    for l in range(0,len(p)-12,7):
        if (l>42 and l<75) or rng.random()<.24:continue
        t=(l+1)%5
        land=rng.uniform(.68,5.9)
        q=p[l:l+9]+n[l:l+9]*w*.42
        surface([*q,*(q+n[l:l+9]*land)[::-1]],light if t else ink)
        line(q+n[l:l+9]*land,1.4,chalk)
        for j in range(3):
            k=l+2+j*2
            line([p[k],p[k]+n[k]*(land+rng.uniform(.25,4.88))],rng.uniform(.4,1.3),coral if t+j==6 else chalk)
def path(a,b,c,d):
    v=np.linspace(0.,1.,round(np.linalg.norm(np.subtract(d,a))*.67))[:,None]
    return (1-v)**3*a+3*(1-v)**2*v*b+3*(1-v)*v*v*c+v**3*d
def road(a,b,c,d,w,s,e):
    rail(path(a,b,c,d),w,e-s,s)
def make():
    dome(416,550,62,-2.7,1.49,6.5)
    dome(416,550,62,1.62,2.46,4.4)
    dome(416,550,47,-.39,.87,2.1)
    dome(730,654,91,2.71,4.68,5.2)
    dome(730,654,91,4.77,5.39,3.3)
    dome(845,429,76,.7,2.87,4.1)
    road([85,714],[188,665],[268,592],[366,593],4.2,1,72)
    road([475,565],[491,596],[565,599],[609,622],5.4,75,122)
    road([644,630],[724,675],[846,685],[948,637],5.5,132,211)
    road([964,629],[1026,593],[1106,572],[1218,417],3.7,211,252)
    road([662,593],[693,541],[763,538],[792,482],2.1,0,0)
    road([507,591],[592,689],[603,767],[494,885],2.6,0,0)
    road([450,503],[529,434],[554,343],[531,220],1.55,0,0)
    # Broken teeth at both ends of the punctured span.
    for x,y,s in [(609,622,1),(644,630,-1)]:
        for k in range(14):
            a=np.array([x,y])+rng.normal(0,2,2)
            line([a,a+[s*rng.uniform(1,10),rng.uniform(-1,6)]],rng.uniform(.2,1.7),ink if k%3==0 else chalk)
    for name,a in [('Colonnade',plate),('Current',etch)]:
        out=cv2.cvtColor(a,cv2.COLOR_RGBA2BGRA if a.shape[-1]==4 else cv2.COLOR_RGB2BGR)
        assert cv2.imwrite(str(C/('Art/'+name+'.png')),out)
if __name__=='__main__':make()
