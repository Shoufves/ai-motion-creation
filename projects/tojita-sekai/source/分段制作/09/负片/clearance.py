"""Split the two fronts at final print size, accumulating all production shutter samples."""
from folio import *
import json
def measure():
    out={}
    s=Folio(1920)
    s.setup()
    s.title(11069.)
    face=s.typeface
    halves=face.replace('if(f>=11069.5)','if(false)')
    center=face.replace('if(m>-.075&&m<1.19&&abs(y)<1.17)','if(false)')
    def mask(shader,n,f):
        s.target.use()
        s.run(n,shader,f=float(f),W=1920.)
        return s.read().max(axis=2)>16
    try:
        for f in range(11049,11084):
            a,b=[np.zeros((1080,1920),bool) for i in range(2)]
            for sub in np.linspace(-.109,.109,14 if f>=11081 else 2):
                a|=mask(halves,'halves',f+sub)
                b|=mask(center,'last',f+sub)
            gap=int((a&b).sum())
            x=np.where(a)[1]
            y=np.where(b)[1]
            pockets=[int(x[x<960].max(initial=-1)),int(x[x>960].min(initial=1920))]
            if len(y):
                closest=int(cv.distanceTransform((~a).astype('uint8'),cv.DIST_L2,5)[b].min())
                lr=[int(y.min()-pockets[0]-1),int(pockets[1]-y.max()-1)]
            else:
                closest,lr=None,None
            out[f]=dict(counters=pockets,he_px=len(y),touch=gap,closest=closest,columns=lr)
            if f>=11068:print(f,out[f],flush=True)
    finally:s.c.release()
    (work/'clearance.json').write_text(json.dumps(out,indent=2),encoding='utf8')
    assert min(f for f,p in out.items() if p['he_px'])==11070
    assert not any(p['touch'] for p in out.values())
if __name__=='__main__':measure()
