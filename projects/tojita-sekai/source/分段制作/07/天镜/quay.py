"""Chart of the inflow at the upper right of the locked plate. Atlas coordinates."""
from studio import *
def inlet():
    src=rgb(art/'AtlasOrtho2.png')
    patch=src[:1376,3216:]
    diff=np.linalg.norm(patch.astype('f')-[147.,181.,247.],axis=2)
    m=np.uint8(diff<9)
    _,ids=cv.connectedComponents(m)
    bay=ids==ids[594,691]
    d=cv.distanceTransform(bay.astype('uint8'),cv.DIST_L2,5)
    yy,xx=np.indices(d.shape,dtype='f')
    x=xx+3216
    y=yy
    wave=rgb(old/'Art/ocean.png')
    grain=cv.resize(wave[:wave.shape[0]//2],(patch.shape[1],patch.shape[0]),interpolation=cv.INTER_AREA)[:,:,0]/255.
    s=np.clip((d-21.+51.*(grain-.41))/167.,0.,1.)[:,:,None]
    layer=(1.-s)*[75,202,209]+s*[24,82,165]
    layer+=np.clip((grain-.42)*97.,-18,49)[:,:,None]
    layer+=np.exp(-abs(d-21.+10*grain)[:,:,None]/3.5)*[55,26,29]
    out=np.uint8(layer.clip(0,255))
    def mark(a,b,w,col,off=(0,0)):
        q=np.round(np.array([a,b])+off-[3216,0]).astype('i')
        cv.line(out,q[0],q[1],col,w,cv.LINE_AA)
    def quay(a,b,w):
        mark(a,b,w+3,(19,58,124),(7,17))
        mark(a,b,w+3,(51,79,135))
        mark(a,b,w,(244,249,255))
        if w>10:
            mark(a,b,w-5,(188,210,223))
            mark(a,b,2,(68,121,170))
    # A lopsided graving basin receives the cantilever from the garden district.
    quay((3540,464),(3722,737),30)
    quay((3722,737),(3800,913),29)
    quay((3800,913),(4060,749),17)
    quay((3810,1009),(4140,805),14)
    for j in range(10):
        a=np.array([3815+29*j,995-18*j])
        quay(a,a+[-37,-55],6)
    for j in range(5):
        a=np.array([3786+j*39,921-j*24])
        length=[87,68,109,203,155][j]
        b=a+[-length*.62,-length]
        quay(a,b,9 if j!=3 else 18)
        if j!=3:
            mark(a+[-9,-37],b+[30,-2],11,(17,77,144),(4,11))
            mark(a+[-9,-37],b+[30,-2],10,(239,249,252))
            mark(a+[-9,-37],b+[30,-2],5,(236,136,153))
    quay((4055,750),(4210,651),14)
    quay((4210,651),(4126,514),15)
    for j in (0,1,2):
        a=(4158+20*j,621-13*j)
        b=(4134+20*j,570-15*j)
        quay(a,b,12)
    quay((4144,487),(4319,377),11)
    quay((4319,377),(4429,550),11)
    alpha=bay.astype('f')*np.clip((x-3430.)/205.,0.,1.)*np.clip((1295.-y)/99.,0.,1.)
    alpha=cv.GaussianBlur(alpha,(5,5),.78)[:,:,None]
    patch[:]=np.uint8(np.round(patch*(1.-alpha)+out*alpha))
    Image.fromarray(src).save(art/'AtlasQuay.png',compress_level=2)
if __name__=='__main__':inlet()
