"""A long exposure of a single cut in the sky. Metres are relative to the eye.
The sound clock and the spatial coordinate are intentionally distinct."""
from orchard import Mason,vectors,unit,curve,D,track
from studio import *
from scipy.interpolate import PchipInterpolator
from math import pi,sin,cos,tau
import random
HERE=home.parents[1]
FIRST=8283.52
STEP=1800./205.
def step(i):return FIRST+i*STEP
def score(f):return (f-FIRST)/STEP
def smooth(a,b,x):
    r=np.clip((np.asarray(x)-a)/(b-a),0.,1.)
    return r*r*(3-2*r)
# No periodic yaw, pitch or focal change. Only the chassis velocity, the
# elastic response of the neighbouring plates and the travelling light share a beat.
def distance():
    u=np.arange(-24,168,1./240.)
    t=u%1
    impulses=np.exp(-((t-.228)/.172)**2)+np.exp(-((t-1.228)/.172)**2)
    envelope=PchipInterpolator([-26,0,1,2,3,4,5,7,8,10,11,12,14,15,16,18,19,20,21,23,24,25,26,28,29,30,31,32,34,36,42,52,64,70,78,91,99,108,132,170],
     [.94,.83,1.02,1.26,1.56,1.97,1.32,1.84,2.12,1.54,1.78,2.47,1.82,2.25,2.8,1.52,1.91,2.5,1.59,2.36,2.84,1.87,2.1,3.1,2.2,2.43,3.18,3.64,2.81,2.11,3.22,2.7,4.8,2.1,2.8,3.5,4.1,4.2,2.5,1.])(u)
    v=envelope*(.715+.91*impulses)
    y=np.cumsum(v)*STEP/240.
    return PchipInterpolator(u,y-y[24*240])
odometer=distance()
# Art-directed banking only on changes of pressure. Pitch of the eye is linked
# to the tangent some distance ahead of its actual position.
def route():
    a=np.array([
    [-8,-8.,-14.,-12.,.687],[0,0.,0.,-10.,.715],
    [2,2.,4.,-8.,.721],[4,4.,10.,4.,.719],
    [6,0.,19.,14.,.695],[8,-16.,26.,21.,.688],
    [10,-31.,27.,15.,.731],[12,-35.,25.,2.,.737],
    [14,-24.,34.,-11.,.713],[16,-4.,56.,-17.,.703],
    [18,23.,70.,-16.,.737],[20,37.,72.,-7.,.713],
    [22,48.,65.,7.,.692],[24,42.,74.,12.,.68],
    [26,20.,97.,9.,.698],[28,4.,119.,4.,.719],
    [30,11.,163.,-10.,.735],[32,41.,211.,-19.,.69],
    [34,74.,225.,-15.,.713],[37,96.,234.,-2.,.73],
    [41,106.,263.,15.,.727],[48,114.,371.,4.,.686],
    [86,204.,211.,0.,.722],[150,442.,498.,0.,.715]])
    a[:,0]=odometer(a[:,0])
    return curve(a)
rail=route()
def center(y):
    a=rail(y)
    return vectors(a[...,0],y,a[...,1])
def station(i):
    y=odometer(i)
    r=rail(y)
    ahead=odometer(i+1.38)
    behind=odometer(i-.45)
    pos=center(y)
    n=unit(center(ahead)-center(behind))
    a=r[2]*D
    q=unit(np.cross(n,[0.,0.,1.]))
    h=np.cross(q,n)
    return pos,cos(a)*q+sin(a)*h,cos(a)*h-sin(a)*q,n,r[3]
def camera(t):return station(score(t))
def size(i):return float((odometer(i+.50)-odometer(i-.50))/STEP)
def frameat(i):
    pos,r,h,d,fl=station(i)
    def loc(x,y,z):
        return pos+np.asarray(x)[...,None]*r+np.asarray(y)[...,None]*d+np.asarray(z)[...,None]*h
    return loc
