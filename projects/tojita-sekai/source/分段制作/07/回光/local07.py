"""Read the Parallax negatives and route every writable path into Afterimage."""
from pathlib import Path
import sys,os
SRC=Path(__file__).resolve().parent
sys.path.insert(0,str(SRC.parent/'天镜'))
import studio
from studio import *
BASE=Path('production')
DEST=BASE/'07/Afterimage'
DECOR=DEST/'Art'
W=studio.work=DEST/'Work'
R=studio.review=DEST/'Review'
F=studio.film=DEST/'Film'
for k in ('TEMP','TMP','TMPDIR'):os.environ[k]=str(W)
def read(path):
    return (SRC/path).read_text(encoding='utf-8')
def test07(cls):
    mode,tag,width,*frames=sys.argv[1:]
    w=int(width)
    camera=cls(w)
    def sample(f):
        return camera.render(f)
    if mode=='film':
        a,b=map(int,frames)
        output(R/(tag+'.mp4'),w,a,b,((f,sample(f)) for f in range(a,b)),12,(8005,8010,8283,8864,9399,9420))
    else:
        cells=[]
        for f in map(int,frames):
            img=sample(f)
            cells.append((f,img))
            if mode=='still':Image.fromarray(img).save(R/(tag+'_'+str(f)+'.png'),compress_level=2)
        board(tag,cells,496,min(3,len(cells)))
