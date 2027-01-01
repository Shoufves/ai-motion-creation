"""TS02 / Rain harvest. A single physical stage in front of the garden.
Local +y down, +z into the channel. (0,0,0) is the garden camera at 2268.
"""
from pathlib import Path
import numpy as np
import moderngl as gl
from math import sin,cos,pi
HERE=Path(__file__).resolve().parent
def ease(a,b,f):
    u=min(1.,max(0.,(f-a)/(b-a)))
    return u*u*(3-2*u)
def arr(x):
    return np.asarray(x,dtype='f4')
def unit(x):
    return x/np.maximum(np.linalg.norm(x,axis=-1,keepdims=True),.000001)

class Loom:
    def __init__(self):
        self.data=[]
    def surface(self,m,n,fn,kind):
        u,v=np.meshgrid(np.linspace(0,1,m+1),np.linspace(0,1,n+1))
        p=np.stack(np.broadcast_arrays(*fn(u,v),u)[0:3],-1)
        tang,along=np.gradient(p,axis=(0,1))
        normal=unit(np.cross(along,tang))
        a=np.concatenate([p,normal,np.stack([u,v,u*0.+kind],-1)],-1)
        idx=np.arange((m+1)*(n+1)).reshape(n+1,m+1)[:-1,:-1]
        order=(idx[...,None]+np.array([0,1,m+2,m+2,m+1,0])).ravel()
        self.data.append(arr(a.reshape(-1,9)[order]))
    def beam(self,a,b,width,thick,kind,orientation=(0,0,1)):
        x,y=arr(a),arr(b)
        axis=unit(y-x)
        s=unit(np.cross(axis,arr(orientation)))
        if np.linalg.norm(s)<.01:s=unit(np.cross(axis,arr((1,0,0))))
        t=unit(np.cross(s,axis))
        s*=width*.5
        t*=thick*.5
        for i in range(4):
            def panel(u,v):
                return np.moveaxis(x+(y-x)*u[...,None]+s*(2.*v[...,None]-1.)+t,2,0)
            self.surface(1,1,panel,kind)
            s,t=t,-s
        for k in (x,y):
            self.surface(1,1,lambda u,v:np.moveaxis(k+s*(2.*u[...,None]-1.)+t*(2.*v[...,None]-1.),2,0),kind)
    def tube(self,path,radius,kind,n=28,m=10):
        t=np.linspace(0.,1.,n+1)
        p=arr([path(a) for a in t])
        v=unit(np.gradient(p,axis=0))
        side=unit(np.cross(v,arr((0,0,1) if abs(v[0,2])<.96 else (1,0,0))))
        tangent=unit(np.cross(side,v))
        def sweep(u,t):
            a=2.*pi*u[...,None]
            return np.moveaxis(p[:,None,:]+radius*(np.cos(a)*side[:,None,:]+np.sin(a)*tangent[:,None,:]),2,0)
        self.surface(m,n,sweep,kind)
    def line(self,a,b,r,kind=3):
        self.tube(lambda u:arr(a)*(1-u)+arr(b)*u,r,kind,1,8)

