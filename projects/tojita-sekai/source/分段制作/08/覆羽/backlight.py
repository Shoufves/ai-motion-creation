"""08: top-row-first RGB, absolute score frames. All writes local to 08."""
import sys, os, math
from pathlib import Path
here=Path(__file__).resolve().parent
root=here.parents[2]
base=Path('production')
home=base/'08/Plica'
art=base/'08/Art'
review=home/'Review'
work=home/'Work'
film=home/'Film'
seventh=here.parents[1]/'07'
prior=base/'07/Afterimage/C'
bridge=prior/'Film/TS08_Afterimage_C_Bridge.mp4'
before=prior/'Film/TS07_Afterimage_C.mp4'
for k in ('TEMP','TMP','TMPDIR'):os.environ[k]=str(work)
sys.path[:0]=[str(root/'PV/runtime'),str(seventh/'天镜')]
import studio
from studio import gl,cv,av,Image,ImageDraw,ImageFont,Plate,output,board,decode,rgba,rgb,np,FF,wav
studio.work,studio.review,studio.film=work,review,film
cv.setNumThreads(3)
def read(n):return (here/n).read_text(encoding='utf8')
def mix7():
    receipt=(seventh/'回光/receipt.frag').read_text(encoding='utf8')
    return 'vec3 poem('+receipt.split('vec3 poem(')[1].split('void main()')[0].replace('vec3 color=f<9432.?paper:ink;','vec3 color=ink;')
def preceding(a,b,w):
    for start,end,path in [(8010,9420,before),(9420,9538,bridge)]:
        if a<end and b>start:yield from decode(path,start,max(a,start),min(b,end),w)
def drive(cls):
    mode,tag,dim,*args=sys.argv[1:]
    w=int(dim)
    assert tag.isidentifier()
    if mode=='film':
        a,b=map(int,args)
        def frames():
            yield from preceding(a,b,w)
            cam=cls(w)
            for f in range(max(a,9538),b):yield f,cam.render(f)
            cam.c.release()
        output(review/(tag+'.mp4'),w,a,b,frames(),13,(9420,9538,9688,9829,9899,10000))
    else:
        cam=cls(w)
        cells=[]
        for f in map(int,args):
            pic=cam.render(f)
            cells.append((f,pic))
            if mode=='still':Image.fromarray(pic).save(review/(tag+'_'+str(f)+'.png'))
        board(tag,cells,min(512,w),3 if len(cells)%3==0 else 4)
        cam.c.release()
