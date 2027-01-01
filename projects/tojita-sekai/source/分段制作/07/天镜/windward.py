"""Hothouse: traverse the reservoir, catch the crown, sail under a peeling firmament."""
from orchard import *
from scipy.interpolate import PchipInterpolator
import random
rand=random.Random(7121)
D=math.pi/180
def drive(a):
    a=np.array(a,dtype=float)
    return PchipInterpolator(a[:,0],a[:,1:],axis=0)
def seam(y):
    return 321.+.25*(y-500.)+95.*np.sin(.004*(y-500.))
def height(x,y):
    return 815.-21.*np.sin(.004*(y-100.))-.000012*(x-450.)**2
def curves():
    path=curve([
    [8278,693,-2428,734,-11.,.77],
    [8283,600,-2058,669,-10.,.768],
    [8291,473,-1415,493,-5.,.74],
    [8301,394,-977,345,4.,.732],
    [8318,265,-575,231,15.,.754],
    [8336,216,-316,158,6.,.735],
    [8352,187,-109,123,-9.,.714],
    [8361,185,-21,115,-20.,.733],
    [8374,192,119,164,-26.,.762],
    [8387,257,289,286,-32.,.756],
    [8394,298,362,367,-32.,.74],
    [8406,375,489,555,-22.,.724],
    [8424,548,770,726,-7.,.699],
    [8442,676,1190,696,9.,.753],
    [8459,503,1561,681,16.,.772],
    [8479,355,1988,685,20.,.756],
    [8494,585,2358,713,16.,.723],
    [8508,781,2760,735,5.,.693],
    [8520,878,3128,760,-12.,.714],
    [8529,964,3390,850,-18.,.748],
    [8545,1140,3872,1026,-13.,.789],
    [8565,1326,4537,1207,1.,.76],
    [8584,1353,5026,1321,12.,.742]])
    look=curve([
    [8278,-.28,-.162],[8286,-.23,-.206],[8300,-.335,-.174],[8318,-.305,-.077],
    [8335,-.301,.007],[8356,-.15,.151],[8371,.239,.453],[8383,.619,.781],
    [8396,.627,1.23],[8409,.527,1.035],[8424,.105,.335],[8442,-.428,.224],
    [8459,-.335,.18],[8477,.521,.182],[8494,.621,.167],[8508,.321,.178],
    [8528,.325,.352],[8543,.365,.291],[8565,.058,.235],[8595,-.23,.125]])
    return path,look
location,orientation=curves()
def camera(t):
    p=location(t)
    n=unit([orientation(t)[0],1.,orientation(t)[1]])
    r=unit(np.cross(n,[.0,.0,1.]))
    v=np.cross(r,n)
    a=p[3]*D
    return p[:3],cos(a)*r+sin(a)*v,cos(a)*v-sin(a)*r,n,p[4]
def aperture(o):
    org,a,b,n,fl=camera(8283.)
    for side in [-1,1]:
        y=np.linspace(0,1,9)[:,None]
        x=np.linspace(-2.5,2.5,147)[None,:]
        qx=x+.071
        qy=-.031-.204*x+y*side*2.68
        pos=org+710.*n+(qx[:,:,None]*a-qy[:,:,None]*b)*710./fl
        o.mesh(pos,50,(.5+.5*side,0,0),vectors(qx,qy,0.)[:,:,:2])

def grove(o,p,width,high,turn,mode,brite):
    u=np.linspace(-.5,.5,9)[None,:]
    v=np.linspace(0,1,5)[:,None]
    a=turn*D
    w=width*(u+.001*v)
    d=(.15-.6*u*u)*width
    q=vectors(p[0]+w*cos(a)+d*sin(a),p[1]+w*sin(a)-d*cos(a),p[2]+high*(.966-v))
    o.mesh(q,mode,brite)