def chamber():
    g=Loom()
    # Split vertical cistern. The ledges recede at dissimilar heights.
    for side,z,w,dx,top in [(-1,-25,3.,6.9,-2),(1,-22,2.7,8.,-4),
            (-1,-17.4,2.,7.7,3),(1,-11,4.,9.9,1),(-1,-6.1,3.4,10.2,-1.6),
            (1,-3.2,2.7,10.6,-2.6),(-1,3,3.,10.6,-3.4),(1,9.8,3.8,11.7,-1.7)]:
        x=side*dx
        g.beam((x,-45,z),(x,54,z),w,3.4,4)
        g.beam((x+side*.94,-45,z-1.8),(x+side*.94,43,z-1.8),w*.39,.57,5)
        g.beam((x-side*.77,top,z-2.25),(x-side*.77,top+29,z-2.25),w*.44,1.19,6)
        g.beam((x-side*1.4,top+.77,z+1.4),(x-side*1.4,-32.,z+1.4),.48,1.17,2)
        if z<0:
            g.tube(lambda t:(x-side*(1.45+1.92*t*t),top-24.*(1.-t)**2,z-.37),.21,2)
            g.tube(lambda t:(x-side*(1.92+1.96*t*t),top-25.*(1.-t)**2,z-.38),.14,3)
        for j in range(2):
            sy=top+11.7*j
            g.beam((x+side*6,sy,z),(x-side*2.86,sy,z),.986,4.96,6)
            g.beam((x+side*6,sy-.49,z),(x-side*2.91,sy-.49,z),.121,5.,7 if z in (-17.4,-11) else 2)
            g.beam((x,sy+3.82,z-1),(x-side*2.54,sy+.19,z-1),.46,1.54,2)
            def hedge(u,v):
                return x+side*(6.9*u-3.1),sy-3.46+v*3.,z-1.57+u*.38
            if (z< -10 or z>6) and j==0:g.surface(1,1,hedge,8)
            if j==0 and z< -5.:
                for k in range(2):
                    def fallow(u,v):
                        return x+side*(4.5*u-3.+k*2.46),sy-.66+v*(2.63-k*1.05),z-2.64-.16*np.sin(pi*v)
                    g.surface(2,4,fallow,15)
    for i in range(4):
        z=-21.7+i*8.5
        side=1 if i%2==0 else -1
        g.beam((-27,7.1+i*4,z),(24,16.2-i*4.34 if i<3 else 6.7,z),1.17,2.3,6)
        g.beam((side*13.,-19.,z),(-side*3.7,-5.63-i*1.96,z),.74,1.88,5)
    # The transfer beam comes through the wall, not across the typography.
    g.beam((-13,1.58,-28.4),(8.56,-6.45,-28.4),1.07,1.7,2)
    g.beam((-13,.994,-28.4),(8.56,-7.036,-28.4),.15,1.77,6)
    g.beam((-9.1,-1.11,-21.5),(-3.165,3.3,-21.5),.54,1.41,3)
    g.beam((-3.165,3.3,-21.5),(-3.165,27,-21.5),.67,.88,4)
    # The carrying yoke is fixed. The inner tether pulls the porcelain up.
    g.beam((9.3,-.37,-14.37),(5.25,-5.84,-14.37),.69,1.14,2)
    g.beam((5.25,-5.84,-14.37),(-1.37,-7.35,-14.37),.57,1.1,2)
    g.beam((9.32,-1.81,-14.48),(3.77,-6.05,-14.48),.28,.85,6)
    g.beam((5.21,-5.82,-14.97),(-1.26,-7.31,-14.97),.19,.14,7)
    g.beam((-1.49,-7.37,-15.02),(-.33,-7.11,-15.02),.77,.49,5)
    # The tether does not bear the entire load: the pivot and flume terminate in the wall.
    g.beam((2.66,-.427,-13.5),(10.39,-1.5,-11.02),.52,1.17,2)
    g.beam((2.66,-.327,-13.85),(5.31,-4.76,-14.12),.311,.64,5)
    g.beam((2.82,-.34,-13.79),(6.23,-.596,-12.6),.46,.75,6)
    g.beam((6.15,-.54,-12.67),(10.18,-2.21,-11.42),.38,.44,2)
    g.beam((9.34,-1.82,-14.42),(10.4,1.73,-11.36),1.34,1.44,4)
    g.beam((2.41,3.89,-15.39),(3.96,4.67,-10.21),.503,.634,3)
    g.beam((2.63,3.89,-15.49),(2.68,3.97,-13.52),.634,.87,4)
    g.beam((1.43,3.67,-2.8),(1.43,24.,-2.8),.86,1.1,4)
    g.beam((-.06,3.74,-2.8),(3.31,3.74,-2.8),.584,.63,4)
    # Staggered mouth. The garden is always behind it.
    g.beam((-19.,-5.4,-3.72),(21.,-4.54,-3.72),5.43,4.4,2)
    g.beam((-15.,-3.03,-5.94),(20.,-2.34,-5.94),.58,1.02,6)
    g.beam((-24.,-.8,-3.87),(-4.13,-.8,-3.87),14.,4.19,5)
    g.beam((-23.,-.8,-5.98),(-5.68,-.8,-5.98),12.3,1.04,3)
    g.beam((5.45,-.17,-3.29),(22.71,-.17,-3.29),13.6,2.5,6)
    g.beam((-18.4,7.72,-3.43),(21.31,7.72,-3.43),7.74,4.74,4)
    g.beam((-14.,3.62,-5.81),(7.78,3.62,-5.81),.73,.88,6)
    g.beam((-8.61,1.47,-10.14),(-6.25,1.47,-10.14),.59,1.35,2)
    g.beam((-7.43,1.54,-10.06),(-7.43,7.79,-10.06),.78,1.13,3)
    g.beam((-7.92,5.02,-10.14),(-6.34,1.78,-10.23),.34,.67,6)
    g.beam((-4.31,-3.24,-5.31),(-3.02,-1.71,-5.31),.521,.787,6)
    g.beam((5.13,4.07,-5.36),(4.48,2.76,-5.36),.677,.74,5)
    g.beam((-3.99,-6.12,-6.08),(-3.21,5.02,-6.08),1.46,1.27,2)
    g.beam((-.81,-2.82,-7.16),(6.41,-1.82,-7.16),.57,2.15,5)
    g.beam((-.82,-2.66,-7.17),(6.41,-1.66,-7.17),.062,2.23,7)
    # High side anchor for the lower trough.
    g.beam((8.77,5.36,-13.74),(2.483,3.89,-13.74),.563,1.12,5)
    g.beam((8.93,10.5,-13.74),(4.27,4.24,-13.74),.522,.94,3)
    g.beam((8.85,5.11,-13.74),(8.85,30.8,-13.74),1.7,2.47,4)
    g.beam((3.44,3.93,-14.08),(2.81,3.61,-13.54),.532,.94,6)
    g.beam((9.38,8.41,-9.41),(4.1,3.85,-10.24),.89,2.05,2)
    g.beam((4.1,3.85,-10.24),(3.36,24.,-10.24),1.74,2.62,4)
    # Run-out flume: an open, skewed U cross-section seen from below.
    def gutter(u,v):
        s=u*2-1
        return 2.76-1.36*v+1.94*s,3.42+v*.14-.55*s*s, -15.72+v*16.07+u*.78
    g.surface(56,42,gutter,9)
    for side in [0,1]:
        x,y,z=gutter(side,0)
        x1,y1,z1=gutter(side,1)
        g.beam((x,y,z),(x1,y1,z1),.448,.422,6,(0,1,0))
        g.line((x,y-.23,z),(x1,y1-.23,z1),.069,1)
    g.tube(lambda t:gutter(t,0),.23,6)
    g.tube(lambda t:gutter(t,.023),.029,7)
    g.surface(2,24,lambda u,v:(2.76-1.36*v+1.63*(2*u-1),3.028+v*.14,-15.52+v*15.82+u*.78),10)
    return arr(np.concatenate(g.data))

