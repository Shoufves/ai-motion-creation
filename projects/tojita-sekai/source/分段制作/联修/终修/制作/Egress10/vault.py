from base import *

def starchart():
    # Independent depth sheets. Star locations never depend on frame time.
    g=np.random.default_rng(1041)
    n=2304
    lenses=[]
    for d,(num,rad) in enumerate(((31200,1.17),(7200,1.68),(1950,2.82))):
        face=np.zeros((n,n),'B')
        x,y=g.uniform(-1.5,1.5,(2,num))
        stream=y+.20*x-.079*np.cos(3.21*x+.4)-.042*np.sin(9.11*x)
        near=np.exp(-((stream+.17)/.107)**2)
        far=np.exp(-((stream-.16)/.086)**2)
        clear=np.exp(-(stream/.071)**2)
        density=.20+.79*near+.66*far-.195*clear
        density*=.83+.24*np.sin(11*x-7*y)+.14*np.cos(39*y+3*x)
        bloom=g.random(num)
        b=g.uniform(.57,1.,num)
        for k in np.where(g.random(num)<density)[0]:
            x0,y0=int((.5+x[k]/3.)*n),int((.5+y[k]/3.)*n)
            radius=rad*(.5+bloom[k]**3)+(.8+.8*d)*bloom[k]**50
            cv2.circle(face,(x0*8,y0*8),round(radius*8),int(255*b[k]),-1,cv2.LINE_AA,shift=3)
        lenses.append(face)
    save(C/'Art/Parallax.png',np.dstack(lenses))
if __name__=='__main__':starchart()
