"""Publish exactly the approved director print, excluding its 75-frame lead-in."""
from pathlib import Path
from fractions import Fraction
import sys
import subprocess
import hashlib

BASE=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(BASE/'PV/runtime'))
import av
import imageio_ffmpeg
from scipy.io.wavfile import read

ROOT=Path('production/03/Recast')
PREVIEW=ROOT/'Review/Anchorage03.mp4'
MIX=BASE/'PV/edit/Tojita_Sekai.wav'
FILM=ROOT/'Film/TS03_Anchorage.mp4'
A,B=3450,4320
LEAD=A-3375
FPS=30
SR=44100
L,R=A*1470,B*1470

def packets(path,trim=0):
    with av.open(str(path)) as c:
        v=c.streams.video[0]
        assert (v.width,v.height,v.average_rate)==(1920,1080,FPS)
        assert v.frames==B-A+trim and v.start_time==0
        assert v.duration*v.time_base==Fraction(B-A+trim,FPS)
        if trim==0:
            a=c.streams.audio[0]
            assert (a.rate,a.channels,a.start_time)==(SR,2,0)
            print('AAC duration in samples:',a.duration*a.time_base*SR,flush=True)
            assert a.duration*a.time_base*SR==R-L
        data=[]
        offset=Fraction(trim,FPS)
        for i,p in enumerate(c.demux(video=0)):
            if i<trim or not p.size:continue
            if not data:assert p.is_keyframe and bytes(p)[4]&31==5
            data.append((p.pts*v.time_base-offset,p.dts*v.time_base-offset,
                         p.duration*v.time_base,hashlib.sha256(bytes(p)).digest()))
        assert len(data)==870 and data[0][0]==0 and min(p[0] for p in data)==0
        return v.codec_context.extradata,data

def main():
    tmp=ROOT/'Work/Anchorage03_checked.mp4'
    if FILM.exists() or tmp.exists():raise FileExistsError('Keep existing film/work files intact')
    FILM.parent.mkdir(parents=True,exist_ok=True)
    sr,x=read(MIX,mmap=True)
    assert sr==SR and x.shape[1]==2 and x.shape[0]>=R
    locked=packets(PREVIEW,LEAD)
    args=[imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-nostdin','-n',
          '-ss','2.500','-i',str(PREVIEW),'-i',str(MIX),'-map','0:v:0','-map','1:a:0',
          '-c:v','copy','-af',f'atrim=start_sample={L}:end_sample={R},asetpts=PTS-STARTPTS',
          '-c:a','aac','-b:a','320k','-movie_timescale','44100','-movflags','+faststart',str(tmp)]
    subprocess.run(args,check=True)
    assert packets(tmp)==locked,'Compressed video packets differ from the approved body'
    print('870/870 original AVC packets incl. PTS, DTS and duration',flush=True)
    if FILM.exists():raise FileExistsError(FILM)
    if FILM.exists(): raise FileExistsError(FILM)
    tmp.rename(FILM)
    print(FILM,flush=True)

if __name__=='__main__':main()
