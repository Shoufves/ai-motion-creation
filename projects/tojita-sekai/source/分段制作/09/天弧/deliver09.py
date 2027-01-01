"""Render once at 1080p. Archive the full-colour frames for the local edit and separate on the IDR."""
from frame import *
import subprocess
import shutil

START, FIRST, END=10073,10110,11100
NAME='TS09_Carillon'
master=review/(NAME+'_Lead.mp4')
picture=film/(NAME+'.mp4')
originals=work/'CarillonRGB'
keys=(10110,10250,10391,10531,10637,10724,10795,10882,10929,11023,11093)

def file(f):
    return originals/f'{f}.png'

def produce():
    from cadenza import Cadenza
    assert not master.exists()
    assert not (work/(master.stem+'.encoding.mp4')).exists()
    if shutil.disk_usage(work).free<9_000_000_000:raise RuntimeError('Need 9 GB free on D:')
    originals.mkdir(exist_ok=False)
    press=Cadenza(1920)
    def sequence():
        for f,p in decode(lead,9420,START,FIRST):
            yield f,p
        for f in range(FIRST,END):
            p=press.render(f)
            ok,code=cv.imencode('.png',cv.cvtColor(p,cv.COLOR_RGB2BGR),[cv.IMWRITE_PNG_COMPRESSION,1])
            if not ok:raise ValueError(f)
            code.tofile(str(file(f)))
            yield f,p
    try:output(master,1920,START,END,sequence(),12,keys)
    finally:press.c.release()

def cut():
    with av.open(str(master)) as mov:
        st=mov.streams.video[0]
        assert st.frames==END-START
        idr=[p for p in mov.demux(st) if p.is_keyframe and p.pts is not None and int(round(p.pts*st.time_base*30))==FIRST-START]
        assert len(idr)==1
    assert not picture.exists()
    tmp=work/(picture.stem+'.conform.mp4')
    # Input seek lands on the IDR. Do not apply a global timestamp shift to compensate decode order.
    subprocess.run([*FF,'-ss',f'{(FIRST-START)/30:.9f}','-i',str(master),'-i',str(wav),
        '-map','0:v:0','-map','1:a:0','-c:v','copy','-af',
        f'atrim=start_sample={FIRST*1470}:end_sample={END*1470},asetpts=PTS-STARTPTS',
        '-c:a','aac','-b:a','320k','-movie_timescale','90000','-video_track_timescale','90000',
        '-movflags','+faststart',str(tmp)],check=True)
    with av.open(str(tmp)) as mov:
        st=mov.streams.video[0]
        assert st.frames==END-FIRST and st.start_time==0,(st.frames,st.start_time)
        assert mov.streams.audio[0].duration==(END-FIRST)*1470
    if picture.exists(): raise FileExistsError(picture)
    tmp.rename(picture)
    print(picture,flush=True)

def check():
    import check09
    a=check09.verify(master,START,END)
    b=check09.verify(picture,FIRST,END,[(master.stem,START,END)])
    assert a['dimensions']==b['dimensions']==[1920,1080]
    assert b['reference'][master.stem]['exact']==END-FIRST
    assert len(list(originals.glob('*.png')))==END-FIRST

if __name__=='__main__':
    for op in sys.argv[1:]:
        {'render':produce,'cut':cut,'check':check}[op]()
