"""Two weightless phrases, beginning with the spent vertical velocity at the top of the throw."""
from aquatint import *
from scipy.interpolate import PchipInterpolator

# Path lengths. Acceleration builds across the whole phrase; the grooves pinch the distance, not the aim.
time=np.array([0.,1.,5.,7.,13.,17.,24.,32.,36.,49.,52.6,58.,66.,70.,72.,74.5,
               83.,86.5,94.,105.,108.6,112.,119.,124.,126.,134.,137.,141.])
run1=PchipInterpolator(time,[0,.0043,.024,.061,.187,.213,.461,.817,1.074,1.89,1.943,
                  2.414,3.197,3.26,3.393,3.45,4.301,4.367,5.265,6.748,6.855,7.419,
                  8.23,9.072,9.184,10.612,10.952,11.834])
run2=PchipInterpolator(time,[0,.006,.042,.119,.27,.312,.653,1.016,1.301,2.039,2.085,
                  2.51,3.25,3.34,3.528,3.59,4.35,4.436,5.427,6.844,6.955,7.526,
                  8.267,9.161,9.264,10.804,11.166,12.12])
axis=np.array([-8.,-.76,0.,.63,1.5,2.66,4.23,5.92,7.43,9.35,11.55,13.41,16.4])
bend1=CubicSpline(axis,[[0,0],[0,0],[0,0],[0,0],[.174,-.095],[.537,-.19],[.65,-.026],
                       [.29,.254],[-.271,.31],[-.706,.013],[-.55,-.106],[.04,.015],[.5,.16]])
bend2=CubicSpline(axis,[[0,0],[0,0],[0,0],[-.03,.011],[-.20,-.11],[-.52,-.347],[-.66,-.33],
                       [-.44,-.106],[.067,.14],[.44,.29],[.28,.233],[-.28,.04],[-.66,-.21]])
def origin(z,second):
    return np.array([*((bend2 if second else bend1)(z) if z>0 else [0,0]),-z])
def basis3(yaw,pitch,bank):
    z=np.array([sin(yaw)*cos(pitch),sin(pitch),cos(yaw)*cos(pitch)])
    r=np.array([cos(yaw),0.,-sin(yaw)])
    d=np.cross(z,r)
    return np.array([r*cos(bank)-d*sin(bank),r*sin(bank)+d*cos(bank),z])
class Apex:
    def __init__(self,second):
        self.second=second
        self.first=10390 if second else 10109
        t=np.arange(0,141.03,.1)
        s=(run2 if second else run1)(t)
        ang2=np.array([0.,0.,-6.,-17.,-13.,1.,26.,62.,83.,91.,93.,86.,61.,21.,-7.])
        ang1=np.array([0.,.1,4.,11.,6.,-6.,-24.,-48.,-67.,-87.,-101.,-118.,-134.,-148.,-159.])
        bank=PchipInterpolator([0,11,24,34,40,48,58,70,79,89,94,103,115,129,141],
                                np.deg2rad(ang1 if second else ang2))(t)
        velocity=np.gradient(s,.1)
        w=gaussian_filter1d(velocity,5.2)
        s1=np.cumsum((w[1:]+w[:-1])*.05)
        s=np.r_[0,s1]*s[-1]/s1[-1]
        xyz=(bend2 if second else bend1)(s)
        view=xyz-(bend2 if second else bend1)((s-1.53).clip(0,None))
        def lead(a,d,width):
            return np.interp(t+d,t,gaussian_filter1d(a,width*10))
        self.view=CubicSpline(t+self.first,np.stack([lead(xyz[:,0],-.3,2.25),lead(xyz[:,1],-.6,3.15),s,
           lead(np.arctan2(-view[:,0],1.53),2.1,4.98),
           lead(np.arctan2(-view[:,1],np.hypot(1.53,view[:,0])),1.17,4.45),lead(bank,-1.,4.66)],axis=-1))
        self.roll=PchipInterpolator(s,bank)
    def frame(self,f):
        x,y,t,yaw,pitch,ang=self.view(f)
        w=smooth(3.,19.,f-self.first)
        m=basis3(yaw*w,pitch*w,ang*w)
        return t,dict(camera=vec([x*w,y*w,-t]),gaze=vec(m[2]),right=vec(m[0]),down=vec(m[1]),s=float(t))
    def location(self,z):
        b=origin(z,self.second)
        d=origin(z-1.53,self.second)-b
        a=self.roll(min(max(z,0.),self.roll.x[-1]))
        return b,basis3(np.arctan2(d[0],d[2]),np.arctan2(d[1],np.hypot(d[0],d[2])),a)
