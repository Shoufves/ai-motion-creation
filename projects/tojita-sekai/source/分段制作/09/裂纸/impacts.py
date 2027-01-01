"""Cross-check the 30 attacks against the real mix and the projected motion of the encoded sample."""
from puncture import *
from scipy.io import wavfile
import csv

def measure(tag,start):
    o=np.rint(onsets).astype('i4')
    prev=None; rows=[]
    for f,im in decode(review/(tag+'.mp4'),start,10530,10795,480):
        gray=cv.cvtColor(im,cv.COLOR_RGB2GRAY)
        if prev is not None:
            y,x=gray.shape
            pt=cv.goodFeaturesToTrack(prev,900,.0038,5.,blockSize=5)
            if pt is None: rows.append((0.,0.,0.,0));prev=gray;continue
            nxt,status,err=cv.calcOpticalFlowPyrLK(prev,gray,pt,None,winSize=(23,23),maxLevel=3)
            p,e=camera(f-.5)
            q=e@(destination-p)
            ref=np.array([240,135])+245.7*(q[:2]/q[2])
            rel=pt[:,0]-ref
            r=np.linalg.norm(rel,axis=-1)
            dot=((nxt[:,0]-pt[:,0])*rel).sum(-1)/np.maximum(r,1)
            k=(status.ravel()>0)&(err.ravel()<29)&(r>58)&(abs(dot)<112)
            d=dot[k]
            if len(d):rows.append((np.percentile(d,80),np.mean(d>0)*100,np.median(d),len(d)))
            else:rows.append((0.,0.,0.,0))
        prev=gray
    data=np.array(rows)
    return data

def sound():
    rate,s=wavfile.read(wav,mmap=True)
    assert rate==44100 and s.shape[1]==2
    t=np.arange(10529.,10794.92,.1)
    samples=np.rint(t*1470).astype('i8')[:,None]+np.arange(-1536,1536)
    x=s[samples].astype('f').mean(-1)
    spec=abs(np.fft.rfft(x*np.hanning(3072),axis=1))
    hz=np.fft.rfftfreq(3072,1./rate)
    def band(a,b):
        u=spec[:,(hz>=a)&(hz<=b)]
        return np.linalg.norm(np.maximum(.0,u-np.roll(u,5,axis=0)),axis=1)
    def seek(flux,approx,a,b):
        w=np.flatnonzero((t>approx+a)&(t<approx+b))
        return t[w[np.argmax(flux[w])]]
    treble=band(6500.,15100.)
    low=band(32.,143.)
    return [(seek(treble,t0,-.55,.58),seek(low,t0,.67,2.44),seek(treble,t1,-.52,.53))
            for t0,t1 in zip(onsets,backs)]
def write(tag,start):
    data=measure(tag,start)
    assert len(data)==264
    peaks=sound()
    stops=edges[:-1]+1
    ends=np.r_[stops[1:],10795]
    pt=srcdir/'strikes.csv'
    heads=['击','原混高频前沿F_约','原混绝对秒','低频上升峰F_约','反拍高频F_约','图像主击F','样片帧0基','图像主击前一帧Z','此击后末帧Z','节内纵向位移','前四帧纵向位移','单帧最大前进F','最大Z增量','前4帧径向P80均值_480px','尾4帧径向P80均值_480px','前4帧外张点占比%','前4帧有效追踪点均值','层次','首3帧路程占比%','独立片帧0基']
    acts=['睫根越顶','斜月玻璃','云透裂边','暗面反击','绯瓣揭开','青底露脉','暖印短答','釉面收束',
          '岸脊突起','负形海岸','白峰缺刻','沿岸飞离','剖开化石','孔后反版','短阶掠侧','露出冰城',
          '逆色脊线','穿过残片','风暴侧压','暗云翻卷','贴云刃','云面收窄','出云见天光','下侧揭纸',
          '纸层过顶','白云印边','岸纹背面','右侧近裁','透出黑缺口','纸天临近']
    z=np.array([travel(f) for f in range(10530,10795)])
    assert (np.diff(z)>0).all()
    with pt.open('w',encoding='utf-8-sig',newline='') as fp:
        out=csv.writer(fp)
        out.writerow(heads)
        for i,(a,b) in enumerate(zip(stops,ends)):
            j,k=a-10531,b-10531
            v=np.diff(z[j:k+1])
            u,note,reply=peaks[i]
            values=[i+1,round(u,1),round(u/30.,5),round(note,1),round(reply,1),a,a-start,
                round(z[j],3),round(z[k],3),round(z[k]-z[j],3),round(z[j+4]-z[j],3),
                a+np.argmax(v),round(v.max(),3),round(data[j:j+4,0].mean(),2),
                round(data[k-4:k,0].mean(),2),round(data[j:j+4,1].mean(),2),
                round(data[j:j+4,3].mean(),1),acts[i],round(100*(z[j+3]-z[j])/(z[k]-z[j]),2),a-10110]
            out.writerow(values)
            print(i+1,a,values[9:16])
    print(pt,'Z end',z[-1],'min step',np.diff(z).min())

if __name__=='__main__':write(sys.argv[1],int(sys.argv[2]))
