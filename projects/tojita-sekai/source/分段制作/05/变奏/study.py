"""Local-only contact proof and absolute-frame accent readings."""
import argparse
from pathlib import Path
from variation import LOOK,WORK,BASE05,WAV,at,cv
import numpy as np
from scipy.io import wavfile
from scipy.signal import find_peaks

def samples():
    rate,y=wavfile.read(WAV,mmap=True)
    assert rate==44100
    # 50 ms RMS and rectified spectral onsets. Pool 3 windows per motion frame.
    u=y[5488*1470:6870*1470].astype('f').mean(axis=1)
    n=2205
    spectrum=abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(u,n)[::490]*np.hanning(n)))
    bands=np.array([np.sqrt((spectrum[:,i:j]**2).sum(1)) for i,j in [(1,7),(7,24),(24,105),(105,780)]])
    bands/=np.percentile(bands,94,axis=1)[:,None]
    rise=np.maximum(0,np.diff(spectrum**.6,axis=0)).sum(1)
    rise/=np.percentile(rise,98)
    frames=np.arange(len(rise))/3+5488+(n/2+245)/1470
    idx=find_peaks(rise,height=.398,distance=6,prominence=.19)[0]
    for a,b in zip([5490,5535,5614,5684,5755,5895,6036,6176,6317,6457,6598,6735],[5535,5614,5684,5755,5895,6036,6176,6317,6457,6598,6735,6870]):
        print(a, ' '.join(f'{frames[i]:.1f}'+ ('!' if rise[i]>.91 else '') for i in idx if a<=frames[i]<b))
    np.savetxt(WORK/'accents.csv',np.column_stack([frames,rise,bands[:,1:].T]),fmt='%.4f',header='F,flux,bass,lowmid,mid,air',delimiter=',')

def proof(path,first,frames,name,w=320,cols=4):
    cap=cv.VideoCapture(str(path))
    a=[]
    prev=-1
    for f in frames:
        if f-first!=prev+1:cap.set(cv.CAP_PROP_POS_FRAMES,f-first)
        ok,im=cap.read()
        assert ok,f
        im=cv.resize(im,(w,w*9//16),interpolation=cv.INTER_AREA)
        for c,t in [(0,3),(255,1)]:cv.putText(im,str(f),(4,im.shape[0]-8),0,.47,(c,)*3,t,cv.LINE_AA)
        a.append(im)
        prev=f-first
    cap.release()
    while len(a)%cols:a.append(0*a[0])
    b=np.vstack([np.hstack(a[i:i+cols]) for i in range(0,len(a),cols)])
    cv.imwrite(str(LOOK/(name+'.jpg')),b,[cv.IMWRITE_JPEG_QUALITY,94])

if __name__=='__main__':
    samples()
    a=[5490,5506,5538,5558,5575,5608,5616,5634,5654,5672,5695,5732,5745,5756,5767,5787,5793,5804,5817,5829,5848,5865,5889,5913,5937,5977,5994,6018,6036,6044,6057,6068,6074,6089,6102,6113]
    b=[6120,6145,6165,6180,6202,6227,6258,6272,6289,6301,6323,6339,6355,6383,6394,6416,6432,6447,6463,6479,6502,6523,6548,6566,6597,6626,6647,6685,6713,6737,6746,6767,6792,6807,6822,6869]
    for i,frames in enumerate([a,b]):proof(BASE05/'Film/TS05_Ascent.mp4',5490,frames,'First'+str(i))
