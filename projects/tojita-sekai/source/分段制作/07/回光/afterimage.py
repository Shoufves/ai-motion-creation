"""Afterimage - complete local replay from the scene masters, no preview inputs."""
from local07 import *
from spring import stream as spring
from turn import Reflection
from force import Chase,Flight
import gc

HEAD=7945
END=9538
CUTS=(8005,8010,8283,8864,9399,9420)

def frames(w=1920,start=HEAD,end=END):
    assert HEAD<=start<end<=END
    for left,right,cls in [(HEAD,8283,Reflection),(8283,8864,Chase),(8864,END,Flight)]:
        a,b=max(left,start),min(right,end)
        if a>=b:continue
        print(cls.__name__,a,b,flush=True)
        cam=cls(w)
        try:
            if cls is Reflection:
                yield from spring(cam,a,b)
            else:
                for f in range(a,b):yield f,cam.render(f)
        finally:
            cam.c.release()
            del cam
            gc.collect()

if __name__=='__main__':
    tag=sys.argv[1]
    assert tag.isidentifier()
    a,b=map(int,sys.argv[2:]) if len(sys.argv)>2 else (HEAD,END)
    output(R/(tag+'.mp4'),1920,a,b,frames(1920,a,b),12,CUTS)