# Each row: frame offset, arc length of object, lateral position, rise, roll.
g1=[
 (32,5.36,.53,.12,-.49,0,[[4,.81,-.38,.79,.19],[24,.42,-.13,.73,.05],[38,.33,.07,.84,-.02],[52,.22,.31,.95,-.17],[84,.45,.69,1.19,-.26]]),
 (4,3.67,.5,.21,-.29,0,[[14,1.59,.07,.86,-.21],[36,.89,-.07,.81,-.23],[49,.76,-.31,.74,-.37],[74,.69,-.42,1.01,-.49],[116,.85,-.12,1.47,-.52]]),
 (31,2.68,.634,-.04,.126,0,[[23,1.18,1.28,-1.23,-.21],[41,.81,1.28,-1.06,-.19],[54,.73,1.16,-.84,-.16],[69,1.34,1.44,-1.03,-.19],[79,1.98,1.75,-1.18,-.13],[86,2.17,1.89,-1.41,.03],[112,2.19,.61,-1.46,.5]]),
 (20,4.64,.371,-.41,.46,0,[[32,2.72,.42,1.55,.12],[50,2.36,.15,1.33,-.07],[64,2.,-.14,1.19,-.21],[91,1.73,-.41,1.,-.39],[134,1.69,-.46,.79,-.66]]),
 (33,4.99,.371,.16,-.43,0,[[47,3.17,.63,1.45,.1],[61,2.96,.348,1.16,.048],[74,3.22,.14,1.01,-.04],[85,3.41,-.07,.97,-.16],[98,3.68,-.33,1.27,-.27],[123,3.5,-.48,1.64,-.49]]),
 (32,4.8,.32,.26,.32,1,[[54,4.21,1.93,.12,-1.06],[71,3.83,1.63,-.13,-.82],[86,3.64,1.42,-.46,-.67],[103,3.05,1.63,-.49,-.54],[126,3.08,1.85,-.73,-.47]]),
 (21,2.93,.505,.062,.146,0,[[56,3.92,1.76,-1.02,-.86],[74,3.63,1.45,-.65,-.69],[85,3.33,1.32,-.54,-.45],[92,3.61,1.35,-.57,-.28],[104,4.56,1.24,-.64,-.14],[111,4.95,1.14,-.68,-.079],[124,5.42,.49,-.76,.34],[143,5.07,.18,-.99,.51]]),
 (22,4.34,.39,.47,.27,0,[[79,5.54,-.98,.7,-.5],[97,5.26,-.81,.48,-.21],[105,5.04,-.67,.52,-.1],[123,4.88,-.68,.82,.25],[140,4.85,-.86,.99,.48]]),
 (19,4.94,.51,.37,.13,0,[[88,6.87,1.16,.77,-.79],[102,6.63,.98,.64,-.63],[117,6.15,.73,.62,-.34],[130,6.92,.68,.61,-.23],[144,7.02,.78,.68,-.14]]),
 (32,6.2,.45,-.25,.34,0,[[101,7.99,-.15,-1.19,-.61],[116,7.54,-.29,-1.12,-.38],[132,7.16,-.46,-1.16,-.16],[153,6.76,-.47,-1.18,-.04]]),
 (33,5.83,.43,.18,-.34,1,[[105,8.43,.26,.91,.71],[120,8.21,.0,.89,.57],[132,8.04,-.12,.87,.38],[154,8.35,-.31,.91,.24]]),
 (12,8.45,.56,.025,.15,0,[[104,8.92,.46,.07,-.33],[119,8.81,.24,.11,-.26],[130,8.68,.13,.14,-.19],[145,8.66,.06,.09,-.08]]),
 (5,4.82,.34,-.33,.26,1,[[113,10.31,.44,-.82,.34],[128,10.1,.26,-.76,.13],[138,9.96,.1,-.62,-.08],[151,10.12,-.21,-.51,-.18]])]