def channel(o):
    # The collector enters from the garden strip and empties into the round lake.
    R=random.Random(67244).uniform
    def course(t,r=0.,h=0.):
        k=t+.12
        return vectors(306+1140.*t+r*.26,-930.+316.*t+136.*np.sin(4.5*t)-r,273.-175.*t-57.*t*t+h)
    t=np.linspace(-1.06,1.042,256)
    def rail(r1,r2,z1,z2,i,c):
        a=np.linspace(0,1,7)[None,:]
        o.mesh(course(t[:,None],r1+(r2-r1)*a,z1+(z2-z1)*a),i,c)
    rail(-56,51,0,0,35,'31c8c2')
    rail(-61,60,-44,-44,31,'569fdb')
    for j in [-1.,1.]:
        rail(j*51,j*66,9,9,34,'f4f9ff')
        rail(j*51,j*51,0,9,34,'adcbe7')
        rail(j*66,j*61,9,-44,36,'f0f7ff')
        rail(j*68,j*68,-7,-14,34,'143566')
        for r,z,w,pal in [(66,9,3,'e8fcfb'),(66,-5,2,'92b6f3'),(65,-16,1.62,'f8ffff'),(61,-39,4.3,'d3e5fc'),(69,16.,.66,'fc686d')]:
            o.tube(course(t,j*r,z),w,pal)
        for u in np.arange(-1.,1.,.021):
            o.tube(course(u,68.*j,np.linspace(6,16,3)),.8,'627391',n=5)
    for u in (-.91,-.714,-.495,-.29,-.091,.212,.49,.715,.92):
        x,y,z=course(u)
        o.lathe([(-65,69),(32,43),(z-144,28),(z-75,38),(z-40,76)],'d0e7fa',32,x,y,23)
        for m in [-1,1]:
            a=np.linspace(0,1,25)
            o.tube(course(u+m*.139*a,0,-193+155*(2*a-a*a)),8.-4*a,'f4faff')
            o.skin(course(u+m*.139*a,0,-193+155*(2*a-a*a)),course(u+m*.139*a,0,-139+104*(2*a-a*a)),34,'26447a')
        o.lathe([(z-60,65),(z-55,70),(z-48,73)],'51bbb2',34,x,y,34)
    # A second channel returns on a branch that sweeps below our left shoulder.
    def garden(t,r=0,h=0):
        return vectors(270.+t*441.+r,-835.-531.*t+153*t*t+16.*np.sin(t*6.28),261.+246.*t-.60*r+h)
    t=np.linspace(-.88,.072,121)
    # A dipped porcelain ledge supports a thicket; broken spouts throw water back
    # into the common reservoir on the far side, not in front of the lens.
    o.skin(garden(t,-101),garden(t,57),35,'33b9d5')
    for j in (-101.,57.):
        o.skin(garden(t,j),garden(t,j,-32),36,'eaf3fa')
        o.tube(garden(t,j),4.,'effcfa')
        o.tube(garden(t,j,-26),2.2,'a0f2f9')
    for i in range(59):
        h=R(26.,78.)
        loc=garden(R(-.69,.083),R(-96.,-34.),-3.)
        grove(o,loc,h*1.71,h,R(28.,74.),52,R(.72,1.))
    for u in [-.8,-.6,-.29,-.07]:
        x,y,z=garden(u)
        o.lathe([(-10,50),(z-70,21),(z-6,44)],'e9fbfc',31,x,y,21)
    for k in range(117):
        u=R(-.77,.74)
        if .021<u<.202:continue
        side=R(51.,69.)*R(.97,1.07)*(-1 if k%3==1 else 1)
        h=R(22,82)*(1.32 if side>0 else .75)
        grove(o,course(u,side,7.),h*1.87,h,R(4,45),52,R(.59,1.0))
    for k in range(200):
        u=R(-.78,.8)
        if u>.17 and k%3:continue
        h=R(10,49)
        grove(o,course(u,69,6.),h*1.64,h,R(-4,31),51,R(.7,1.))
    for u in [-.37,-.345,.259,.624,.801,.818]:
        t=np.linspace(.0,1.,49)[:,None]
        b=np.linspace(-.014,.014,9)[None,:]
        z=course(u)[2]
        o.mesh(course(u+b,72.+28.*np.sqrt(t),4.-t*z),54,'61d5f7')