def polar(x,y,angle):return (x*np.cos(angle)-y*np.sin(angle),x*np.sin(angle)+y*np.cos(angle))
def gc(a,b):return np.stack(np.broadcast_arrays(a,b),axis=-1)
def opening(o):
    loc=frameat(0.)
    focus=station(0.)[-1]
    for side in (-1.,1.):
        u=np.linspace(-2.8,2.8,176)[None,:]
        v=np.linspace(0,4.,9)[:,None]
        x=u+.071
        y=-.032-.204*u+side*v
        p=loc(x*12/focus,12.,-y*12/focus)
        o.mesh(p,1,(side,0,0),gc(x,y))
    # A reflection, not a portal. Front and back take the same two-colour print.
    loc=frameat(4.35)
    for side in (-1,1):
        u=np.linspace(-1.03,1.03,191)[None,:]
        v=np.linspace(0,1,68)[:,None]
        z=v*side*1.14
        x0,z0=polar(u,z,.193)
        p=loc(1.8+x0*19.2,4.6*(-u*u-z*z)-abs(z)*.88,2.1+z0*19.2)
        o.mesh(p,2,(side,0,0),gc(u,z))
    # Sliver of the lake carried off below the line.
    loc=frameat(.33)
    u=np.linspace(-1.,1.,73)[None,:]
    v=np.linspace(-1.,1.,57)[:,None]
    p=loc(u*4.6-3.1,18.-v*2.2,-4.8+v*3.63)
    o.mesh(p,3,(0,0,0),gc(u,v))
def stroke(o,i,side,direction,w,l,tilt,hue,kind=5,lead=0.,sway=0.,fork=.0,depth=.0,bend=.0,offset=.0,group=1):
    # The narrow end of the porcelain lip points downrange; the other end curls
    # back over the camera. Coordinates belong to this bank, not the screen.
    loc=frameat(i)
    k=size(i)
    rnd=random.Random(381+round(i*198)+int(hue*71))
    angle=direction*D
    def surface(u,v,h=0.):
        a=angle+tilt*D*(u-.38)+sway*np.sin(u*4.5)
        inner=(3.12+lead+(.99+bend)*np.sin(u*pi*1.24)**2)
        envelope=.026+np.sin(np.pi*np.clip(u,0.,1.))**(.64+.22*rnd0)
        span=.46*w*envelope*(1.27-.87*u)
        r=inner+span*(.5+.5*v)
        y=(u-.264)*l*.47+2.42+depth*(v+1.)*span*.45+np.sin(3.*v+u*7)*.016*w
        mid=offset+fork*np.sin(4.1*u-.81)
        z=mid+.08*span*(1.-v*v)+h
        x,z=polar(r*side,z,a)
        return loc(x*k,y*k,z*k)
    rnd0=rnd.random()
    u=np.linspace(.0,1.,83)[:,None]
    v=np.linspace(-1.,1.,23)[None,:]
    flag=(i,side,hue)
    p=surface(u,v)
    o.mesh(p,kind,flag,gc(u,.5+.5*v))
    if kind in (5,11):
        o.mesh(surface(u,v,-.089),6,flag,gc(u,.5+.5*v))
        for q in (-1,1):
            b=np.linspace(-.086,.007,3)[None,:]
            o.mesh(surface(u,q,b),8,flag,gc(u,b*11.))
        # Lifted filaments along only one edge; no independent speed-line layer.
        for j in range(group):
            g=u*(.94-.031*j)+.019*j
            radius=.007+.009*rnd.random()
            vec=-1.05-.071*j-.14*np.sin(g*6.2)**2
            v1=np.array([0.,radius])[None,:]
            o.mesh(surface(g,vec+v1,.12+j*.112),9,(i,side,(j+int(hue))%4),gc(g,vec+v1))
def cloud(o,i,x,z,w,h,deg,kind,tilt,hue=0.,bend=.0):
    u=np.linspace(0.,1.,55)[None,:]
    v=np.linspace(0.,1.,19)[:,None]
    a=deg*D
    dx,dz=polar(w*(u-.5),h*(.5-v),a)
    loc=frameat(i)
    p=loc(x*1.36+.62*dx,tilt*(u-.5)+bend*np.sin(6.*u+2.*v),z*1.17+.62*dz)
    o.mesh(p,kind,(i,np.sign(x),hue),gc(u,v))
