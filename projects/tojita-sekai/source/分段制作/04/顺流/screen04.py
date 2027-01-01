"""04 director review only. Absolute frames at 30 fps; audio from the project mix."""
import subprocess
from time import monotonic
from uuid import uuid4
from current04 import CurrentPress, LOOK, WORK, at, av, route

FIRST, CUT, END = 4260, 4320, 5490
WAV = at.BASE/'PV/edit/Tojita_Sekai.wav'
REVIEW = LOOK/'TS04_Current_A.mp4'

def assemble():
    if REVIEW.exists():
        raise FileExistsError(REVIEW)
    temp = WORK/('Current_'+uuid4().hex+'.mp4')
    s = CurrentPress(1920)
    cmd = [at.imageio_ffmpeg.get_ffmpeg_exe(), '-hide_banner','-loglevel','error','-nostdin',
           '-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-framerate','30','-i','pipe:0',
           '-i',str(WAV),'-map','0:v:0','-map','1:a:0',
           '-filter:a',f'atrim=start_sample={FIRST*1470}:end_sample={END*1470},asetpts=PTS-STARTPTS',
           '-c:v','libx264','-preset','medium','-crf','11','-pix_fmt','yuv420p',
           '-g','120','-force_key_frames',f'expr:eq(n,{CUT-FIRST})','-forced-idr','1',
           '-x264-params','open-gop=0','-c:a','aac','-b:a','320k','-movflags','+faststart','-n',str(temp)]
    start = monotonic()
    print(temp,s.c.info['GL_RENDERER'],type(s).__name__,route.__module__,flush=True)
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for f in range(FIRST,END):
            s.frame=f
            route(s,f)
            proc.stdin.write(s.finish().tobytes())
            if (f-FIRST+1)%60==0 or f==END-1:
                print(f,round(monotonic()-start,1),flush=True)
        proc.stdin.close()
        if proc.wait():raise RuntimeError('encoder failed')
    required={'lee','shoal','coastline','loom_on_tide','loom','scape','undertow04','narrows','soundboard','folded','vitreous','chord','surge'}
    print('passes:',sorted(s.passes),flush=True)
    if not required.issubset(s.passes):
        raise RuntimeError(f'Missing sea passes: {required.difference(s.passes)}')
    with av.open(str(temp)) as mux:
        v=mux.streams.video[0]
        assert v.frames==END-FIRST and v.average_rate==30
        assert mux.streams.audio[0].duration*mux.streams.audio[0].time_base==41
        assert any(pkt.is_keyframe and pkt.pts*pkt.time_base==2 for pkt in mux.demux(v))
    if REVIEW.exists(): raise FileExistsError(REVIEW)
    temp.rename(REVIEW)
    print(REVIEW,flush=True)

if __name__=='__main__':
    assemble()
