"""Master the 572 new frames once. Rewrap the locked IDRs, never join AAC."""
import argparse
from fractions import Fraction
import heapq
import subprocess
from plica import Chase
from backlight import before, bridge, work, film, review, output, av, FF, wav

START, CUT, IN, END = 9305, 9420, 9538, 10110
NAME = 'TS08_Plica'
KEYS = [9547, 9583, 9618, 9653, 9688, 9759, 9808, 9829, 9864, 9899, 9934, 9969, 10019, 10052, 10085]
TICK = Fraction(1,90000)
SAMPLE = Fraction(1,44100)

def paths(name):
    if not name.isidentifier():raise ValueError(name)
    return film/(name+'_F9538.mp4'),film/(name+'.mp4'),review/(name+'_Lead.mp4')

def picture():
    scene=Chase(1920)
    try:
        for f in range(IN,END):
            yield f,scene.render(f)
    finally:
        scene.c.release()

def params(v):
    a=v.codec_context.extradata
    assert a[0]==1 and a[4]&3==3 and a[5]&31==1
    j=8+int.from_bytes(a[6:8],'big')
    assert a[j]==1
    vps=a[8:j],a[j+3:j+3+int.from_bytes(a[j+1:j+3],'big')]
    assert [b[0]&31 for b in vps]==[7,8]
    return b''.join(len(b).to_bytes(4,'big')+b for b in vps)

def nals(b):
    i=0
    while i<len(b):
        n=int.from_bytes(b[i:i+4],'big')
        assert 0<n<=len(b)-4-i
        yield b[i+4:i+4+n]
        i+=4+n

def sources(first,new):
    return [(n,a,b,p) for n,a,b,p in [(8010,START,CUT,before),(CUT,CUT,IN,bridge),(IN,IN,END,new)] if a>=first]

def coded(first,new):
    baseheader=None
    for zero,a,b,p in sources(first,new):
        with av.open(str(p)) as inp:
            v=inp.streams.video[0]
            assert v.time_base==TICK and v.frames==b-zero
            header=params(v)
            if baseheader is None:baseheader=header
            seen=set()
            for j,pkt in enumerate(k for k in inp.demux(v) if k.size):
                assert pkt.dts==(j-2)*3000 and pkt.pts%3000==0 and pkt.duration==3000
                f=zero+pkt.pts//3000
                assert (zero+j<a)==(f<a)
                if f<a:continue
                assert a<=f<b and f not in seen
                seen.add(f)
                if zero+j==a:assert f==a and pkt.is_keyframe
                if pkt.is_keyframe:
                    types=[z[0]&31 for z in nals(bytes(pkt))]
                    assert 5 in types
                    # A different CRF may change the PPS. Repeat only at the new IDRs.
                    if baseheader!=header:
                        assert 7 not in types and 8 not in types
                        copy=av.Packet(header+bytes(pkt))
                        copy.pts,copy.dts,copy.duration,copy.time_base=pkt.pts,pkt.dts,pkt.duration,pkt.time_base
                        copy.is_keyframe=True
                        pkt=copy
                pkt.pts+=(zero-first)*3000
                pkt.dts+=(zero-first)*3000
                yield pkt
            assert len(seen)==b-a
            print(a,b,'closed AVC',len(seen),'new parameter sets:',header!=baseheader,flush=True)

def audio(first,path):
    subprocess.run([*FF,'-i',str(wav),'-vn','-map','0:a:0','-af',
        f'atrim=start_sample={first*1470}:end_sample={END*1470},asetpts=PTS-STARTPTS',
        '-c:a','aac','-b:a','320k','-movie_timescale','44100',str(path)],check=True)

def join(first,new,dst):
    temp=work/(dst.stem+'.assembling.mp4')
    mix=work/(dst.stem+'.m4a')
    assert not any(p.exists() for p in (dst,temp,mix))
    audio(first,mix)
    opts={'movie_timescale':'90000','video_track_timescale':'90000','movflags':'+faststart',
          'avoid_negative_ts':'disabled','use_editlist':'1'}
    with av.open(str(sources(first,new)[0][3])) as src,av.open(str(mix)) as sound,av.open(str(temp),'w',options=opts) as mux:
        v=mux.add_stream_from_template(src.streams.video[0])
        a=mux.add_stream_from_template(sound.streams.audio[0])
        v.time_base=TICK
        a.time_base=SAMPLE
        assert sound.streams.audio[0].duration==(END-first)*1470
        def wrap(items,stream):
            for block in items:
                if block.size:
                    block.stream=stream
                    yield block
        for block in heapq.merge(wrap(coded(first,new),v),wrap(sound.demux(audio=0),a),key=lambda b:b.dts*b.time_base):
            mux.mux(block)
    with av.open(str(temp)) as m:
        assert m.streams.video[0].frames==END-first
        assert m.streams.audio[0].duration==(END-first)*1470
        v=m.streams.video[0]
        v.thread_type='AUTO'
        v.thread_count=5
        pts=[p.pts for p in m.decode(v)]
        assert pts==list(range(0,(END-first)*3000,3000))
    if dst.exists(): raise FileExistsError(dst)
    temp.rename(dst)
    print(dst,flush=True)

if __name__=='__main__':
    arg=argparse.ArgumentParser()
    arg.add_argument('mode',choices=['all','render','join'])
    arg.add_argument('--name',default=NAME)
    args=arg.parse_args()
    for folder in (film,work,review):folder.mkdir(parents=True,exist_ok=True)
    new,full,lead=paths(args.name)
    if args.mode!='join':
        output(new,1920,IN,END,picture(),12,KEYS)
    if args.mode!='render':
        join(CUT,new,full)
        join(START,new,lead)