def feathers(o):
    # Four sets of exchanged downstrokes. There is space between the beats:
    # each third stroke goes over us, rather than filling the opposite foot.
    for j,row in enumerate([
      (1.,-1,25,10,27,39,1,5), (2.,1,-34,14,23,-7,2,7),
      (3.,-1,71,17,31,-75,3,7),(4.,1,-5,22,42,-63,4,5),
      (5.,1,36,13,25,-86,2,7),(6.,-1,5,16,28,53,0,5),
      (7.,1,-41,26,36,116,0,11),(8.,-1,18,25,45,-62,1,5),
      (9.,-1,-62,11,17,34,2,7),(10.,1,-3,15,24,93,3,5),
      (11.,-1,31,21,34,-100,2,7),(12.,1,-71,28,46,41,4,11),
      (13.,1,37,17,29,43,0,7),(14.,-1,5,21,36,82,1,5),
      (15.,1,-22,23,39,-116,3,7),(16.,-1,18,29,55,72,4,5),
      (17.,-1,79,14,26,29,2,7),(18.,1,16,17,40,51,3,11),
      (19.,1,-39,21,32,-77,2,7),(20.,-1,-16,28,39,51,0,5),
      (21.,1,-16,10,23,-63,2,7),(22.,-1,8,23,38,-57,1,5),
      (23.,1,77,27,36,96,4,5),(24.,-1,51,30,52,67,0,11),
      (25.,1,-11,19,32,-40,1,7),(26.,-1,-17,20,49,62,4,11),
      (27.,1,-78,25,21,97,2,7),(28.,-1,11,32,41,-74,3,5),
      (29.,1,-57,19,31,-30,2,5),(30.,-1,-21,22,46,132,1,7),
      (31.,1,-24,27,49,39,2,7),(32.,-1,46,28,54,-62,0,5),
      (33.,1,-24,28,42,-75,1,5),(34.,-1,18,26,45,-60,2,7)]):
        stroke(o,*row,lead=[.29,.23,-.36,-.39][j%4],sway=.046*sin(j*3.7),
               fork=1.82*cos(j*.528),depth=-.54+.207*(j%5),bend=.61*sin(j),group=[1,0,3,2,0][j%5])

def sails(o):
    # Solid cloud hems: their far, slow facets take the shadow of the fracture
    # before it reaches the long mirrored cut. These are not normalised billboards.
    def skin(first,last,side,ang,edge,arch,w,palette,pitch=.0):
        n=round((last-first)*23)+1
        t=np.linspace(0,1,n)[:,None]
        phase=first+(last-first)*t
        def cubic(vals):
            a,b,c,d=vals
            return a*(1.-t)**3+3*b*t*(1.-t)**2+3*c*t*t*(1.-t)+d*t*t*t
        a=cubic(ang)*D
        lip=cubic(edge)
        h=cubic(arch)
        def point(v,rise):
            bank=w*(.005+np.sin(t*pi)**.69)
            rho=lip+21.+bank*v
            crest=h+bank*np.sin(v*pi)*.21+.37*rise
            x,z=polar(side*rho,crest,a+pitch*v)
            y=odometer(phase)
            cp=center(y)
            q=cp+vectors(x,(v-.062)*bank*(.21-.53*t),z)
            return q
        v=np.linspace(0.,1.,57)[None,:]
        c=(first,last,palette)
        o.mesh(point(v,0.),13,c,gc(t,v))
        if w>60:
            o.mesh(point(v,-2.),14,c,gc(t,v))
            a1=np.linspace(-2,0,3)[None,:]
            o.mesh(point(0.,a1),15,c,gc(t,a1*0.))
        for k in range(2):
            vv=np.array([[0.,.0021/(1+k)]])-(k+1)*.009
            o.mesh(point(vv,.4),16,(first,last,float(k)),gc(t,vv))
    skin(-1.,6.85,1,[-37,-16,11,69],[23,9,11,22],[8,-16,-3,11],62.,4,.4)
    skin(2.2,11.9,-1,[32,77,-118,-69],[36,18,-4,33],[8,-24,10,15],104.,1,-.69)
    skin(5.4,11.33,1,[48,67,-52,31],[13,-5,7,25],[5,31,14,-7],91.,3,-.3)
    skin(9.4,16.8,1,[-59,-100,-83,44],[38,1,-6,56],[-5,-25,-12,29],112.,0,-.71)
    skin(11.16,19.13,-1,[21,-28,-206,-226],[26,10,7,17],[6,4,19,15],140.,2,.69)
    skin(15.,22.8,1,[166,99,-80,-106],[30,13,5,36],[-14,27,-31,16],135.,4,.84)
    skin(18.7,26.,-1,[-43,-28,45,72],[47,-11,31,46],[-11,-5,-14,21],143.,0,-.91)
    skin(21.7,29.65,1,[28,-38,-124,-127],[32,14,3,23],[41,10,15,22],184.,2,.73)
    skin(24.9,32.24,-1,[13,101,89,-43],[48,-16,22,23],[31,-22,-32,22],172.,3,.76)
    skin(28.6,36.8,1,[-2,77,129,39],[73,6,23,40],[-17,31,45,7],198.,1,.54)
