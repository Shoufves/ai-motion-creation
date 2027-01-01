from base import *

def exposed():
    a=cv2.imread(str(C/'Art/Thread.png'),-1)
    soft=cv2.GaussianBlur(a[:,:,3],(5,5),1.15)
    main,mask,stats,_=cv2.connectedComponentsWithStats(np.uint8(soft>153))
    keep=np.isin(mask,np.flatnonzero(stats[1:,4]>450)+1).astype('B')
    a[:,:,3]=np.uint8(255*np.clip(cv2.GaussianBlur(keep.astype('f'),(3,3),.67),0,1))
    tone=a[:,:,:3].copy()
    # The backing carries an ivory halftone: use the uninterrupted cloth to restore the glove.
    cut=cv2.morphologyEx(tone,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
    blend=np.clip((np.arange(a.shape[1])[None,:,None]-1124.)/84,0,1)
    a[:,:,:3]=np.uint8(tone*(1.-blend)+cut*blend)
    assert cv2.imwrite(str(C/'Art/Sleeve.png'),a)
if __name__=='__main__':exposed()
