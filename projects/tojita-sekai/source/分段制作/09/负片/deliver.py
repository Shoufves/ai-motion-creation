"""Undertow B: [10073,10110) context + [10110,10913) locked + [10913,11071) new."""
import hashlib
import json
import shutil
import subprocess
from undertow import UndertowB, output, decode, lead, wav, FF, rgb, cv, av, work, review, film, base, sys

START, FIRST, NEW, END = 10073, 10110, 10913, 11071
NAME = 'TS09_Undertow_B'
MASTER = review / (NAME+'_Lead.mp4')
PICTURE = film / (NAME+'.mp4')
ORIGINALS = work / 'UndertowBRGB'
LOCKED = base / '09/Shear/Work/ShearRGB'
KEYS = (10110,10250,10391,10531,10637,10725,10795,10882,10913,10950,11008,11042)

def produce():
    assert not MASTER.exists() and not PICTURE.exists()
    assert not (work/(MASTER.stem+'.encoding.mp4')).exists()
    if shutil.disk_usage(work).free < 7_000_000_000:
        raise RuntimeError('Need 7 GB on D:')
    ORIGINALS.mkdir(exist_ok=False)
    film.mkdir(exist_ok=True)
    press = UndertowB(1920)
    def sequence():
        yield from decode(lead,9420,START,FIRST)
        for f in range(FIRST,END):
            path = ORIGINALS / f'{f}.png'
            if f < NEW and '--from-source' not in sys.argv:
                shutil.copyfile(LOCKED/path.name,path)
                yield f,rgb(path)
                continue
            pic = press.render(f)
            ok,code = cv.imencode('.png',cv.cvtColor(pic,cv.COLOR_RGB2BGR),[cv.IMWRITE_PNG_COMPRESSION,1])
            if not ok:
                raise ValueError(f)
            code.tofile(str(path))
            yield f,pic
    try:
        output(MASTER,1920,START,END,sequence(),12,KEYS)
    finally:
        press.c.release()

def packets(path,first):
    with av.open(str(path)) as mov:
        video = mov.streams.video[0]
        assert video.frames == END-first
        data = {}
        for p in mov.demux(video):
            if p.pts is None:
                continue
            frame_id = first + int(round(p.pts * video.time_base * 30))
            assert frame_id not in data
            data[frame_id] = (bool(p.is_keyframe),hashlib.sha256(bytes(p)).hexdigest())
        assert sorted(data)==list(range(first,END))
        assert data[FIRST][0]
        return data

def cut():
    expected = packets(MASTER,START)
    assert not PICTURE.exists()
    tmp = work/(NAME+'.conform.mp4')
    assert not tmp.exists()
    subprocess.run([*FF,'-ss',f'{(FIRST-START)/30:.9f}','-i',str(MASTER),'-i',str(wav),
        '-map','0:v:0','-map','1:a:0','-c:v','copy','-af',
        f'atrim=start_sample={FIRST*1470}:end_sample={END*1470},asetpts=PTS-STARTPTS',
        '-c:a','aac','-b:a','320k','-movie_timescale','90000','-video_track_timescale','90000',
        '-movflags','+faststart',str(tmp)],check=True)
    assert packets(tmp,FIRST)=={f:d for f,d in expected.items() if f>=FIRST}
    with av.open(str(tmp)) as mov:
        assert mov.streams.video[0].start_time==0
        assert mov.streams.audio[0].duration==(END-FIRST)*1470
    if PICTURE.exists(): raise FileExistsError(PICTURE)
    tmp.rename(PICTURE)
    print(PICTURE,flush=True)

def check():
    import check09
    check09.review,check09.work = review,work
    a = check09.verify(MASTER,START,END)
    b = check09.verify(PICTURE,FIRST,END,[(MASTER.stem,START,END)])
    assert a['dimensions']==b['dimensions']==[1920,1080]
    assert b['reference'][MASTER.stem]['exact']==END-FIRST
    assert {p.stem for p in ORIGINALS.glob('*.png')}=={str(i) for i in range(FIRST,END)}
    assert all(check09.digest(LOCKED/f'{i}.png')==check09.digest(ORIGINALS/f'{i}.png') for i in range(FIRST,NEW))
    p = packets(MASTER,START)
    assert packets(PICTURE,FIRST)=={f:d for f,d in p.items() if f>=FIRST}
    import numpy as np
    window=[]
    for f,data in decode(PICTURE,FIRST,11049,END,1920):
        mid=data[390:690,876:1044]
        window.append((f,int(mid.max()),int(np.count_nonzero(mid[:,:,1]>80))))
    assert window[-1][0]==END-1 and window[-1][2]>3000
    assert max(x[2] for x in window[:-1])==0
    stats=dict(review_start=START,first=FIRST,end_exclusive=END,locked_png_identical=NEW-FIRST,
               shared_packets_identical=END-FIRST,centre_rgb=[876,390,1044,690],centre_peak_and_green_pixels=window)
    (work/'UndertowB_match.json').write_text(json.dumps(stats,indent=2),encoding='utf8')
    print(stats,flush=True)

if __name__=='__main__':
    for op in sys.argv[1:]:
        if op!='--from-source':
            {'render':produce,'cut':cut,'check':check}[op]()
