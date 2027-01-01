"""F9759 macro lens only. Everything outside the illustration stays on the original grade."""
import argparse
import os
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = Path('production/Refine08/IrisDetail')
WORK = OUT / 'Work'
WORK.mkdir(parents=True,exist_ok=True)
sys.path[:0] = [str(ROOT/'PV/runtime'),str(HERE.parent/'结构'),str(ROOT/'分段制作/08/覆羽')]
from drawing import cv,np,draw
from plates import assemble,BASE
from echo08 import Chase

for key in ('TEMP','TMP','TMPDIR'):
    os.environ[key] = str(WORK)
tempfile.tempdir = str(WORK)
cv.setNumThreads(2)

def glass(text):
    start = text.index('vec3 irisprint(')
    end = text.index('// Cast and reflected light',start)
    shader = (HERE/'lens.glsl').read_text(encoding='utf8')
    # Only the macro portrait is changed. Splinters sample the original,
    # full portrait as before; no sharpening pass over the photographs.
    sample = 'vec4 raw=sampleCut(profile,z/art);'
    assert text.count(sample)==1
    return (text[:start]+shader+text[end:]).replace(
        sample, 'vec4 raw=sampleCut(closeInk,(z-vec2(648.,368.))/vec2(272.,133.));')

class Lens(Chase):
    def __init__(self):
        super().__init__(1920)
        self.upload('closeInk',draw())
        self.corrected = glass(self.end)
        self.use_macro = False

    def run(self, name, frag, **kwargs):
        if self.use_macro:
            return super().run('macro',self.corrected,**kwargs)
        return super().run(name,frag,**kwargs)

    def pair(self, f):
        self.use_macro = False
        old = self.render(f)
        self.use_macro = True
        new = self.render(f)
        return old[:,:,::-1], new[:,:,::-1]

def read(f):
    return tuple(cv.imread(str(WORK/f'{prefix}{f}.png')) for prefix in ('Old','New'))

if __name__=='__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('frames',nargs='*',type=int)
    ap.add_argument('--film',action='store_true')
    ap.add_argument('--base',type=Path,default=BASE)
    args = ap.parse_args()
    if args.film:
        # Check the outgoing overlap and use only the affected interval.
        last = max(f for f in range(9832,9842) if np.any(cv.absdiff(*read(f))))
        assert last<9841
        assemble('Lens',OUT,args.base,(9747,9759,last+1,9849,1),read)
    else:
        scene = Lens()
        for f in args.frames or range(9759,9842):
            assert 9759<=f<=9845
            old,new = scene.pair(f)
            for label,a in [('Old',old),('New',new)]:
                assert cv.imwrite(str(WORK/f'{label}{f}.png'),a,[cv.IMWRITE_PNG_COMPRESSION,1])
            print(f,np.count_nonzero(cv.absdiff(old,new)),flush=True)
        scene.c.release()
