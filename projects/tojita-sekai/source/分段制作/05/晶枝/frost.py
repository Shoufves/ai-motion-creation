"""A local replacement for the crystal meshes in Variation. No movie or sound output."""
import argparse
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
OLD=HERE.parent/'变奏'
sys.dont_write_bytecode=True
sys.path.insert(0,str(OLD))
from variation import Variation, route, at, cv
from arbor import forest
import numpy as np

OUT=Path('production/05/Frost')
FRAMES=OUT/'Frames'
REVIEW=OUT/'Review'
FIRST,END=5614,5734


class CrystalPress(Variation):
    def __init__(self,w):
        super().__init__(w)
        self.grafts={}
        sky=(OLD.parent/'sky05.glsl').read_text(encoding='utf8')
        paper=(OLD/'paper.glsl').read_text(encoding='utf8')
        def src(filename):
            return filename.read_text(encoding='utf8').replace('//sky05',sky).replace('//paper',paper)
        self.crystal=self.c.program(vertex_shader=src(HERE/'frost.vert'),
                                    fragment_shader=src(HERE/'frost.frag'))
        # Only the isolated alpha-mask plants are removed. Keep the original
        # ridge including every bit of the terrain silhouette and ridge depth.
        ledge=src(OLD/'ledge.frag')
        old='bool vine=v.a>.4&&max(abs(uv.x-.5),abs(uv.y-.5))<.498&&bank<.06;'
        if ledge.count(old)!=1:raise RuntimeError('Unexpected ledge revision')
        ledge=ledge.replace(old,'bool vine=false;').replace('    color=vec4(mix(c,fog,',
            src(HERE/'socket.glsl')+'\n    color=vec4(mix(c,fog,')
        self.passes['ledge']=self.c.program(vertex_shader=src(OLD.parent/'zen_ridge05.vert'),
                                            fragment_shader=ledge)

    def row(self,locus,n,u):
        p=self.crystal
        p['locus'].value=locus
        p['f'].value=self.frame
        for key in ('cam','ride'):
            if key in u:p[key].value=u[key]
        for k,(channel,name) in enumerate([('filament','~Filament'),('paint','~Glaze'),('foil','@Foil')]):
            self.tex(name).use(k)
            p[channel].value=k
        for i in range(n):
            seed=(717,372,628,891,911,704)[i%6]
            key=seed,locus
            if key not in self.grafts:
                v,idx,count=forest(seed,locus==1,locus==2)
                self.grafts[key]=self.c.vertex_array(p,[(self.c.buffer(v),'3f 4f 4f','stem','facet','cutInfo')],
                                                    self.c.buffer(idx))
            p['index'].value=float(i)
            self.grafts[key].render()

    def custom(self,program,nx=1,ny=1,uniforms=None,strips=False,**images):
        if program=='alpine':
            if uniforms['layer']==1:self.row(0,16,uniforms)
            return
        if program in ('quill','zen_splinter05'):
            self.clear_relief()
            self.row(2,1,uniforms)
            self.sheet()
            return
        super().custom(program,nx,ny,uniforms,strips,**images)
        if program=='ledge':self.row(1,19,uniforms)


def draw(s,f):
    if not FIRST<=f<END:raise ValueError(f)
    s.frame=f
    # Four spatial taps on the crystal geometry only, each with 4x MSAA.
    # All other passes sample exactly the original frame and pixel centres.
    acc=np.zeros((*s.dims[::-1],3),np.uint16)
    for dx,dy in ((-.274,-.139),(.139,-.274),(.274,.139),(-.139,.274)):
        s.crystal['subpixel'].value=2*dx/s.dims[0],2*dy/s.dims[1]
        route(s,f)
        acc+=s.finish()
    return ((acc+2)//4).astype('uint8')


def save(p,rgb):
    ok,b=cv.imencode('.png',cv.cvtColor(rgb,cv.COLOR_RGB2BGR),[cv.IMWRITE_PNG_COMPRESSION,3])
    if not ok:raise RuntimeError(p)
    with p.open('xb') as stream:stream.write(b)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=('proof','frames'))
    parser.add_argument('frames',type=int,nargs='*')
    parser.add_argument('--tag',default='Proof')
    args=parser.parse_args()
    if not args.tag.isidentifier():parser.error('Bad tag')
    public=args.action=='frames'
    if public and args.frames:parser.error('frames always writes the exact delivery range')
    numbers=list(range(FIRST,END)) if public else args.frames
    if not numbers or not all(FIRST<=f<END for f in numbers):parser.error('Use F5614..5733')
    paths={f:FRAMES/f'{f}.png' if public else REVIEW/f'{args.tag}_{f}.png' for f in numbers}
    for p in paths.values():
        if p.exists():raise FileExistsError(p)
    (FRAMES if public else REVIEW).mkdir(parents=True,exist_ok=True)
    press=CrystalPress(1920)
    print(press.c.info['GL_RENDERER'],flush=True)
    for f,p in paths.items():
        rgb=draw(press,f)
        assert rgb.shape==(1080,1920,3) and rgb.dtype==np.uint8
        save(p,rgb)
        if not public or f%10==0 or f==END-1:print(p,flush=True)


if __name__=='__main__':main()
