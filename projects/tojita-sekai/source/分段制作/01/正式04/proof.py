"""Decode the completed film. Check clock, every luma delta, stereo sync and contact in model space."""
from sunlight import AUDIO, FILM, DELIVERY, HERE, rail
from PIL import Image,ImageDraw,ImageFont
import av
import csv
import sys
import json
import numpy as np
import cv2
from fractions import Fraction


def stereo(path):
    with av.open(str(path)) as src:
        stream=src.streams.audio[0]
        assert stream.duration*stream.time_base==34
        assert stream.rate==44100
        data=[]
        for frame in src.decode(stream):
            raw=frame.to_ndarray()
            assert raw.dtype==np.float32 and len(frame.layout.channels)==2
            data.append(raw.T if frame.format.is_planar else raw.reshape(-1,2))
    joined=np.vstack(data)
    assert len(joined)>=1499400
    return joined[:1499400]


def sync(path):
    raw=stereo(AUDIO)
    render=stereo(path)
    windows=[]
    for sample_time in (1.,5.68,9.77,14.45,19.29,26.56,29.23,33.5):
        idx=round(44100*sample_time)
        x=raw[idx-14336:idx+14336]
        y=render[idx-18432:idx+18432]
        c=cv2.matchTemplate(y,x,cv2.TM_CCORR_NORMED).ravel()
        windows.append(dict(s=sample_time,lag_samples=int(c.argmax()-4096),corr=round(float(c.max()),6)))
    return windows


def contact():
    # Evaluate all 24 wheel centers relative to their own curved rail, including both tracks of each truck.
    delta=0.
    chord=0.
    for i in range(170,556):
        poses,_=rail.poses(i)
        for j in range(3):
            center,ang=poses['Saloon %d'%j]
            for k in range(2):
                pt,yaw=poses['Truck %d%d'%(j,k)]
                chord=max(chord,np.linalg.norm(center+rail.axis(ang)*3.8*(1-2*k)-pt))
                nearest=rail.A[np.argmin(np.sum((rail.XY-pt[:2])**2,axis=1))]
                for along in (-.71,.71):
                    side=rail.axis(rail.angle(nearest+along)+np.pi/2)
                    for across in (-.764,.764):
                        wheel=pt+rail.rot(yaw)@np.array([along,across,0])
                        track=rail.point(nearest+along,across)
                        delta=max(delta,abs((wheel-track)@side))
    return dict(truck_center_error_mm=round(float(chord)*1000,6),wheel_lateral_offset_mm=round(float(delta)*1000,3))


def verify(tag,master=False,overview=False):
    folder=DELIVERY if master else FILM
    path=folder/(tag+'.mp4')
    picks=[65,217,357,522,642,777,829,899,1019]
    if overview:
        board=Image.new('RGB',(1968,1206),'#10162c')
        font=ImageFont.truetype('fonts/consola.ttf',16)
    shots=list(csv.DictReader((HERE/'shots.csv').open(encoding='utf-8-sig')))
    assert int(shots[0]['in_frame'])==0 and int(shots[-1]['out_exclusive'])==1020
    assert all(a['out_exclusive']==b['in_frame'] for a,b in zip(shots,shots[1:]))
    records=[]
    stats={}
    with av.open(str(path)) as src:
        s=src.streams.video[0]
        s.thread_type='AUTO'
        assert s.average_rate==30 and s.duration*s.time_base==34
        stats.update(size=[s.width,s.height],fps=int(s.average_rate),seconds=float(s.duration*s.time_base))
        if master:assert stats['size']==[1920,1080]
        assert s.frames==1020
        prev=None
        for i,frame in enumerate(src.decode(s)):
            assert frame.pts*s.time_base==Fraction(i,30)
            if overview and i in picks:
                j=picks.index(i)
                x,y=12+j%3*652,12+j//3*398
                board.paste(frame.to_image().resize((640,360),Image.Resampling.LANCZOS),(x,y))
                ImageDraw.Draw(board).text((x+1,y+365),f'F{i:04d}    {i/30:06.3f} s',font=font,fill='#dce4ff')
            lum=frame.to_ndarray(format='gray')
            d=float(cv2.mean(cv2.absdiff(lum,prev))[0]) if i else None
            mean,std=cv2.meanStdDev(lum)
            records.append((i,round(i/30,6),round(d,5) if d is not None else '',round(float(mean[0,0]),4),round(float(std[0,0]),4)))
            prev=lum
    assert len(records)==1020
    seq=np.float64(records[1:])[:,2]
    stats['frames']=len(records)
    stats['duplicates']=[int(i+1) for i in np.flatnonzero(seq==0)]
    stats['min_sigma']=min(row[4] for row in records)
    stats['max_deltas']=[(int(i+1),float(seq[i])) for i in np.argsort(-seq)[:12]]
    stats['sync']=sync(path)
    stats.update(contact())
    with (folder/(tag+'_frames.csv')).open('w',encoding='utf8',newline='') as handle:
        table=csv.writer(handle)
        table.writerow(['frame','seconds','delta_mean','mean','sigma'])
        table.writerows(records)
    report=json.dumps(stats,indent=2)
    (folder/(tag+'_proof.json')).write_text(report,encoding='utf8')
    if overview:
        board.save(folder/(tag+'_overview.jpg'),quality=95,subsampling=0)
    print(report)


if __name__=='__main__':
    assert sys.argv[1].isidentifier()
    verify(sys.argv[1],'--master' in sys.argv,'--overview' in sys.argv)
