"""Breakwaters and articulated daylight reflectors, expressed in metres."""
from math import pi, sin, cos
import numpy as np
from porcelain import Mesh
from flight import camera, course, hull

def basin():
    m=Mesh()
    rng=np.random.default_rng(3543)
    def column(x,z,w,h,d,lean,k=4,base=-1.6,top=.94):
        m.beam((x,base,z),(x+lean,h,z),w,d,k,(0,0,1),top)
    # Deep cut facades, with the gap between their feet kept open at the water.
    def escarpment(x,z,w,h,d,tilt):
        for sign in [-1,1]:
            for j in range(2):
                def pos(u,v):
                    a=1-2*j
                    X=sign*(w*.5-v*w*.04) if j else (u-.5)*w*(1.-v*.08)
                    Z=sign*(d*.5-v*d*.032) if not j else (u-.5)*d*(1.-v*.064)
                    return x+X+v*v*tilt, v*(h+Z*.061)-3, z+Z, u if sign*a>0 else 1-u,v
                m.plate(1,7,pos,8 if j else 9)
        m.plate(1,1,lambda u,v:(x+tilt+(u-.5)*w*.92,h+(v-.5)*d*.936*.061-3,z+(v-.5)*d*.936),4)
        for s in (-1,1):
            column(x+s*w*.431,z-d*.492,w*.037,h-1,d*.037,tilt,1)
            column(x+s*w*.427,z-d*.492,w*.022,h*.239,d*.06,tilt*.07,5 if s==1 else 4)
    for s in (-1,1):
        for j in range(43):
            z=j*37.-212.
            x=rng.uniform(211,538)
            h=rng.uniform(21,147)*(.71+.32*sin(z*.023+s))
            if s==1 and z>510.:h*=.24+.47*sin(z*.012)**2
            escarpment(s*x,z,rng.uniform(16,51),h,rng.uniform(15,37),s*rng.uniform(4,24))
            if j%5==0:
                for l in range(3):
                    column(s*(x+5*l),z+l*7,3.8,h*.927+l*7,4,s*8,4,top=.28)
    # Rim of the artificial sky, far across open water.
    for x,w,h in [(-156,127,42),(-30,102,35),(156,184,60)]:
        escarpment(x,1286,w,h,28,x*.11)
    # Off-axis light collectors. u goes to the free tip, v across the face.
    def vane(x,z,side,reach,rise,breadth,sweep,root,bend,red):
        def shape(u,v,d=0):
            a=2.*v-1.
            t=.51+.61*np.sin(np.pi*(.88*u+.185))-.078*u
            edge=a*t*breadth*.5
            l=u*(1-.095*a*a-.027*a)
            return (x-side*(reach*l+edge*sweep),root+rise*l+bend*(l*(1-l)-.111*a*a),
                    z+edge+l*sweep*reach+d*.178, v,1.-u)
        for d in (-1,1):
            def skin(u,v,delta=d):
                X,Y,Z,A,B=shape(u,v,delta)
                return X,Y+delta*.186,Z,A,B
            m.plate(14,10,skin,7 if d<0 else 4)
        for t in [0.,1.]:
            def rib(u,v):
                X,Y,Z,A,B=shape(u,t,2*v-1)
                return X,Y+(v-.5)*.412,Z
            m.plate(17,1,rib,1 if t==1 else 2)
            if t==0:
                for v0 in [0.,.023]:
                    def mark(u,v):
                        X,Y,Z,A,B=shape(u,v0+v*.024,-1.07)
                        return X,Y-.201,Z
                    m.plate(13,1,mark,5 if red and v0==0. else 4)
            def tip(u,v):
                X,Y,Z,A,B=shape(t,u,2*v-1)
                return X,Y+(v-.5)*.410,Z
            m.plate(11,1,tip,5 if t==1 and red else 1)
        # Diaphragm and pin meet the collector on its centre line.
        for k in [0,.35,.64]:
            K=shape(k,.5)[:3]
            L=shape(k+.31,.5)[:3]
            m.beam(K,L,.47,.784*(1.-.7*k),1,taper=.719)
        A=shape(.364,.5)[:3]
        m.beam((x+side*1.,-1,z-1.164),A,1.,1.42,4,taper=.42)
        m.beam((x+side*1.,-.85,z-1.163),A,.61,1.47,1,taper=.37)
        m.rod(x,root,z-breadth*.33,z+breadth*.36,.907,3)
        m.rod(x,root,z-breadth*.336,z-breadth*.295,.72,2)
        m.rod(x,root,z-breadth*.351,z-breadth*.335,.364,5 if red else 4)
        column(x+side*1.337,z,2.36,root,2.57,-side*1.337,1,top=.741)
        column(x+side*1.337,z,3.02,1.147,5.637,-side*.347,4)
    for side,seq in [(-1,[(-22,18),(31,24),(53,15),(142,25),(189,17),(204,11),(241,32),
            (312,17),(362,41),(385,18),(407,20),(429,32),(517,18),(546,27),(585,13),(604,15),(661,25)]),
            (1,[(-6,24),(26,29),(49,32),(74,43),(132,16),(155,18),(172,23),(220,34),(268,23),
            (289,19),(314,23),(332,14),(364,18),(414,22),(568,27),(625,22),(652,26),(683,34)])]:
        for i,(z,x) in enumerate(seq):
            if 118<z<248 or 338<z<545 or z==661 or z==683:continue
            root=rng.uniform(5,12)
            h=rng.uniform(5,23)
            vane(side*x,z,side,rng.uniform(.53,1.51)*x,h,rng.uniform(8.1,22),rng.uniform(-.517,.756),root,rng.uniform(-8,11),i%3==0)
    # A drowned arcade; varying spans visible in section behind the mirrors.
    for side,z0,x0,dz,H in [(1,-19,62,39,31),(-1,126,86,42,43),(1,306,43,31,24),(-1,478,76,31,42)]:
        for i in range(6):
            z=z0+dz*i
            x=side*(x0+4*i)
            column(x,z,6,H,3.4,side*5,4)
            column(x-side*2.,z,1.415,H,4.1,side*5,1)
            m.beam((x+side*5,H,z-2),(x+side*9,H,z+dz+2),5,1.726,4)
            m.beam((x+side*4,H-1.338,z-1),(x+side*8,H-1.338,z+dz+1),4,.768,3)
            m.beam((x+side*3.532,H*.568,z),(x+side*6.5,H,z+dz*.332),2.03,1.094,4)
    # Sheltered part of the basin. One large span, not a series of identical hoops.
    def lintel(start,end,width,height,pier):
        m.beam(start,end,width,height,8)
        m.beam(np.array(start)-[0,height*.41,0],np.array(end)-[0,height*.41,0],width*.97,height*.329,1)
        for x,y,z in (start,end):
            s=np.sign(x)
            column(x+s*1.7,z,3.65,y,pier,-s*1.7,8)
            column(x+s*1.7,z+.47,4.245,1.33,pier+2,-s*.222,3)
            column(x+s*1.7,z-1,4.28,1.487,pier,0,5)
            m.beam((x+s*.588,y*.52,z),(x*.621,y,z),pier*.3,1.45,1)
    lintel((-15,9,196),(14,13,176),5,4,4.8)
    lintel((-19,14,247),(16,7.5,221),9,3.5,6.2)
    # A white wave-breaker far apart from the enclosed headland.
    lintel((-16.6,11.,652.),(12.3,7.76,683.),6.,3.,3.4)
    # Cropped fast foreground: each strut supports a diving reflector, not a portal.
    for x,z,dx,h,w,cap in [
        (-6.44,8.4,1.61,9,.69,4),(-5.512,25.28,-1.,7,.793,1),(-5.59,27.1,-1.1,7,.36,4),
        (-3.5,39.56,1.1,5.3,1.27,4),(-3.31,59.26,-.135,8.,.74,5),
        (-3.87,127.,.49,4.91,1.12,1),(-6.38,149.4,.97,4.827,1.18,4),(-12.25,159.5,.31,7.,1.08,1),
        (-7.78,193.,-2.,8.,2.66,4),(-8.59,212.,-.2,11.,1.29,1),
        (-8.,255.,-1.,9.,1.34,5),(-9.4,269.,-.632,8.,1.52,4),(-10.5,288.,-.47,9.,2.1,1),
        (-6.11,323.,-.53,7.51,1.375,4),(5.274,349.,.964,10.,1.26,1),
        (8.11,383.,1.11,11.,2.16,5),(9.713,409.,-.53,13.,1.32,4),
        (9.248,451.,-.157,12.,1.06,4),(8.34,480.,.621,12.,1.673,1),
        (6.54,522.,.017,10.2,1.31,4),(6.77,526.,.021,9.5,.63,1),
        (-4.92,547.,-.146,7.53,1.365,4),(-7.51,571.,.31,6.82,1.6,1),
        (-6.07,609.,-.1,7.2,1.531,4),(-4.34,632.,-.052,7.,1.049,4),(4.875,660.,.71,8.,1.2,1)]:
        column(x,z,w*1.34,h,w,dx,1,top=.61)
        column(x,z-.24*w,w*1.16,h,w*.63,dx,cap,top=.59)
        column(x,z,1.71*w,.612,2.725*w,dx*.12,4)
        s=np.sign(x)
        if z in (127.,149.4,159.5):
            m.rod(x+dx,h,z-.869,z+1.,w*.71,2)
            m.rod(x+dx,h,z-.91,z-.821,w*.476,3)
            continue
        if 343.<z<534.:
            m.beam((x+dx,h,z),(s*15.727,11.19,z-4.36),w*.686,w*.439,1)
            m.beam((x+dx,h,z),(x+dx,h-2.58,z),w*.461,w*.54,2,(0,0,1))
            continue
        m.beam((x+dx,h,z),(x+dx+s*4,h+4,z-2),w,w*.956,cap,taper=.512)
        m.beam((x+dx+s*4,h+4,z-2),(x+dx+s*10.,h+5,z+2),w*2.735,.386,2)
    # A folded solar breakwater. Each canopy is cut from a sheet sweepside;
    # the two lips leave a lenticular negative in the strip of sky.
    def sail(z0,z1,s,base,lean,outer,inlet,tip,offset,style,stroke=0):
        def curve(u,v):
            z=z0+(z1-z0)*u
            reach=(outer+inlet*np.sin(pi*u)+tip*u)
            fold=np.sin(.86*pi*v)
            X=base+lean*u-reach*v+fold*2.68
            Y=offset+(7.+4.*np.sin(pi*(u+.19)))*v+3.5*fold+1.91*u
            return X*s,Y,z+v*lean
        def skin(u,v,row=0.,code=0):
            x,y,z=curve(u,v)
            return x+s*row*.211,y+row*.434,z,u,v if code==0 else v*.19
        m.plate(15,12,lambda u,v:skin(u,v,0),style)
        m.plate(15,12,lambda u,v:skin(u,v,1),4)
        # Seam on the shallow side, sockets and faceted pressure ribs.
        for edge in [0.,1.]:
            def cut(u,v):
                X,Y,Z=curve(u,edge)
                return X+.211*s*v,Y+.434*v,Z
            m.plate(15,1,cut,5 if stroke and edge==1. else 3)
            def side(u,v):
                X,Y,Z=curve(edge,u)
                return X+.211*s*v,Y+.434*v,Z
            m.plate(12,1,side,3)
        for b in [.98,.021,.107,.797]:
            def rib(u,v):
                X,Y,Z=curve(u,b+v*(.013 if b>.5 else .042))
                return X-.033*s,Y-.063,Z
            m.plate(23,1,rib,5 if stroke and b==.107 else 2 if b==.797 else 1)
        for j,q in enumerate([.012,.369,.711,.983]):
            A=curve(q,0.)
            L=(A[0]+s*3.1,-1.,A[2]-3.4)
            m.beam(L,A,3.05,1.752,9,taper=.712)
            m.beam((A[0]+s*2,1.142,A[2]-1.99),curve(q,.38),1.132,1.718,1,taper=.359)
            column(A[0]+s*2.151,A[2]-2.041,4.7,2.,6.2,-1.*s,4)
            for b0,b1 in [(0.,.202),(.202,.379),(.379,.613),(.613,.888)]:
                B=curve(q,b0)
                E=curve(q,b1)
                m.beam(B,E,1.519-b0,.586,1 if j!=2 else 2,taper=.861)
            if j==0 or j==3:
                m.rod(A[0],A[1],A[2]-2.487,A[2]+3.776,1.664,1,1.27)
                m.rod(A[0],A[1],A[2]-2.551,A[2]-2.461,1.41,2)
    sail(111.,167.,1,11.,4.,14.,10.,12.,6.,16,1)
    sail(142.,189.,-1,21.,-3.1,8.,5.,12.,10.,8)
    # A torn daylight curtain: tall load ribs flank a real service slit.
    for s in (-1.,1.):
        for i,(z,x,h) in enumerate([(137,16,32),(146,15,47),(174,22,41),(208,19,56),(222,21,37)]):
            if s<0 and i==0:continue
            x=x+(i%2)*3.
            column(s*x,z,5.,h,6.11,-s*x*.516,8)
            column(s*(x-.92),z-2.86,3.26,h*.91,.716,-s*x*.472,1)
            m.beam((s*x,1.57,z-5.),(s*x,1.57,z+7.),7.2,3.8,4)
            m.beam((s*x,h*.552,z-1.),(s*x*.262,h*.805,z),1.11,5.416,16)
    # The entrance is a cut through a painted wall. The returns and the underside
    # each have thickness; the wedge of light is a gap, not an added spotlight.
    for y,z,x,l in [(7.44,197.,-7.,21.),(11.63,233.,-4.,29.)]:
        def face(u,v):
            return x+l*(u-.5),y+v*39.+u*5.,z-17.*u+v*4.,u,1.-v
        m.plate(8,4,face,16)
        m.beam((x-l*.5,y,z),(x+l*.5,y+5,z-17.),1.34,1.57,2)
    # Before passing the carrier the camera dives beneath the lamp, not along a fence.
    sail(297.,346.,-1.,14.,-4.,9.,6.,9.,5.5,16)
    sail(352.,401.,1.,16.,7.,11.,7.,14.,3.,7,1)
    sail(380.,445.,-1.,14.,-3.,14.,7.,-2.,4.68,16,1)
    sail(421.,512.,1.,16.,-2.,14.,6.,3.,5.36,9)
    sail(461.,531.,-1.,14.,-2.,6.,5.,1.,4.58,7)
    sail(537.,589.,-1.,16.,-5.,21.,6.,-14.,6.72,16,1)
    # Tilted fragments of the same print. Wide, narrow, wide; the last hinge opens
    # onto the uninterrupted sea so the following lower-density bar has a horizon.
    for k,(z,h,gap,w,tilt) in enumerate([(346.,8.7,5.56,14.,8.),(363.,7.42,3.17,9.,9.),
             (378.,7.81,2.76,22.,12.),(406.,9.58,1.1,13.,10.),(420.,10.41,1.7,16.,8.),
             (444.,11.03,2.5,9.,5.),(457.,11.1,3.43,25.,-1.),(488.,9.36,2.97,18.,-6.),
             (542.,8.1,.74,13.,-6.),(568.,7.5,1.03,20.,6.),(603.,8.34,3.,11.,10.),
             (626.,7.12,5.,8.,9.),(664.,8.1,8.,11.,7.)]):
        for s in (-1,1):
            def screen(u,v):
                x=s*(gap+u*(15.46-gap))
                Y=h+(3.782*abs(sin(k*.68)))*u+.643*x*sin(k*.86)*.187
                return x,Y+v*1.27,z+v*w+x*tilt*.059,u,v
            m.plate(1,1,screen,16 if k%3==1 else 17)
            X,Y,Z=screen(1.,.5)[:3]
            column(X+s*1.153,Z,2.886,Y,4.73,-s*1.156,8)
            m.beam((X+s*.455,Y*.39,Z),screen(.469,.5)[:3],1.524,1.034,2,taper=.54)
            for edge in (0.,1.):
                m.beam(screen(0.,edge)[:3],screen(1.,edge)[:3],.783,.326,1)
                m.beam(screen(edge,0.)[:3],screen(edge,1.)[:3],.31,.412,5 if edge==0 and k in [1,6,10] else 2)
    # Fresnel keepers at the final lip; the gap opens into the sea.
    for s in (-1,1):
        for j,z in enumerate([624.,651.,678.]):
            x=(11.-j*2.197)
            column(s*x,z,2.67,22.+j*10.,7.5,s*13.,8)
            column(s*(x-.61),z-2.95,2.056,19.+j*9.,2.612,s*11.85,4)
            m.beam((s*x,1.2,z-4.7),(s*x,1.2,z+6.),4.36,2.69,3)
    return m.finish()

def plume():
    m=Mesh()
    # z at each outlet, radius and nominal tracing length, trigger family.
    for x,y,z,r,L,b in [(0,1.426,.13,.087,14.,0),(-.379,1.35,.29,.072,9.,1),
                        (0,1.013,-.55,.06,7.,2),(0,.168,-3.54,.062,15.,3)]:
        m.plate(43,1,lambda u,v:(x+(v-.5)*r,y,z-L*u,u,v),12+b)
    return m.finish()
