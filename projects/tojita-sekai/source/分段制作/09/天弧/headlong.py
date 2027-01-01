"""B2 motion print, starting exactly behind the last Mneme exposure."""
from mneme import *
import chasm as geom
from ballistic import aim,advance,impulse,goal
import inlay09 as register

class FallPass:
    def keys(self,program,kvs):
        for k,v in kvs.items():
            if k in program:program[k].value=v
    def bind(self,program):
        j=0
        for name,tex in self.tex.items():
            if name in program:
                tex.use(j);program[name].value=j;j+=1
    def plunge_init(self):
        if hasattr(self,'plates'):return
        t,eyes=self.rig2.frame(10530.)
        self.surface.use()
        self.run('liminal',self.turn,f=10530.,W=float(self.w),**eyes)
        self.upload('Prior',np.frombuffer(self.surface.read(components=4),np.uint8).reshape(self.h,self.w,4))
        for name in ('Terminus','Vitreum','Nocturne','Watershed','Enamel'):
            self.upload(name,rgb(art/(name+'.png')))
        self.upload('Aeolian',knock(art/'Aeolian.png'))
        shard=knock(art/'Soundingboard.png')
        shard[:,:36]=0
        shard[:,-36:]=0
        self.upload('Shard',shard)
        self.upload('Typhoon',knock(art/'Typhoon.png'))
        self.upload('Vault',rgb(art/'Vault.png'))
        self.airlight=self.c.texture((self.w,self.h),4)
        self.airlight.filter=(gl.LINEAR,gl.LINEAR)
        self.airlight.repeat_x=self.airlight.repeat_y=False
        self.tex['Yonder']=self.airlight
        self.distant=self.c.framebuffer([self.airlight])
        self.upload('Rosace',register.ornament())
        self.shore=read('field.glsl')+read('intaglio.glsl')
        self.interior=self.shore+read('meridian.frag')
        self.transfer=self.shore+read('root.frag')
        self.slit=self.shore+read('unseal.frag')
        self.clearprint=self.shore+'uniform sampler2D Yonder; void main(){pixel=texture(Yonder,uv);}'
        furnace=read('gravure.frag').replace('void main(){',read('strikes.glsl')+'\nvoid main(){')
        self.rift=self.c.program(vertex_shader=read('gravure.vert'),fragment_shader=self.shore+furnace)
        self.plates=geom.collection(self.c,self.rift)
        self.plates.extend(geom.capture(self.c,self.rift,k,g) for k,g in register.plates())
        self.db=self.c.depth_renderbuffer((self.w,self.h))
        self.basin=self.c.framebuffer([self.texture],self.db)
        self.restore_origin()
    def restore_origin(self):
        # Use the actual interleaved A2 meshes. Freeze their local shape, then only the camera moves.
        orbit=read('inertia.vert')+'\n'+read('peel.vert')
        vert=read('pages.vert').replace('    vec3 world=',orbit+'\n    vec3 world=')
        vert=vert.replace('    vec3 off=world-camera;',read('unfold.glsl')+'\n    vec3 off=world-camera;')
        vert=vert.replace('void main(){','uniform vec3 loc,bx,by,bz;\nvoid main(){')
        vert=vert.replace('    zEye=dot(off,gaze);','''    vec3 a2=vec3(dot(off,right),dot(off,down),dot(off,gaze));
    vec3 a=a2-loc*.482;
    zEye=dot(a,bz);''')
        vert=vert.replace('1.02375*dot(off,right),1.82*dot(off,down)','1.02375*dot(a,bx),1.82*dot(a,by)')
        layers=read('folio.glsl')+'\n'+read('fossil.glsl')+'\n'+read('peel.frag')+'\n'
        frag=read('pages.frag').replace('float lineAt(',layers+'float lineAt(')
        frag=frag.replace('    pixel=outInk*ss','    if(mode>=24)outInk=fossil();\n    pixel=laminate(tintplate(outInk))*ss')
        frag=frag.replace('texture(LastDe,uv)*ss(1.34,.66,s)','texture(LastDe,uv)*ss(10130.,10119.,f)')
        self.reversal=self.c.program(vertex_shader=vert,fragment_shader=self.shore+read('flight.glsl')+frag)
        a,b=grid(self.c)
        self.a2return=self.c.vertex_array(self.reversal,[(a,'2f','xy')],b)
    def crossing(self,m):
        self.second=True
        orig=self.p,self.vao
        self.p,self.vao=self.reversal,self.a2return
        self.keys(self.p,m)
        t,eye=self.rig2.frame(10530.)
        self.draw(10530.,t,eye)
        self.p,self.vao=orig
        self.second=False
    def plunge_sample(self,f):
        eye,b=aim(f)
        m=dict(loc=vec(eye),bx=vec(b[0]),by=vec(b[1]),bz=vec(b[2]),f=float(f),W=float(self.w))
        self.distant.use()
        data=dict(**m,load=impulse(f),last=vec(goal))
        self.run('endwall',self.interior,**data)
        self.basin.use()
        self.basin.clear(depth=1.)
        self.run('aerial',self.clearprint)
        self.c.enable(gl.DEPTH_TEST)
        self.bind(self.rift);self.keys(self.rift,data)
        for kind,shape,lo,hi in self.plates:
            if hi<=eye[2]-.05 or lo>eye[2]+94.+.18*eye[2]:continue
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
    def ride(self,f):
        self.plunge_init()
        hit=impulse(f)
        shutter=.153+.17*hit[0]
        n=4 if self.w<736 else 8 if self.w<1600 else 12
        if f<10540 or hit[0]>.6:n+=4
        if 10635<=f<=10683 or 10723<=f<=10727:
            n+=5
            if hit[1]>.13:n+=5
        return np.rint(np.mean([self.plunge_sample(f+d) for d in np.linspace(-shutter/2,shutter/2,n)],axis=0,dtype='f4')).astype('u1')

class Headlong(FallPass,Trace):
    def render(self,f):
        if f<10531:return super().render(f)
        return self.ride(f)
if __name__=='__main__':run(Headlong)
