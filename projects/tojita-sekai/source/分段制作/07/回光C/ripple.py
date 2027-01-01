"""Mirror-bound reflected white linework. All screen coordinates are top-down.
No surface colour is carried through the portrait or the flyaway strands.
"""
from site07 import *
from breath import Breath, Spark, First, replace1
from shear import ease
import turn

# Root fractions, wind-combed width and strand count, projected length,
# depth phase, individual lift and lag at the nape.
BUNCH=[
 (-.979,36,3, 735, 1.71,1.07,1.36),
 (-.828,62,5, 938, 1.57,1.11,.05),
 (-.687,26,3, 732, 1.19,1.03,1.23),
 (-.541,63,6,1074, 1.06,.95,-.99),
 (-.367,28,2, 788, .75,.91,-1.3),
 (-.181,54,6,1194, .42,.89,.81),
 ( .036,28,3, 818,-.02,.81,-.42),
 ( .241,72,7,1290,-.55,.91,1.13),
 ( .465,38,3, 827,-.66,.95,.43),
 ( .588,38,4, 921,-.81,1.01,-1.05),
 ( .792,59,5, 876,-1.21,1.00,-1.42),
 ( .963,38,3, 754,-1.66,1.02,1.21)]
# X at the old gaze and tangent of each arc during the lift / sweep /
# follow-through. The seventh guide exits past the optical axis.
KEYS=np.array([
 [-397,-336,-295,-499, .96,.82,-.22, .22],
 [-286,-271,-180,-437, .59,.73,-.43, .34],
 [-242,-214,-124,-329, .41,.40,-.63, .39],
 [-192, -75, 112,-238, .08,.62,-.36,-.22],
 [-135, -53,  77,-194, .13,.69,-.50,-.11],
 [ -61,  16, 167,-121,-.22,.56,-.55,-.29],
 [  44,  90, 211, -7, -.43,.45,-.60,-.20],
 [  84, 109, 243,  60,-.59,.22,-.60,-.30],
 [ 198, 157, 296,  97,-.74,.01,-.74,-.16],
 [ 256, 208, 301, 118,-.83,-.23,-.73,-.23],
 [ 284, 222, 363, 221,-.91,-.32,-.33,-.33],
 [ 382, 334, 415, 354,-.81,-.24,-.26,-.18]])
COUNT=sum(q[2] for q in BUNCH)
def bundle():
    random=np.random.default_rng(207)
    rows=[]
    for j,(root,space,n,L,phase,lag,late) in enumerate(BUNCH):
        for i in range(n):
            t=(i+random.uniform(-.24,.24))/(n-1)-.5
            tilt=random.uniform(-1.,1.)
            pen=[1.81,.68,1.13,.89,1.45,.86,.73][i]
            if n==2 or n==3:pen*=.83
            rows.append((root,space*t,j,L+random.uniform(-65.,75.),phase+.071*tilt,
                         lag,late+.33*tilt,pen,random.uniform(.78,1.),
                         tilt,random.uniform(0.,6.28)))
    return np.array(rows,dtype=float).T[:,:,None]
