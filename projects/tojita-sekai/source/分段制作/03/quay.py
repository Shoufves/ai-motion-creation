"""Transfer of the slip geometry. Positive travel = -X of the breakwater."""
import ast
import numpy as np
from porcelain import Mesh
from slip import existing
from math import pi,sin,cos

def shell_mount():
    m=Mesh()
    origin=-360.+1.352
    def foil(x1,x2,y,z,t):
        k=[4,1,5,2,4,8][t]
        for j in range(2):
            def cap(u,v):
                a,b=x1 if j==0 else x2
                return z[0]+u*(z[1]-z[0]),y[j],origin-a-(b-a)*v
            def front(u,v):
                x=(1.-v)*(x1[0]+u*(x1[1]-x1[0]))+v*(x2[0]+u*(x2[1]-x2[0]))
                return z[j],y[0]+v*(y[1]-y[0]),origin-x
            def side(u,v):
                return z[0]+u*(z[1]-z[0]),y[0]+v*(y[1]-y[0]),origin-x1[j]-(x2[j]-x1[j])*v
            m.plate(1,1,cap,1 if j==0 or k==1 else k)
            m.plate(1,1,front,k)
            m.plate(1,1,side,8 if k==4 else k)
    blocks=existing('04','dock').split('void cradle(){')[1].split('// A shaped matte')[0].splitlines()
    def read(node):
        if isinstance(node,ast.Call) and isinstance(node.func,ast.Name) and node.func.id=='vec2':
            return tuple(ast.literal_eval(v) for v in node.args)
        return ast.literal_eval(node)
    for row in blocks:
        if not row.strip().startswith(('section(','foil(')):continue
        t=ast.parse(row.strip().rstrip(';'),mode='eval').body
        v=[read(i) for i in t.args]
        if t.func.id=='foil':foil(*v)
        else:foil(v[:2],v[:2],v[2:4],v[4:6],v[6])
    foil([-1.72,-.91],[-1.72,-.91],[.84,2.971],[-1.17,-.59],3)
    foil([-1.99,-.48],[-1.99,-.48],[2.977,3.112],[-1.47,-.411],1)
    return m.finish()

def chamber():
    m=Mesh()
    def lid(u,v,h=0.):
        return -1.253+.223*(u-.54)**2+h,(u-.58)*1.424-v*.163,v*1.721-2.046,u,v
    m.plate(24,12,lid,34)
    for lo,hi,k in [(.447,.594,31),(.418,.431,35),(.64,.674,35)]:
        m.plate(3,5,lambda u,v:lid(lo+(hi-lo)*u,v,-.008),k)
    for i in [0.,1.]:
        m.plate(1,10,lambda u,v:lid(i,v,.79*u),31)
        m.plate(8,2,lambda u,v:lid(u,i,.79*v),32)
    m.beam((-1.273,-.61,-1.374),(-1.273,.457,-1.526),.131,.178,35,(1.,0.,0.))
    for y in [-.581,.421]:
        m.beam((-1.358,y,-1.587-y*.143),(-1.358,y,-1.27-y*.143),.174,.124,32)
    return m.finish()
def causeway():
    m=Mesh()
    def foot(x,z,h,l,w,k):
        m.beam((x,-2,z),(x+l,h,z),3.5,w,k,(0,0,1),.788)
        m.beam((x,1.018,z-w*.589),(x,1.018,z+w*.589),4.86,3.27,3)
        m.beam((x,2.351,z-w*.61),(x,2.351,z+w*.61),4.902,.517,4)
    for x0,z0 in [(44.,-454.),(89.,-384.),(129.,-279.)]:
        for j in range(3):
            x,z=x0+4*j,z0+12*j
            h=12.+5*j
            foot(x,z,h,-4,4.7,8)
            m.beam((x-4,h,z),(x-12,h+4,z+7),3.462,1.02,4)
            m.beam((x-4,h-7,z),(x-10,h+2,z+6),2.089,1.1,1)
    # Shore camera looking between the shoes of the freight pier.
    for x,z,h,w in [(-7.437,-330.,19.,2.),(-6.4,-321.,9.,1.451),(-5.036,-298.,16.05,1.47),
                    (-3.831,-295.,11.,1.24),(-24.891,-257.,17.,3.341)]:
        foot(x,z,h,-5.,w,8)
        m.beam((x,h*.26,z),(x-5.731,h*.582,z+12.),2.164,1.03,1)
    m.beam((-13.6,13.,-330.),(-11.54,9.33,-294.),6.6,2.24,4)
    m.beam((-11.54,9.33,-294.),(-12.03,13.,-255.),6.6,2.24,2)
    # The plan view becomes a printing bed with receding ivory margins.
    for s,z0,w,X,L in [(-1,-238,32,15.,62.),(1,-224,41,10.,73.),(-1,-190,42,18.,59.)]:
        a=np.array([s*X,.328,z0])
        b=a+[s*6.,.844,L]
        for k,y,shift,W,H in [(3,-1.,w*.5,w,2.),(4,.14,w*.5,w,.42),(5,.391,.844,1.699,.11),
                               (8,.721,6.369,1.362,.761),(1,.947,13.554,5.91,1.142)]:
            offset=[s*shift,y,0.]
            m.beam(a+offset,b+offset,W,H,k)
        for j in range(5):
            st=a+(b-a)*(.021+.206*j)
            m.beam(st+[s*2.,.31,0.],st+[s*(w-4),.31,-8.-j],1.387+.53*j,.442,1 if j!=1 else 5)
    for j,(s,z,x,u,v,h,r) in enumerate([(1,-245.,18.,-3.,-11.,14.,8.),
            (-1,-237.,21.,-6.,19.,17.,7.),(1,-218.,16.,8.,-17.,23.,16.),
            (-1,-204.,31.,-1.,-28.,29.,31.),(1,-184.,14.,14.,16.,27.,13.),
            (1,-158.,15.,2.,-20.,10.,7.),(-1,-154.,11.,7.,28.,16.,8.)]):
        tip=np.array([s*x,h,z])
        other=np.array([u,h+r,z+v])
        foot(s*x,z,h,0.,3.884,8)
        def wing(a,b,offset=0):
            width=(1.-b*.876)*18.
            return (s*x+(u-s*x)*b+.182*(a-.5)*width,
                h+r*b+1.55*np.sin(a*pi)+offset,z+v*b+(a-.5)*width)
        m.plate(13,2,wing,16 if j%3==1 else 4)
        m.plate(13,2,lambda a,b:wing(a,b,-.51),7)
        for k in (0.,1.):
            m.beam(wing(k,0.),wing(k,1.),.961,.744,5 if k==1. and j in (1,3,5) else 2)
        m.beam(tip,other,2.632,2.11,1,taper=.244)
    # Artificial coast before the side bank. One broken sky, two openings.
    for j,(x,z,w,h) in enumerate([(24.,-178.,55.,46.),(34.,-123.,57.,84.),(71.,-65.,134.,134.)]):
        for k in range(4):
            u=k/4.
            H=h*(1.019-.078*sin(j*4+k*1.92))
            Z=z+w*u
            foot(x,Z,H,-.359*H,w*.157,8)
            def skin(a,b):
                return x-.359*H*b,1.+H*b,Z+a*(w*.246),a*.25+u,1-b
            m.plate(2,4,skin,16 if j==2 else 8)
            m.beam((x,1.33,Z),(x-.359*H,H,Z),3.,1.22,4,(0,0,1))
            m.beam((x,3.72,Z),(x,3.72,Z+w*.25),3.,1.232,1)
        m.beam((x-28.,h*.527,z),(x-25.,h*.59,z+w),13.,4.33,3)
    for x,z,h in [(-38,-129,29),(-24,-131,42),(-46,-114,26),(-42,-26,31)]:
        foot(x,z,h,-9.,7.,8)
        m.beam((x-9.,h,z),(x+13.,h-3.,z+12.),8.,2.804,4)
        m.beam((x-4.,h*.603,z),(x+9.,h-3.,z+9.42),2.863,2.046,1)
    return m.finish()

