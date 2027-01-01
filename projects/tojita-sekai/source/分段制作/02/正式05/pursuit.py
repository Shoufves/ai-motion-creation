"""Local proof only. Retain the locked lead and exit from the two 04_4 source prints."""
from causeway import Print
from binding import PREV,CLEAN2,clip,sys
from fractions import Fraction
import av

START,IN,OUT,STOP=1530,1575,1830,1890

def handle(path,origin,a,b,width):
    with av.open(str(path)) as movie:
        stream=movie.streams.video[0]
        assert stream.average_rate==30 and (stream.width,stream.height)==(1920,1080)
        stream.thread_type='AUTO'
        movie.seek(int(Fraction(a-origin,30)/stream.time_base),stream=stream)
        wanted=a
        for frame in movie.decode(stream):
            f=round(frame.time*30)+origin
            if f<a:continue
            if f>=b:break
            assert f==wanted and frame.pts*stream.time_base==Fraction(f-origin,30)
            wanted+=1
            yield frame.reformat(width=width,height=width*9//16,format='rgba',
                                 src_colorspace='ITU709').to_ndarray().tobytes()
        assert wanted==b

def handles(a,b,width):
    yield from zip(handle(PREV,0,a,b,width),handle(CLEAN2,1020,a,b,width),strict=True)

def passage(width):
    printer=Print(width)
    yield from handles(START,IN,width)
    for f in range(IN,OUT):
        yield printer.frame(f)
    yield from handles(OUT,STOP,width)

if __name__=='__main__':
    tag=sys.argv[1]
    width=int(sys.argv[2])
    assert width in (960,1280,1920)
    clip(tag,START,STOP,passage(width),width,True)
