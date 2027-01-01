from project import *
def measure(a,b,width=640,folder=None):
    y=[]
    if folder:
        path=O/'Review'/(folder+'.mp4')
        with av.open(str(path)) as movie:
            for i,fr in enumerate(movie.decode(video=0)):
                if i>=b-a:break
                y.append(fr.reformat(480,270,format='gray').to_ndarray())
    else:
        s=Stage(width)
        for f in range(a,b):
            c=s.picture(f)
            y.append(cv2.resize(c[:,:,1],(480,270),interpolation=cv2.INTER_AREA))
    tile=[]
    for frame in y:
        x=(frame.astype('f')/255)**2.2
        digi=cv2.integral(x)
        z=(digi[120:,160:]-digi[:-120,160:]-digi[120:,:-160]+digi[:-120,:-160])/19200
        tile.append(np.r_[x.mean(),z[::15,::20].ravel()])
    d=np.diff(tile,axis=0)
    event=np.where(d>.1,1,np.where(d<-.1,-1,0))
    last=0
    turns=[]
    for r in event:
        turns.append((r*last)<0)
        last=np.where(r==0,last,r)
    turns=np.lib.stride_tricks.sliding_window_view(np.array(turns),30,axis=0).sum(axis=2)
    for i,j in zip([a,11234,11374,11515,11655,11936],[11234,11374,11515,11655,11936,b]):
        tmp=turns[max(i-a,0):j-a]
        if not len(tmp):continue
        print(i,'full',tmp[:,0].max(),'local',tmp[:,1:].max(),'frames',np.where(tmp[:,1:].max(axis=1)>=7)[0][::9]+i,'largest',np.round(np.max(abs(d[max(i-a,0):j-a,0])),2))
    for k in np.argsort(abs(d[:,0]))[-10:]:
        print(a+1+k,round(float(d[k,0]),2))
if __name__=='__main__':measure(11046,11655,folder=sys.argv[1] if len(sys.argv)>1 else None)
