"""Back panel of the camisole, separated from the two pale locks over it."""
from inks import *

def tailor():
    art=read(ART/'lift.png')
    h,w=art.shape[:2]
    # Coordinates from the 1440 x 810 drawing, shoulder inset begins 130 px from the left.
    mask=np.zeros((1620,2880),np.uint8)
    s=np.linspace(0,1,84)[:,None]
    def ink(value,first,*parts):
        a=np.asarray(first)
        path=[a[None,:]]
        for b in parts:
            if len(b)==2:
                a=np.asarray(b)
                path.append(a[None,:])
            else:
                p,q,b=np.asarray(b).reshape(3,2)
                path.append((1-s)**3*a+3*s*(1-s)**2*p+3*s*s*(1-s)*q+s**3*b)
                a=b
        xy=np.concatenate(path)+np.array([130,0])
        cv.fillPoly(mask,[np.int32(np.rint(2*xy))],value,cv.LINE_AA)
    # The arm contour, not the original deep back cut, sets the fabric boundary.
    ink(74,(193,487),(203,503,217,510,222,481),(274,509,377,515,445,501),
        (456,550,499,588,540,560),(562,596,567,699,548,754),(579,823),
        (284,823),(316,773),(305,688,256,633,227,567),(206,530,196,507,193,487))
    ink(114,(218,478),(248,501,371,514,446,498),(447,504),
        (367,523,298,516,237,498),(277,587,291,665,355,729),
        (281,684,231,546,218,478))
    ink(115,(545,580),(520,679,482,698,370,767),(473,707,487,688,545,580))
    ink(120,(547,639),(531,712,450,752,414,785),(505,756,528,753,548,765),
        (529,741,497,746,487,744),(541,706,531,673,547,639))
    ink(104,(303,698),(350,755,374,793,456,825),(418,825),(345,775,321,762,303,698))
    ink(122,(218,479),(213,447,220,422,233,401),(240,400),
        (223,422,221,450,225,489),(219,482))
    ink(126,(441,505),(448,446,462,367,490,359),(500,357),
        (467,368,457,438,448,505))
    # Hair laid over the straps; the edge travels clear of the raised arm.
    ink(175,(339,303),(302,462,158,402,222,611),(177,425,362,443,372,283))
    ink(231,(342,316),(302,435,207,412,216,560),(217,413,355,424,363,300))
    ink(204,(380,295),(358,379,347,475,286,552),(356,498,361,349,390,279))
    mask=cv.resize(mask,(w,h),interpolation=cv.INTER_AREA)
    art[:,:,2]=mask
    stow('Shoulder',art)

if __name__=='__main__':tailor()
