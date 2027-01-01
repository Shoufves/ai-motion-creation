from pathlib import Path
import sys, os, csv, subprocess, json, hashlib, time
S=Path(__file__).resolve().parent
ROOT=S.parents[3]
SEG=ROOT/'分段制作'
sys.path.insert(0,str(ROOT/'PV/runtime'))
OUT=Path('cache/FinalPolish/Astra')
D=Path('production')
FILM=D/'完整版/Tojita_Sekai.mp4'
WAV=ROOT/'PV/edit/Tojita_Sekai.wav'
for p in ['Film','review','proof','logs','tmp']:(OUT/p).mkdir(exist_ok=True,parents=True)
for k in ('TEMP','TMP','TMPDIR'):os.environ[k]=str(OUT/'tmp')
os.environ['OPENBLAS_NUM_THREADS']='1'
import av,numpy as np,cv2 as cv
from imageio_ffmpeg import get_ffmpeg_exe
FF=get_ffmpeg_exe()
cv.setNumThreads(2)
def insert(*names):
    sys.path[:0]=[str(SEG/n) for n in names]
def swap(txt,old,new):
    assert txt.count(old)==1,old
    return txt.replace(old,new)
def decode(a,b,path=FILM,origin=0,matrix='ITU709'):
    with av.open(str(path)) as c:
        s=c.streams.video[0]
        s.thread_count=3
        if a>origin:c.seek(int((a-origin)/30/s.time_base),stream=s)
        target=a
        for x in c.decode(s):
            f=round(x.time*30)+origin
            if f<a:continue
            if f>=b:break
            assert f==target,(path,target,f)
            target+=1
            yield x.reformat(format='rgb24',src_colorspace=matrix).to_ndarray()
        assert target==b,(target,b,path)
def tile(ims,name,w=480,n=3):
    out=[]
    for f,x in ims:
        z=cv.resize(x,(w,w*9//16),interpolation=cv.INTER_AREA)
        for col,size in [(0,3),(255,1)]:cv.putText(z,str(f),(8,21),0,.56,(col,)*3,size,cv.LINE_AA)
        out.append(z)
    while len(out)%n:out.append(np.zeros_like(out[0]))
    pic=np.vstack([np.hstack(out[k:k+n]) for k in range(0,len(out),n)])
    cv.imencode('.jpg',pic[:,:,::-1],[1,95])[1].tofile(OUT/'proof'/(name+'.jpg'))
def board(name,fs,w=480,n=3,path=FILM,origin=0):
    ims=[]
    for f in sorted(fs):
        im=next(decode(f,f+1,path,origin))
        ims.append((f,im))
    tile(ims,name,w,n)
def encode(name,a,b,seq,matrix='bt709',keys=(),w=1920):
    out=OUT/'Film'/(name+'.mp4')
    tmp=OUT/'tmp'/out.name
    assert not out.exists(),out
    vf='scale=out_color_matrix='+matrix+':out_range=tv:flags=accurate_rnd+full_chroma_inp,format=yuv420p'
    cmd=[FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{w*9//16}','-r','30','-i','-',
         '-i',str(WAV),'-vf',vf,'-colorspace','bt709','-color_range','tv','-color_trc','bt709','-color_primaries','bt709',
         '-c:v','libx264','-crf','10','-preset','fast','-threads','6','-maxrate','86M','-bufsize','17M',
         '-profile:v','high','-level:v','5.1','-x264-params','keyint=45:min-keyint=1:open-gop=0',
         '-force_key_frames',','.join(f'{(f-a)/30:.9f}' for f in (a,*keys)),'-forced-idr','1',
         '-video_track_timescale','90000','-movie_timescale','44100','-movflags','+faststart',
         '-af',f'atrim=start_sample={a*1470}:end_sample={b*1470},asetpts=PTS-STARTPTS','-ar','44100','-ac','2','-c:a','aac','-b:a','384k',str(tmp)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
        count=0
        try:
            for x in seq:
                assert x.shape==(w*9//16,w,3) and x.dtype==np.uint8,x.shape
                p.stdin.write(x.tobytes())
                if count%40==0:print(name,a+count,flush=True)
                count+=1
        finally:p.stdin.close()
        assert p.wait()==0 and count==b-a,count
    if out.exists(): raise FileExistsError(out)
    tmp.rename(out)
    print(out,a,b,count,flush=True)
def check(name,a,b,ids=None):
    from scipy.io import wavfile
    fn=OUT/'Film'/(name+'.mp4')
    with av.open(str(fn)) as m:
        v=m.streams.video[0]
        au=m.streams.audio[0]
        assert (v.width,v.height,v.average_rate,v.frames,au.rate,au.channels)==(1920,1080,30,b-a,44100,2)
        peaks=max(p.size for p in m.demux(v))
    fs=[];delta={};prev=None
    with av.open(str(fn)) as m:
        for i,fr in enumerate(m.decode(video=0)):
            assert fr.pts*fr.time_base*30==i
            gray=cv.resize(fr.to_ndarray(format='gray'),(480,270),interpolation=cv.INTER_AREA)
            if prev is not None:delta[i+a]=round(cv.absdiff(gray,prev).mean(),3)
            prev=gray
            if ids and i+a in ids:fs.append((a+i,fr.reformat(format='rgb24',src_colorspace='ITU709').to_ndarray()))
    assert i+1==b-a
    if fs:tile(fs,name)
    wave=wavfile.read(WAV,mmap=True)[1][a*1470:b*1470]
    snd=np.frombuffer(subprocess.check_output([FF,'-v','error','-i',str(fn),'-map','0:a','-f','f32le','-']),'<f4').reshape(-1,2)
    offsets=[];corr=[]
    for t in np.linspace(1024,len(wave)-7000,12,dtype=int):
        for ch in (0,1):
            y=cv.matchTemplate(snd[t-800:t+6800,ch].copy().reshape(1,-1),np.asarray(wave[t:t+6000,ch]).copy().reshape(1,-1),cv.TM_CCORR_NORMED)
            offsets.append(int(y.argmax())-800);corr.append(float(y.max()))
    rec=dict(file=str(fn),start=a,stop=b,frames=i+1,peak_bytes=peaks,offsets=offsets,min_corr=min(corr),diff=delta,sha256=hashlib.sha256(fn.read_bytes()).hexdigest())
    (OUT/'logs'/(name+'.json')).write_text(json.dumps(rec,ensure_ascii=False,indent=2),'utf8')
    print({k:v for k,v in rec.items() if k!='diff'})
if __name__=='__main__':board(sys.argv[1],list(map(int,sys.argv[2:])))