def lower_garden(o):
    # Smallest-scale cast relief retained on the deck just below the collector.
    R=random.Random(791).uniform
    for j in range(162):
        a=R(-1.46,2.12)
        radius=R(188,476)
        p=[radius*cos(a),radius*sin(a),R(23,43)]
        h=R(7.,25.)
        grove(o,p,h*1.8,h,R(-31,37),52,R(.50,.93))
    for j in range(30):
        a=R(-.76,.76)
        p=[R(79,182),R(-355,247),R(22,46)]
        h=R(16.,44.)
        grove(o,p,h*1.84,h,R(-21,24),51,R(.82,1.0))
    # Overflow from the cupped leaves.
    for j in range(4):
        t=np.linspace(-1.05+j*.60,-.98+j*.60,13)[None,:]
        h=np.linspace(0,1,54)[:,None]
        r=71.+36.*np.sqrt(h)
        o.mesh(vectors(r*np.cos(t),r*np.sin(t),143.-136.*h),54,'9aeff0')

def vault(o):
    # Scene units are metres along the crack and metres away from its edge.
    # The front, exposed laminae and back all use this coordinate system.
    yaxis=np.r_[np.linspace(-3300,-1010,100),np.linspace(-1000,4720,1431),np.linspace(4732,7190,97)][:,None]
    axis=np.r_[np.linspace(0.,264,67),np.linspace(272,608,43),np.linspace(640,4210,55)][None,:]
    for side in (-1.,1.):
        def emit(a,y,h,idx=41,k=.0,tone=.0):
            x=seam(y)+side*a
            o.mesh(vectors(x,y,height(x,y)+h),idx,(side*.5+.5,k,tone),vectors(a,y,0.)[:,:,:2])
        emit(axis,yaxis,0.,40)
        emit(axis,yaxis,14.,41)
        for z,z1,id_,v in [(-1,1.,43,.33),(1.,3.,42,.58),(3.,7.,42,.16),(7.,13.,42,.46),(13.,15.,43,.07)]:
            emit(0.,yaxis,np.array([[z,z1]]),id_,v)
        for x,w,h,c in [(1.,2.,2.,.08),(11.,3.,6.,.37),(17.,7.,3.,.88),(69.,11.,7.,.69),(187.,22.,15.,.78),(382.,26.,15.,.26)]:
            a=np.linspace(x,x+w,4)[None,:]
            emit(a,yaxis,14.+h,44,c)
            for edge in (x,x+w):emit(edge,yaxis,np.array([[14.,14.+h]]),45,c)
        # Split girders are raked around the hinge. Their cast panels are solid,
        # and their ends face the camera at a grazing angle as each bank lifts.
        I=random.Random(461+int(side))
        u=283
        while u<5200:
            u+=I.uniform(82.,253.)
            w=I.uniform(9.,31.)
            top=I.uniform(30.,70.)
            r=np.linspace(0.,963.,179)[None,:]
            y=u+(.078+.10*side)*r+.00053*r*r
            for v in [0,w]:
                emit(r,y+v,np.array([[12],[top]]),45,I.uniform(.27,.66))
            emit(r,y+np.array([[0.],[w]]),top,44,.3)
            emit(0.,u+np.array([[0.],[w]]),np.array([[12.,top]]),44,.52)
            if I.random()<.59:
                for k in (0,w-.9):
                    emit(r,y+k+np.array([[0.],[1.8]]),top+.78,43,.14)
            if I.random()<.36:
                u+=23.
                r=np.linspace(5.,236.,39)[None,:]
                emit(r,u+.12*r+np.array([[0.],[8.]]),21.,45,.86)
        # Flakes separated on one bank and still pinned to it at the far root.
        R=I.uniform
        for j in range(175):
            y=R(370,3720)
            a=R(1.4,37.5)
            th=R(1.4,43.)*(1.75 if j%7==0 else .66)
            w=R(1.3,28.6)
            h=R(5.,88.)
            e=np.linspace(0,1,7)[:,None];b=np.linspace(-1,1,3)[None,:]
            d=(a-w*e+b*.45*w*(1.-e*e))
            at=y+e*h
            emit(d,at,-.24-th*e**2,46,R(.06,.89),th*.036)
            emit(d,at,1.2-th*e**2,46,.4,th*.036)
        # A handful of long tears with very different free lengths.
        for j,(y,dy,w,k) in enumerate([(411,258,33,131),(790,404,63,150),(1413,299,51,134),(1762,510,109,195),(2448,203,51,136),(2780,396,94,86),(3134,324,36,91)]):
            if (j%2==0)!=(side<0.):continue
            t=np.linspace(0.,1.,81)[:,None]
            u=np.linspace(0.,1.,11)[None,:]
            r=18.+w*(u-.22)*np.sin(.36+2.76*t)**.72-17.*t
            v=y+dy*(1.-t)+u*w*.32
            h=-2.-k*t**1.78+u**2*(.13*k)*t+t*14.*np.sin(t*7.6+u)
            emit(r,v,h,46,.91,1.4)
            emit(r,v,h+2.5,46,.19,1.4)
            for j in [0,-1]:
                emit(r[:,j:j+1] if j==0 else r[:,-1:],v[:,j:j+1] if j==0 else v[:,-1:],h[:,j,None]+np.array([[0,2.5]]),46,.53,1.4)

