"""The Orchard. Nadir and flight share Blender vertices and metric coordinates.
Eye faces north (+Y); positive Z points out of the lake towards the split ceiling."""
from studio import *
from scipy.interpolate import CubicSpline
from math import sin,cos,pi,sqrt,tau
S=math.sin
D=pi/180
def unit(a):
    a=np.asarray(a)
    return a/np.maximum(.00001,np.linalg.norm(a,axis=-1,keepdims=True))
def clamp(x,start,end):return max(0.,min(1.,(x-start)/(end-start)))
def soft(a,b,t):
    v=clamp(t,a,b)
    return v*v*(3-2*v)
def curve(keys):
    a=np.array(keys,dtype=float)
    return CubicSpline(a[:,0],a[:,1:],axis=0,bc_type='natural')
# Camera follows the collector's eastern lip. No beat is added to the angular spline.
route=curve([
 [8275,665,-2034,702,-12.5,.849],
 [8283,613,-1945,671,-11.4,.867],
 [8300,520,-1640,580,-6.4,.847],
 [8318,454,-1330,483,1.2,.809],
 [8340,384,-959,366,9.,.807],
 [8363,290,-627,257,14.,.784],
 [8387,223,-334,170,4.,.759],
 [8405,191,-148,125,-11.,.747],
 [8420,186,-24,116,-21.,.748],
 [8434,191,99,153,-31.,.771],
 [8449,214,230,227,-32.,.785],
 [8468,266,387,322,-16.,.756],
 [8493,312,532,405,2.,.769],
 [8510,388,612,500,11.,.797],
 [8526,402,663,637,14.,.766],
 [8543,445,728,778,21.,.74],
 [8565,498,935,1074,10.,.763],
 [8590,533,1275,1390,3.,.745]])
aim=curve([
 [8278,-.27,-.225],[8295,-.263,-.203],[8318,-.235,-.153],[8343,-.224,-.157],
 [8365,-.267,-.176],[8388,-.292,-.093],[8408,-.204,.033],[8423,-.093,.132],
 [8440,.175,.325],[8457,.39,.395],[8477,.76,.702],[8495,1.21,1.81],[8512,.827,2.74],[8531,.12,2.07],
 [8554,.12,.983],[8588,.47,.69]])
def view(t):
    v=route(t)
    n=unit([aim(t)[0],1.,aim(t)[1]])
    rt=unit(np.cross(n,[0.,0.,1.]))
    u=np.cross(rt,n)
    a=v[3]*D
    return v[:3],cos(a)*rt+sin(a)*u,cos(a)*u-sin(a)*rt,n,v[4]
def project(t,point):
    pos,r,u,d,fl=view(t)
    rel=point-pos
    depth=np.dot(rel,d)
    return np.array([np.dot(rel,r),-np.dot(rel,u)])*fl/max(.5,depth)
def color(c):
    return np.array(list(bytes.fromhex(c)),'f')/255.
def vectors(x,y,z):return np.stack(np.broadcast_arrays(x,y,z),axis=-1)
class Mason:
    def __init__(self):self.blocks=[];self.ids={}
    def mesh(self,xyz,idx,tint='ffffff',uv=None):
        p=np.asarray(xyz,'f')
        i,j=p.shape[:2]
        if (i,j) not in self.ids:
            ix=np.arange(i*j,dtype='i').reshape(i,j)[:-1,:-1]
            self.ids[i,j]=(ix.ravel()[:,None]+np.array([0,1,j,1,j+1,j])).ravel()
        a=np.empty((i,j,9),'f')
        a[:,:,:3]=p
        if uv is None:
            a[:,:,3]=np.linspace(0,1,j)
            a[:,:,4]=np.linspace(0,1,i)[:,None]
        else:a[:,:,3:5]=uv
        a[:,:,5]=idx
        a[:,:,6:]=color(tint) if isinstance(tint,str) else tint
        self.blocks.append(a.reshape(-1,9)[self.ids[i,j]])
    def skin(self,a,b,i,c):
        self.mesh(np.stack([a,b],axis=0),i,c)
    def tube(self,p,w,c,m=34,n=8):
        p=np.array(p)
        d=unit(np.gradient(p,axis=0))
        a=unit(np.cross(d,[0.,1.,.07]))
        b=np.cross(a,d)
        phi=np.linspace(0,tau,n+1)[None,:,None]
        self.mesh(p[:,None,:]+np.asarray(w).reshape(-1,1,1)*(np.cos(phi)*a[:,None,:]+np.sin(phi)*b[:,None,:]),m,c)
    def lathe(self,profile,c,i=34,x=0,y=0,ns=96,ang=0,span=tau):
        z,r=np.array(profile,dtype=float).T
        theta=np.linspace(ang,ang+span,ns+1)
        self.mesh(vectors(x+r[:,None]*np.cos(theta),y+r[:,None]*np.sin(theta),z[:,None]),i,c)
    def get(self):return np.vstack(self.blocks)

