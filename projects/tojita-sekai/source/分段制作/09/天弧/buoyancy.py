"""Transport, aim and body roll do not share a clock. Frames are absolute, never accumulated."""
from umbra import *
from scipy.ndimage import gaussian_filter1d

class Steadicam:
    def __init__(self,second):
        self.second=second
        lower,upper=(10390,10531) if second else (10109,10250)
        at=where if second else C
        roll=cant if second else bank
        travel=distance2 if second else motion
        f0=np.arange(lower-17,upper+16,.125)
        s=np.array([travel(min(upper,max(lower,f))) for f in f0])
        # Keep the musical brakes in z; the head looks into turns and coasts across rests.
        sm=gaussian_filter1d(s,4.45)
        sm=np.where(f0<=lower+3.25,s,sm)
        c=np.array([at(v) for v in sm])
        v=np.array([at(z-1.76)-a for z,a in zip(sm,c)])
        yaw=np.arctan2(v[:,0],v[:,2])
        pitch=np.arctan2(v[:,1],np.hypot(v[:,2],v[:,0]))
        bank0=roll(s.clip(0,21))*np.pi/180
        def lp(a,shift,sd):
            return np.interp(f0+shift,f0,gaussian_filter1d(a,8*sd))
        # Damp the lateral carriage separately; little residual displacement even at a hard brake.
        self.view=CubicSpline(f0,np.stack([.79*c[:,0]+.21*lp(c[:,0],.48,3.8),
                             .73*c[:,1]+.27*lp(c[:,1],-.9,3.1),sm,
                             lp(yaw,1.91,3.48),lp(pitch,.95,4.08),
                             lp(bank0,-1.16,3.87)],axis=-1))
        self.first=lower
    def frame(self,f):
        x,y,s,yaw,pitch,b=self.view(f)
        tr=smooth(self.first+4.,self.first+13.,f)
        x*=tr;y*=tr;yaw*=tr;pitch*=tr;b*=tr
        gaze=np.array([sin(yaw)*cos(pitch),sin(pitch),cos(yaw)*cos(pitch)])
        r=np.array([cos(yaw),0.,-sin(yaw)])
        d=np.cross(gaze,r)
        return s,dict(camera=(float(x),float(y),-float(s)),gaze=vec(gaze),
                       right=vec(r*cos(b)-d*sin(b)),down=vec(r*sin(b)+d*cos(b)),s=float(s))

def points(a):return spline(a)
# Independent absolute flight paths in the transported world frame. z, x offset, y offset, attitude.
# Nothing snaps back on a release: the held elements keep their acquired drift.
hang={
 1.58:points([[10110,1.1,0,0,0],[10124,1.18,.02,-.17,.01],[10133,1.4,-.12,-.09,.06],
              [10143,1.69,.03,.13,.16],[10168,1.7,.12,.36,.56]]),
 3.63:points([[10125,3.53,0,0,0],[10136,2.89,.02,.12,.08],[10142,2.78,.14,.26,.14],
              [10150,3.91,.33,.27,.18],[10157,4.93,.41,.23,.29],[10164,5.05,.29,.07,.38],
              [10174,4.81,-.07,-.18,.49],[10192,4.44,-.16,-.52,.54]]),
 4.66:points([[10140,4.78,0.,.11,0.],[10147,4.42,-.16,.07,-.02],[10157,4.10,-.25,-.11,-.12],
               [10167,3.73,-.23,-.26,-.36],[10186,3.48,.21,-.48,-.43]]),
 6.35:points([[10149,6.08,.04,.01,.32],[10155,5.71,.08,-.13,.24],[10163,5.42,-.17,-.18,.11],
               [10174,5.51,-.19,-.14,-.06],[10189,5.98,.06,-.07,-.12]]),
 7.36:points([[10155,6.86,0,0.,0.],[10166,6.79,-.23,-.2,-.22],[10174,7.18,-.43,-.33,-.28],
              [10182,7.31,-.56,-.23,-.08],[10196,7.23,-.74,-.06,.23],[10232,6.88,-1.,.21,.42]]),
 8.29:points([[10162,8.17,0.,0.,.07],[10171,7.59,-.07,-.21,-.18],[10178,7.53,-.26,-.29,-.27],
              [10185,7.84,-.32,-.31,-.33],[10193,9.11,-.19,-.32,-.49],[10203,9.52,.16,-.24,-.6],
              [10218,9.33,.57,.13,-.84]]),
 10.35:points([[10182,10.25,.15,.21,-.12],[10190,9.98,-.06,.08,-.13],[10197,9.85,-.15,-.03,-.19],
              [10212,9.45,-.22,.16,-.26],[10229,9.1,-.1,.53,-.42]]),
 11.47:points([[10187,10.84,-.18,.12,.24],[10195,10.46,-.05,-.14,.2],[10203,10.32,.07,-.25,.17],
              [10212,10.46,.18,-.14,.13],[10225,11.03,.31,.03,.0]]),
 12.48:points([[10194,12.72,-.12,-.03,.11],[10202,12.19,-.29,.22,.25],[10209,12.26,-.51,.23,.48],
              [10217,12.97,-.45,.06,.7],[10227,13.49,-.32,-.06,.87],[10245,13.91,-.13,-.09,.98]]),
 14.11:points([[10202,13.84,-.34,-.16,.17],[10211,13.26,-.22,-.23,.06],[10217,13.14,-.15,-.12,-.02],
                  [10226,13.27,.18,-.04,-.19],[10239,13.5,.55,.06,-.34]]),
 15.73:points([[10211,15.94,.01,-.03,.02],[10220,15.11,.04,.02,.08],[10229,14.76,.14,.27,.17],
              [10237,15.89,.08,.29,.23],[10246,16.27,-.12,.03,.42],[10258,16.32,-.22,-.35,.53]])}

