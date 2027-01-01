"""One review encoding with a grayscale witness of the corresponding clean layer."""
from headwind import REV, WORK, render, np, cv, studio, ExitStack
from pathlib import Path
import sys
def proof(tag):
    assert tag.isidentifier()
    out=REV/(tag+'.mp4')
    assert not out.exists()
    w,h=960,540
    with ExitStack() as stack:
        video=studio.pipe(stack,out,(w,h),930,3450,16)
        clean=np.memmap(WORK/(tag+'_clean.u8'),mode='w+',dtype='u1',shape=(2520,450,800))
        for f,(a,b) in render(range(930,3450),w):
            assert len(a)==len(b)==w*h*4
            video.stdin.write(a)
            y=cv.cvtColor(np.frombuffer(b,np.uint8).reshape(h,w,4),cv.COLOR_RGBA2GRAY)
            clean[f-930]=cv.resize(y,(800,450),interpolation=cv.INTER_AREA)
            if f%300==0: print(f,flush=True)
        video.stdin.close()
        assert video.wait()==0
        clean.flush()
    print(out)
if __name__=='__main__':proof(sys.argv[1])