def corona(o):
    # Water is drawn down branching troughs into a central, fluted shaft.
    o.lathe([(0,126),(12,125),(27,97),(56,54),(120,45),(152,62),(170,114),(178,96),(158,29)],'2452a5',32)
    for h,w,col in [(30,100,'d6eafd'),(51,65,'fbfaf6'),(103,52,'7299bc'),(131,53,'edf9ff'),(137,60,'e53a67'),(147,66,'fafcf8')]:
        o.lathe([(h,w-9),(h+1.2,w),(h+6,w),(h+7,w-9)],col)
    for j in range(21):
        a=tau*j/21
        o.lathe([(13,119),(49,68),(88,48),(128,56),(171,103)],'f1fbff',31,ns=6,ang=a,span=.163)
        o.lathe([(18,116),(49,69),(86,52),(128,60),(171,106)],'b2def4',34,ns=4,ang=a+.028,span=.053)
    for j in range(8):
        phi=[-.089,.77,1.42,2.22,2.99,3.82,4.71,5.537][j]
        length=[403,415,348,430,379,328,366,428][j]
        lift=[83,266,199,161,228,142,162,92][j]
        width=[.49,.373,.41,.352,.411,.438,.343,.408][j]
        def blade(s,t,lower=0.):
            # t root -> lip, s left gutter -> right gutter. No scaled stock petal.
            v=t**1.4
            a=phi+s*width*(.91+.14*np.sin(pi*t)-.61*v**2)+.091*t
            radius=48.+(length-48.)*t*(1.-(.069+.024*j%2*.005)*s*s*t)
            seam=5.*(1.-np.cos(2.6*s))
            z=165+lift*v+41.*t*(1.-s*s)-21.*np.sin(pi*t)+14.*s*t+seam
            z-=lower*((1.-v)*(30.-17.*s*s)+4.7)
            return vectors(radius*np.cos(a),radius*np.sin(a),z)
        u=np.linspace(-1.,1.,39)[None,:]
        v=np.linspace(.0,1.,62)[:,None]
        o.mesh(blade(u,v),30,'fcfcf3')
        o.mesh(blade(u,v,1.),31,'abc5ef')
        for side in (-1.,1.):
            k=np.linspace(0,1,85)
            for q in (0,1):
                o.skin(blade(side,k,q),blade(.959*side,k,q),34,'101f59')
            o.skin(blade(side,k),blade(side,k,1),32,'3254ad')
            o.tube(blade(side,k,.47),.97,'f9faf5')
            o.tube(blade(side*.93,k,1.),1.3,'5bd8cf' if j%3 else 'df4768')
            # Raised bronze-coloured expansion clips and the chains under the lip.
            for t in [.23,.36,.38,.811,.832,.926]:
                m=np.linspace(t,t+.012,5)[:,None]
                b=np.linspace(.833,1.,7)*side
                o.mesh(blade(b,m,1.04),34,'f6f2e8')
                o.mesh(blade(b,m,-.075),34,'395584' if t<.9 else 'e73264')
        lip=np.linspace(-1,1,65)
        o.skin(blade(lip,1),blade(lip,1,1.),34,'1b407b')
        o.tube(blade(lip,1,.04),1.9,'f6fafc')
        o.tube(blade(lip,1,.88),1.2,'ff9daf' if j%2 else '97ffec')
        # Arched underside and secondary branching veins on the ceramic shells.
        pts=np.linspace(.01,.992,73)
        for i,off in enumerate([-.62,-.35,-.095,0,.095,.35,.62]):
            carrier=blade(off,pts,1.)
            carrier[:,2]-=(1.-pts)**2*57.*(1.-abs(off))+.63
            o.tube(carrier,((1.-pts)*5.8+1.)*(.71 if off!=0 else 1.61),'f9fbff' if i%2 else 'd9f5fc',n=9)
            if i==3:
                o.skin(carrier,blade(off,pts,1),32,'0f306a')
                o.tube(carrier-[0,0,3.8],1.9,'f43064')
            for z in [.21,.415,.64,.76]:
                q=np.linspace(z,z+.093,11)
                foot=blade(off,q,1.)
                foot[:,2]-=(1.-q)**2*57.*(1.-abs(off))+.63
                o.tube(foot*(1.-np.linspace(0.,1.,11)[:,None])+blade(off+.16,q,1.)*np.linspace(0.,1.,11)[:,None],.88,'f0f9ff')
        # Hand-painted overhang, recessed arch and leaf support at the source.
        for y in (.15,.336,.617):
            section=blade(lip,y,1.)
            o.tube(section-[0,0,1.4],1.1,'5179bd')
        o.tube(blade(np.zeros_like(pts),pts,-.05),2.4,'e7fcff')
    o.lathe([(168,86),(195,73),(208,58),(255,38),(290,28),(309,9)],'effaff',31)
    o.lathe([(205,64),(209,65),(217,67),(219,53)],'ff3866',34)
    for a in np.linspace(0,tau,17)[:-1]:
        o.lathe([(176,89),(241,56),(310,29),(389,11),(411,9)],'f2fafe',34,ns=6,ang=a,span=.242)
    o.lathe([(220,54),(313,33),(403,11),(466,4),(478,0)],'305aa2',32)

