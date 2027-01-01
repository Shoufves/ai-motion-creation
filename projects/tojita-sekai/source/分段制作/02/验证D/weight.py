"""Staging in units of one figure height. Y down; Z away from the edge."""
from blue import *
from math import sin,cos,pi,sqrt
from functools import lru_cache
import figure as fig
from scipy.interpolate import PchipInterpolator
import sole
s=fig.s
def optics(f):
    u=s(1493,1550,f); v=s(1548,1586,f)
    return 492.-52.*u+918.*v,675.-57.*u+30.*v,423.-98.*u+30.*v,-.235+.101*u+.304*v
def stage(f):
    x,y,h,yaw=optics(f)
    pitch=.1+.081*s(1494,1534,f)-.019*s(1549,1580,f)
    cs,sn=cos(yaw),sin(yaw)
    c,b=cos(pitch),sin(pitch)
    return np.array([[cs,0.,-sn],[-sn*b,c,-cs*b],[sn*c,b,cs*c]]),np.array([x,y]),h
def project(f,v):
    basis,off,h=stage(f)
    pos=basis@np.array(v)
    return off+h*pos[:2]/(1.+pos[2]/8.6)
edge=.613
def route(x):return max(0.,x-edge)*.163
def support(x):return .109 if x>edge else 0.
# The origin of a footprint is the heel. Roll about the planted toe,
# never about the ankle. Units in the drawing are 700 per standing height.
TOE=48.
ANKLE=49.
BONE=159.
PLAN=[[(1495,1508,.239),(1522,1540,.765),(1558,1572,1.428),(1588,1603,2.066)],
      [(1508,1522,.454),(1542,1557,1.073),(1573,1587,1.751)]]
mass=PchipInterpolator([1362,1378,1391,1406,1441,1476,1491,1497,1508,1517,1523,1532,1540,1546,1555,1570,1585,1599],
    [-.008,-.018,-.041,-.069,-.064,-.04,-.011,.015,.106,.284,.387,.535,.704,.818,.933,1.263,1.599,1.90])
def shoe(f,j):
    x0=[-.077,.031][j]
    for lo,hi,x1 in PLAN[j]:
        if f>=hi:
            x0=x1
            continue
        peak=.47 if lo==1542 else (.265 if lo==1495 else .32)
        angle=peak*s(lo-(10 if lo==1542 else 6),lo+1,f)*(1.-s(lo+1,hi-1,f))
        if f<=lo:
            return x0,support(x0),angle
        u=(f-lo)/(hi-lo)
        x=x0+s(0.,1.,u)*(x1-x0)
        # Clear the nosing, then follow gravity down, braking before contact.
        y=support(x0)+(support(x1)-support(x0))*s((.261 if j else .595),1.,u)
        y-=(.052 if lo==1522 else (.079 if lo==1542 else .049))*sin(pi*u)**2
        if lo==1542:
            # Early clearance across the back edge of the high platform.
            y-=.016*(s(1542.,1546.,f)-s(1546.,1550.,f))
        return x,y,angle
    return x0,support(x0),0.

@lru_cache(512)
def rig(f):
    x=float(mass(f))
    base=project(f,(x,0.,route(x)))
    h=np.linalg.norm(base-project(f,(x,-1.,route(x))))
    feet=[]
    y=-1.e4
    for j in range(2):
        sx,sy,a=shoe(f,j)
        tip=project(f,(sx+TOE/700.,sy,route(sx)+(.035 if j else -.035)))
        ax,ay=(tip-base)*(700./h)
        ankle=np.array([354.+ax-TOE*cos(a)+ANKLE*sin(a),735.+ay-TOE*sin(a)-ANKLE*cos(a)])
        hx=354.+10.*(1-2*j)
        dx=ankle[0]-hx
        # Solve the intersection envelope before drawing either knee.
        y=max(y,ankle[1]-sqrt((BONE*2-1.05)**2-dx*dx))
        feet.append((sx,sy,a,tip,ankle,hx))
    return x,base,h,feet,y

