"""Mux only the provided local master excerpt. Check presentation times and decode both streams."""
import argparse
import hashlib
import subprocess
from fractions import Fraction
from press import *
import av
import imageio_ffmpeg as ff
from scipy.signal import correlate

def export(video,sound):
    with av.open(str(MIX)) as c:
        assert c.streams.audio[0].sample_rate==44100
    subprocess.run([ff.get_ffmpeg_exe(),'-v','error','-nostdin','-n','-i',video,'-i',MIX,'-map','0:v','-map','1:a',
                    '-c:v','copy','-af',f'atrim=start_sample={1470*F0}:end_sample={1470*F1},asetpts=PTS-STARTPTS',
                    '-c:a','aac','-b:a','448k','-movie_timescale','44100','-video_track_timescale','90000',
                    '-movflags','+faststart',sound],check=True)

def verify(path,with_audio=False,save=False):
    with av.open(str(path)) as c:
        assert len(c.streams.audio)==int(with_audio)
        v=c.streams.video[0]
        assert (v.width,v.height,v.average_rate)==(1920,1080,30)
        assert v.duration*v.time_base==Fraction(F1-F0,30)
        if with_audio:
            a=c.streams.audio[0]
            assert a.channels==2 and a.sample_rate==44100 and a.start_time==0
            assert a.duration*a.time_base==Fraction(F1-F0,30),a.duration
        v.thread_type='AUTO'
        v.thread_count=5
        h=hashlib.sha256()
        prev=None
        keys=[]
        diff=[]
        for i,im in enumerate(c.decode(v)):
            assert im.pts*v.time_base==Fraction(i,30)
            if im.key_frame:keys.append(i)
            m=im.to_ndarray(format='yuv420p')
            h.update(m)
            small=at.cv.resize(m[:1080],(320,180),interpolation=at.cv.INTER_AREA)
            assert small.std()>4
            if i:diff.append(float(at.cv.absdiff(small,prev).mean()))
            prev=small
            if i==F1-F0-1 and save:
                at.put(path.parent/(path.stem+'_F9419.png'),im.to_ndarray(format='rgb24'))
        assert i+1==F1-F0 and keys[0]==0 and max(np.diff(keys+[i+1]))<=60
        assert min(diff)>0
        print(path.name,i+1,'frames, keys',keys,'/ min-max Y difference',round(min(diff),2),round(max(diff),2))
        print('sha256(YUV420)',h.hexdigest())
        return h.digest()

def audio(p,source=False):
    fragment=['-af',f'atrim=start_sample={1470*F0}:end_sample={1470*F1}'] if source else []
    b=subprocess.check_output([ff.get_ffmpeg_exe(),'-v','error','-i',p,'-map','0:a',*fragment,'-ac','2','-ar','44100','-f','f32le','pipe:1'])
    return np.frombuffer(b,'<f4').reshape(-1,2)[:1470*(F1-F0)]

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('label',nargs='?',default='BreakSeal')
    parser.add_argument('--check-only',action='store_true')
    args=parser.parse_args()
    video=DEST/(args.label+'.mp4')
    sound=DEST/(args.label+'_Sound.mp4')
    if not args.check_only:export(video,sound)
    assert verify(video,save=not args.check_only)==verify(sound,True)
    x=audio(MIX,True)
    y=audio(sound)
    assert x.shape==y.shape==(845250,2)
    for start in (512,len(x)//2,len(x)-44612):
        for ear in range(2):
            m=x[start:start+44100,ear]
            n=y[start:start+44100,ear]
            lag=np.argmax(correlate(n,m,method='fft'))-len(m)+1
            quality=float(np.corrcoef(n,m)[0,1])
            print('sample',start,'LR'[ear],'lag',lag,'correlation',round(quality,6))
            assert lag==0 and quality>.97
