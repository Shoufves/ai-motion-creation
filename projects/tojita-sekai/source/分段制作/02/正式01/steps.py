"""Far figure on 0104.3 plate A. One unit of path length is her height."""
from blue import *
from math import sin,cos,pi,sqrt,floor
from functools import lru_cache
import figure as fig
from PyQt5.QtGui import QPainter,QImage,QColor,QPainterPath
from scipy.interpolate import PchipInterpolator
ease=fig.s

# Keys are accumulated strides, not a sliding screen position. Halt on double support.
clock=PchipInterpolator([1493,1519,1538,1556,1575,1819,1848,1889,2082,2158,2739,2874,2911,2947,3040,3066,3257,3306,3346,3450],
    [0,1,2,3,4,18,19,21,32,36,69,77,79,80,80,81,92,95,96,96])
def cycle(f):
    s=float(clock(np.clip(f,1493,3450)))
    n=int(s)
    u=s-n
    gain=.34
    dist=(.045+gain*(s-.5)) if n else .215*u
    fixed=.045+gain*n
    a=fixed-gain if n else -.047
    active=a+(fixed+gain-a)*ease(.05,.94,u)
    z=sin(pi*u)**2
    pos=[(fixed-dist,0.,0.),(active-dist,.064*z,.38*sin(2*pi*u)*sin(pi*u))]
    if n%2:pos.reverse()
    return dist,s,pos

def bez(p,xy,shade):
    path=QPainterPath()
    path.moveTo(*xy[0])
    for k in xy[1:]:
        (path.lineTo if len(k)==2 else path.quadTo)(*k)
    path.closeSubpath()
    p.fillPath(path,QColor(shade))
def limb(p,h,k,r,t,c):
    x,y=h;dx,dy=k[0]-x,k[1]-y
    inv=1./max(1.,sqrt(dx*dx+dy*dy))
    nx,ny=dy*inv,-dx*inv
    pt=lambda q,d:(x+dx*q+nx*d,y+dy*q+ny*d)
    bez(p,[pt(0,r),(*pt(.48,(r+t)*.41),*pt(1,t)),(*pt(1.04,0),*pt(1,-t)),(*pt(.47,-r*1.05),*pt(0,-r))],c)
    p.setPen(QColor(c))
    p.setBrush(QColor(c))
    from PyQt5.QtCore import QPointF
    p.drawEllipse(QPointF(*k),float(t),float(t))

class Walk:
    def __init__(self):self.A=fig.Cel('A').paths
    def render(self,f):
        travel,s,pos=cycle(f)
        w,h=800,800
        im=QImage(w,h,QImage.Format_RGBA8888_Premultiplied)
        im.fill(0)
        p=QPainter(im);p.setRenderHint(QPainter.Antialiasing)
        p.translate(60.,0.)
        # As the weight goes over the planted foot, the pelvis rises.
        stride=ease(0.,.72,s)*(1.-ease(79.1,80,s)+ease(80,81,s)-ease(95,96,s))
        lift=19.*stride*cos(2*pi*s)+5*sin(.054*f)
        bob=7.+lift*.62
        swing=sin((s-.43)*pi)*stride
        lean=12*stride+13*(ease(1481,1504,f)-ease(1506,1527,f))
        for j in [1,0]:
            x,y,angle=pos[j]
            ankle=(340.+700*x,711.-700*y-1*j)
            hip=(340.+12*(1-2*j),356.+bob)
            dx,dy=ankle[0]-hip[0],ankle[1]-hip[1]
            d=sqrt(dx**2+dy**2)
            flex=sqrt(max(0.,188.**2-(d*.5)**2))*(.13+.66*min(1,y/.041))
            knee=(hip[0]+dx*.51+flex*dy/d,hip[1]+dy*.51-flex*dx/d)
            limb(p,hip,knee,23,13,'#555479' if j else '#393e5d')
            limb(p,knee,ankle,13,7,'#929bbd' if j else '#7981ac')
            p.save();p.translate(*ankle);p.rotate(angle*57.296)
            bez(p,[(-8,-4),(7,-4),(17,12,41,16),(49,23,38,24),(-10,24),(-12,11)],'#252c50')
            p.restore()
        def paint(i,far=False):
            ink,part,ops=self.A[i]
            def mappt(x,y):
                x,y=fig.pull(x,y,f,part)
                if part=='hair':y+=ease(327,155,x)*(16*sin(.07*f+.024*x)-7*stride+25*ease(2960,3020,f))
                if part=='hem':
                    u=ease(285,432,y)
                    x+=u*((x-334)*.16*stride-14*stride+7*sin(.1*f))
                    y-=u*(8*stride+6*swing)
                if i in [6,7]:
                    amt=ease(155,363,y)
                    x+=amt*(56+(1 if far else -1)*83*swing)+(28 if far else 0)
                    y-=amt*13*abs(swing)
                x+=lean*ease(359,106,y)
                return x,y+bob
            path=QPainterPath()
            for op,points in ops:
                method={'curveTo':'cubicTo','qCurveTo':'quadTo','closePath':'closeSubpath'}.get(op,op)
                getattr(path,method)(*(a for pt in points for a in mappt(*pt)))
            p.fillPath(path,QColor('#555573') if far else ink)
        for k in [6,7]:paint(k,True)
        for k in range(3,10):paint(k)
        p.end()
        a=np.frombuffer(im.constBits().asstring(im.byteCount()),'u1').reshape(h,w,4)
        return cv.GaussianBlur(a,(9,9),1.45).tobytes(),(travel,s,*[v for xy in pos for v in xy[:2]])
