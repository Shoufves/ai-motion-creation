from math import sin,cos,pi
import numpy as np
def e(a,b,f):
    t=min(1.,max(0.,(f-a)/(b-a)))
    return t*t*(3.-2.*t)
def inherited(f):
    t=lambda a,b:e(a,b,f)
    breath=t(1551,1584);close=t(1564,1679);plan=t(1575,1644);lift=t(1613,1678);arc=t(1667,1763)
    level=t(1679,1762);run=.17*t(1710,1775)+.83*t(1775,1859)
    x=790-169*close+439*plan-108*lift-144*arc+205*run
    y=444+132*close+201*plan-350*lift+100*arc-20*run
    roll=-.046+.103*close-.277*plan+.393*arc-.264*run
    lens=2120-574*lift-512*arc
    rate=(96+55*breath+41*close)*(1+.265*plan-.662*lift+.154*level+1.042*run)
    yaw=.76-.25*breath-.15*close-.597*plan-.535*arc+.214*run
    pitch=.636-.133*close+.827*plan-1.127*level+.036*run
    return np.array([3.06*lift,-3.25 if f<1700 else 0.,1.33*plan+8.28*lift+1.25*arc+4.68*run,x,y,yaw,pitch,roll,lens,rate],float)
def pose(spec):
    x,y,z,u,v,h,p,r,l,s=spec
    forward=np.array([sin(h)*cos(p),sin(p),cos(h)*cos(p)])
    right=np.array([cos(h),0.,-sin(h)])
    down=np.cross(forward,right)
    view=np.array([right*cos(r)+down*sin(r),down*cos(r)-right*sin(r),forward])
    origin=spec[:3]-forward*l/s
    return origin,view,np.array([u,v,l])
def project(spec,q):
    eye,m,l=pose(spec)
    a=m@(np.array(q)-eye)
    return a[:2]*l[2]/a[2]+l[:2]

def spline(keys,f):
    k=np.asarray(keys,float); x=k[:,0];v=k[:,1:]
    if f<=x[0]:return v[0]
    if f>=x[-1]:return v[-1]
    i=int(np.searchsorted(x,f,'right')-1)
    d=np.diff(v,axis=0)/np.diff(x)[:,None]
    a,b=d[:-1],d[1:]
    m=np.vstack([d[0],np.where(a*b>0,2*a*b/np.where(abs(a+b)>1e-9,a+b,1.),0.),d[-1]])
    t=(f-x[i])/(x[i+1]-x[i])
    return v[i]+(v[i+1]-v[i])*t*t*(3-2*t)+t*(1-t)*(x[i+1]-x[i])*((1-t)*m[i]-t*m[i+1])
keys=[
    [1578,*inherited(1578)], [1579,*inherited(1579)],
    [1593,.27,-3.25,.64,786,606,.21,.896,-.102,1808,167],
    [1608,2.48,-3.25,3.73,982,625,-.38,1.326,-.16,1630,145],
    [1627,3.06,-3.25,8.03,907,558,-.95,1.556,-.115,1450,104],
    [1638,3.06,-3.25,8.42,885,538,-1.04,pi/2,-.039,1460,103],
    [1651,3.06,-3.25,8.51,927,476,-1.025,1.37,.04,1420,118],
    [1676,3.06,-3.25,8.61,1038,176,-1.027,.382,.077,1197,155],
    [1697,3.06,-3.25,8.61,1074,175,-1.281,.192,.021,1130,161],
    [1717,3.06,-3.25,8.61,1072,165,-1.413,.09,-.061,1065,170],
    [1731,3.06,-2.11,8.72,1007,362,-1.211,.165,-.118,987,199],
    [1746,3.06,-.38,9.35,964,552,-.825,.212,-.112,1038,193],
    [1758,3.06,0.,10.437,866,659,-.427,.212,-.084,978,188],
    [1775,3.06,0.,12.531,861,731,-.031,.251,-.029,882,225],
    [1787,3.06,0.,13.63,883,706,-.154,.238,.022,902,266],
    [1798,3.06,0.,13.73,943,609,-.643,.232,.075,966,292],
    [1809,3.06,0.,13.81,912,549,-.767,.227,.075,982,303],
    [1821,3.06,0.,14.062,943,514,-.711,.227,.026,1014,303],
    [1829,*inherited(1829)],[1830,*inherited(1830)]]
def axis(f):
    return inherited(f) if f<=1579 or f>=1829 else spline(keys,f)

def post(s):
    # World-space intersection of the near pier's trailing corner with the centre row.
    eye,axes,lens=pose(s)
    ray=axes[1]+axes[2]*(lens[1]-450.)/lens[2]
    q=np.array([4.67,0.,11.84])
    q[1]=-(q-eye)@ray/ray[1]
    return q

def edge(f):
    s=axis(f)
    return project(s,post(s))[0]

# Keep the existing shaft at its original world position. Track the near edge
# through a short lateral truck, with optical shift registered to the vane hub.
track=[[1803,edge(1803)],[1804,edge(1804)],[1807,687.],
       [1813,655.],[1820,624.],[1826,596.],[1827,588.],
       [1828,571.],[1829,edge(1829)],[1830,edge(1830)]]
def cam(f):
    s=axis(f)
    if 1804<f<1829:
        eye,r,lens=pose(s)
        hub=np.array([3.89,-.371*3.11,15.716])
        near=post(s)
        a=lens[2]/(r[2]@(near-eye))
        b=lens[2]/(r[2]@(hub-eye))
        slide=(project(s,near)[0]-spline(track,f)[0])/(a-b)
        s[:3]+=r[0]*slide
        s[3]+=b*slide
    return s
# The lip and the lift share a plan position, not an elevation.
flight=[
    [1575,-5.91,-4.26,-3.42,1.29,-.26,.61],
    [1588,-1.87,-4.24,-1.02,1.39,-.046,.8],
    [1602,.31,-3.51,1.68,1.06,-1.12,.43],
    [1613,2.26,-3.42,3.84,1.09,-.18,.76],
    [1625,3.07,-4.19,5.84,1.41,-.54,1.12],
    [1638,3.04,-3.56,7.02,1.26,-.23,.45],
    [1654,3.13,-3.375,7.98,.924,-.163,.72],
    [1678,3.24,-3.49,8.39,1.12,-.148,.63],
    [1695,3.25,-3.671,9.183,1.07,-.35,.86],
    [1709,3.34,-3.212,9.516,1.048,.64,.613],
    [1726,3.401,-1.517,9.382,1.149,1.042,.82],
    [1739,3.305,-.374,9.623,1.132,.187,.36],
    [1749,3.19,-.157,10.36,.96,-.115,.772],
    [1761,3.17,-.615,11.51,.763,-.324,.71],
    [1775,3.39,-.741,12.82,.618,.194,.71],
    [1791,3.39,-.546,13.931,.414,-.39,.41],
    [1802,3.18,-.324,14.245,.423,-.067,.83],
    [1812,3.094,-.225,14.61,.376,-.41,.51],
    [1821,3.292,-.744,15.357,.225,-.723,.64],
    [1826,3.561,-1.109,15.68,.124,-.743,.32],
    [1830,3.942,-1.989,15.73,.082,-.428,.75]]
def petal(f):return spline(flight,f)