def threshold():
    """The giant printing bed in section. The light well sits between its lips."""
    m=Mesh()
    # Three non-concentric load paths frame the plunging lens. Their ends are
    # sunk in the tide, with the overhead heel cut back toward the far wall.
    def rail(A,B,w,d,k,s=1.):
        m.beam(np.array(A),np.array(B),w,d,k,(1.,0.,0.),s)
    def cheek(x,z,y,Z,Y,w,d,k):
        rail([x,-3,z],[x,y,z],w,d,k)
        rail([x,y,z],[x,Y,Z],w,d,k,.67)
        rail([x,.71,z],[x,y*.92,z],.29*w,d+.13,18)
        rail([x,Y,Z],[x+.03,Y+9.,Z+np.sign(Z-z)*7.],.65*w,d,20,.19)
        rail([x,.128,z],[x,1.377,z],1.41*w,1.56*d,20)
    # Abutment on the left, a diagonal throat at mid depth, a final cropped
    # red shoe gliding past the right edge. They do not form identical gates.
    cheek(-86.,-47.,6.,-61.,22.,7.,3.2,19)
    rail([-88.,2.,-48.],[-85.,21.74,-61.],.81,1.,20)
    rail([-86.,22.,-61.],[-84.,32.,-107.],4.9,3.6,19)
    rail([-86.,20.86,-61.],[-84.,30.86,-107.],1.22,3.8,20)
    rail([-84.,32.,-107.],[-84.,-3.,-111.],8.1,4.1,18)
    cheek(-58.,-90.,14.,-66.,23.,5.2,3.3,18)
    rail([-58.,14.,-90.],[-58.,6.,-103.],3.,3.,19)
    rail([-58.,12.4,-90.],[-58.,21.4,-66.],.61,3.64,21)
    rail([-58.,23.,-66.],[-54.,47.,-6.],6.,3.,19,.22)
    cheek(-33.,-50.,4.3,-61.33,12.5,2.91,3.3,20)
    rail([-33.,4.3,-50.],[-33.,12.5,-61.33],1.17,3.52,18)
    rail([-33.,4.3,-49.],[-33.,13.,-10.],1.12,2.,19)
    rail([-33.,12.5,-61.33],[-33.,14.,-95.],2.45,3.2,19)
    rail([-33.,11.81,-61.33],[-33.,13.31,-95.],.568,3.37,20)
    cheek(-15.8,-81.1,5.3,-76.31,7.5,2.16,1.83,19)
    rail([-15.8,.166,-81.1],[-15.8,4.99,-81.1],.568,2.22,21)
    rail([-15.8,7.5,-76.31],[-15.81,15.,-42.],1.742,2.19,20)
    # Broad cut ceramic facings on the outer corners, distinct from the pipes.
    for x,Y,z,span,h,sgn in [(-87.7,22.,-61.,29.,34.,1.),(-59.81,22.,-66.,34.,29.,-1.),
                             (-34.69,12.5,-61.33,28.,19.,1.)]:
        def cut(a,b):
            return x+.088*b*h,Y+b*h-a*(Y*.68)*(1.-b),z+sgn*(a*span+b*span*.27),a,b
        m.plate(3,3,cut,18)
        rail(cut(0.,0.)[:3],cut(0.,1.)[:3],1.11,.538,20)
    return m.finish()
