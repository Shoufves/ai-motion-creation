from base import *

def prepare():
    # The silhouette travels at a shallow angle. Retain only the main cut, not antialias dust.
    path=C/'Source/Outrider.png'
    if not path.exists():
        import shutil
        shutil.copyfile(ROOT/'generated_images/image-2026-12-31_16-18-23.png',path)
    a=cv2.imread(str(path),-1)
    cut=cv2.GaussianBlur(a[:,:,3],(5,5),1.25)
    mask=cv2.morphologyEx((cut>118).astype('B'),cv2.MORPH_CLOSE,np.ones((5,5),'B'))
    n,labels,stats,centers=cv2.connectedComponentsWithStats(mask)
    mask=(labels==np.argmax(stats[1:,4])+1).astype('B')*255
    save(C/'Art/Leap.png',cv2.GaussianBlur(mask,(7,7),1.3))
    # Re-engrave terrain, inverted aqueducts and illuminated clouds on different sides of the sheets.
    w,h=3072,1344
    y,x=np.mgrid[:h,:w].astype('f')
    x/=w
    y/=h
    def atlas(s,u,v):
        a=cv2.imread(str(C/('Art/'+s+'.png')),-1)
        return cv2.remap(a,u*a.shape[1],v*a.shape[0],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101).astype('f')/255
    a=atlas('Taiga',x*1.58-.17,y*.97+.035*np.sin(x*17))
    b=atlas('Spindles',x*1.3,.68-y*.82+.24*np.sin(9*x))
    coast=atlas('Basins',x*1.23,y*.59+.19)
    rock=atlas('Crust',x*1.7,y*1.61)
    fog=atlas('morning',x*1.36-.13,.935-y*.84-.26*np.sin(x*19.))
    n=atlas('district',x*2.5+y*.33,.68*y-.1*x)
    urban=cv2.cvtColor(n[:,:,:3],cv2.COLOR_BGR2GRAY)
    light=np.clip(coast[:,:,1]*.65+urban*.35,0,1)
    arch=np.clip(b[:,:,3]*1.6,0,1)
    cloud=np.clip(fog[:,:,3]*2.1,0,1)
    tint=(.17+.79*rock[:,:,0])*.062
    crease=np.clip((light-.44)*2.6,0,1)
    mat=np.dstack([np.clip(crease*.69+.27*a[:,:,2]+tint,0,1),
                   np.clip(arch*(.31+.64*b[:,:,2])+cloud*.18,0,1),
                   np.clip(cloud*(.21+.78*fog[:,:,1])+.027*rock[:,:,2],0,1)])
    save(C/'Art/Strata.png',np.uint8(255*mat))

if __name__=='__main__':prepare()