def shell(o):
    # This is one relief surface cut lengthwise. The same UV ink wraps over
    # its rim; 1 metre of glass does not magically become 1 metre of sky.
    def skin(a,y,side,h=0):
        path=338.+.402*(y-600.)+41.*np.sin(y*.0032)
        x=path+side*a
        z=854.-.000049*(np.maximum(0,y-490.))**2-.000034*(x-180.)**2
        return vectors(x,y,z+h)
    # Triangulate each face on one common lattice. The raised enamel channels
    # and underside ribs roll with the porcelain, including the cut edge.
    ys=np.concatenate([np.linspace(-2840,-36,125),np.linspace(-32.,1896.,483),np.linspace(1910.,5100.,171)])[:,None]
    r=np.concatenate([np.linspace(0,258,75),np.linspace(265,545,41),np.linspace(600,5110,85)])[None,:]
    for side in (-1,1):
        def paint(k,y,h,kind,shade=.5):
            o.mesh(skin(k,y,side,h),kind,(.5+.5*side,shade,0.),vectors(k,y,0.)[:,:,:2])
        for dz,kind in [(0,40),(10,41)]:
            paint(r,ys,dz,kind)
        for h,h1,kind in [(-.4,1.1,43),(1.1,9.,42),(9.,10.3,43)]:
            paint(0.,ys,np.array([[h,h1]]),kind)
        for j,k in enumerate([1.,7,21,53,57,108,179,271,389,582,901,1154]):
            w=[1.6,4,2.2,4,2.,10.,3.,21.,5.,12.,16.,11.][j]
            row=np.linspace(k,k+w,4)[None,:]
            paint(row,ys,10.9,44,.97 if j in (1,7) else .15)
        for j,y in enumerate([278,404,522,539,634,711,737,744,807,893,942,1024,1199,1440,1916,2298]):
            k=np.linspace(0.,1120.,223)[None,:]
            edge=y+(.16 if side>.5 else -.083)*k+.000097*k*k
            w=[8.,11.,2.,4.,13.][j%5]
            for h,h1,kind in [(10.,24.,45)]:
                paint(k,edge,np.array([[h],[h1]]),kind)
                paint(k,edge+w,np.array([[h],[h1]]),kind)
                paint(k,edge+np.array([[0.],[w]]),h1,44,.42)
        for j,k in enumerate([2.,6.,19.,27.,56.,67.,144.,353.,601.]):
            row=np.linspace(k,k+[.9,3.,7.,2.,1.,.66,1.,1.2,2.][j],3)[None,:]
            paint(row,ys,-.7,46,.17 if j in (1,2,6) else .87)
    # A rib of the outer vault rises out of the right lower bank and sweeps
    # across the flight. Its skins are flanged, and its soffit has real bays.
    def gallery(t,d,v):
        a=t*2.51+.039
        r=735.+d
        return vectors(465.+r*np.cos(a)+v*.16,945.+509.*t+418.*t*t+v,859.+r*np.sin(a)-v*.14)
    t=np.linspace(.0,1.354,245)[:,None]
    v=np.linspace(0,121,11)[None,:]
    for a,b,col,idx in [(0,121,'bfd9ff',47),(2,24,'284484',48),(30,88,'0b225d',48),(95,118,'233c84',48)]:
        o.mesh(gallery(t,-5. if idx==48 else 0.,np.linspace(a,b,9)[None,:]),idx,col)
    for j in [0,25,31,87,93,121]:
        wall=gallery(t,np.linspace(-14.,40.,9)[None,:],j)
        o.mesh(wall,47,'f3fcff' if j in [0,121] else 'a2d6f8')
        o.tube(wall[:,0],3.8 if j==0 else 2.6,'fafaf4' if j!=25 else 'f14e76',47)
    for y in np.linspace(.014,1.335,85):
        arch=gallery(y,-4.-32*np.sin(v*pi/121.),v)[0]
        o.tube(arch,2.42,'b5e0ff',47)
        o.skin(arch,gallery(y,-4.,v)[0],47,'6687b6')
    for j in range(4):
        a=np.linspace(0.,1.365,127)
        loc=gallery(a,-18.-j*9.-(290.-34.*j)*np.sin(a*pi/1.34)**3,-128.-j*37.)
        o.tube(loc,3.0 if j else 7.,'f3faff' if j!=1 else 'fe667d',47)
    # Secondary sweeping arcs behind the first reflected vault.
    for j in range(4):
        u=np.linspace(0,1,134)[:,None]
        a=3.476*u+.093
        e=np.linspace(0,1,5)[None,:]
        q=1360.+249*j+e*22.
        rib=vectors(780.-q*np.cos(a)+320*j,1740.+311*j+u*761.-e*36.,792.+q*np.sin(a))
        o.mesh(rib,47,'b6dcff')
        o.tube(rib[:,-1],5.,'ffffee',47)