def pose(f):
    x,base,h,feet,lo=rig(f)
    # Distributed response to load. Never interpolate above the reach limit.
    pad=1.7+.84*(1.-s(1495,1505,f))
    pad+=6.8*(s(1537,1543,f)-s(1543,1552,f))
    pad+=19.*(s(1529,1535,f)-s(1535,1539,f))
    pad+=2.4*(s(1556,1559,f)-s(1559,1564,f))
    cy=max(lo+1.,sum(rig(f+i)[4]*w for i,w in zip(range(-2,3),[1,2,3,2,1]))/9.+pad)
    legs=[]
    for sx,sy,a,tip,ankle,hx in feet:
        hip=np.array([hx,cy])
        dx,dy=ankle-hip
        d=np.hypot(dx,dy)
        assert d<=BONE*2,(f,d)
        knee=.5*(hip+ankle)+np.array([dy,-dx])*sqrt(BONE**2-(d*.5)**2)/d
        legs.append((hip,knee,ankle,tip,a))
    return x,base,h,cy-365.,legs


# Paint is sampled from the approved pose. Isolate the long glove and
# remove the hidden section from the torso plate before animating it.
def poly(size,points):
    a=np.zeros(size,'uint8')
    cv.fillPoly(a,[np.int32(points)],255,cv.LINE_AA)
    return a
def pre(pic):
    a=np.asarray(pic.convert('RGBa')).copy()
    return a
@lru_cache(1)
def artwork():
    im=pre(sole.custom('A'))
    hand=poly(im.shape[:2],[(568,402),(574,365),(587,349),(608,348),(635,373),(632,436),(624,463),(621,502),(613,575),(606,622),(606,660),(590,772),(594,794),(586,872),(557,915),(537,923),(531,901),(519,902),(522,885),(545,820),(559,771),(563,699),(558,642),(567,592),(571,516)])
    top=poly(im.shape[:2],[(0,0),(1023,0),(1023,875),(762,873),(720,897),(694,901),(651,895),(635,889),(642,879),(613,876),(580,862),(548,886),(480,918),(0,940)])
    arm=cv.multiply(im,np.repeat(hand[:,:,None],4,axis=2),scale=1/255.)
    main=cv.multiply(im,np.repeat(top[:,:,None],4,axis=2),scale=1/255.)
    # Fill the cloth beneath the occluded arm, with the palette of the
    # same artwork. The inner contour of the shoulder stays jointed.
    clear=cv.dilate(hand,np.ones((9,9),'u1'))
    clear[:419]=0
    sub=main[388:941,425:732].copy()
    sel=clear[388:941,425:732]
    sub[:,:,:3]=cv.inpaint(sub[:,:,:3],sel,7,cv.INPAINT_NS)
    sub[:,:,3]=cv.inpaint(sub[:,:,3],sel,7,cv.INPAINT_NS)
    main[388:941,425:732]=sub
    main[431:624,537:589]=0
    main[858:,:]=cv.multiply(main[858:,:],np.repeat(top[858:,:,None],4,axis=2),scale=1/255.)
    return im,main,arm,pre(sole.pair('A'))

def mix(dst,src):
    dst[:]=cv.add(src,cv.multiply(dst,np.repeat(255-src[:,:,3:4],4,axis=2),scale=1/255.))
def damp(a,amount):
    b=a.copy()
    b[:,:,:3]=cv.convertScaleAbs(b[:,:,:3],alpha=amount)
    return b
def stamp(dst,img,matrix,dark=1.):
    # Draw just the affected rectangle, sampling premultiplied pixels.
    corners=np.array([[0,0,1],[img.shape[1],0,1],[0,img.shape[0],1],[img.shape[1],img.shape[0],1]])@matrix.T
    x,y=np.maximum(0,np.floor(corners.min(axis=0)).astype(int)-2)
    r,b=np.minimum(1024,np.ceil(corners.max(axis=0)).astype(int)+2)
    if x>=r or y>=b:return
    m=matrix.copy()
    m[:,2]-=[x,y]
    src=cv.warpAffine(img,m,(r-x,b-y),flags=cv.INTER_LINEAR)
    mix(dst[y:b,x:r],src if dark==1 else damp(src,dark))
def matrix(point,pivot,sc,a):
    M=np.float32([[cos(a),-sin(a),0],[sin(a),cos(a),0]])*sc
    M[:,2]=np.array(point)-M[:,:2]@pivot
    return M
