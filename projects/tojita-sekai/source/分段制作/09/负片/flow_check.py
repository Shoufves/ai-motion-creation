"""Read decoded 720p candidates. Compare the director's centre band and outward ink flow."""
import csv
from undertow import *
import check09
import cv2

def band(im):
    y,x=np.nonzero(im[307:413]>126)
    return int(x.min()),int(x.max()),round((np.ptp(x)+1)/12.8,3)

def velocity(a,b):
    # Reject background, nearly flat features, lost tracks and failed reverse matches.
    m=(a>115).astype('u1')*255
    m[:274]=m[446:]=0
    m[:,593:687]=0
    m[:,:15]=m[:,1265:]=0
    p=cv2.goodFeaturesToTrack(a,300,.007,6,mask=m,blockSize=5)
    opts=dict(winSize=(21,21),maxLevel=2)
    q,status,err=cv2.calcOpticalFlowPyrLK(a,b,p,None,**opts)
    r,back,_=cv2.calcOpticalFlowPyrLK(b,a,q,None,**opts)
    ok=((status*back).ravel()==1)&(np.linalg.norm(r-p,axis=2).ravel()<1.1)&(err.ravel()<41)
    side=np.sign(p[ok,0,0]-639.5)
    move=(q[ok,0,0]-p[ok,0,0])*side
    return (len(move),round(float(np.median(move)),3) if len(move) else '')

def check():
    name=sys.argv[1] if len(sys.argv)>1 else 'Undertow09'
    tag='UndertowB' if name=='UndertowB09' else 'Undertow'
    path=review/(name+'.mp4')
    check09.work=work
    check09.verify(path,10913,11071)
    folder=review/(tag+'Frames')
    folder.mkdir(exist_ok=True)
    old={f:band(cv2.cvtColor(im,cv2.COLOR_RGB2GRAY)) for f,im in decode(review/'Mantle09.mp4',10913,11042,11071,1280)}
    grid=[]
    allpics=[]
    rows=[]
    prev=None
    for f,im in decode(path,10913,10913,11071,1280):
        if f%5==0 or f in (10913,11042,11044,11046,11048,11069):
            Image.fromarray(im).save(folder/f'{f}.png')
        if f%5==0 and f>=10935:grid.append((f,im))
        allpics.append((f,cv2.resize(im,(320,180),interpolation=cv2.INTER_AREA)))
        if f<11042:continue
        a=cv2.cvtColor(im,cv2.COLOR_RGB2GRAY)
        x,y,w=band(a)
        n,d=(0,'') if prev is None else velocity(prev,a)
        rows.append((f,round((f-10913)/30,6),old[f][2],w,x,y,n,d,int(a[260:460,584:696].max())))
        prev=a
    for i in range(4):
        board(tag+'Strip'+str(i+1),allpics[40*i:40*(i+1)],320,5)
    board(tag+'Every5',grid,480,4)
    with (review/(tag+'Motion.csv')).open('w',encoding='utf-8-sig',newline='') as h:
        w=csv.writer(h)
        w.writerow(['全曲F','样片s','Mantle中央宽%','Undertow中央宽%','最左x','最右x','有效跟踪点','横向向外中值px每帧','中口最高灰度'])
        w.writerows(rows)
    for row in rows:print(row)
    print('After both outer edges disappear',np.median([r[7] for r in rows if r[3]==100 and r[7]!='']))
    assert max(r[-1] for r in rows[7:-1])<16 and rows[-1][-1]>200

if __name__=='__main__':check()
