"""Render the lake, pure white-on-alpha tracing, and an in-sync shot in one pass."""
from site07 import *
from ripple import Stream
import csv

def inspect(tag,lo=8196,hi=8305):
    folder=REV/(tag+'Layers')
    for name in ('Lake','Lines','Frames'):
        (folder/name).mkdir(parents=True,exist_ok=False)
    movie=REV/(tag+'.mp4')
    assert not movie.exists()
    s=Stream(1920)
    x=np.arange(1920)[None,:]+.5-960
    y=np.arange(1080)[:,None]+.5-540
    rad=np.hypot(x,y)
    bank=rad>=386
    tip=np.hypot(x-76.68,y+34.56)<19
    rows=[]
    crops=[]
    key=[]
    def render():
        for f in range(lo,hi):
            picture=s.render(f)
            if 8196<=f<=8270:
                cam=s.cam
                lake=cam.shot(f,3)
                alpha=cam.shot(f,4)
                assert np.array_equal(alpha[:,:,0],alpha[:,:,1]) and np.array_equal(alpha[:,:,0],alpha[:,:,2])
                a=alpha[:,:,0]
                ink=np.full((1080,1920,4),255,'uint8')
                ink[:,:,3]=a
                for scene,img in [('Lake',lake),('Lines',ink)]:
                    Image.fromarray(img).save(folder/scene/(str(f)+'.png'),compress_level=1)
                if f>=8230:
                    Image.fromarray(picture).save(folder/'Frames'/(str(f)+'.png'),compress_level=1)
                prediction=lake.astype('uint16')+(((255-lake.astype('uint16'))*a[:,:,None]+127)//255)
                delta=np.abs(prediction.astype('int16')-picture)
                count=np.count_nonzero(a)
                rows.append((f,count,round(np.sum(a)/255.,1),np.count_nonzero(a[bank]),
                             np.count_nonzero(delta[bank]),int(delta.max()),int(delta[a==0].max()),
                             round(rad[a>0].max(initial=0),2),np.count_nonzero(a[tip])))
                if f in (8205,8228,8234,8238,8241,8244,8247,8250,8253,8255,8257,8258,8259,8260,8262,8265,8268,8270):
                    key.append((f,picture))
                if f in range(8230,8271):
                    b=cv.resize(picture[126:954,546:1374],(398,398),interpolation=cv.INTER_AREA)
                    for w,k in [(4,0),(1,255)]:
                        cv.putText(b,str(f),(4,24),0,.62,(k,k,k),w,cv.LINE_AA)
                    crops.append(b)
            yield f,picture
    output(movie,1920,lo,hi,render(),12,(8283,))
    with (folder/'Audit.csv').open('x',newline='',encoding='utf8') as d:
        w=csv.writer(d)
        w.writerow(('F','alpha_pixels','equivalent_white_px','alpha_outside','delta_outside',
                    'recompose_max_LSB','zero_alpha_max_LSB','r_max_px','star_19px'))
        w.writerows(rows)
    sheet(tag+'_Keys',key,300)
    while len(crops)%12:crops.append(np.zeros_like(crops[0]))
    for n in range(0,len(crops),12):
        Image.fromarray(np.vstack([np.hstack(crops[j:j+4]) for j in (n,n+4,n+8)])).save(
            folder/('Lake_%d.jpg'%(n+8230)),quality=96,subsampling=0)
    s.c.release()
    print(movie, np.max(rows,axis=0),rows[-13:],flush=True)
if __name__=='__main__':inspect(sys.argv[1])
