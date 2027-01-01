"""Rail-less camera. One unit of Z per frame until the pressure wall."""
from studio import *
from scipy.interpolate import CubicSpline,PchipInterpolator
from math import sin,cos,pi,tau,sqrt
import random
D=pi/180.
ARCHIVE=home.parents[1]/'03/Recast/Art'
MATERIAL=['flat','morning','citadel','district','crest','Spine','plinth','bloom','brine','Chasm','vapor','petal0','petal1','petal2','roller','turn2','flume','Valley','ether','glass','ink','hand','lake','sky','bolt','petal','chart','dawn','fan','ember','tile']
# Palette indices are plates, not lights: 0 true colour, 1 paper, 2 indigo, 3 sky,
# 4 rose, 5 jade, 6 positive/negative print, 7 opaline, 8 ink, 9 chalk.
W,B,N,R,M,P,L,I,C,X=1,2,3,4,5,6,7,8,9,10
def ease(a,b,x):
    v=np.clip((x-a)/(b-a),0.,1.)
    return v*v*(3-2*v)
def path(a):return CubicSpline(a[:,0],a[:,1:],axis=0,bc_type='natural')
# Hand-placed survey points are (F, east, altitude, roll, lens).
tracks=np.array([
 [8243,0,2,-12,.84],[8283,0,0,-12,.845],[8310,0,-4,-10,.9],[8332,7,-6,4,.87],
 [8357,21,2,31,.84],[8380,25,17,49,.75],[8403,18,35,65,.75],[8424,6,38,46,.84],
 [8454,-23,24,15,.92],[8488,-46,16,-8,.81],[8520,-46,27,-25,.82],
 [8554,-28,37,-10,.74],[8586,2,39,-4,.82],[8618,27,41,11,.83],
 [8641,36,49,18,.78],[8670,30,73,31,.79],[8705,-1,110,49,.86],
 [8740,-14,158,19,.8],[8775,-4,192,-16,.84],[8808,12,210,-17,.85],
 [8838,18,212,-7,.86],[8845,18,212,-5,.85],[8862,18,212,-4,.86],[8872,18,212,-5,.76],
 [8890,15,210,-11,.73],[8916,8,185,-40,.79],[8942,14,162,-35,.83],
 [8976,47,155,-13,.86],[8997,57,161,9,.86],[9020,52,168,16,.81],
 [9057,44,164,6,.84],[9090,39,159,-12,.88],[9115,37,159,-8,.89],
 [9131,38,168,-6,.79],[9162,54,200,-25,.78],[9198,87,251,-48,.82],
 [9224,88,291,-36,.82],[9250,64,317,-8,.80],[9279,42,344,11,.86],
 [9301,35,357,6,.81],[9338,35,360,-9,.79],[9400,35,360,-9,.79]],float)
rail=path(tracks)
zcurve=PchipInterpolator([8220,8283,8311,8354,8424,8480,8530,8565,8635,8705,8775,8828,8840,8845,8852,8863,8871,8879,8900,8986,9021,9118,9150,9198,9250,9301,9338,9420],
[8220,8283,8311,8354,8424,8480,8530,8565,8635,8705,8775,8828,8840,8845,8843.85,8843.06,8846.5,8859,8881,8977,9012,9108,9135,9190,9230,9288,9338,9420])
def norm(v):return v/np.maximum(1e-9,np.linalg.norm(v,axis=-1,keepdims=True))
def up(f):
    a=rail(f)[...,2]*D
    return np.stack([-np.sin(a),np.cos(a),a*0],axis=-1)
def spine(f):
    c=rail(f)
    return np.stack([c[...,0],c[...,1],zcurve(f)-8800.],axis=-1)
def axes(t):
    delta=spine(t+1.65)-spine(t-1.65)
    mask=((t>8842)&(t<8870))
    delta=np.where(np.asarray(mask)[...,None],(0.,0.,1.),delta)
    d=norm(delta)
    u=up(t)
    right=norm(np.cross(u,d))
    return right,norm(np.cross(d,right)),d
def survey(t):
    t=np.asarray(t)
    o=spine(t)
    a,b,c=axes(t)
    return o,a,b,c
def towards(f,offset=0.):
    o=spine(f)
    # Acceleration is carried by the route. A rock-steady head anticipates turns.
    d=spine(f+8.5)-spine(f-2.5)
    lock=ease(8827,8841,f)*(1.-ease(8872,8881,f))
    d=norm(norm(d)*(1-lock)+np.array([0,0,1])*lock)
    u=up(f)
    right=norm(np.cross(u,d))
    front=norm(np.cross(d,right))
    return o,right,front,d,rail(f)[3]