def aqueduct(o):
    # Two intake spurs. Brackets follow the sweep of the upper embankment,
    # leaving daylight between each truss and the masonry below.
    for j,(x,y,z,span,k) in enumerate([(310,-1027,397,-1320,.36),(482,-850,314,1194,.18)]):
        def point(u,h=0,r=0):
            return vectors(x+span*u,y+u*span*k+144*u*u+r,z*(1.-.66*u)+h)
        u=np.linspace(0.,1.,93)
        r=np.linspace(-28.,28.,7)[None,:]
        o.mesh(point(u[:,None],-.004*r*r,r),34,'e5fcfa')
        for side in (-1,1):
            a=point(u,1.,side*28)
            o.skin(a,point(u,-19.,side*28),34,'284390')
            o.tube(a,3.2,'e6fbff')
            o.tube(a-[0,0,6],1.8,'f6426c' if j==0 else '97ffee')
            o.tube(a-[0,0,19],2.7,'ffffff')
            o.tube(point(u,9.,side*23),1.7,'ffffff')
        o.skin(point(u,-19,-28),point(u,-19,28),34,'96addd')
        for a in np.linspace(.019,.98,6):
            xx,yy,zz=point(a)
            o.lathe([(-80,48),(32,36),(zz-51,10),(zz-19,29)],'92b5ee',34,xx,yy,14)
            o.lathe([(zz-33,19),(zz-19,29),(zz-12,29)],'e3faff',34,xx,yy,16)
            for e in (-1,1):
                b=np.linspace(0,min(.108,a if e<0 else 1-a),17)
                o.tube(point(a+e*b,-19.-117.*(1.-b/.108)**2),4.,'b7ecfa')
        g=point(0.)
        o.lathe([(0,32),(z-28,16),(z-22,34),(z+28,34),(z+36,29),(z+41,0)],'ecffff',34,*g[:2])
        o.lathe([(z+14,35),(z+19,35)],'3675ac',34,*g[:2])
    t=np.linspace(.0,1.,121)
    a=t*np.pi
    p=vectors(396-86*np.cos(a),-938.5-88.5*np.cos(a),376.+41.5*np.cos(a)+148.*np.sin(a))
    offset=np.array([-8.1,7.9,0.])
    for side in [-1.,1.]:
        q=p+side*offset
        u=q+vectors(0.,0.,14.+13.*np.cos(a)**2)
        o.skin(q,u,34,'496bb2')
        for h,c in [(q,'f3fffd'),(q+[0,0,4.],'ef5c80'),(u,'ffffff')]:
            o.tube(h,1.67,c)
    o.skin(p+offset,p-offset,34,'27538c')
    for k in range(6,118,7):
        o.tube(np.linspace(p[k]+offset,p[k]-offset,6),1.36,'e4f9ff')
    o.skin(p+offset+[0,0,14.],p-offset+[0,0,14.],34,'f7ffff')
