"""One stationary editorial axis. Printed film, moving water and hair are separate exposures."""
from site07 import *
import turn
import force

def replace1(s,k,v):
    assert s.count(k)==1,k
    return s.replace(k,v)

class Breath(turn.Reflection):
    def __init__(self,w):
        super().__init__(w)
        self.sweep.release()
        self.plumes.release()
        self.plumes=self.c.program(vertex_shader=source("capillary.vert"),fragment_shader=source("capillary.frag"))
        self.sweep=self.c.vertex_array(self.plumes,[])
        self.sculpt.release()
        self.person.release()
        portrait=replace1(turn.read("profile.frag"),"fade*=smoothstep(-265.,-24.,y);",
                          "fade*=smoothstep(mix(-265.,-46.,r(8225.,8236.)),-12.,y);")
        portrait=replace1(portrait,"pixel=vec4(","fade*=1.-r(8227.,8245.)*(1.-smoothstep(0.,102.,y))*.9; pixel=vec4(")
        self.person=self.c.program(vertex_shader=turn.read("profile.vert"),fragment_shader=portrait)
        self.sculpt=turn.face_mesh(self.c,self.person)
        self.person['portrait']=0
        x=self.src
        x=replace1(x,'float fall=mix(lake,1.,extend)*(1.-s(8261.,8276.));','float fall=mix(lake,1.,extend);')
        x=replace1(x,'uv+.26*bend','uv+.26*bend*(1.-s(8233.,8245.))')
        a=x.index("    if(frame>8241.)plane=")
        b=x.index("    vec2 q=R(angle)*plane",a)
        # Integral of the hinge easing to constant angular speed. The actual
        # atlas' four corners are sampled; no interpolated plate or padding.
        x=x[:a]+"""    float dt=max(0.,frame-8143.);
    float inside=min(1.,dt/14.);
    float angle=-.395*(1.-s(8067.,8141.))+.00149*(dt*inside*(1.-.5*inside)+.5*max(0.,dt-14.));
"""+x[b:]
        a=x.index("    // The slit")
        b=x.index("void main()",a)
        x=x[:a]+source("glint.glsl")+'\n'+x[b:]
        x=replace1(x,"vec3 breathe(",source('corona.glsl')+"\nvec3 breathe(")
        self.src=x

class Spark(force.Chase):
    def sources(self):
        v,g,a,h=super().sources()
        i=h.index('        float k=exp(-length(q')
        j=h.index('    // The field',i)
        h=h[:i]+"""        vec2 p=q+vec2(.071,-.032);
        p.y-=.203*q.x;
        float tail=1.-smoothstep(8283.8,8289.,f);
        c+=corona(p,f,.5)*tail;
    }
"""+h[j:]
        h=replace1(h,'void main(){',source('corona.glsl')+'\nvoid main(){')
        return v,g,a,h

class First:
    def __init__(self,w):
        self.w=w
        self.mode=None
    def render(self,f):
        cls=Breath if f<8283 else Spark
        if cls!=self.mode:
            if self.mode:self.c.release()
            self.cam=cls(self.w)
            self.c=self.cam.c
            self.mode=cls
        return self.cam.render(f)

if __name__=='__main__':sample(First)
