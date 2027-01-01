"""Write a review with two seconds of TS04_Tide; never extract a standalone film here."""
import sys,subprocess,time,json
from uuid import uuid4
from variation import Variation,route,LOOK,ART,WAV,WORK,BASE05,av,at
from impress import PAGES

FIRST,CUT,END=5430,5490,6870
PREVIOUS=BASE05.parent/'04/Tide/Film/TS04_Tide.mp4'
STAGES=set('inlet breaker isobars alpine ledge quill calyx wingprint ovule filigree fountain zen_disc ingress sidereal zen_tide zen_wind cathedral rub cambium sailcloth comet summit intaglio upstroke snap lift lune'.split())

def assemble(name):
    if not name.isidentifier():raise ValueError(name)
    dest=LOOK/(name+'.mp4')
    if dest.exists():raise FileExistsError(dest)
    for p in [WAV,PREVIOUS]+[ART/f'Copper{k}.png' for r,seq in PAGES.values() for k in seq]:
        if not p.exists():raise FileNotFoundError(p)
    temp=WORK/('variation-'+uuid4().hex+'.mp4')
    s=Variation(1920)
    cmd=[at.imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-nostdin','-f','rawvideo',
        '-pix_fmt','rgb24','-s','1920x1080','-framerate','30','-i','pipe:0','-i',str(WAV),
        '-map','0:v:0','-map','1:a:0','-filter:a',
        f'atrim=start_sample={FIRST*1470}:end_sample={END*1470},asetpts=PTS-STARTPTS',
        '-c:v','libx264','-preset','medium','-crf','11','-pix_fmt','yuv420p',
        '-g','120','-force_key_frames',f'expr:eq(n,{CUT-FIRST})','-forced-idr','1',
        '-x264-params','open-gop=0','-c:a','aac','-b:a','320k','-movflags','+faststart','-n',str(temp)]
    print(s.c.info['GL_RENDERER'],temp,flush=True)
    start=time.monotonic()
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
        for f in range(FIRST,END):
            s.frame=f
            route(s,f)
            p.stdin.write(s.finish().tobytes())
            if not (f-FIRST)%90 or f in [5490,6036,6317,6869]:
                print(f,round(time.monotonic()-start,2),flush=True)
        p.stdin.close()
        if p.wait():raise RuntimeError('encoder')
    if not STAGES.issubset(s.passes):raise RuntimeError(STAGES.difference(s.passes))
    with av.open(str(temp)) as mux:
        v,a=mux.streams.video[0],mux.streams.audio[0]
        assert v.frames==END-FIRST and v.average_rate==30 and v.start_time==0
        assert a.duration*a.time_base==(END-FIRST)//30 and a.rate==44100
        assert any(pkt.is_keyframe and pkt.pts*pkt.time_base==2 for pkt in mux.demux(v))
    log=dict(renderer=s.c.info['GL_RENDERER'],stages=sorted(s.passes),cmd=cmd,source=str(PREVIOUS))
    (WORK/(name+'.json')).write_text(json.dumps(log,indent=2,ensure_ascii=False),encoding='utf8')
    if dest.exists(): raise FileExistsError(dest)
    temp.rename(dest)
    print(dest,flush=True)
if __name__=='__main__':
    assemble(sys.argv[1])
