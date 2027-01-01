"""Proof only. Uses no output directories of previous episodes."""
from pathlib import Path
import argparse, subprocess, time
from reverse06 import Reverse,START,END,LOOK,WORK,WAV,OLD,at,np,cv
import av

def previous(frames,width):
    with av.open(str(OLD)) as v:
        st=v.streams.video[0]
        v.seek(round((frames[0]-5490)/30/st.time_base),stream=st)
        for p in v.decode(st):
            j=round(p.time*30)+5490
            if j>frames[-1]:break
            if j in frames:
                x=p.to_ndarray(format='rgb24')
                yield j, x if width==1920 else cv.resize(x,(width,width*9//16),interpolation=cv.INTER_AREA)

def shots(s,frames):
    lead=[f for f in frames if f<START]
    if lead:yield from previous(lead,s.size[0])
    for f in frames:
        if f>=START:yield f,s.render(f)

def proof(s,args):
    result=[]
    for f,rgb in shots(s,args.frames):
        if args.save:at.put(LOOK/(args.name+'_%04d.png'%f),rgb)
        im=cv.resize(rgb,(args.size,args.size*9//16),interpolation=cv.INTER_AREA)
        for stroke,col in [(3,(11,28,55)),(1,(251,251,255))]:
            cv.putText(im,str(f),(8,21),0,.52,col,stroke,cv.LINE_AA)
        result.append(im)
    n=args.columns
    while len(result)%n:result.append(np.zeros_like(result[-1]))
    path=LOOK/(args.name+'.jpg')
    at.put(path,np.vstack([np.hstack(result[i:i+n]) for i in range(0,len(result),n)]))
    print(path)

def movie(s,args):
    lo,hi=args.movie
    assert 6810<=lo<hi<=END
    frames=range(lo,hi)
    path=LOOK/(args.name+'.mp4')
    tmp=WORK/(args.name+'.tmp.mp4')
    if path.exists() or tmp.exists():raise FileExistsError(args.name)
    cmd=[at.imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-nostdin','-f','rawvideo','-pix_fmt','rgb24',
         '-s','%dx%d'%s.size,'-framerate','30','-i','pipe:0','-i',str(WAV),
         '-map','0:v:0','-map','1:a:0','-af',f'atrim=start_sample={1470*lo}:end_sample={1470*hi},asetpts=PTS-STARTPTS',
         '-vf','scale=in_range=full:out_color_matrix=bt709:out_range=tv,format=yuv420p',
         '-c:v','libx264','-preset','veryfast','-threads','5','-crf','12','-g','120',
         '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',
         '-c:a','aac','-b:a','320k','-movflags','+faststart','-n',str(tmp)]
    if lo<START:cmd[-2:-2]=['-forced-idr','1','-force_key_frames',f'expr:eq(n,{START-lo})']
    tick=time.monotonic()
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
        for j,(f,rgb) in enumerate(shots(s,frames)):
            assert j+lo==f
            p.stdin.write(rgb.tobytes())
            if j%60==0:print(f,round(time.monotonic()-tick,2),flush=True)
        p.stdin.close()
        if p.wait():raise RuntimeError('encode')
    with av.open(str(tmp)) as stream:
        v,a=stream.streams.video[0],stream.streams.audio[0]
        assert v.frames==len(frames) and v.average_rate==30 and a.rate==44100
    if path.exists(): raise FileExistsError(path)
    tmp.rename(path)
    print(path,lo,hi,flush=True)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('name')
    parser.add_argument('-w','--width',type=int,default=1280)
    parser.add_argument('-s','--size',type=int,default=416)
    parser.add_argument('-c','--columns',type=int,default=3)
    parser.add_argument('--save',action='store_true')
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('-f','--frames',type=int,nargs='+')
    group.add_argument('-m','--movie',type=int,nargs=2)
    args=parser.parse_args()
    assert args.name.isidentifier()
    LOOK.mkdir(parents=True,exist_ok=True)
    WORK.mkdir(parents=True,exist_ok=True)
    s=Reverse(args.width,args.width*9//16)
    (movie if args.movie else proof)(s,args)

if __name__=='__main__':main()