POSE=bundle()
def project(f):
    u=np.linspace(0.,1.,137)[None,:]
    side,comb,g,L,phase,lag,late,width,value,fine,seed=POSE
    pitch=ease(8229,8259,f)
    breath=ease(8185,8205,f)*(1.-ease(8206,8227,f))
    a=-.12*breath+.126*ease(8218,8235,f)+.86*pitch
    down=max(0.,(f-8227.)/37.)
    # Bind at the back of the same turning ellipsoid as the bangs. While
    # occluded the locks are swept away from the eye into the depth of the shot.
    x0=side*449.+comb*.52
    y0=-363.+160.*side**2
    z0=409.*np.sqrt(np.maximum(.057,1.-.79*(x0/527.)**2-.88*(y0/650.)**2))+23.
    yy=y0*np.cos(a)+z0*np.sin(a)
    zz=z0*np.cos(a)-y0*np.sin(a)
    scale=(1.+.31*pitch)*(1.+pitch*np.clip((zz-160.)/2040.,-.23,.18))
    rx=(x0-12.*pitch)*.65448*scale
    ry=.65448*(yy*scale-47.+down*down*(1540.+148.*down)-3.*breath)
    # The nape is already below the crop before the tips catch its weight.
    ry+=np.maximum(0.,f-8250.15)**2*5.75
    x1,x2,x3,x4,k1,k2,k3,bow=KEYS[g[:,0].astype(int)].T[:,:,None]
    tm=f-late*.74-lag*2.24*u
    arc=np.sin(u*np.pi)
    rot=ease(8227.4,8244.8,f-late)
    prop=ease(8239.,8251.,tm)
    rise=.70-1.36*rot-.33*prop
    # First the loose lengths turn sideways in depth. Only once they
    # stream upward does the lagged curve travel across the water.
    groupY=ry+u*L*rise
    y=groupY+comb*(.13+.28*u)*arc+u*(fine*8.+8.*np.sin(seed))
    y+=arc*L*.048*np.sin(phase+.276*(f-8241.))*rot
    sign=np.tanh(side*7.)
    loose=sign*(83.+163.*(1.-side*side))*np.sin(1.66*u)
    rest=rx+loose+u*(15.*np.sin(5.2*u+phase)+fine*11.)
    first=ease(8236.,8243.,tm+.8*u)
    height=np.maximum(ry-y,0.)
    # Bend the root against the nape first, then sweep the lengths in three
    # banks. Relative curvature varies within the comb, including the outer
    # two long, independently delayed filaments.
    t=f-late*.4-.0013*(-y)
    t0=ease(8242.,8249.5,t)
    t1=ease(8247.,8254.,t)
    t2=ease(8252.,8258.15,t+1.45)
    xc=x1+(x2-x1)*t0+(x3-x2)*t1+(x4-x3)*t2
    slope=k1+(k2-k1)*t0+(k3-k2)*ease(8248.2,8257.,t)
    depth=np.clip(y/340.,-1.3,1.3)
    curve=xc+340.*depth*(slope+bow*depth)
    curve+=comb*(.84+.34*np.cos(u*5.4+phase))+13.*fine*u
    curve+=(.9+u*1.4)*np.sin(seed+.005*y)*9.7
    # Peak of each lock passes the cheek at its own height. The visible
    # overlap stays behind the crown, even when the root falls out of shot.
    curve+=np.sin(phase*4.2+depth*2.7-.229*(t-8248.))*19.*(1.-t2)
    curve+=18.*np.sin(.016*comb+1.25*phase+.0039*y-.30*(t-8248.))
    span=245.+51.*np.sin(4.3*phase)+.93*np.maximum(.0,ry-97.)
    a=np.clip(height/span,0.,1.)
    a=1.-(1.-a)**2
    x=rest+first*(rx+(curve-rx)*a-rest)
    # Longest guide is the last brush across the hot point at (+77,-35).
    x-=29.*t2*(g==7)*ease(.41,.81,u)
    w=width*(1.06+.21*arc+.115*np.cos(seed+3.3*u))
    alpha=value*(.945+.055*np.cos(seed+u*5.1))*(.75+.25*first)
    alpha*=ease(.0,.054,u)*(1.-ease(.91+.041*fine,1.,u))
    w*=1.-.53*ease(.65+.101*fine,1.,u)
    return np.stack([x,y,w,alpha],axis=-1).astype('f')

