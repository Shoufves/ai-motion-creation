"""Independent relief mesh for the porcelain spine, mirrors and the wind farm."""
import numpy as np
from math import sin,cos,pi
from flight import path,course
def unit(a):
    return a/np.maximum(1.e-9,np.linalg.norm(a,axis=-1,keepdims=True))
class Mesh:
    def __init__(self):self.parts=[]
    def put(self,p,n,uv,k,indices):
        r=np.concatenate((p,n,uv,np.full_like(p[...,:1],k)),axis=-1)
        self.parts.append(r.reshape(-1,9)[indices.ravel()])
    def finish(self):return np.ascontiguousarray(np.vstack(self.parts),dtype='f4')
    def plate(self,nu,nv,d,k):
        u,v=np.meshgrid(np.linspace(0.,1.,nu+1),np.linspace(0.,1.,nv+1))
        a=d(u,v)
        p=np.stack(np.broadcast_arrays(*a[:3],u)[:3],-1)
        st=np.stack(np.broadcast_arrays(a[3],a[4]),-1) if len(a)>3 else np.stack((u,v),-1)
        n=unit(np.cross(np.gradient(p,axis=1),np.gradient(p,axis=0)))
        t=np.arange(u.size).reshape(u.shape)[:-1,:-1].reshape(-1,1)
        self.put(p,n,st,k,t+np.array([0,1,nu+1,nu+1,1,nu+2]))
    def beam(self,start,end,w,h,k,ref=(0,1,0),taper=1.):
        delta=np.array(end)-start
        s=unit(np.cross(delta,ref))*w*.5
        t=unit(np.cross(delta,s))*h*.5
        P=np.array([start-s-t,start+s-t,start+s+t,start-s+t,end-taper*(s+t),end+taper*(s-t),end+taper*(s+t),end+taper*(-s+t)])
        quads=P[np.array([[0,1,2,3],[4,7,6,5],[0,4,5,1],[1,5,6,2],[2,6,7,3],[3,7,4,0]])]
        norm=unit(np.cross(quads[:,1]-quads[:,0],quads[:,3]-quads[:,0]))
        self.put(quads,np.broadcast_to(norm[:,None,:],quads.shape),np.tile([[0,0],[1,0],[1,1],[0,1]],(6,1,1)),k,
                 np.arange(0,24,4)[:,None]+[0,1,2,0,2,3])
    def rod(self,x,y,z,z2,r,k,fac=1.,n=16):
        def face(u,v):
            R=r*(1.-u+fac*u)
            return x+R*np.cos(v*2*pi),y+R*np.sin(v*2*pi),z+u*(z2-z)
        self.plate(1,n,face,k)
        for a,b in [(z,r),(z2,r*fac)]:
            self.plate(1,n,lambda u,v:(x+b*u*np.cos(v*2*pi),y+b*u*np.sin(v*2*pi),a),k)
    def arch(self,a,b,z,y,r,lo,hi,w,d,k,res=56):
        for j in [0,1]:
            def face(u,v):
                t=lo+(hi-lo)*u
                return a+b*(r+v*w)*np.cos(t),y+(r+v*w)*np.sin(t),z+j*d
            self.plate(res,1,face,k)
            def side(u,v):
                t=lo+(hi-lo)*u
                return a+b*(r+j*w)*np.cos(t),y+(r+j*w)*np.sin(t),z+v*d
            self.plate(res,1,side,2 if k!=5 else k)
        for t in (lo,hi):
            self.plate(1,1,lambda u,v:(a+b*(r+u*w)*np.cos(t),y+(r+u*w)*np.sin(t),z+v*d),3)

# Registration points on the 02 spine. The glazed shell is a closed, curved loft;
# machined stems, saddles, apertures and the red cinch are separate solids.
edge=path([[.023,.65,.654],[.051,.599,.658],[.082,.554,.654],[.111,.476,.65],
 [.144,.294,.621],[.183,.217,.596],[.235,.17,.563],[.307,.163,.534],
 [.405,.218,.509],[.51,.284,.475],[.613,.331,.462],[.711,.36,.458],[.922,.392,.446]])
def ship():
    m=Mesh()
    def surface(u,v,side,slack=0):
        t=.023+.899*v
        left,right=np.moveaxis(edge(t),-1,0)
        a=left+(right-left)*u
        # Rounded forefoot and flared upper lip.
        r=.092+.582*np.sin(pi*v)**.73+.19*(1.-v)
        w=r*(.149+.808*np.sin(.19+2.38*u)**.56)+slack
        return (side*w,(a-.397)*5.665,(.47-t)*6.796,a,t)
    for sign in (-1.,1.):
        m.plate(40,76,lambda u,v:surface(u,v,sign),10)
        for a,b,slack,k,l in [(.017,.063,.013,4,.96),(.876,.917,.012,2,.87),(.926,1.,.012,1,.666)]:
            m.plate(3,51,lambda u,v:surface(a+u*(b-a),.009+l*v,sign,slack),k)
        m.plate(6,2,lambda u,v:surface(.862+.138*u,.285+.027*v,sign,.023),5)
    for t in (0.,1.):
        m.plate(4,65,lambda u,v:surface(t,v,2.*u-1.),11 if t==0 else 3)
        m.plate(16,2,lambda u,v:surface(u,t,2.*v-1.),2)
    for x,s in [(0.,1.),(-.379,.784),(.379,.784)]:
        for j,(y,z,back,r) in enumerate([(1.426,2.51,.26,.294),(1.013,2.047,-.422,.271),(.669,1.281,-1.27,.243),(.39,.49,-2.275,.211),(.168,-.605,-3.44,.154)]):
            if x and j==4:continue
            y-=abs(x)*.20
            z-=abs(x)*.927
            back+=abs(x)*.41
            r*=s
            m.rod(x,y,z,back,r*.725,3)
            m.rod(x,y,z,back+.42,r,2,.83)
            m.rod(x,y,back+.457,back+.313,r*1.033,3)
            m.rod(x,y,back+.412,back+.327,r*1.053,5 if j==0 else 4)
            m.rod(x,y,back+.235,back-.09,r*.774,11,.634)
            m.rod(x,y,back-.095,back-.127,r*.463,6)
            for a in [.62,.706,.936]:
                d=z+(back-z)*a*.722
                m.rod(x,y,d,d-.046,r*1.055,4 if a==.62 else 3)
    for side in (-1.,1.):
        for j in range(3):
            m.beam((side*(.186+.068*j),.21,-2.3),(side*(.103+.038*j),.237+.041*j,-3.584+.186*j),.047,.067,3)
        m.beam((side*.19,1.379,2.685),(side*.246,.892,.46),.183,.064,1)
    return m.finish()