# The fluted upper shell and short folded cheek meet at a single spout.
def sculpture():
    g=Loom()
    def leaf(u,v):
        k=2.*u-1.
        swell=np.sin(np.pi*u)**.69
        span=v**.91
        # Asymmetric fan opening to the left, curled back to the right.
        x=2.57+.45*k+span*(8.3*k-1.95+1.32*np.sin(u*2.84))
        y=-.42-v*(2.88+2.88*swell+1.62*k-.576*np.sin(3.*pi*u))+.28*np.sin(1.2*pi*v)*k
        z=-13.77+v*(3.33-4.15*swell+1.22*k)+2.55*v*(1.-v)*k
        flutes=.105*v**.6*np.cos(2*pi*(5.25*u-.311*v+.21*u*u))
        return x,y+flutes*.46,z-flutes
    g.surface(180,50,leaf,11)
    for side in [0,1]:
        g.tube(lambda t:leaf(side,t),.084,12)
    g.tube(lambda t:leaf(t,1.),.126,12,94)
    g.tube(lambda t:leaf(t,.975),.028,7,89)
    g.tube(lambda t:leaf(t,0.),.12,12)
    for a in (.14,.37,.542,.755,.904):
        g.tube(lambda t:leaf(a,t),.039,12,47)
    # Appended attributes carry the joint's opening angle in the vertex stage.
    hinge=leaf(.37,1.)
    g.beam((hinge[0]-.23,hinge[1]-.17,hinge[2]),(hinge[0]+.37,hinge[1]-.23,hinge[2]),.53,.53,2)
    for v in g.data:v[:,8]+=20.
    def lip(u,v):
        bell=np.sin(np.pi*u)**.76
        return (2.13+.91*v-8.69*u-1.97*u*v,
              -.4+1.841*u+2.131*bell+.99*v*bell+.28*np.sin(2.*pi*u),
              -13.77+3.8*u+2.28*bell*v)
    g.surface(83,20,lip,13)
    for side in (0,1):g.tube(lambda t:lip(t,side),.072,12,63)
    g.tube(lambda t:lip(t,.048),.022,7,66)
    g.tube(lambda t:lip(t,.382),.089,12,73)
    g.tube(lambda t:lip(t,.93),.029,7,73)
    g.beam((2.03,-.43,-13.8),(3.09,-.43,-13.8),.336,.513,3)
    g.beam((2.11,-.279,-13.834),(3.01,-.279,-13.834),.084,.565,7)
    for p0,span,drop in [(.14,.134,.83),(.72,.113,1.39),(.779,.17,1.92)]:
        def lichen(u,v):
            x,y,z=lip(p0+u*span,0.)
            return x,y+.021+drop*v,z-.058-.1*np.sin(pi*v)
        g.surface(20,4,lichen,15)
    # Swing only the upper shell. The inlet mouths below the fulcrum stay seated.
    a=arr(np.concatenate(g.data))
    return a,arr(hinge)