def clouds(o):
    for arg in [
      (1.61,-13.,-.2,30.,20.,15,21,16.,0.,2.6),
      (3.52,20,-3.,46.,28.,-15,20,18.,0.,2.8),
      (4.77,-14.,19.,55.,33.,197,21,-18.,1.,3.2),
      (6.61,16.,-8.,67.,42.,210,22,18.,0.,4.6),
      (8.33,-15.,4.,74.,49.,26,20,-23,1.,4.),
      (9.72,16.,14.,85.,39.,196,21,26,3.,6.),
      (11.93,-20.,-6.,89.,48.,-25,22,14,1.,4.),
      (13.08,32.,-6.,94.,61.,241,20,32.,2.,13.),
      (15.3,-15.,19.,96.,52.,118,21,-29.,2.,2.),
      (16.8,38.,2.,90.,61.,185,21,64.,1.,6.),
      (17.59,-41.,-27.,134.,75.,-28,22,43.,0.,6.),
      (19.92,28.,-19.,111.,83.,-154,20,16.,0.,4.),
      (22.48,-31.,31.,148.,79.,-28,21,-42.,2.,5.),
      (23.88,12.,-40.,147.,91.,191,22,-23.,1.,5.),
      (25.38,57.,7.,138.,86.,209,20,31.,2.,9.),
      (27.26,-28.,-22.,136.,79.,-66,20,43.,1.,9.),
      (29.84,49.,40.,209.,124.,205,21,55.,1.,13.),
      (31.32,-64.,-6.,144.,72.,-39,22,45.,0.,5.),
      (32.47,19.,-67.,212.,133.,119,20,83.,2.,12.),
      (35.29,-39.,72.,243.,162.,-144,20,59.,0.,20.)]:
        cloud(o,*arg)
def fault(o):
    # One scored cut across two skies. Torsion of the print is independent
    # from the camera. The crack front runs ahead on each attack.
    u=np.linspace(1.41,37.,1430)[:,None]
    v=np.linspace(0.,1.,38)[None,:]
    angles=np.array([(1.,19.),(4.,17.),(6.,33.),(8.,67.),(10.,85.),(12.,33.),
        (14.,0.),(16.,-28.),(18.,-66.),(20.,-104.),(22.,-98.),(24.,-32.),
        (26.,0.),(28.,35.),(30.,43.),(32.,19.),(34.,-3.),(38.,11.)])
    a=PchipInterpolator(*angles.T)(u)*D
    y=odometer(u)
    c=center(y)
    s=(odometer(u+.5)-odometer(u-.5))/STEP
    for side in (-1.,1.):
        x=1.63*np.sin(u*.767)+1.42*np.sin(u*.315)
        z=2.28*np.sin(u*.593+.42)-.5
        pos=c+vectors(x*s,0.,z*s)
        xyz=np.broadcast_to(pos,(len(u),v.size,3))
        o.mesh(xyz,30.,vectors(0.*u+side,a,s),gc(u,v))
def build():
    o=Mason()
    opening(o);sails(o);clouds(o);feathers(o);fault(o)
    return o.get()