@lru_cache(1)
def fabric():
    im=artwork()[0]
    # Rectify the foreshortened right leg into UV strips before bending it.
    def strip(stations):
        y,l,r=np.float32(stations).T
        fy=np.arange(y[0],y[-1]+1)[:,None]
        axis=np.interp(fy,y,(l+r)*.5)
        width=np.interp(fy,y,r-l)
        if y[0]>1100:width*=1.+.119*np.sin((fy-y[0])/(y[-1]-y[0])*pi*1.5)
        # Build a small allowance at the occluded edge of the stocking.
        xx=axis+np.clip((np.arange(128)-64)[None,:],-width*.5+3,width*.5-3)
        tex=im[fy.astype(int),xx.astype(int)].copy()
        alpha=np.clip(width*.5+1.-np.abs(np.arange(128)[None,:]-64),0.,1.)
        # Feather inner ends over the paired strip at the kneecap.
        if y[0]>1100:
            alpha*=np.clip((fy-y[0])/14,0.,1.)
        else:
            alpha*=np.clip((y[-1]+2-fy)/8,0.,1.)
        tex[:,:,:3]=np.uint8(tex[:,:,:3]*alpha[:,:,None])
        tex[:,:,3]=np.uint8(255.*alpha)
        return tex
    thigh=strip([(905,577,661),(974,570,651),(1023,559,626),(1060,545,612),(1105,524,591),(1120,517,582)])
    shin=strip([(1142,509,580),(1180,496,567),(1219,489,554),(1261,486,541),(1325,483,525),(1343,481,524)])
    return thigh,shin
def leg(dst,coords,far):
    h,k,a,tip,roll=coords
    off=np.array([158.,96.])
    h,k,a=[v+off for v in (h,k,a)]
    thigh,shin=fabric()
    dark=.78 if far else 1.
    # The two ends overlap at the knee. The hem and the boot cover the
    # cropped edges; every strip carries the original painted contours.
    for i,(u,v,tex) in enumerate([(h,k,thigh),(k,a,shin)]):
        delta=v-u
        d=np.linalg.norm(delta)
        lateral=np.array([delta[1],-delta[0]])/d
        along=delta/d
        mm=np.zeros((2,3),'f4')
        mm[:,0]=lateral*.452
        mm[:,1]=along*(d+(18 if not i else 26))/tex.shape[0]
        mm[:,2]=u-64*mm[:,0]-(7. if not i else 10.)*along
        stamp(dst,tex,mm,dark)
    boot=artwork()[3][87:].copy()
    boot[:24]=np.uint8(boot[:24]*np.linspace(0.,1.,24)[:,None,None])
    stamp(dst,boot,matrix(a,[150.,143.],.16,roll),dark)

def perform(f):
    x,base,h,bob,legs=pose(f)
    standing,torso,arm,shoeArt=artwork()
    canvas=np.zeros((1024,1024,4),'u1')
    for j in (1,0):leg(canvas,legs[j],j==1)
    swing=np.clip((shoe(f,0)[0]-shoe(f,1)[0])*2.74,-1,1)
    lead=.055+.023*sin(f*.12)+.041*(s(1517,1534,f)-s(1538,1551,f))
    at=np.array([512.,461.+bob])
    mat=matrix(at,[640.,782.],.447, -lead)
    shoulder=mat@np.float32([603.,395.,1.])
    armBody=arm[320:948,487:659].copy()
    stamp(canvas,armBody,matrix(shoulder+[18.,2.],[116.,75.],.437,-.195-.383*swing),.73)
    stamp(canvas,torso[:934,:873],mat)
    stamp(canvas,armBody,matrix(shoulder,[116.,75.],.446,.34*swing-.036))
    # Wind phases propagate from the neck to the ends; lower mask only
    # reaches the loose fabric, never the planted heel.
    y,g=np.indices((468,452),dtype='f4')
    y+=45;g+=177
    sy=461.+bob
    a=.367-.282*s(1501.,1532.,f)+.198*s(1536.,1568.,f)
    top=np.clip((sy-146-y)/52,0,1)*np.clip((g-359)/110,0,1)
    dx=g-521;dy=y-sy+218.
    xx=g+top*(dx*(cos(a)-1)-dy*sin(a))
    yy=y+top*(dx*sin(a)+dy*(cos(a)-1))
    tail=np.clip((510-g)/216,0,1)*np.clip((sy-63-y)/78,0,1)
    yy+=tail*(16*np.sin(.101*f+.022*g)+12*np.sin(.049*f+.035*y))
    hem=np.clip((430-g)/82,0,1)*np.clip((y-sy+53.)/62.,0,1)
    yy+=hem*(11*sin(.157*f)+5.*swing)
    canvas[45:513,177:629]=cv.remap(canvas,xx.astype(np.float32),yy.astype(np.float32),cv.INTER_LINEAR)
    contacts=[v for legData in legs for v in legData[3]]
    return cv.GaussianBlur(canvas,(5,5),.81).tobytes(),(*base,h,x),contacts
