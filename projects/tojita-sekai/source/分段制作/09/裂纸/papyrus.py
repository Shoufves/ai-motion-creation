"""Continuous sky coating and torn fibres. The lip and its curl share ONE measured cut."""
from puncture import *

def outline(n=8192):
    # The parchment is not perforated symmetrically. Radial samples are in world metres.
    r=np.array([.94,1.01,1.13,1.06,.98,.94,.86,.83,.77,.81,.85,.84,.88,.92,.95,1.13,
        1.14,1.33,1.19,1.11,1.1,1.05,.98,1.03,.88,.83,.72,.78,.89,.99,.91,.95,
        .92,.99,.92,.91,.87,.98,.89,.91,.83,.87,.74,.91,.95,.93,.96,1.08])
    t=np.arange(n)/n
    rng=np.random.default_rng(298531)
    def rough():
        v=t*0.
        for j,w in [(39,.054),(99,.026),(257,.016),(540,.009),(1023,.005),(2046,.002)]:
            k=rng.normal(size=j)
            v+=np.interp(t,np.arange(j)/j,k,period=1.)*w
        return v
    a=np.interp(t,np.arange(len(r))/len(r),r,period=1.)
    b=rough()
    c=rough()
    tooth=np.power(rng.random(n),13.)
    lit=np.clip(rng.normal(.41,.19,n),.0,1.)
    return np.array([np.stack([a+.66*b,a+.52*b+.21*c,a,tooth],axis=1)],dtype='f4')

# Angle, half span, reach, hinge time, full turn, detached, tilt. Facing camera: Y down.
leaves=[
  (-2.74,.72,.75,10789,10864,10948,-.32),(-1.97,.34,.47,10798,10841,10918,.29),
  (2.35,.43,.35,10808,10878,10962,.37),(1.28,.35,.24,10837,10888,10930,-.18),
  (-.51,.39,.136,10858,10933,10964,-.21),(.49,.34,.10,10899,10949,10978,.33),
  (-2.88,.37,.18,10888,10934,10961,.34),(-1.24,.30,.115,10904,10947,10978,-.42),
  (2.12,.29,.23,10909,10955,10975,-.21)]
def mesh(c,program):
    a,b=241,78
    u,v=np.mgrid[-1.:1.:complex(a),0.:1.:complex(b)]
    buf=c.buffer(np.dstack([u,v]).astype('f4').tobytes())
    g=(np.arange(a-1)[:,None]*b+np.arange(b-1)[None,:]).reshape(-1,1)
    ib=c.buffer((g+np.array([0,b,b+1,0,b+1,1])).astype('u4').tobytes())
    return c.vertex_array(program,[(buf,'2f','st')],ib)
def setup(s):
    data=outline()
    wrap=s.c.texture((data.shape[1],1),4,data.tobytes(),dtype='f4')
    wrap.filter=(gl.LINEAR,gl.LINEAR)
    wrap.repeat_x=True
    s.tex['Rip']=wrap
    s.curl=s.c.program(vertex_shader=src('roll.vert'),fragment_shader=s.shore+src('roll.frag'))
    s.mesh=mesh(s.c,s.curl)
def draw(s,data):
    t=data['f']
    s.c.enable(gl.DEPTH_TEST)
    s.bind(s.curl);s.keys(s.curl,data)
    for i,(a,w,h,start,full,free,twist) in enumerate(leaves):
        if t>=free+14:continue
        open0=smooth(start,full,t)
        depart=max(.0,(t-full)/(free-full))
        # Accumulated forward pressure peels sheets in the gaps between rising notes.
        tilt=.21+.16*cos(1.3*i)+1.98*open0+.52*depart
        if i==0:tilt=.175+2.49*open0+.28*depart
        lift=.62*depart**2+.72*depart**4
        s.keys(s.curl,dict(hinge=(a,w,h,twist),load0=(tilt,lift,float(i))))
        s.mesh.render()
    s.c.disable(gl.DEPTH_TEST)