def archway(o):
    # A broken, two-storey spine runs diagonally over BOTH banks. Gaps between
    # buttresses reveal the upturned day. The camera comes through its elbow.
    def pier(t,u,v):
        q=2.94*t
        return vectors(1560.-(1210.+v)*np.cos(q),3997.+818.*t+u+v*.23,682.+(795.+v)*np.sin(q)-u*.22)
    a=np.linspace(.0,1.12,222)[:,None]
    for start,stop,d,col in [(0.,175.,-32,'2c4989'),(176.,213.,-61.,'bad6ed'),(-77.,-52.,-61.,'e8f6fb')]:
        o.mesh(pier(a,np.linspace(start,stop,5)[None,:],d),47,col)
        for u in (start,stop):
            o.mesh(pier(a,u,np.linspace(d,91.,6)[None,:]),47,'8bc2ed')
            o.tube(pier(a.ravel(),u,d),5.3,'e4faff',47)
    for u in np.linspace(.02,1.105,109):
        t=np.linspace(0.,1.,13)
        q=pier(u,t*286-74,-55.-25.*np.sin(pi*t))
        o.skin(q,q+np.array([1,-1,13]),47,'aaddff')
        o.tube(q,2.3,'fbfeff',47,5)
    for i in range(5):
        t=np.linspace(0,1.095,130)
        u=-92.-i*25.
        h=-36.-(136.-15*i)*np.sin(t*8.9)**2
        o.tube(pier(t,u,h),7.8 if i==0 else 3.2,'eeeafc' if i else 'e34976',47,9)
    for i in (0,.057,.568,.694,.872):
        a=np.linspace(i,i+.055,16)[:,None]
        b=np.linspace(0,1,9)[None,:]
        o.mesh(pier(a,72,80.+234*b),48,'f6fcff')

def scene():
    o=Mason()
    corona(o);lower_garden(o);channel(o)
    vault(o);archway(o);aperture(o)
    return o.get()
class Sky(Heaven):
    files=('stratum.vert','opal.frag','loft.frag','outfly.frag')
    camera=staticmethod(camera)
    scene=staticmethod(scene)
    def extras(self):
        base=home.parents[1]
        self.upload('flora',rgba(base/'02/WhiteStreet/Art/Grove.png'))
        self.upload('sward',rgba(base/'02/WhiteStreet/Art/Wayside.png'))
        self.upload('bone',rgb(base/'02/Final04/Art/Hull.png'))
        self.upload('fibres',rgb(base/'05/Art/Glaze.png'))
    def prepare(self,data):
        a=data.reshape(-1,3,9)
        q=a[:,:,:3].mean(axis=1)
        keep=~((q[:,0]<-466.)&(q[:,1]>120.)&(a[:,0,5]==16.))
        return a[keep].reshape(-1,9).copy()
def test(tag,w,mode,args,cls=Sky):
    h=cls(w,mode=='fine')
    if mode in ('reel','fine'):
        b,e=map(int,args)
        output(review/(tag+'.mp4'),w,b,e,track(h,b,e),13)
    else:
        pictures=[]
        for f in map(int,args):
            a=h.render(f)
            if w>=1088:Image.fromarray(a).save(review/(tag+str(f)+'.png'),compress_level=2)
            pictures.append((f,a))
        board(tag,pictures,424,3)
if __name__=='__main__':
    mode,tag,w,*a=sys.argv[1:];test(tag,int(w),mode,a)
