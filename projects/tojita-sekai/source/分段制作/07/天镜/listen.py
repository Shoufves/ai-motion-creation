"""Measure source onsets on a tenth-frame grid. No inferred BPM offsets."""
from studio import *
from scipy.io import wavfile
from scipy.signal import find_peaks
import csv
def sample():
    rate,y=wavfile.read(wav,mmap=True)
    assert rate==44100
    y=y[7943*1470:9421*1470].astype('f').mean(axis=1)
    x=np.lib.stride_tricks.sliding_window_view(y,2048)[::147]
    waves=[]
    for i in range(0,len(x),300):
        waves.append(np.abs(np.fft.rfft(x[i:i+300]*np.hanning(2048),axis=1)))
    a=np.vstack(waves)
    norm=np.percentile(a,85,axis=0)
    flux=np.maximum(0,np.diff(np.log1p(a/(norm+.01)),axis=0))
    bands=np.stack([flux[:,u:v].mean(axis=1) for u,v in [(1,7),(7,29),(29,184),(184,696)]],axis=1)
    b=bands/bands.std(axis=0)
    s=b@np.array([.42,.16,.16,.26])
    peaks=find_peaks(s,distance=13,prominence=.59)[0]
    t=7943+(peaks*147+1080)/1470
    with (work/'Onsets.csv').open('w',newline='') as o:
        out=csv.writer(o)
        out.writerow(('F','s','low','body','vocal','metal','combined'))
        for f,i in zip(t,peaks):
            out.writerow([round(f,2),round(f/30,5),*b[i].round(2),round(s[i],2)])
    for l,h in [(8000,8016),(8260,8424),(8424,8565),(8565,8705),(8705,8845),(8845,8986),(8986,9127),(9127,9250),(9250,9399)]:
        print(l,' '.join('%.1f'%f+('*' if s[i]>=2.6 else '') for f,i in zip(t,peaks) if l<=f<h and s[i]>.96))
if __name__=='__main__':sample()
