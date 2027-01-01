from inks import *
def bank():
    a=read(R/'02/Final02/Art/Azure.png')
    h,w=a.shape[:2]
    y,x=np.indices((h,w),np.float32)
    u,v=x/w,y/h
    r,g,b=a[:,:,:3].astype('f').transpose(2,0,1)
    m=np.clip((r-137+.17*(b-g))/63,0,1)
    m*=np.clip(np.minimum(u,1-u)*115,0,1)
    l=lum(a)
    q=(l-.65)*2.97
    L=cv.GaussianBlur(l,(0,0),4)
    z=np.clip(q+3.77*(l-L),0,1)
    z=.74*z+.26*stipple(z,x,y,6.31)
    # Separate the two halves of the existing cumulus bank and taper their underside.
    thresh=.67+.154*np.cos(4*u+1.1)+.13*np.sin(9*u+.44)
    mask=np.clip((thresh+.17*l+.09*(l-L)-v)*49,0,1)
    s=np.dstack([z,q,q,m*mask])
    stow('bank',s*255)
    # A high crest, using the underlying real brush marks rather than flat blue.
    a=read(R/'01/Final03/Film/Art/morning.png')
    h,w=a.shape[:2]
    y,x=np.indices((h,w),np.float32)
    l=lum(a)
    L=cv.GaussianBlur(l,(0,0),4)
    m=np.clip((a[:,:,0].astype('f')-83)/78,0,1)
    m*=np.clip(9*np.minimum(x/w,1-x/w),0,1)
    m*=np.clip((.85+.05*np.cos(17*x/w)+.08*l-y/h)*25,0,1)
    z=np.clip((l-.45)*1.82+2.3*(l-L),0,1)
    z=.75*z+.25*stipple(z,x,y,6.3)
    stow('crest',255*np.dstack([z,z,l,m]))
if __name__=='__main__':bank()
