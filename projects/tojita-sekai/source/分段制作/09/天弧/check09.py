"""Offline delivery check. No new renders; all reports go to Limb/Work."""
import hashlib
import json
from fractions import Fraction
from scipy.io import wavfile
from scipy.signal import correlate
from frame import *

def digest(path):
    h=hashlib.sha256()
    with path.open("rb") as reader:
        for b in iter(lambda:reader.read(1024*1024),b""):
            h.update(b)
    return h.hexdigest()

def video(path, first, end):
    with av.open(str(path)) as stream:
        s=stream.streams.video[0]
        assert s.start_time==0 and s.average_rate==30 and s.frames==end-first
        assert s.duration*s.time_base==Fraction(end-first,30)
        assert s.width*9==s.height*16
        s.thread_count=3
        count=0
        for i,a in enumerate(stream.decode(s)):
            assert a.pts*s.time_base==Fraction(i,30),i
            count+=1
            yield first+i,a.to_ndarray(format="yuv420p")
        assert count==end-first,count

def audio(path,first,end):
    n=(end-first)*1470
    with av.open(str(path)) as stream:
        s=stream.streams.audio[0]
        assert s.start_time==0 and s.rate==44100 and s.channels==2
        assert s.duration*s.time_base==Fraction(n,44100)
        parts=[]
        k=0
        for item in stream.decode(s):
            assert item.pts*s.time_base==Fraction(k,44100)
            k+=item.samples
            parts.append(item.to_ndarray())
        samples=np.concatenate(parts,axis=1)[:,:n]
        assert samples.shape==(2,n)
    rate,mix=wavfile.read(wav,mmap=True)
    assert rate==44100
    ref=mix[first*1470:end*1470].T
    # Search +/- one frame plus the next quarter-frame, independently for each ear.
    pad=1900
    size=min(7168,n-2*pad)
    assert size>2048
    tests=[]
    for j in range(2):
        for pos in np.unique(np.r_[np.arange(pad,n-size-pad,3*1470),n-size-pad]):
            a=samples[j,pos:pos+size].astype('d')
            b=ref[j,pos-pad:pos+size+pad].astype('d')
            if np.std(b)<1.e-6:continue
            energy=np.r_[0.,np.cumsum(b*b)]
            den=energy[size:]-energy[:-size]
            dot=correlate(b,a,mode='valid',method='fft')/np.sqrt(np.maximum(den*(a@a),1.e-19))
            peak=int(dot.argmax())
            tests.append([j,int(pos),peak-pad,round(float(dot[peak]),6)])
    assert tests
    error=[x for x in tests if x[2]!=0]
    return dict(rate=rate,length=n,decoded_including_pad=k,windows=len(tests),nonzero=error,
                min_ncc=min(row[3] for row in tests),channels=2)

def verify(path,first,end,refs=()):
    result=dict(file=str(path),sha256=digest(path),start=first,end_exclusive=end)
    result['audio']=audio(path,first,end)
    result['reference']={}
    sources=[]
    for name,l,h in refs:
        other=video(review/(name+'.mp4'),l,h)
        sources.append((name,other,next(other,None)))
        result['reference'][name]=[]
    result['frames']=0
    for f,yuv in video(path,first,end):
        height=yuv.shape[0]*2//3
        if not result['frames']:result['dimensions']=[yuv.shape[1],height]
        y=yuv[:height]
        assert (int(y.max())-int(y.min()))>7,f
        for i,(name,other,at) in enumerate(sources):
            while at is not None and at[0]<f:at=next(other,None)
            if at is not None and at[0]==f:
                err=cv.absdiff(yuv,at[1])
                result['reference'][name].append((f,float(err.mean()),int(err.max())))
                at=next(other,None)
            sources[i]=(name,other,at)
        result['frames']+=1
    for name,other,_ in sources:
        other.close()
        data=result['reference'][name]
        worst=max(data,key=lambda x:x[1])
        result['reference'][name]=dict(start=data[0][0],end_exclusive=data[-1][0]+1,count=len(data),
            changed=[x[0] for x in data if x[2]!=0],
            exact=sum(x[2]==0 for x in data),mean_mae=float(np.mean([x[1] for x in data])),
            worst_mae=worst,peak=max(x[2] for x in data))
    report=work/(path.stem+'_check.json')
    report.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
    print(report)
    print(result)
    assert not result['audio']['nonzero']
    return result

if __name__=='__main__':
    verify(review/'Carillon09.mp4',10489,11100,[('Freefall09',10489,10835),('Mneme09',10073,10531)])
