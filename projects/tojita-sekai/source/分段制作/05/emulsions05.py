"""Original pressure, frost and ink plates. Run once before the GPU passes."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'PV/runtime'))
import numpy as np
import cv2 as cv

ART=Path('production/05/Art')
r=np.random.default_rng(5073)
size=2048
y,x=np.mgrid[0:size,0:size].astype('f')/size
tau=2*np.pi

def weave(u,v,a,b):
    d=r.normal(size=(b,a)).astype('f')
    return cv.remap(d,u*a,v*b,cv.INTER_CUBIC,borderMode=cv.BORDER_WRAP)

def octaves(u,v,a,b,decay=.68,num=7):
    return sum(weave(u,v,a*2**i,b*2**i)*decay**i for i in range(num))

def store(name,*layers):
    img=np.stack([np.clip(128.+l*48.,0,255).astype('uint8') for l in layers],-1)
    ART.mkdir(exist_ok=True,parents=True)
    target=ART/(name+'.png')
    cv.imencode('.png',img[:,:,[2,1,0,3]])[1].tofile(target)
    print(target,flush=True)

def frost():
    # Contour currents are transported by the low pressure field, not frame noise.
    u=x+.038*octaves(x,y,5,3,.49,6)
    v=y+.056*octaves(x,y,5,3,.46,6)
    a=octaves(u,v,7,6,.69,8)
    b=octaves(u+.028*a,v,3,36,.62,6)
    c=octaves(x+.033*b,y+.027*a,14,12,.66,7)
    d=octaves(x,y+.058*np.sin(tau*x)+.008*a,9,96,.74,5)
    store('Glaze',a,b,.66*c+.45*a,d)
    u=x+.085*octaves(u,v,3,3,.37,5)
    v=y+.062*octaves(x,y,4,3,.39,5)
    field=octaves(u,v,5,5,.52,7)
    fibres=octaves(u,v+.016*field,8,105,.66,5)
    b=octaves(x+.026*field,y+.03*b,16,16,.67,7)
    # Natural optical density, scalloped fronts, low sun on one side of ridges.
    slope=(np.roll(field,4,0)-np.roll(field,-5,1))
    fog=np.sin(3.5*field+1.12*b)*.6+.62*field+.21*fibres
    store('Filament',field,fog,.84*b+.32*fibres,2.*slope+.29*b)

if __name__=='__main__':frost()