def whiteface():
    g=turn.read('profile.frag')
    g=replace1(g,'iris=visible*(1.-smoothstep(48.,52.,dist))*(.62+.15*g.y/50.);',
              'iris=visible*(line(dist-18.,1.97)*.78+line(dist-40.,.97)*smoothstep(8.,35.,g.y)*.46);')
    g=replace1(g,'fade*=smoothstep(-265.,-24.,y);',
                'fade*=smoothstep(mix(-265.,-117.,r(8225.,8237.)),-18.,y);lit*=1.-.76*r(8222.,8235.);')
    g=g[:g.index('    pixel=vec4(')]+'''    lit*=mix(1.,smoothstep(-44.,67.,y),r(8226.,8243.));
    float p0=max(max(lit,eye*1.19),max(iris,.89*gleam));
    pixel=vec4(min(1.,p0)*fade,lip,0.,fade);
}'''
    return g

def mirror(script):
    cut=script.index('    vec4 mask=texture(low,uv+bend);')
    stop=script.index('vec2 point=vec2(.071',cut)
    x=script[:cut]+source('lake.glsl')+'\n'+script[stop:]
    i=x.index('    vec3 body=mix(city')
    j=x.index('    float arc=length',i)
    x=x[:i]+'''    vec3 body=city;
    if(frame<8170.&&v>.381)return city;
'''+x[j:]
    x=replace1(x,'body+=lake*breath*.39*exp(-sq((q.y-.245)/.16)-sq(q.x/.31))*vec3(.16,.416,.78);','')
    # Line pass bypasses the negative and film grain; all colours except
    # white and the coverage channel belong to the separately exposed lake.
    x=replace1(x,'vec3 breathe(', 'float traceInk=.0;\nvec3 breathe(')
    x=replace1(x,'    c=clamp(c,0.,1.)+.014*','    if(kind==4){frag=vec4(c,1.);return;}\n    c=clamp(c,0.,1.)+.014*')
    x=replace1(x,'    frag=vec4(lyrics.rgb+','''    if(kind!=3)c=mix(clamp(c,0.,1.),vec3(1.),traceInk);
    frag=vec4(lyrics.rgb+''')
    return x

class Lines(Breath):
    def __init__(self,w):
        super().__init__(w)
        self.sweep.release();self.plumes.release()
        self.guide=self.c.texture((137,COUNT),4,dtype='f4')
        edge=replace1(source('silk.vert'),'side*n*p.z','side*n*(p.z+1.22)')
        self.plumes=self.c.program(vertex_shader=edge,fragment_shader=source('pencil.frag'))
        self.plumes['knots']=1
        self.sweep=self.c.vertex_array(self.plumes,[])
        self.sculpt.release();self.person.release()
        self.person=self.c.program(vertex_shader=turn.read('profile.vert'),fragment_shader=whiteface())
        self.sculpt=turn.face_mesh(self.c,self.person)
        self.person['portrait']=0
        self.src=mirror(self.src)
    def draw(self,f):
        # Render every line of the forecast, even the ones outside the water.
        # The aperture is evaluated after refraction on the sampled image.
        c=self.c
        self.jacket.use();self.jacket.clear()
        if 8072<=f<8193:self.run('letters',self.hinge,F=float(f),full=(float(self.w),float(self.h)))
        self.face.use();self.face.clear()
        if 8170<=f<=8260:
            self.person['t']=float(f)
            self.tex['portrait'].use(0)
            c.enable(gl.DEPTH_TEST)
            self.sculpt.render()
            c.disable(gl.DEPTH_TEST)
        self.braid.use();self.braid.clear()
        if 8170<=f<=8265:
            self.guide.write(project(f).tobytes());self.guide.use(1)
            self.plumes['t']=float(f)
            c.enable(gl.BLEND)
            c.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
            self.sweep.render(vertices=136*6,instances=COUNT)
            c.disable(gl.BLEND)
        self.target.use()

class Stream(First):
    def render(self,f):
        cls=Lines if f<8283 else Spark
        if cls!=self.mode:
            if self.mode:self.c.release()
            self.cam=cls(self.w)
            self.c=self.cam.c
            self.mode=cls
        return self.cam.render(f)
if __name__=='__main__':sample(Stream)