def at4(curve,f):
    return curve(max(curve.x[0],min(curve.x[-1],f)))
class Weightless(Inversion):
    def __init__(self,w):
        super().__init__(w)
        self.rig1=Steadicam(False)
        self.rig2=Steadicam(True)
        v=read('pages.vert').replace('    vec3 world=',read('inertia.vert')+'\n    vec3 world=')
        frag=read('pages.frag').replace('float lineAt(',read('inertia.glsl').replace('return vec4(base,1.)*reach*',read('river.glsl')+'\n        return vec4(base,1.)*pierce*reach*')+'\nfloat lineAt(')
        frag=frag.replace('    pixel=outInk*ss','    if(mode>=13)outInk=inert();\n    pixel=outInk*ss')
        self.p=self.c.program(vertex_shader=v,fragment_shader=self.common+frag)
        a,b=grid(self.c)
        self.vao=self.c.vertex_array(self.p,[(a,'2f','xy')],b)
    def frontispiece(self,mesh,t,f):
        self.frame_now=f
        if self.second or t>=10.:return
        def page(mode,z,x,y,w,id=0,**props):
            if mode<13:return mesh(mode,z,x,y,w,id=id)
            k=f-10109.
            h=smooth(1.7,19.+id*7,k)
            g=smooth(10.,28.,k)
            k0=smooth(3.,13.,k)
            edge=(1.-2.*id)
            if mode==18:
                w*=1.+(.08 if id else -.035)*h
                z+=.37*h if id else -.27*k0
                x+=(-.16 if id else -.14)*h
                y+=(-.17 if id else .31)*h
                tilt=(.27 if id else -.39)*h
            elif mode==16:
                z-=.38*k0
                x+=edge*.17*g
                tilt=-edge*.28*g
            elif mode==15:
                z+=.38*h
                x+=edge*.17*k0
                tilt=-edge*.164*h
            elif mode==14:
                z-=.02*h
                y+=edge*.12*h
                tilt=.09*g
            else:tilt=.0
            mesh(mode,z,x,y,w,tilt,id=id)
        super().frontispiece(page,t,f)
    def reliefs(self,mesh,t):
        f=self.frame_now
        if self.second:return self.rise(mesh,t,f)
        def loose(k,z,x,y,width,angle,aspect,depth,turn,id=0):
            if z in hang and k!=11:
                z,dx,dy,tilt=at4(hang[z],f)
                mesh(k,z,x+dx,y+dy,width,angle+tilt,aspect,depth,turn,id)
            else:
                life=(f-10110.-z*6.8)
                if abs(life)>72:return
                u=smooth(-7.,19.+id%4,life)
                v=smooth(1.,35.,life)
                side=1. if id%2 else -1.
                drift=.48 if k==11 else .2
                x+=side*drift*(u-.24)-.17*v
                y-=.23*u-.43*v
                z+=(-.58*u+.21*v if id%3==1 else .58*u-.67*v)
                angle+=side*((1.7+.36*(id%5))*u-.44*v) if k==11 else .42*u
                mesh(k,z,x,y,width,angle,aspect,depth,turn,id)
        loose(4,1.58,-.14,.88,4.27,-.27,.495,.32,-.73)
        loose(5,2.68,.73,-.64,4.05,.16,.24,-.22,.15)
        loose(19,3.63,.18,-1.21,4.92,.16,.42,-.67,.38)
        loose(20,4.66,-.06,1.15,5.34,-.14,.36,-.34,.47)
        loose(5,5.63,-1.09,.57,3.38,-.51,.31,.16,-.8,1)
        loose(7,6.35,1.15,-.29,4.97,-.71,.524,-.47,.42)
        loose(8,7.36,.79,1.12,3.6,-.75,.48,.31,.48)
        loose(21,8.29,.88,.14,3.94,-.98,.49,.18,.21)
        loose(5,9.37,-.83,-.51,3.25,-1.18,.31,.14,.76)
        loose(6,10.35,.13,.94,4.12,-.33,.29,-.36,-.73,1)
        loose(22,11.47,.85,.74,4.18,-.64,.39,.51,.42)
        loose(9,12.48,1.52,-.228,3.48,.23,.52,.35,.37)
        loose(5,13.74,-.64,.23,4.17,-.39,.23,.12,-.46,1)
        loose(23,14.11,.29,.88,4.57,.24,.43,.26,-.42)
        loose(10,15.73,.01,-.83,4.88,.11,.41,-.26,-.74)
        mesh(12,16.88,.52,.05,8.86,-.48,.56,.025,.29)
        loose(5,17.72,.3,-.73,4.56,.16,.36,-.39,.41)
        for i,(z,x,y,w) in enumerate([(1.3,.47,-.13,.34),(1.65,.29,-.12,.105),(2.04,-.57,.33,.18),
            (3.6,-.39,.09,.11),(4.01,.08,.25,.132),(5.27,.28,-.41,.27),(6.95,-.31,-.33,.19),
            (7.05,-.12,-.5,.092),(10.04,.25,.27,.23),(10.51,-.28,-.06,.15),(12.38,-.36,.32,.17),
            (13.04,.26,.07,.095),(15.05,.21,-.16,.082),(16.79,-.42,.22,.28),(18.27,.24,.12,.15)]):
            loose(11,z,x,y,w,1.876*i,1.,0.,.0,i)
    def rise(self,mesh,t,f):
        super().reliefs(mesh,t)
    def background(self,f,second):
        t,eye=(self.rig2 if second else self.rig1).frame(f)
        self.surface.use()
        if second:
            self.run('liminal',self.turn,f=float(f),W=float(self.w),**eye)
            old=self.p,self.vao
            self.p,self.vao=self.axes,self.sheet2
        else:self.run('vacuum',self.airspace,f=float(f),W=float(self.w),**eye)
        self.second=second
        self.draw(f,t,eye)
        self.second=False
        if second:self.p,self.vao=old
        return eye
    def render(self,f):
        if 10250<=f<10391:return super().render(f)
        second=f>=10391
        tt=(self.rig2 if second else self.rig1)
        v=tt.view.derivative()(f)
        speed=abs(v[2])+.64*np.linalg.norm(v[3:])
        count=9 if speed>.15 else 4 if speed>.035 else 2
        if self.w<900:count=min(count,3)
        if f in (10110,10391):count=1
        if count==1:self.background(f,second)
        else:
            acc=np.zeros((self.h,self.w,4),'f4')
            for dt in np.linspace(-.116,.116,count):
                self.background(f+dt,second)
                acc+=np.frombuffer(self.surface.read(components=4,alignment=1),np.uint8).reshape(acc.shape)
            self.texture.write(np.rint(acc/count).astype('uint8').tobytes())
        self.texture.build_mipmaps(max_level=6)
        self.target.use()
        if second:self.run('ink2',self.ink,f=float(f),W=float(self.w))
        else:self.run('retina',self.screen,W=float(self.w),f=float(f),**tt.frame(f)[1])
        return self.read()
if __name__=='__main__':run(Weightless)
