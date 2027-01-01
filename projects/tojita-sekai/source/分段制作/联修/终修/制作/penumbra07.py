"""Only the leading pair. Read scene eye-space Z before transparent emissions."""
from wake07 import *
import moderngl as gl

class ClearEdge:
    def __init__(self,scene):
        self.scene=scene
        self.n=scene.body.count
        self.vao=scene.body.vao
        self.src=scene.c.framebuffer([scene.flow])
        self.z=scene.c.texture(scene.flow.size,4,dtype='f2')
        self.dst=scene.c.framebuffer([self.z])
        scene.geo['surfaceZ']=16
    def render(self):
        s=self.scene
        n=self.vao.vertices-self.n
        self.vao.render(vertices=n)
        s.c.copy_framebuffer(self.dst,self.src)
        self.z.use(16)
        s.fb.use()
        s.fb.depth_mask=False
        s.c.enable(gl.BLEND)
        s.c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
        self.vao.render(vertices=self.n,first=n)
        s.c.disable(gl.BLEND)
        s.fb.depth_mask=True

class Arc(High):
    def __init__(self,w):
        super().__init__(w)
        self.body=ClearEdge(self)
    def sources(self):
        v,g,a,h=super().sources()
        g=swap(g,'float translucence=1.;','uniform sampler2D surfaceZ; float translucence=1.;')
        g=swap(g,'float whitecore=exp(-x*x*(19.+15.*tail));','''
        float frontZ=texelFetch(surfaceZ,ivec2(gl_FragCoord.xy),0).b;
        float space=frontZ-depth;
        float contact=smoothstep(.03,clamp(5.2+.035*depth,5.5,22.),space);
        x/=mix(.48,1.,contact);
        float whitecore=exp(-x*x*(19.+15.*tail))*smoothstep(.05,.94,contact);''')
        g=swap(g,'translucence*=.97-.15*tail;', '''
        translucence*=(.97-.15*tail)*contact;
        if(translucence<.002)discard;''')
        g=swap(g,'c+=lit*falloff*','c+=milk*pow(fringe,.63)*lamp*exp(-rangeL*.091)*.43+lit*falloff*')
        return v,g,a,h

if __name__=='__main__':
    stage=Arc(1920)
    frames=[8543,8545,8547,8550,8552,8554,8631,8635,8639,8641,8644,8645]
    if 'film' in sys.argv:
        encode('Windlight07B',8283,8864,(stage.render(f) for f in range(8283,8864)),keys=(8490,8565,8845))
        check('Windlight07B',8283,8864,frames)
    else:tile([(f,stage.render(f)) for f in frames],'edgeLight',428,3)
    stage.c.release()
