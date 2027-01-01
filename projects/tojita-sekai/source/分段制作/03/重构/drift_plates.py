"""Replacement hair only. Original face, back, fingers, hem and feet stay on the cel."""
from inks import *

def drift():
    a=read(ART/'Decision.png')
    h,w=a.shape[:2]
    mask=np.zeros((2160,3240),np.uint8)
    t=np.linspace(0,1,81)[:,None]
    def stroke(first,*segments):
        points=[]
        p=np.array(first)
        for seg in segments:
            v,b,end=np.asarray(seg).reshape(3,2)
            points.append((1-t)**3*p+3*t*(1-t)**2*v+3*(1-t)*t**2*b+t**3*end)
            p=end
        cv.fillPoly(mask,[np.rint(4*np.concatenate(points)).astype('i')],255,cv.LINE_AA)
    # Two main currents separate behind the nape. The tips diverge as they rise.
    stroke((501,41),(425,89,379,10,290,82),(338,56,360,70,388,85),
            (438,111,454,87,473,84),(407,101,381,184,242,128),
            (300,182,393,182,458,138),(471,130,481,126,502,109))
    stroke((490,36),(432,77,400,39,338,56),(400,35,433,75,490,34))
    stroke((445,73),(382,63,336,7,275,98),(346,15,373,69,445,76))
    stroke((477,69),(393,86,386,122,320,95),(348,121,385,125,425,102),
            (447,89,469,80,477,69))
    stroke((489,117),(415,181,369,218,323,169),(364,198,397,183,489,112))
    stroke((380,151),(315,196,287,163,242,166),(272,156,315,183,365,143))
    feather=cv.resize(mask,(w,h),interpolation=cv.INTER_AREA)
    y,x=np.indices((h,w))
    ix=(x<round(w*480/810))&(y<round(h*225/540))
    a[ix,3]=feather[ix]
    a[ix,:3]=[231,249,221]
    stow('Drift',a)

if __name__=='__main__':drift()
