"""An orbit about the red nose of the cantilever, with an actual volume below it."""
import sys
from surface import HERE,write,np,cv
sys.path.insert(0,str(HERE.parent/'02/正式04_3'))
import headwind as h
from scipy.ndimage import gaussian_filter

original=h.shader
def source(name):
    s=original(name)
    view=(HERE/'gorge.glsl').read_text(encoding='utf8')
    s=s[:s.index('vec3 gorgeView(')]+view+s[s.index(' // The chasm has'):]
    s=s.replace('if(f>2928.){','if(f>=2865.){')
    i=s.index(' // Wind streaks in planes')
    s=s[:i]+s[s.index('float gutter=',i):]
    s=s.replace(' vec3 v=d-Z+', ' c=ravineAir(c,o,d,stop,p);\n vec3 v=d-Z+')
    s=s.replace('x=-5.06;depth=12.87','x=-8.38;depth=12.87')
    s=s.replace('i==0?-1.17:i==1?3.43','i==0?-2.10:i==1?-1.63')
    s=s.replace('vec3(-.814,.219,','vec3(-.814,.154,')
    return s

def volume():
    rng=np.random.default_rng(16547)
    vol=np.zeros((112,112,112),'f')
    for sig,amp in [(10.,.61),(4.66,.46),(2.,.305),(.92,.16),(.42,.062)]:
        q=gaussian_filter(rng.standard_normal(vol.shape,dtype='f'),sig,mode='wrap')
        vol+=amp*q/q.std()
    return np.clip(127.+54.*vol,0,255).astype('u1')

class Canyon:
    def __init__(self,w):
        h.shader=source
        self.cam=u=h.Unit(w,'return')
        a=volume()
        tx=u.ctx.texture3d(a.shape,1,a.tobytes())
        u.p['moisture'].value=len(u.slots)
        u.slots.append(tx)
    def rgb(self,f):
        raw=self.cam.render(f)[0]
        return cv.cvtColor(np.frombuffer(raw,'u1').reshape(self.cam.wh[1],self.cam.wh[0],4),
                           cv.COLOR_RGBA2RGB)
if __name__=='__main__':write(Canyon)
