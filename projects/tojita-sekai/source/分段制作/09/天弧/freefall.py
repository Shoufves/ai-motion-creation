"""A1: backward track, viewing the travelled spline.  x right, y down, z into the picture."""
from lift import Limb
from frame import *
from scipy.interpolate import CubicSpline
import orbit

# Travel coordinates, not a time remapping of the old camera. Coast through the rest after beat seven.
release=spline([[10109.,0.],[10110.,.044],[10111.,.084],[10112.,.112],[10113.,.124],[10114.33,.131]])
def motion(f):
    if f<10114.33:return float(release(f)[0])
    if f<10220.83:return .110+float(orbit.rail(f)[0])
    return float(runout(f)[0])
runout=spline([[10220.83,15.06],[10224,15.49],[10228.67,15.82],[10233.,16.86],
               [10235.52,16.94],[10242.,18.58],[10245.66,18.83],[10250.,20.46]])
# The track is tangent to the lower atmosphere. C - lookback supplies a real yaw and pitch.
guide=CubicSpline([-8.,0.,1.25,2.4,4.34,6.17,8.08,10.3,12.96,14.16,16.9,19.1,21.9,26.],
                  [[0,0],[0,0],[0,0],[.15,-.19],[1.53,-.62],[2.22,-.66],[1.49,-.20],
                   [-.45,.39],[-2.13,.12],[-2.25,-.18],[-1.21,-.71],[.41,-.56],[.86,.18],[.33,.65]])
bank=CubicSpline([0,1.2,2.7,4.36,5.41,6.36,8.44,10.16,12.7,14.56,16.5,19.,20.56,22.5],
                 [0,0,-23,13,59,89,118,112,55,11,-31,-24,-8,17],bc_type='clamped')
def C(t):
    return np.array([*(guide(t) if t>1.2 else [0.,0.]),-t])
def unit(v):return v/np.linalg.norm(v)
def basis(t):
    c=C(t)
    z=unit(C(t-1.64)-c)
    y0=np.array([0,1,0])
    r=unit(np.cross(y0,z))
    d=np.cross(z,r)
    a=np.deg2rad(bank(t)) if t>1.2 else .0
    return np.array([r*cos(a)-d*sin(a),r*sin(a)+d*cos(a),z])
def vec(p):return tuple(map(float,p))
def pose(t):
    V=basis(t)
    return dict(camera=vec(C(t)),right=vec(V[0]),down=vec(V[1]),gaze=vec(V[2]),s=float(t))
def grid(c):
    nx,ny=165,28
    y,x=np.mgrid[0:ny+1,0:nx+1]
    vbo=c.buffer(np.vstack([x.ravel()/nx,y.ravel()/ny]).T.astype('f4').tobytes())
    off=np.array([0,1,nx+2,0,nx+2,nx+1])
    indices=(x[:-1,:-1]+(nx+1)*y[:-1,:-1]).ravel()[:,None]+off
    return vbo,c.buffer(indices.astype('u4').tobytes())