def fall():
    g=Loom()
    for i in range(11):
        s=i/10.-.5
        def sheet(u,v):
            w=(.113+.058*np.cos(2.84*i))*(1.-.44*v)
            return 2.56+.773*s+(u-.5)*w+v*.08, -.26+v*3.33,-13.91+.05*np.sin(9.*s)-.171*v
        g.surface(4,45,sheet,14+i*.073)
    return arr(np.concatenate(g.data))

class Collector:
    def __init__(self,ctx,wh,art):
        self.ctx=ctx
        self.map=ctx.texture(wh,4)
        self.map.repeat_x=self.map.repeat_y=False
        self.frame=ctx.framebuffer([self.map],ctx.depth_renderbuffer(wh))
        self.p=p=ctx.program(vertex_shader=(HERE/'collector.vert').read_text(encoding='utf8'),
                              fragment_shader=(HERE/'collector.frag').read_text(encoding='utf8'))
        self.tx=[]
        for i,(sam,name) in enumerate([('glaze','Hull'),('gorge','Chasm'),('tree','Aquifer'),('salt','Spine')]):
            if sam not in p:continue
            im=art(name).convert('RGBA' if sam in ('tree','salt') else 'RGB')
            tx=ctx.texture(im.size,len(im.getbands()),im.tobytes())
            tx.build_mipmaps()
            tx.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
            tx.repeat_x=tx.repeat_y=False
            p[sam].value=len(self.tx)
            self.tx.append(tx)
        shell,self.hinge=sculpture()
        self.scene=ctx.vertex_array(p,[(ctx.buffer(np.vstack([chamber(),shell,fall()]).tobytes()),'3f 3f 3f','xyz','normal','sty')])
        self.cable=ctx.buffer(reserve=20000)
        self.lines=ctx.vertex_array(p,[(self.cable,'3f 3f 3f','xyz','normal','sty')])
    def draw(self,f):
        self.frame.use()
        self.frame.clear(depth=1.)
        self.ctx.enable(gl.DEPTH_TEST)
        self.ctx.depth_func='<'
        for i,t in enumerate(self.tx):t.use(i)
        p=self.p
        p['clock'].value=float(f)
        angle=-.238+.424*ease(2196,2223,f)-.047*ease(2223,2237,f)
        p['theta'].value=angle
        x,y,z=self.hinge
        v=x-2.57
        h=y+.42
        here=arr((2.57+v*cos(angle)-h*sin(angle),-.42+v*sin(angle)+h*cos(angle),z))
        cable=Loom()
        for s in (-.18,.18):
            cable.line(here+arr((s,-.075,0)),(-.93+s,-7.15,-15.01),.039,3)
        buf=np.concatenate(cable.data,axis=0)
        self.cable.write(buf.tobytes())
        self.scene.render()
        self.lines.render(vertices=len(buf))
        self.ctx.disable(gl.DEPTH_TEST)
