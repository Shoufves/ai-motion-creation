"""Render independent GL contexts; join closed picture streams under one original stereo excerpt."""
from pathlib import Path
import sys, subprocess, time
import numpy as np
from carve import BASE, PROD, OUT

sys.path.insert(0,str(BASE/'PV/runtime'))
import av, cv2 as cv, imageio_ffmpeg
FF=[imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-nostdin','-loglevel','error','-xerror','-n']
HOME=OUT.parent
HERE=Path(__file__).resolve().parent
WORK=HOME/'Work'
REV=HOME/'Review'
FILM=HOME/'Film'
for folder in [WORK,REV,FILM]:folder.mkdir(parents=True,exist_ok=True)
MIX=BASE/'PV/edit/Tojita_Sekai.wav'
FIVE=PROD/'Polish/Film/Variation.mp4'
LENGTH={'back':(6780,6870),'breath':(6870,7440),'fold':(7440,8010)}
NAME='TS06_Caesura'
JOINT='05_to_06_Caesura.mp4'
BARE='CaesuraBare'

def encode(w,fast):
    return ['-c:v','libx264','-preset','veryfast' if fast else 'medium',
            '-crf','15' if fast else '11','-pix_fmt','yuv420p','-g','60',
            '-x264-params','open-gop=0','-threads','8','-video_track_timescale','90000']

def read_stage(part,w):
    if part=='fold':
        from fold import Press
        return Press(w)
    sys.path.insert(0,str(HERE.parent/'失重'))
    from pressure import Arc
    return Arc(w,w*9//16)

def render(part,tag,w,clean=False):
    f0,f1=LENGTH[part]
    dst=WORK/(part+'_'+tag+'.mp4')
    if dst.exists():raise FileExistsError(dst)
    h=w*9//16
    if part=='back':
        subprocess.run([*FF,'-ss','43','-i',FIVE,'-an','-frames:v','90','-vf',f'scale={w}:{h}',*encode(w,w<1920),dst],check=True)
        return
    stage=read_stage(part,w)
    cmd=[*FF,'-f','rawvideo','-pixel_format','rgb24','-video_size',f'{w}x{h}',
         '-framerate','30','-i','pipe:0','-an',*encode(w,w<1920),dst]
    t=time.perf_counter()
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as pipe:
        for f in range(f0,f1):
            pixels=stage.render(f,False) if part=='fold' and clean else stage.render(f)
            if pixels.shape!=(h,w,3) or pixels.dtype!=np.uint8:raise ValueError((f,pixels.shape))
            pipe.stdin.write(pixels.tobytes())
            if (f-f0)%90==0:
                print(part,f,round(time.perf_counter()-t,2),flush=True)
    if pipe.returncode:raise RuntimeError(pipe.returncode)
    print(dst,round(time.perf_counter()-t,2),flush=True)

def mux(start,parts,out):
    sources=['ffconcat version 1.0']
    frame=start
    dims=None
    for part,label in parts:
        src=WORK/(part+'_'+label+'.mp4')
        left,right=LENGTH[part]
        with av.open(str(src)) as con:
            v=con.streams.video[0]
            if not (left==frame and v.frames==right-left and v.average_rate==30 and v.start_time==0):
                raise ValueError((src,frame,v.frames))
            if dims and dims!=(v.width,v.height):raise ValueError('size mismatch')
            dims=v.width,v.height
        sources += [f"file 'file:{src.as_posix()}'",f'duration {(right-left)/30:.9f}']
        frame=right
    subprocess.run([*FF,'-protocol_whitelist','pipe,file','-f','concat','-safe','0','-i','pipe:0',
        '-i',MIX,'-map','0:v:0','-map','1:a:0','-c:v','copy','-video_track_timescale','90000',
        '-af',f'atrim=start_sample={1470*start}:end_sample={1470*frame},asetpts=PTS-STARTPTS',
        '-c:a','aac','-b:a','448k','-aac_ms','0','-movie_timescale','44100','-movflags','+faststart',out],
        input=('\n'.join(sources)+'\n').encode(),check=True)
    print(out,flush=True)

if __name__=='__main__':
    mode,*args=sys.argv[1:]
    if mode in LENGTH:render(mode,args[0],int(args[1]),'clean' in args)
    elif mode=='short':
        mux(7440,[('fold',args[0])],REV/('Last_'+args[0]+'.mp4'))
    elif mode=='connect':
        lead,left,right,tag=args
        mux(6780,[('back',lead),('breath',left),('fold',right)],REV/(tag+'.mp4'))
    elif mode=='publish':
        lead,left,right=args
        mux(6870,[('breath',left),('fold',right)],FILM/(NAME+'.mp4'))
        mux(6780,[('back',lead),('breath',left),('fold',right)],REV/JOINT)
        mux(6870,[('breath',left),('fold',BARE)],FILM/(NAME+'_clean.mp4'))
    else:raise ValueError(mode)
