"""Director's reel. Includes exactly 60 frames of 04. Never writes a standalone film."""
import argparse
import subprocess
from time import monotonic
from uuid import uuid4
from ascent05 import at, av, AscentPress, LOOK, WORK, route

FIRST,CUT,END=5430,5490,6870
WAV=at.BASE/'PV/edit/Tojita_Sekai.wav'

def assemble(name):
    if not name.isidentifier():raise ValueError(name)
    dest=LOOK/(name+'.mp4')
    if dest.exists():raise FileExistsError(dest)
    temp=WORK/('Ascent_'+uuid4().hex+'.mp4')
    s=AscentPress(1920)
    cmd=[at.imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-nostdin',
         '-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-framerate','30','-i','pipe:0',
         '-i',str(WAV),'-map','0:v:0','-map','1:a:0',
         '-filter:a',f'atrim=start_sample={FIRST*1470}:end_sample={END*1470},asetpts=PTS-STARTPTS',
         '-c:v','libx264','-preset','medium','-crf','11','-pix_fmt','yuv420p',
         '-g','120','-force_key_frames',f'expr:eq(n,{CUT-FIRST})','-forced-idr','1',
         '-x264-params','open-gop=0','-c:a','aac','-b:a','320k','-movflags','+faststart','-n',str(temp)]
    time0=monotonic()
    print(temp,s.c.info['GL_RENDERER'],flush=True)
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for f in range(FIRST,END):
            s.frame=f
            route(s,f)
            proc.stdin.write(s.finish().tobytes())
            if f in (5490,5755,6036,6317,6598,6869) or f%90==0:
                print(f,round(monotonic()-time0,2),flush=True)
        proc.stdin.close()
        if proc.wait():raise RuntimeError('encode failed')
    paths={'bore','surf05','intaglio05','zen_ridge05','zen_splinter05','shelf05','borealis05',
           'zen_disc','zen_leaves','zen_stars','emerald05','veins05','drift05','corolla05'}
    if not paths.issubset(s.passes):raise RuntimeError(paths.difference(s.passes))
    with av.open(str(temp)) as mux:
        v=mux.streams.video[0]
        a=mux.streams.audio[0]
        assert v.frames==END-FIRST and v.average_rate==30 and v.start_time==0
        assert a.duration*a.time_base==(END-FIRST)//30 and a.rate==44100
        assert any(pkt.is_keyframe and pkt.pts*pkt.time_base==2 for pkt in mux.demux(v))
    if dest.exists(): raise FileExistsError(dest)
    temp.rename(dest)
    print(dest,flush=True)
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('name')
    assemble(parser.parse_args().name)
