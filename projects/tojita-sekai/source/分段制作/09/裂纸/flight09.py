from puncture import *
import papyrus
class Paper(Verse):
    def setup(self):
        if hasattr(self,'basin'):return
        t,eyes=self.rig2.frame(10530.)
        self.surface.use()
        self.run('liminal',self.turn,f=10530.,W=float(self.w),**eyes)
        self.upload('Prior',np.frombuffer(self.surface.read(components=4),np.uint8).reshape(self.h,self.w,4))
        for n in ('Vitreum','Nocturne','Watershed','Enamel','Pliocene'):
            if n not in self.tex:self.upload(n,rgb(art/(n+'.png')))
        for n in ('Vane','Typhoon'):
            if n not in self.tex:self.upload(n,knock(art/(n+'.png')))
        self.airlight=self.c.texture((self.w,self.h),4)
        self.airlight.filter=(gl.LINEAR,gl.LINEAR)
        self.airlight.repeat_x=self.airlight.repeat_y=False
        self.tex['Yonder']=self.airlight
        self.distant=self.c.framebuffer([self.airlight])
        self.shore=read('field.glsl')+read('intaglio.glsl')
        papyrus.setup(self)
        self.interior=self.shore+src('jet.glsl')+src('edge.frag')
        self.transfer=self.shore+read('root.frag')
        self.slit=self.shore+read('unseal.frag').replace('float edge=abs(line)-reach', '''float rough=ss(.02,.18,reach);
    float valley=lum(texture(Watershed,ping(.56+rot(.291)*q*.917)).rgb);
    line+=rough*(.28*(valley-.43)+.067*sin(16.*q.y+1.14)+.031*sin(41.*q.y+9.*valley)+.09*q.y*q.y);
    float edge=abs(line)-reach''').replace('first=mix(first,trim,crack);','''first=mix(first,mix(vec3(.997),ice,valley),rough*ss(.076,.007,edge)*.84);
    first=mix(first,trim,crack);''').replace('uniform sampler2D Prior;', 'uniform sampler2D Prior,Watershed;')
        self.clearprint=self.shore+'uniform sampler2D Yonder; void main(){pixel=texture(Yonder,uv);}'
        self.rift=self.c.program(vertex_shader=read('gravure.vert'),fragment_shader=self.shore+src('paper.frag'))
        self.plates=assemble(self.c,self.rift)
        self.db=self.c.depth_renderbuffer((self.w,self.h))
        self.basin=self.c.framebuffer([self.texture],self.db)
        self.restore_origin()
    def shoot(self,f):
        eye,b=camera(f)
        m=dict(loc=vec(eye),bx=vec(b[0]),by=vec(b[1]),bz=vec(b[2]),f=float(f),W=float(self.w))
        self.distant.use()
        data=dict(**m,load=surge(f),last=vec(destination))
        self.run('torn',self.interior,**data)
        self.basin.use()
        self.basin.clear(depth=1.)
        self.run('empty',self.clearprint)
        if f>=10532:papyrus.draw(self,data)
        page=step(f)+(eye[2]-stops[step(f)])/length[step(f)]
        if page<30.41:
            self.c.enable(gl.DEPTH_TEST)
            self.bind(self.rift);self.keys(self.rift,dict(**data,page=page))
            for n,(kind,shape,lo,hi) in enumerate(self.plates):
                if hi<=eye[2]-.04 or n//3+1>page+3.96:continue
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
    def sample(self,f):
        self.setup()
        if f<10795:
            gain=surge(f)[0]
            shutter=.086+.236*gain
            n=int(2+(5+8*gain)*self.w/1440.)
        else:
            shutter=.138 if f<10950 else .32
            n=2 if f<10950 else 4
        frames=[self.shoot(f+dt) for dt in np.linspace(-.5*shutter,.5*shutter,n)]
        return np.rint(np.mean(frames,axis=0,dtype='f4')).astype('u1')
    def render(self,f):
        if f<10531:return super().render(f)
        return self.caption(f,self.sample(f))
if __name__=='__main__':run(Paper)
