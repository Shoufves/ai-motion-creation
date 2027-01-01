"""Production route. Rebuild from the raw plates in absolute-frame order."""
import gc
import sys
from studio import output, review
from spring import Opening, stream as opening
from register import Chase
from reprise import Finish

def stream(w=1920, start=7945, end=9420):
    assert 7945 <= start < end <= 9420
    for low,high,cls in [(7945,8283,Opening),(8283,8864,Chase),(8864,9420,Finish)]:
        a,b=max(low,start),min(high,end)
        if a>=b:continue
        cam=cls(w)
        print(cls.__name__, a, b, flush=True)
        try:
            if cls is Opening:
                yield from opening(cam,a,b)
            else:
                for f in range(a,b):
                    yield f,cam.render(f)
        finally:
            cam.c.release()
            del cam
            gc.collect()

if __name__=='__main__':
    tag=sys.argv[1]
    assert tag.isidentifier()
    output(review/(tag+'.mp4'),1920,7945,9420,stream(),12,(8005,8010,8283,8864))