def axispoint(f,x,y,z=0):
    o,a,b,d=survey(f)
    return o+x*a+y*b+z*d
class Shop:
    def __init__(self):
        self.rows=[]
        self.events=[]
    def geo(self,xyz,mat,tone,flags=0.,s0=0.,s1=1.,t0=0.,t1=1.,event=0.):
        xyz=np.array(xyz,np.float32)
        nt,ns=xyz.shape[:2]
        t,s=np.mgrid[0:nt,0:ns]
        vals=np.empty((nt,ns,9),'f')
        vals[:,:,:3]=xyz
        vals[:,:,3]=s0+(s1-s0)*s/(ns-1)
        vals[:,:,4]=t0+(t1-t0)*t/(nt-1)
        vals[:,:,5:]=[MATERIAL.index(mat),tone,flags,event]
        v=np.arange(ns*nt,dtype='i').reshape(nt,ns)[:-1,:-1]
        ids=v.ravel()[:,None]+np.array([0,ns,ns+1,0,ns+1,1])
        tris=vals.reshape(-1,9)[ids.ravel()]
        self.rows.append(tris)
    def page(self,o,a,b,mat,tone,**kw):
        self.geo([[o-a+b,o+a+b],[o-a-b,o+a-b]],mat,tone,**kw)
    def card(self,f,x,y,w,h,mat,tone,angle=0,rx=0,ry=0,z=0,**kw):
        o,a,b,n=survey(f)
        p=o+x*a+y*b+z*n
        a,b=cos(angle*D)*a+sin(angle*D)*b,cos(angle*D)*b-sin(angle*D)*a
        a,n=a*cos(ry*D)+n*sin(ry*D),n*cos(ry*D)-a*sin(ry*D)
        b=b*cos(rx*D)+n*sin(rx*D)
        self.page(p,a*w*.5,b*h*.5,mat,tone,**kw)
    def band(self,lo,hi,x,y,width,mat,tone,slant=0,n=0,times=1,**kw):
        t=np.linspace(lo,hi,n or max(3,int(hi-lo)+1))
        o,a,b,c=survey(t)
        def arg(p):return np.broadcast_to(p(t) if callable(p) else p,t.shape)[:,None]
        th=arg(slant)*D
        k=.5*arg(width)*(a*np.cos(th)+b*np.sin(th))
        p=o+arg(x)*a+arg(y)*b
        self.geo(np.stack([p-k,p+k],axis=1),mat,tone,t0=times,t1=0.,**kw)
    def rod(self,p,q,w,ink,axis=(0,0,1),**kw):
        h=norm(np.cross(q-p,axis))*.5*w
        self.page(.5*(p+q),.5*(p-q),h,'flat',ink,**kw)
    def join(self):
        a=np.vstack(self.rows)
        bins=np.floor((a[::3,2]+8800)/12).astype('i')
        ix=np.argsort(bins,kind='stable')
        self.bins=bins[ix]
        self.v=np.ascontiguousarray(a.reshape(-1,3,9)[ix])
        self.rows=[]

def plates():
    # All source paintings are local Tojita material. Keep their grain, not old camera moves.
    src={'hand':home.parents[1]/'01/Final04/art/Carriage.png',
         'lake':art/'AtlasOrtho2.png','sky':old/'Art/sun.png','glass':old/'Art/ocean.png',
         'petal':home.parents[1]/'01/Final03/Film/art/petal1.png',
         'ink':home.parents[1]/'04/Art/Foil.png','chart':ARCHIVE/'district.png',
         'ember':ARCHIVE/'roller.png','dawn':ARCHIVE/'BayRaw.png',
         'fan':ARCHIVE/'bloom.png','tile':ARCHIVE/'plinth.png','bolt':ARCHIVE/'vapor.png'}
    for m in MATERIAL:
        if m=='flat':yield np.full((1024,1024,4),255,'uint8');continue
        path=src.get(m,ARCHIVE/(m+'.png'))
        p=Image.open(path).convert('RGBA')
        if m=='petal' and p.getchannel('A').getextrema()[0]>100:
            p.putalpha(p.getchannel('R').point(lambda x:max(0,min(255,(x-42)*2.5))))
        yield np.asarray(p.resize((1024,1024),Image.Resampling.LANCZOS))
