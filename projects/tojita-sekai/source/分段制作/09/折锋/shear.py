"""B2 spatial study. A1, B1, A2, lyrics, absolute onsets and sound are inherited unmodified."""
from pathlib import Path
import sys
srcpath=Path(__file__).resolve().parent
sys.path.insert(0,str(srcpath.parent/'裂纸'))
from rift09 import *
stage=base/'09/Shear'
frame.home=stage
frame.work,frame.review,frame.film=[stage/k for k in ('Work','Review','Film')]
frame.reset()
home,work,review,film=stage,frame.work,frame.review,frame.film
from thresholds import landfall
def shader(n):return (srcpath/n).read_text(encoding='utf8')

def grid3(x,y,z,u,v,key):
    return np.dstack([x,y,z,u,v,np.full_like(u,float(key))])

def archipelago():
    # The landscape is one long fracture. Both the lower ledge and the ice face
    # have the same break line; their far point is what comes over the lens.
    u,v=np.mgrid[0.:1.:257j,0.:1.:103j]
    for i,(zc,angle,span,lip,lean) in enumerate([
          (216.,-1.67,48.,4.25,.19),(238.,.49,49.,5.,-.47),
          (253.,-2.65,60.,6.5,.11),(274.,-1.18,47.,4.25,.35)]):
        q=(u-.5)*2.
        x=q*span
        edge=3.085+lip+np.abs(q)*3.1+2.6*np.sin(q*5.1+.91*i)+.47*np.cos(21.*q+3.*i)+.24*np.sin(52.*q)
        root=zc+lean*x+5.*np.sin(2.*q-i)
        for j in [0,1]:
            y=edge+v*(26. if j==0 else .34)+(.8+q)*v*v*(1. if j==0 else -1.)
            z=root+v*(11. if j==0 else -10.-6.*np.sin(4.*q+i))-q*q*7.
            path=route(z)
            xx=cos(angle)*x-sin(angle)*y+path[:,:,0]
            yy=sin(angle)*x+cos(angle)*y+path[:,:,1]
            yield grid3(xx,yy,z,u,v,2*i+j)
    # A solid squall. A single eye is pierced off centre; the outer band turns over
    # the previously passed precipice and the inner folded funnel goes on ahead.
    u,v=np.mgrid[0.:1.:351j,0.:1.:122j]
    for i in range(2):
        t=2.*pi*u
        q=(v if not i else -v)
        r=(13.5+2.4*np.sin(3.*t+.2)+.86*np.sin(9.*t))*(1.+v*3.15 if i==0 else 1.-v*.60)
        z=309.+6.1*np.sin(t+.7)+3.8*np.sin(3.*t+1.9*v)-1.4*np.cos(7.*t)
        z+=(-42.*v+1.8*np.cos(t*6.)*v if i==0 else 21.5*v)
        x=r*np.cos(t)*1.14-2.+.16*(z-308.)
        y=r*np.sin(t)*.86-3.+.059*(z-310.)
        yield grid3(x,y,z,u,v,i+8)
    # One long accordion of sky, seen edge-on from underneath and then crossed through
    # torn stair steps. Shared folds retain their position for several successive blows.
    u,v=np.mgrid[0.:1.:263j,0.:1.:313j]
    z=316.+v*146.
    rail=route(z)
    k=2.*u-1.
    for i in range(2):
        flip=(-1 if i==1 else 1)
        angle=.88-2.74*v+.24*np.sin(6.*v)
        # The two sides change orientation asymmetrically, not at each kick.
        if i:angle=angle-.64+.56*np.cos(7.4*v+.21)
        a=k*(56. if i==0 else 34.)
        jag=abs(2.*np.mod((z-320.+.26*a)/51.,1.)-1.)
        crown=2.8+12.5*jag+1.55*np.sin(.14*z+.38*a)+.07*abs(a)+.012*a*a
        if i:crown=4.3+14.*(1.-jag)+.025*a*a+3.7*np.sin(.12*z)
        else:crown+=3.82*np.exp(-((z-394.)/21.)**2)
        b=crown*flip
        x=rail[:,:,0]+np.cos(angle)*a-np.sin(angle)*b
        y=rail[:,:,1]+np.sin(angle)*a+np.cos(angle)*b
        yield grid3(x,y,z,u,v,10+i)

