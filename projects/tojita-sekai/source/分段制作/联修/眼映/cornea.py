"""Replace only the 08 close-up on the unmodified baseline, in memory."""
import argparse
from pathlib import Path
import sys
import os
import tempfile

HERE=Path(__file__).resolve().parent
PROJ=HERE.parents[2]
OUT=Path('production/Refine08/IrisDetail/Cornea')
OUT.mkdir(exist_ok=True,parents=True)
SOURCE=OUT.parents[1]/'ConformEight/BeforeEight_F0000-10109.mp4'
PRIOR=OUT.parent/'Lens_F9759-9838.mp4'
sys.path[:0]=[str(PROJ/'PV/runtime'),str(HERE.parent/'结构'),str(PROJ/'分段制作/08/覆羽')]
from plates import assemble,frames,patch
from gouache import cv,np,portrait
from echo08 import Chase
import av

for k in ('TMP','TEMP','TMPDIR'):os.environ[k]=str(OUT)
tempfile.tempdir=str(OUT)

def macro(s):
    a=s.index('vec3 irisprint(')
    b=s.index('// Cast and reflected light',a)
    s=s[:a]+(HERE/'waterglass.glsl').read_text(encoding='utf8')+s[b:]
    a=s.index('float hatch=sin(.72*')
    b=s.index('c=mix(c,mix(lapis,milk0',a)
    s=s[:a]+s[b:]
    key='vec4 raw=sampleCut(profile,z/art);'
    assert s.count(key)==1
    return s.replace(key,'vec4 raw=sampleCut(china,(z-vec2(648.,368.))/vec2(272.,133.));')

class Cornea(Chase):
    def __init__(self):
        super().__init__(1920)
        self.slate=macro(self.end)
        self.mod=False
        art=portrait()
        self.upload('china',art)
        assert cv.imwrite(str(OUT/'China.png'),art[:,:,[2,1,0,3]])

    def run(self,name,frag,**kw):
        if self.mod:return super().run('chinaPrint',self.slate,**kw)
        return super().run(name,frag,**kw)

    def pair(self,f):
        self.mod=False
        base=self.render(f)
        self.mod=True
        pic=self.render(f)
        return np.ascontiguousarray(base[:,:,::-1]),np.ascontiguousarray(pic[:,:,::-1])

def rgb(pixels):
    return av.VideoFrame.from_ndarray(pixels,format='yuv420p').to_ndarray(format='bgr24',src_colorspace=1)

def board(f,scene):
    stub=next(frames(SOURCE,f,f+1))[1]
    prior=next(frames(PRIOR,f-9759,f-9758))[1]
    fresh=patch(*scene.pair(f),stub,1)[0]
    before,after=map(rgb,(prior,fresh))
    wide=np.vstack([cv.resize(im,(1120,630),interpolation=cv.INTER_AREA) for im in (before,after)])
    detail=np.hstack([im[120:957,566:1450] for im in (before,after)])
    for label,im in [('Frame',wide),('Iris',detail),('Clean',after)]:
        assert cv.imwrite(str(OUT/f'{label}{f}.png'),im)
    print(f,flush=True)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('samples',type=int,nargs='*')
    ap.add_argument('--film',action='store_true')
    args=ap.parse_args()
    scene=Cornea()
    if args.film:
        assert all(np.array_equal(*scene.pair(f)) for f in [9839,9840,9841])
        assemble('Cornea',OUT,SOURCE,(9747,9759,9839,9849,1),scene.pair)
    else:
        for f in args.samples or [9780]:
            assert 9759<=f<9839
            board(f,scene)
    scene.c.release()