class Pilot(Plate):
    def __init__(self,w,first=8283,last=9338,shutter=1):
        super().__init__(w)
        from odyssey import build
        s=Shop()
        build(s,first,last)
        s.join()
        self.bins=s.bins
        c=self.c
        self.p=c.program(vertex_shader=(here/'pass.vert').read_text(),fragment_shader=(here/'ink.frag').read_text())
        self.va=c.vertex_array(self.p,[(c.buffer(s.v.tobytes()),'3f 2f 4f','vert','coord','recipe')])
        self.sky=c.program(vertex_shader=VTX,fragment_shader=(here/'air.frag').read_text())
        self.back=c.vertex_array(self.sky,[])
        self.pack=c.texture_array((1024,1024,len(MATERIAL)),4)
        for k,t in enumerate(plates()):self.pack.write(t.tobytes(),viewport=(0,0,k,1024,1024,1))
        self.pack.build_mipmaps()
        self.pack.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
        self.pack.anisotropy=4.
        self.pack.use(0)
        self.post=c.program(vertex_shader=VTX,fragment_shader=(here/'flight.frag').read_text())
        self.blit=c.vertex_array(self.post,[])
        self.buff=c.texture((w,self.h),4)
        self.buff.repeat_x=self.buff.repeat_y=False
        self.flow=c.texture((w,self.h),4,dtype='f2')
        self.flow.repeat_x=self.flow.repeat_y=False
        self.fb=c.framebuffer([self.buff,self.flow],c.depth_renderbuffer((w,self.h)))
        self.buff.use(1);self.flow.use(2)
        self.post['pic']=1;self.post['vel']=2
        self.shutter=shutter
        print('path',len(s.bins),'triangles',flush=True)
    def draw(self,f):
        self.fb.use();self.fb.clear()
        self.c.disable(gl.DEPTH_TEST)
        self.sky['f']=f
        self.sky['view']=tuple(rail(f))
        self.back.render(vertices=3)
        self.c.enable(gl.DEPTH_TEST)
        self.c.depth_func='<='
        p=self.p
        for suf,t in [('',f),('1',f-.35)]:
            pos,right,upward,facing,focal=towards(t)
            for k,v in zip(['org','rt','up','fw','lens'],[pos,right,upward,facing,focal]):
                if k+suf in p:p[k+suf].value=tuple(v) if k!='lens' else float(v)
        p['f']=float(f)
        d=float(zcurve(f))
        lo,hi=np.searchsorted(self.bins,[(d-138)/12,(d+254)/12])
        if hi>lo:self.va.render(first=lo*3,vertices=(hi-lo)*3)
        self.c.disable(gl.DEPTH_TEST)
        self.target.use()
        self.post['f']=float(f)
        # A luminous spindle is projected onto the same flight line and occluded by nearer solids.
        pos,right,upward,facing,focal=towards(f)
        follow=[]
        for dt in [0.,-2.,-4.,-6.,-8.,-10.]:
            t=min(8844.,f+dt)
            t0=t+15.-11.5*ease(8801.,8845.,t)
            v=axispoint(t0,-1.62*sin((t-8322)*.045),-.61+1.13*sin((t-8290)*.052))
            v=v*(1.-ease(8824.,8843.,t))+np.array([18.,212.,49.5])*ease(8824.,8843.,t)-pos
            z=max(.2,np.dot(v,facing))
            follow.append((np.dot(v,right)*focal/z,-np.dot(v,upward)*focal/z,z))
        if 'lead' in self.post:self.post['lead']=tuple(follow)
        self.blit.render(vertices=3)
        return self.read()
    def render(self,f):
        if self.shutter==1:return self.draw(f)
        a=np.zeros((self.h,self.w,3),'uint16')
        for q in np.linspace(-.17,.17,self.shutter):a+=self.draw(f+q)
        return ((a+self.shutter//2)//self.shutter).astype('uint8')
if __name__=='__main__':
    mode,tag,width,*extra=sys.argv[1:];width=int(width)
    frames=list(map(int,extra))
    game=Pilot(width,min(frames),max(frames)+1)
    if mode=='reel':
        i,j=frames
        output(review/(tag+'.mp4'),width,i,j,((f,game.render(f)) for f in range(i,j)),14)
    else:
        cells=[]
        for f in frames:
            a=game.render(f);cells.append((f,a))
            if width>=1280:Image.fromarray(a).save(review/(tag+str(f)+'.png'))
        board(tag,cells,384,4)