class Fall(Limb):
    def __init__(self,w):
        super().__init__(w)
        for k in ('WideLoam','WideCoves','WideBloom'):
            self.upload(k,np.asarray(Image.open(art/(k+'.png'))))
        from lift import knock
        self.upload('Scion',knock(art/'Scion.png'))
        self.texture=self.c.texture((self.w,self.h),4)
        self.texture.repeat_x=self.texture.repeat_y=False
        self.surface=self.c.framebuffer([self.texture])
        self.tex['View']=self.texture
        self.airspace=self.common+read('fall.glsl')+read('airspace.frag')
        self.screen=self.common+read('fall.glsl')+read('eyeline.frag')
        self.p=self.c.program(vertex_shader=read('pages.vert'),fragment_shader=self.common+read('pages.frag'))
        a,b=grid(self.c)
        self.vao=self.c.vertex_array(self.p,[(a,'2f','xy')],b)
    def frontispiece(self,mesh,t,f):
        if t<10.:
            for k,d in enumerate((1.57,1.34,1.12)):
                mesh(k,-d,0.,0.,3.555555556*d/.91)
            mesh(3,-1.76,.0,.0,1.77777778*1.76/.91)
    def station(self,z):
        return C(z),basis(z)
    def draw(self,f,t,eye):
        p=self.p
        i=0
        for k,v in self.tex.items():
            if k in p:v.use(i);p[k].value=i;i+=1
        for k,v in dict(eye,f=float(f),W=float(self.w)).items():
            if k in p:p[k].value=v
        self.c.enable(gl.BLEND)
        self.c.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
        def mesh(k,z,x,y,width,angle=0.,aspect=.5625,depth=.0,turn=.0,id=0):
            if z>t+abs(depth)+abs(turn)+.09 or t-z>13: return
            point,v=self.station(z)
            center=point+x*v[0]+y*v[1]
            u=v[0]*cos(angle)+v[1]*sin(angle)
            h=-v[0]*sin(angle)+v[1]*cos(angle)
            args=dict(mode=k,n=id,origin=vec(center),gu=vec(u*width),gv=vec(h*width*aspect),
                      normal=vec(v[2]),bend=vec([depth,turn,t-z]))
            for key,value in args.items():
                if key in p:p[key].value=value
            self.vao.render()
        self.frontispiece(mesh,t,f)
        self.reliefs(mesh,t)
        self.c.disable(gl.BLEND)
    def reliefs(self,mesh,t):
        # Elements don't follow the camera. Offsets are in each station's transported frame.
        mesh(4,1.62,-.04,.95,4.25,-.29,.495,.28,-.69)
        mesh(5,2.63,.66,-.42,3.84,.26,.31,-.2,.17,0)
        mesh(6,3.92,.13,-.66,3.14,.89,.27,-.21,.44,0)
        mesh(5,5.5,-1.12,.53,3.58,-.51,.32,.14,-.88,1)
        mesh(7,6.96,.96,-.30,4.6,-.65,.435,-.34,.19)
        mesh(8,7.84,.82,1.04,3.36,-.73,.49,.31,.51)
        mesh(5,9.25,-.8,-.49,3.45,-1.33,.26,.12,.87,0)
        mesh(6,10.76,-.52,.67,4.16,-.58,.28,-.26,-.64,1)
        mesh(9,12.55,1.45,-.064,3.63,.074,.52,.35,.37)
        mesh(5,13.68,-.64,.35,3.86,-.32,.22,.11,-.35,1)
        mesh(10,15.53,.21,.83,4.89,.04,.39,-.31,-.90)
        mesh(5,17.72,.3,-.73,4.56,.16,.36,-.39,.41,0)
        mesh(12,16.88,.52,.05,8.86,-.48,.56,.025,.29)
        for i,(z,x,y,w) in enumerate([(1.3,.47,-.13,.28),(1.65,.29,-.12,.105),(2.04,-.57,.33,.18),
            (3.6,-.39,.09,.095),(4.01,.08,.25,.114),(5.27,.28,-.41,.18),(6.95,-.31,-.33,.19),
            (7.05,-.12,-.5,.092),(10.04,.25,.27,.13),(10.51,-.28,-.06,.15),(12.38,-.36,.32,.17),
            (13.04,.26,.07,.095),(15.05,.21,-.16,.072),(16.79,-.42,.22,.28),(18.27,.24,.12,.15)]):
            mesh(11,z,x,y,w,1.876*i,1.,0.,.0,i)
    def shot(self,f):
        if f>=10249.6:return super().shot(f)
        self.surface.use()
        t=motion(f)
        eye=pose(t)
        self.run('vacuum',self.airspace,f=float(f),W=float(self.w),**eye)
        self.draw(f,t,eye)
        self.texture.build_mipmaps(max_level=6)
        self.target.use()
        self.run('retina',self.screen,W=float(self.w),f=float(f),**eye)
        return self.read()
    def render(self,f):
        if f>=10250:
            beats=(10250,10268,10285,10303,10321,10338,10356,10373)
            steps=(14 if self.w>=1184 else 7) if min(abs(f-g) for g in beats)<5 else (8 if self.w>=1184 else 4)
            offsets=np.linspace(0.,.137,steps) if f in beats else np.linspace(-.133,.133,steps)
            return np.rint(np.mean([self.shot(f+d) for d in offsets],axis=0,dtype='f4')).astype('uint8')
        if f==10110:return self.shot(f)
        v=abs(motion(f+.4)-motion(f-.4))
        n=(10 if v>.08 else 4 if v>.034 else 1)
        if self.w<900:n=min(n,3)
        if n==1:return self.shot(f)
        k=.103 if f<10123 else .127
        return np.rint(np.mean([self.shot(f+d) for d in np.linspace(-k,k,n)],axis=0,dtype='f4')).astype('uint8')
if __name__=='__main__':run(Fall)