def mount_sheets(s):
    p=s.shore+shader('pulp.glsl')
    cuts=shader('bridge.glsl')
    moving=read('gravure.vert').replace('void main(){','uniform float f;\n'+cuts+'void main(){').replace('vec3 pt=corner-loc;', 'vec3 pt=release(corner,key)-loc;')
    s.panels=s.c.program(vertex_shader=moving,fragment_shader=p+shader('sheets.frag'))
    blocks=list(archipelago())
    s.stage_panels=[mount(s.c,s.panels,int(q[0,0,5]),q) for q in blocks]
    s.bridge=s.c.program(vertex_shader=shader('vein.vert').replace('#include JOINT',cuts),fragment_shader=p+shader('vein.frag'))
    s.blossom=papyrus.mesh(s.c,s.bridge)
    for j in [0,1]:
        s.bridge[f'anchor{j}'].value=vec(blocks[11-j][131,160,:3])
    s.shoreline=s.c.program(vertex_shader=read('gravure.vert'),fragment_shader=p+shader('coast.frag'))
    s.coasts=[mount(s.c,s.shoreline,i,q) for i,q in enumerate(landfall())]
    s.tongue=s.c.program(vertex_shader='#version 330\nuniform float f;\n'+shader('hinge.glsl')+shader('tongue.vert'),
                         fragment_shader=p+shader('tongue.frag'))
    s.upper=papyrus.mesh(s.c,s.tongue)
    fold=shader('hinge.glsl')+shader('dogear.glsl')
    s.corners=s.c.program(vertex_shader='#version 330\nuniform float f;\n'+fold+shader('dogear.vert'),
                          fragment_shader=p+fold+shader('dogear.frag'))
    s.corner=papyrus.mesh(s.c,s.corners)
    s.thread=s.c.program(vertex_shader='#version 330\nuniform float f;\n'+fold+shader('fibre.vert'),
                        fragment_shader=p+shader('fibre.frag'))
    u,v=np.mgrid[-1.:1.:3j,0.:1.:61j]
    triangle=s.c.buffer(np.dstack((u,v)).astype('f4').tobytes())
    grid=(np.arange(2)[:,None]*61+np.arange(60)[None,:]).reshape(-1,1)
    indices=s.c.buffer((grid+np.array([0,61,62,0,62,1])).astype('u4').tobytes())
    s.fibre=s.c.vertex_array(s.thread,[(triangle,'2f','st')],indices)
    s.lips=s.c.program(vertex_shader='#version 330\nuniform float f;\n'+shader('hinge.glsl')+shader('curl.vert'),
                       fragment_shader=p+shader('curl.frag'))
    s.ply=papyrus.mesh(s.c,s.lips)
    s.interior=s.shore+src('jet.glsl')+fold+shader('origin.frag')

def spread(s,data,at):
    s.c.enable(gl.DEPTH_TEST)
    s.bind(s.lips);s.keys(s.lips,data)
    for side in (-1.,1.):
        s.lips['side'].value=side
        s.ply.render()
    if at<wall:
        s.bind(s.corners);s.keys(s.corners,data)
        for side in (-1.,1.):
            s.corners['side'].value=side
            s.corner.render()
    if at>350. and at<wall:
        s.bind(s.thread);s.keys(s.thread,data)
        for i in range(24):
            s.thread['key'].value=float(i)
            s.fibre.render()
    if 263.<at<wall:
        s.bind(s.tongue);s.keys(s.tongue,data)
        for side in (-1.,1.):
            s.tongue['side'].value=side
            s.upper.render()
    if at<210.:
        s.bind(s.shoreline);s.keys(s.shoreline,data)
        for i,va,lo,hi in s.coasts:
            if hi<at+.04 or lo>at+99.:continue
            va.render()
    if 269.<at<411.:
        s.bind(s.bridge);s.keys(s.bridge,data)
        for d in (-1.,1.):
            s.bridge['side'].value=d
            s.blossom.render()
    if at>78.:
        s.bind(s.panels);s.keys(s.panels,data)
        for i,va,lo,hi in s.stage_panels:
            if hi<at+.05 or lo>at+195.:continue
            va.render()
    s.c.disable(gl.DEPTH_TEST)

class Shear(Rift):
    def setup(self):
        if hasattr(self,'stage_panels'):return
        super().setup()
        for n in ['Fjords','Rosace','Terminus','Nocturne','Vitreum']:
            if n not in self.tex:self.upload(n,rgb(art/(n+'.png')))
        mount_sheets(self)
    def sample(self,f):
        if 10531<=f<10795:
            self.setup()
            pressure=surge(f)[0]
            taut=10741<=f<=10746
            duration=.109+.147*pressure
            samples=int(3.+(3.+(15. if taut else 10.)*pressure)*self.w/1160.)
            if taut:
                duration*=.65
                samples=max(samples,19)
            accum=np.zeros((self.h,self.w,3),'f4')
            for dt in np.linspace(-duration*.5,duration*.5,samples):
                accum+=self.shoot(f+dt)
            return np.rint(accum/samples).astype('u1')
        return super().sample(f)
    def shoot(self,f):
        eye,b=camera(f)
        m=dict(loc=vec(eye),bx=vec(b[0]),by=vec(b[1]),bz=vec(b[2]),f=float(f),W=float(self.w))
        self.distant.use()
        data=dict(**m,load=surge(f),last=vec(destination))
        self.run('torn',self.interior,**data)
        self.basin.use()
        self.basin.clear(depth=1.)
        self.run('empty',self.clearprint)
        if f>=10532:spread(self,data,eye[2])
        page=step(f)+(eye[2]-stops[step(f)])/length[step(f)]
        if page<5.5:
            self.c.enable(gl.DEPTH_TEST)
            self.bind(self.rift);self.keys(self.rift,dict(**data,page=page))
            for n,(kind,shape,lo,hi) in enumerate(self.plates):
                if n//3+1>3 or hi<=eye[2]-.04 or n//3+1>page+3.96:continue
                self.rift['family'].value=int(kind)
                shape.render()
            self.c.disable(gl.DEPTH_TEST)
        if eye[2]<16.3:
            self.c.enable(gl.BLEND)
            self.c.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
            self.run('unseal',self.slit,**data)
            self.c.disable(gl.BLEND)
        if f<10558.:self.crossing(m)
        if eye[2]<7.84:
            self.texture.build_mipmaps(max_level=6)
            self.target.use()
            self.run('root',self.transfer,**m)
            return self.read()
        return np.frombuffer(self.basin.read(components=3,alignment=1),np.uint8).reshape(self.h,self.w,3)

if __name__=='__main__':run(Shear)