class Day(Plate):
    make=staticmethod(build)
    eye=staticmethod(camera)
    programs=['stride.vert','tissue.frag','aerial.frag','shutter.frag']
    def sources(self):
        return [(here/f).read_text(encoding='utf8') for f in self.programs]
    def __init__(self,w,samples=1):
        super().__init__(w)
        self.samples=samples
        c=self.c
        code=self.sources()
        self.geo=c.program(vertex_shader=code[0],fragment_shader=code[1])
        self.sky=c.program(vertex_shader=VTX,fragment_shader=code[2])
        self.lens=c.program(vertex_shader=VTX,fragment_shader=code[3])
        self.air=c.vertex_array(self.sky,[])
        self.finish=c.vertex_array(self.lens,[])
        data=self.make()
        buf=c.buffer(data.tobytes())
        self.body=c.vertex_array(self.geo,[(buf,'3f 2f 1f 3f','xyz','st','kind','color')])
        print('plate',len(data)//3,flush=True)
        self.maps()
        for i,(k,tx) in enumerate(self.tex.items()):
            tx.use(i)
            for pr in [self.sky,self.geo,self.lens]:
                if k in pr:pr[k]=i
        self.buff=c.texture((w,self.h),4,dtype='f1')
        self.buff.repeat_x=self.buff.repeat_y=False
        self.flow=c.texture((w,self.h),4,dtype='f2')
        self.flow.repeat_x=self.flow.repeat_y=False
        self.fb=c.framebuffer([self.buff,self.flow],c.depth_renderbuffer((w,self.h)))
        self.buff.use(14);self.flow.use(15)
        self.lens['pic']=14;self.lens['vel']=15
    def maps(self):
        self.upload('cloudbank',rgba(old/'Art/clouds.png'))
        self.upload('skyplate',rgb(HERE/'02/WhiteStreet/Art/VaultClouds.png'))
        self.upload('feather',rgb(art/'Aeolian.png'))
        self.upload('marble',rgb(HERE/'05/Art/Glaze.png'),True)
        self.upload('fiber',rgb(HERE/'05/Art/Filament.png'),True)
        self.upload('etch',rgb(art/'Skyskin.png'))
        self.upload('plume',rgba(HERE/'03/Recast/Art/crest.png'))
        self.upload('lagoon',rgb(old/'Art/ocean.png'))
    def stage(self,f):
        self.fb.use()
        self.fb.clear()
        b=score(f)
        c=self.c
        for suffix,t in [('',f),('1',f-.35)]:
            pos,rt,up,fw,fl=self.eye(t)
            for pr in [self.sky,self.geo]:
                for k,a in zip(('org','rt','up','fw','lens'),(pos,rt,up,fw,fl)):
                    if k+suffix in pr:pr[k+suffix].value=float(a) if k=='lens' else tuple(a)
        for pr in [self.geo,self.sky,self.lens]:
            if 'f' in pr:pr['f']=float(f)
            if 'beat' in pr:pr['beat']=float(b)
        c.disable(gl.DEPTH_TEST)
        self.air.render(vertices=3)
        c.enable(gl.DEPTH_TEST)
        self.body.render()
        c.disable(gl.DEPTH_TEST)
        self.target.use()
        self.finish.render(vertices=3)
        return self.read()
    def render(self,f):
        if self.samples==1:return self.stage(f)
        s=self.samples
        a=np.zeros((self.h,self.w,3),dtype=np.uint16)
        for t in np.linspace(-.128,.128,s):a+=self.stage(f+t)
        return ((a+s//2)//s).astype('uint8')
def test(klass=Day):
    mode,tag,w,*args=sys.argv[1:]
    w=int(w);c=klass(w,3 if mode=='fine' else 1)
    if mode in ('reel','fine'):
        b,e=map(int,args)
        output(review/(tag+'.mp4'),w,b,e,track(c,b,e),12)
    else:
        pictures=[]
        for f in map(int,args):
            a=c.render(f)
            if w>=1088:Image.fromarray(a).save(review/(tag+str(f)+'.png'),compress_level=2)
            pictures.append((f,a))
        board(tag,pictures,412,3)
if __name__=='__main__':test()
