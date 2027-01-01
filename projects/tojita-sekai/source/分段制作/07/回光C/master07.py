"""Afterimage C: absolute frames, full original audio. No local film inputs."""
from site07 import *
from spring import stream
from ripple import Lines, Spark
from trill import Plates
import gc

HEAD, END = 7945, 9538
CUTS = (8005, 8010, 8283, 8864, 9399, 9420)
REVIEW = 'TS07_Afterimage_C'
ROUTE = ((HEAD,8283,Lines), (8283,8864,Spark), (8864,END,Plates))

def frames(start=HEAD,end=END):
    assert HEAD <= start < end <= END
    for left,right,cls in ROUTE:
        a,b=max(start,left),min(end,right)
        if a>=b:continue
        print(cls.__name__,a,b,flush=True)
        camera=cls(1920)
        try:
            if cls is Lines:
                yield from stream(camera,a,b)
            else:
                for f in range(a,b):
                    yield f,camera.render(f)
        finally:
            camera.c.release()
            del camera
            gc.collect()

if __name__=='__main__':
    assert len(sys.argv) in (1,2,4)
    tag=sys.argv[1] if len(sys.argv)>1 else REVIEW
    assert tag.isidentifier()
    a,b=map(int,sys.argv[2:]) if len(sys.argv)==4 else (HEAD,END)
    assert tag!=REVIEW or (a,b)==(HEAD,END)
    assert not (TEMP/(tag+'.encoding.mp4')).exists()
    output(REV/(tag+'.mp4'),1920,a,b,frames(a,b),12,CUTS)
