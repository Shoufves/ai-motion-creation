"""Version C imports the frozen B art/camera and only writes underneath C."""
import os,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(1,str(HERE.parent/'回光'))
import local07
from local07 import *
OUT=DEST/'C'
ART=OUT/'Art'
REV=OUT/'Review'
TEMP=OUT/'Work'
FILM=OUT/'Film'
PATCH=OUT/'Patch'
for p in (ART,REV,TEMP,FILM,PATCH):p.mkdir(parents=True,exist_ok=True)
local07.R=studio.review=REV
local07.W=studio.work=TEMP
local07.F=studio.film=FILM
for k in ('TEMP','TMP','TMPDIR'):os.environ[k]=str(TEMP)
def source(name):
    return (HERE/name).read_text(encoding='utf-8')
def sheet(tag,frames,height=304,cols=3):
    cells=[]
    for f,img in frames:
        tile=cv.resize(img,(round(height*16/9),height),interpolation=cv.INTER_AREA)
        for w,v in [(4,0),(1,255)]:
            cv.putText(tile,str(f),(7,21),0,.56,(v,v,v),w,cv.LINE_AA)
        cells.append(tile)
    while len(cells)%cols:cells.append(np.zeros_like(cells[0]))
    a=np.vstack([np.hstack(cells[i:i+cols]) for i in range(0,len(cells),cols)])
    path=REV/(tag+'.jpg')
    assert not path.exists(),path
    Image.fromarray(a).save(path,quality=94,subsampling=0)
    print(path,flush=True)
def sample(cls):
    mode,tag,w,*args=sys.argv[1:]
    assert tag.isidentifier()
    w=int(w)
    c=cls(w)
    if mode=='film':
        a,b=map(int,args)
        output(REV/(tag+'.mp4'),w,a,b,((f,c.render(f)) for f in range(a,b)),12,(8005,8010,8283,8864,9399,9420))
    else:
        frames=[]
        for f in map(int,args):
            a=c.render(f)
            if mode=='still':
                path=REV/(tag+'_'+str(f)+'.png')
                assert not path.exists()
                Image.fromarray(a).save(path,compress_level=3)
            frames.append((f,a))
        sheet(tag,frames)
    c.c.release()