def launch(o):
    org,a,b,n,focal=view(8283.)
    for side in [-1,1]:
        y=np.linspace(0,1,38)[:,None]
        x=np.linspace(-2.4,2.4,143)[None,:]
        qx=x+.071
        qy=-.031-.204*x+y*side*2.68
        pos=org+290*n+(qx[:,:,None]*a-qy[:,:,None]*b)*290/focal
        o.mesh(pos,50,(.5+.5*side,0,0),vectors(qx,qy,0.)[:,:,:2])
def build_scene():
    o=Mason()
    corona(o);aqueduct(o);shell(o);launch(o)
    return o.get()
class Heaven(Plate):
    scene=staticmethod(build_scene)
    camera=staticmethod(view)
    files=('nadir.vert','ceramic.frag','heaven.frag','glass.frag')
    def extras(self):pass
    def prepare(self,a):return a
    def __init__(self,w,fine=False):
        super().__init__(w)
        c=self.c
        self.fine=fine
        vert,matte,sky,post=[(here/x).read_text(encoding='utf8') for x in self.files]
        self.shader=c.program(vertex_shader=vert,fragment_shader=matte)
        self.light=c.program(vertex_shader=(here/'map.vert').read_text(),fragment_shader='#version 330\nvoid main(){}')
        self.field=c.program(vertex_shader=VTX,fragment_shader=sky)
        self.air=c.vertex_array(self.field,[])
        self.out=c.program(vertex_shader=VTX,fragment_shader=post)
        self.lens=c.vertex_array(self.out,[])
        self.objects=[]
        geo=self.scene()
        static=geo[geo[:,5]<40.]
        city=self.prepare(np.load(work/'Cistern.npy').reshape(-1,9))
        for x in [city,static,geo[geo[:,5]>=40.]]:
            buf=c.buffer(x.tobytes())
            real=c.vertex_array(self.shader,[(buf,'3f 2f 1f 3f','xyz','st','kind','color')])
            shade=c.vertex_array(self.light,[(buf,'3f 24x','xyz')])
            self.objects.append((real,shade))
        print('scene',len(static)//3,len(geo)//3,flush=True)
        sz=4096 if fine else 3072
        self.depth=c.depth_texture((sz,sz))
        self.shadows=c.framebuffer(depth_attachment=self.depth)
        self.shadows.use();self.shadows.clear()
        c.enable(gl.DEPTH_TEST)
        for _,shadow in self.objects[:2]:shadow.render()
        c.disable(gl.DEPTH_TEST)
        self.depth.repeat_x=self.depth.repeat_y=False
        self.depth.compare_func='<='
        self.depth.use(0)
        self.shader['sunlight']=0
        self.upload('paint',rgb(old/'Art/sun.png'))
        self.upload('foam',rgb(old/'Art/ocean.png'))
        self.upload('grid',rgb(art/'AtlasOrtho2.png'))
        self.upload('cirrus',rgba(old/'Art/clouds.png'))
        self.extras()
        for i,(k,tx) in enumerate(self.tex.items(),1):
            tx.use(i)
            for pr in [self.shader,self.field,self.out]:
                if k in pr:pr[k]=i
        self.buff=c.texture((w,self.h),4,dtype='f1')
        self.buff.repeat_x=self.buff.repeat_y=False
        self.flow=c.texture((w,self.h),4,dtype='f2')
        self.flow.repeat_x=self.flow.repeat_y=False
        self.fb=c.framebuffer([self.buff,self.flow],c.depth_renderbuffer((w,self.h)))
        self.buff.use(14);self.flow.use(15)
        self.out['pic']=14;self.out['vel']=15
    def stage(self,f):
        self.fb.use()
        c=self.c
        self.fb.clear()
        c.disable(gl.DEPTH_TEST)
        for suffix,t in [('',f),('1',f-.32)]:
            pos,rt,up,fw,fl=self.camera(t)
            for pr in [self.shader,self.field]:
                for k,a in zip(('org','rt','up','fw','lens'),(pos,rt,up,fw,fl)):
                    if k+suffix in pr:pr[k+suffix].value=float(a) if k=='lens' else tuple(a)
        for pr in [self.shader,self.field,self.out]:
            if 'f' in pr:pr['f']=float(f)
        self.air.render(vertices=3)
        c.enable(gl.DEPTH_TEST)
        self.shader['shift']=(0.,0.)
        for va,_ in self.objects:va.render()
        if f<8488:
            for x,y in [(-2520,-204),(-2180,1620),(2400,260),(460,2240),(2670,2040),(0,-2300)]:
                self.shader['shift']=(float(x),float(y))
                self.objects[0][0].render()
        c.disable(gl.DEPTH_TEST)
        self.target.use()
        self.lens.render(vertices=3)
        return self.read()
    def render(self,f):
        if not self.fine:return self.stage(f)
        a=np.zeros((self.h,self.w,3),dtype=np.uint16)
        for t in [-.108,0,.108]:a+=self.stage(f+t)
        return ((a+1)//3).astype('uint8')
def track(cam,b,e):
    if b<8283:yield from decode(review/'Alveole.mp4',7945,b,8283,cam.w)
    for f in range(max(b,8283),e):yield f,cam.render(f)
if __name__=='__main__':
    mode,tag,width,*other=sys.argv[1:]
    w=int(width)
    h=Heaven(w,mode=='fine')
    if mode in ('reel','fine'):
        b,e=map(int,other)
        output(review/(tag+'.mp4'),w,b,e,track(h,b,e),13)
    else:
        pictures=[]
        for f in map(int,other):
            a=h.render(f)
            if w>=1088:Image.fromarray(a).save(review/(tag+str(f)+'.png'))
            pictures.append((f,a))
        board(tag,pictures,416,3)
