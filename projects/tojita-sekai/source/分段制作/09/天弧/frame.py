"""09 / Limb | absolute, half-open intervals. No writes outside the new project."""
from pathlib import Path
import sys,os
here=Path(__file__).resolve().parent
root=here.parents[2]
base=Path('production')
home=base/'09/Limb'
art,work,review,film=[home/k for k in ('Art','Work','Review','Film')]
for key in ('TEMP','TMP','TMPDIR'):os.environ[key]=str(work)
sys.path[:0]=[str(root/'PV/runtime'),str(here.parents[1]/'07/天镜')]
import studio
from studio import gl,np,cv,Image,ImageFont,ImageDraw,Plate,output,board,decode,rgba,rgb,av,wav,FF
from scipy.interpolate import PchipInterpolator
from math import pi,cos,sin,sqrt
eighth=here.parents[1]/'08/覆羽'
lead=base/'08/Plica/Film/TS08_Plica_Resonant.mp4'
def reset():
    for key in ('TEMP','TMP','TMPDIR'):os.environ[key]=str(work)
    studio.review,studio.work,studio.film=review,work,film
    cv.setNumThreads(3)
reset()
def read(file):return (here/file).read_text(encoding='utf8')
def spline(arr):
    a=np.array(arr,dtype='d')
    return PchipInterpolator(a[:,0],a[:,1:],axis=0)
def smooth(a,b,f):
    t=min(max((f-a)/(b-a),0.),1.)
    return t*t*(3.-2.*t)
def ramp(a,b,f):return min(max((f-a)/(b-a),0.),1.)
def run(scene):
    mode,name,width,*args=sys.argv[1:]
    w=int(width)
    assert name.isidentifier()
    obj=scene(w)
    def sequence(a,b):
        if a<10110:yield from decode(lead,9420,a,min(b,10110),w)
        for f in range(max(a,10110),b):yield f,obj.render(f)
    if mode=='film':
        a,b=map(int,args)
        output(review/(name+'.mp4'),w,a,b,sequence(a,b),13,(10110,10250,10391,10531,10812,11023))
    else:
        cells=[]
        for f in map(int,args):
            _,pic=next(sequence(f,f+1))
            cells.append((f,pic))
            if mode=='still':Image.fromarray(pic).save(review/f'{name}_{f}.png')
        board(name,cells,min(512,w),3 if len(cells)%3==0 else 4)
    obj.c.release()
