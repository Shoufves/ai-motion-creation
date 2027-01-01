from reed_plates import *
from math import sqrt

def night():
    p=Paper(2100,1090,417)
    r=p.rng
    for i in range(60):
        x=r.uniform(0.,2300.)
        a=r.uniform(-60,1130)
        L=r.uniform(120.,970.)
        for j in range(13):
            y=a+r.uniform(-13,25)
            p.arc([x-L,y,x-L*.74,y-2,x+.1*L,y,x+.17*L,y],r.uniform(14,194),r.uniform(.5,3),.7)
    for i in range(15):
        x=r.uniform(-150,2110)
        y=r.uniform(360,857)
        a=r.uniform(.2,1.1)
        # Layered scalloped vapor in engraving, with dark hollows between the ascending banks.
        for j in range(29):
            d=r.uniform(-1.,1.)
            h=y-240*a*(1-d*d)+r.uniform(-86,86)*a
            X=x+320*d*a
            rad=r.uniform(39,161)*a
            q=np.linspace(-.81,pi+.57,97)
            width=rad*(1.+.084*np.sin(q*6+j*.18)+.042*np.cos(q*13))
            path=np.stack((X+np.cos(q)*width,h-np.sin(q)*width),1)
            p.paint(path,74+3*j)
            p.paint(path,18,2.05)
            for k in range(5):
                p.trace(path+[.6,3+k*3.3],2.5,1.2,r.uniform(156,254))
            for k in range(13):
                p.trace(path+[.8,12+k*3.45],1.2,1,r.uniform(46,145))
    p.finish('fresco')

def wing():
    p=Paper(880,1920,17)
    r=p.rng
    # Long asymmetric bronze ginkgo leaves, split along the rim.
    arc1=bez([166,1840,334,1412,191,1090,88,583,66,438,183,123,488,61])
    arc2=bez([166,1840,495,1530,750,802,774,537,826,203,644,75,488,61])
    p.paint(np.vstack([arc1,arc2[::-1]]),61)
    for j in range(133):
        t=j/133
        end=15
        a=(1-t)*arc1+t*arc2
        a[:,1]+=56*np.exp(-((t-.61)/.041)**2)*(np.arange(len(a))/len(a))**2
        p.trace(a,r.uniform(3,10),r.uniform(1,6),5+168*t+23*sin(13*t))
        if j%3==1:
            p.trace(a,r.uniform(1.1,6),r.uniform(1.3,3.3),r.uniform(175,246))
        if j in [6,27,72,113,128]:
            p.paint(a,249,5.6);p.paint(a+2,3,1.5)
        if j%4:continue
        for k in range(3):
            y=r.integers(33,115)
            l=r.integers(25,49)
            side=(1 if t>.62 else -1)
            spread=(t if t<.62 else 1-t)*130
            z=a[y:y+l]+np.stack([np.linspace(0,spread*side,l),np.zeros(l)],1)
            p.trace(z,1.98,1.2,202)
    for j in (arc1,arc2):
        p.paint(j,6,18)
        p.paint(j,237,7)
    p.finish('sail')

def sun():
    p=Paper(1236,1236,3303)
    g=p.plate
    r=p.rng.uniform
    radius=574
    c=np.array([618.,618.])
    cv.circle(g,(1236,1236),1150,(237,237,237,255),-1,cv.LINE_AA)
    for k in range(136):
        x,y=r(-496,496),r(-482,482)
        L=r(12,103)
        if x*x+y*y>(radius-L-6)**2:continue
        for j in range(19):
            t=np.linspace(-1.,1.,55)
            q=np.stack((x+L*t,y+.45*L*np.sin(1.74*t+j*.042)+j*2),1)+c
            p.trace(q,r(.1,4.),1.,r(63,209))
    for i in range(292):
        y=r(-564,564)
        x=sqrt(max(0.,radius**2-y*y))
        t=np.linspace(-1,1,88)
        q=np.stack((x*t,y+8*np.sin(t*3+.37*i)),1)
        p.trace(q+c,r(.1,4.8),.72,r(22,157))
    p.finish('stippled')
if __name__=='__main__':
    night()
    wing()
    sun()
