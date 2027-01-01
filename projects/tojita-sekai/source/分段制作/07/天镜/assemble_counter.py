"""One time base, one AAC encode. Only 7945:8005 is an unchanged pre-roll."""
import sys,gc
from studio import review,output
import spring,recoil,ravel

def stream(width,start=7945,end=9420,samples=1):
    for a,b,cls in [(7945,8283,spring.Opening),(8283,8864,recoil.Race),(8864,9420,ravel.Race)]:
        i,j=max(a,start),min(b,end)
        if j<=i:continue
        print(cls.__module__,i,j,flush=True)
        cam=cls(width) if cls is spring.Opening else cls(width,samples)
        if cls is spring.Opening:
            yield from spring.stream(cam,i,j)
        else:
            for f in range(i,j):yield f,cam.render(f)
        cam.c.release()
        del cam
        gc.collect()

if __name__=='__main__':
    tag,w,*args=sys.argv[1:]
    assert tag.isidentifier()
    w=int(w);samples=int(args[0]) if args else 1
    output(review/(tag+'.mp4'),w,7945,9420,stream(w,samples=samples),12,(8005,8010,8283,8864))
