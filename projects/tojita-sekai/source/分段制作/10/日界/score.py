from base import *
# Absolute times in 30 fps units. The listener sees the front, not the vowel maximum.
import csv
with (ROOT/'PV/节拍.csv').open(encoding='utf-8-sig') as stream:
    STARTS=[int(x[3]) for x in csv.reader(stream) if x[0].isnumeric() and 316<=int(x[0])<=332 and x[1]=='1']
TAKES=[[] for _ in range(16)]
def phrase(f):
    return int(np.searchsorted(np.rint(STARTS),f,side='right')-1)
def singers(w,k):
    v=TAKES[k]
    if not v:return []
    xs=[0.]
    for a,b in zip(v,v[1:]):xs.append(xs[-1]+min(.114,.055+.0087*(b-a)))
    xs=[x*min(1.,.694/max(.01,xs[-1])) for x in xs]
    offset=.36-.5*xs[-1]
    return [(round(t),round(w*(offset+x))) for x,t in zip(xs,v)]

class Choir:
    def __init__(self,w):
        self.w=w
        self.height=w*9//16
        a=cv2.imread(str(C/'Art/Cantabile.png'),0)
        self.masks={}
        self.clear={}
        self.onsets=[]
        sw=round(.276*w)
        sh=round(.276*w*9/16)
        self.dh=sh
        mask=cv2.resize(a,(sw*3,sh*3),interpolation=cv2.INTER_AREA)
        for i,notes in enumerate(TAKES):
            cov=np.zeros((sh*3,w*3),np.uint16)
            for t,x in singers(w,i):
                cov[:,x*3:(x+sw)*3]+=mask
                m=np.minimum(cov,np.maximum(0,510-cov.astype('i'))).astype('B')
                self.masks[t]=cv2.resize(m,(w,sh),interpolation=cv2.INTER_AREA)
                blank=255-np.minimum(255,cov).astype('B')
                self.clear[t]=cv2.resize(blank,(w,sh),interpolation=cv2.INTER_AREA)
                self.onsets.append((t,2.*(x+.81*sw)/w-1.,1. if i%2 else -1.))
    def mask(self,f):
        k=phrase(f)
        if k<0 or k>=16:return
        for t in TAKES[k][::-1]:
            if round(t)<=f:return self.masks[round(t)]
    def impress(self,frame,f):
        a=self.mask(f)
        if a is not None:
            y=self.height-self.dh-round(.021*self.w)
            t=max(k for k in self.clear if k<=f)
            panel=frame[y:y+self.dh]
            # Count all white plates at once. No white: under-ink allowed. Multiple white: paper cut to black.
            ink=panel[:,:,0].astype(np.uint16)
            ink=np.where(ink<=2,0,ink)
            stay=self.clear[t].astype(np.uint16)
            single=(a.astype(np.uint16)*(255-ink)+127)//255
            for i in range(3):panel[:,:,i]=(panel[:,:,i].astype(np.uint16)*stay+127)//255+single
        return frame
