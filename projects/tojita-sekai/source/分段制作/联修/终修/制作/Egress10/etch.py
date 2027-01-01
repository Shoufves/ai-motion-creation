"""Prepare the four single-ink printing blocks. Preserve black inside the planet."""
from base import *
from scipy.ndimage import gaussian_filter
def prep():
    img=cv2.imread(str(C/'Art/Flare.png'),0).astype('f')/255
    sheet=np.zeros((1024,1536),'B')
    for y,x in [(0,0),(0,768),(512,0),(512,768)]:
        m=img[y:y+512,x:x+768]
        v,u=np.indices(m.shape)
        blur=cv2.GaussianBlur(m,(0,0),3)
        if x==768 and y==0:
            take=np.clip(233.9-np.hypot(u-379,v-263),0,1)
            t=m
        else:
            amp=cv2.GaussianBlur(np.abs(m-blur),(0,0),2.8)
            take=np.clip((amp-.006)*35,0,1)
            t=np.clip(.95*m+.13*(m-blur),0,1)
            if x==0 and y==0:
                take*=np.clip((u-18.)/35,0,1)*np.clip((492.-v)/49,0,1)
                take*=np.clip((757-u)/20,0,1)
            else:
                take*=np.clip((np.minimum(u,767-u)-8)/18.,0,1)
        sheet[y:y+512,x:x+768]=np.uint8(t*take*255)
    save(C/'Art/Plasma.png',sheet)
    # Amplitude, local slope and plate roughness for the gravity cuts.
    rng=np.random.default_rng(4812)
    a=np.zeros((1024,2048),np.float32)
    for i in range(8):
        n=5<<i
        tmp=rng.standard_normal((n,n*2)).astype('f')
        a+=cv2.resize(tmp,(2048,1024),interpolation=cv2.INTER_CUBIC)*(.61**i)
    a*=.19
    v,u=np.indices(a.shape,dtype='f')
    b=cv2.remap(a,u+176*a,v-67*a,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    d=cv2.Sobel(b,-1,1,0)-cv2.Sobel(b,-1,0,1)
    save(C/'Art/Crust.png',np.uint8(np.clip(.5+np.dstack([a,b,d*2.1]),0,1)*255))
if __name__=='__main__':prep()