def compileflight(rows):
    return [(k,w,asp,d,p,n,points(key)) for k,w,asp,d,p,n,key in rows]
class Parabola(Mazarine):
    def __init__(self,w):
        super().__init__(w)
        self.rig1,self.rig2=Apex(False),Apex(True)
        self.a=compileflight(g1)
        self.p,self.vao=self.firstplates()
        self.screen=self.common+read('fall.glsl')+read('wordmark.frag')
    def firstplates(self):
        ink=self.common+read('intaglio.glsl')
        v=read('pages.vert').replace('    vec3 world=',read('inertia.vert')+'\n    vec3 world=')
        add=read('inertia.glsl').replace('return vec4(base,1.)*reach*',read('river.glsl')+'\n        return vec4(base,1.)*pierce*reach*')
        frag=read('pages.frag').replace('float lineAt(',read('folio.glsl')+'\n'+add+'\nfloat lineAt(')
        frag=frag.replace('    pixel=outInk*ss','    if(mode>=13)outInk=inert();\n    pixel=tintplate(outInk)*ss')
        frag=frag.replace('texture(LastDe,uv)*ss(1.34,.66,s)','texture(LastDe,uv)*ss(10130.,10119.,f)')
        prog=self.c.program(vertex_shader=v,fragment_shader=ink+frag)
        a,b=grid(self.c)
        return prog,self.c.vertex_array(prog,[(a,'2f','xy')],b)
    def station(self,z):return (self.rig2 if self.second else self.rig1).location(z)
    def frontispiece(self,mesh,t,f):
        self.frame_now=f
        if self.second or t>=7.:return
        def page(mode,z,x,y,w,id=0):
            k=f-10109.
            a,b,c=smooth(1.5,34.,k),smooth(9.,46.,k),smooth(13.,52.,k)
            side=1.-id*2.
            if mode==3:
                return mesh(mode,z-.42*smooth(9.,24.,k),x,y,w,id=id)
            if mode==18:
                z+=.174*b if id else -.166*a
                x+=-.13*b if id else -.18*b
                y+=-.117*b if id else .16*b
                rot=(.25 if id else -.27)*b
            elif mode==16:z-=.36*b;x+=side*.087*c;rot=-side*.18*c
            elif mode==15:z+=.24*c;x+=side*.142*b;rot=-side*.216*b
            elif mode==14:y+=side*.071*b;rot=.14*c
            else:rot=0.
            mesh(mode,z,x,y,w,rot,id=id)
        Float.frontispiece(self,page,t,f)
    def filament(self,mesh,t,f,second):
        # A small set of paper slips adrift on different cross currents.
        places=[(.36,-.42,.27,.149,20),(1.17,.41,-.14,.182,41),
           (2.47,-.41,-.06,.104,58),(3.14,.52,.24,.21,68),(4.53,-.53,.26,.26,85),
           (4.79,-.33,.21,.116,87),(5.56,.42,.03,.105,99),(6.65,.32,-.25,.14,107),
           (7.95,-.14,.33,.174,118),(9.11,-.29,-.31,.268,125),(10.46,.4,.1,.07,136)]
        for j,(z,x,y,w,b) in enumerate(places):
            age=f-b
            if age< -20 or age>80:continue
            a=smooth(-17.,17.+j%3*8,age)
            v=smooth(-5.,36.,age)
            bend=(1 if j%2 else -1)
            z+=.36*a-.15 if j%3==0 else .24-.69*a
            angle=.86*j+bend*(1.61*a-.23*v)
            x+=.236*bend*(v-.46)
            y+=.17*a-.36*v
            mesh(11,z,-x if second else x,y,w,angle,1.,id=j+2)
    def reliefs(self,mesh,t):
        f=self.frame_now-(10390 if self.second else 10109)
        routes=self.b if self.second else self.a
        for k,w,aspect,d,p,n,keys in routes:
            if f<keys.x[0]-6 or f>keys.x[-1]+45:continue
            z,x,y,angle=at4(keys,f)
            mesh(k,z,x,y,w,angle,aspect,d,p,n)
        self.filament(mesh,t,f,self.second)
if __name__=='__main__':run(Parabola)
