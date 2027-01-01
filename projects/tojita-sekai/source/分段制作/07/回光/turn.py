"""Ming radicals go round the hinge, the initial stroke becomes a lock of hair."""
from local07 import *
import spring
sys.path.append(str(SRC.parent/'铭刻'))
import punch

def key_nacre():
    source=rgb(DECOR/'Nacre.png')
    assert source.shape==(1254,1254,3)
    light=(255.-source[:,:,0].astype('f'))
    carbon=np.clip(light*1.43,0,255).astype('uint8')
    # Restore a short jaw below the cheeks without scaling the rest of the face.
    for contour in [[(285,608),(336,603),(374,581),(414,570),(449,571),(482,571),(498,577),(539,594),(552,617),(553,660),(474,697),(369,688),(352,662),(346,636),(289,624)],
                    [(582,836),(679,836),(679,872),(582,872)]]:
        for flip in range(2):
            a=np.array(contour)
            if flip:a[:,0]=1254-a[:,0]
            cv.fillPoly(carbon,[a],0)
    y,x=np.mgrid[0:1254,0:1254].astype('f')
    d=np.maximum(0,1-abs(x-633.)/203.)
    y+=np.clip((y-862.)/96.,0,1)*(7.*d+28.*d**2.4)
    carbon=cv.remap(carbon,x,y,cv.INTER_CUBIC)
    a=cv.dilate(carbon,cv.getStructuringElement(cv.MORPH_ELLIPSE,(3,3)))
    density=cv.addWeighted(carbon,.81,a,.38,0.)
    scarf=np.zeros_like(a)
    cv.fillPoly(scarf,[np.int32([(0,0),(1253,0),(1253,1253),(984,1253),(939,1050),(997,602),(923,720),(860,866),(755,915),(500,915),(365,846),(268,659),(353,1253),(0,1253)])],255)
    return np.dstack((density,cv.GaussianBlur(density,(0,0),2.36),scarf))

def face_mesh(c,p):
    # Cartesian topology on the front of an ellipsoid; the crown continues over the back.
    x=np.linspace(-32,1278,178,dtype='f')
    y=np.linspace(-930,1254,246,dtype='f')
    a,b=np.meshgrid(x,y)
    q=np.stack((a,b),axis=-1)
    i=np.arange(a.size,dtype=np.int32).reshape(a.shape)[:-1,:-1,None]
    indices=i+np.int32([0,1,len(x),1,len(x)+1,len(x)])
    return c.vertex_array(p,[(c.buffer(q.tobytes()),'2f','vertex')],c.buffer(indices.tobytes()))

def script():
    code=read('../天镜/water.frag')
    plate=code.split('vec3 breathe')[0]
    plate=plate.replace('s(8263.,8275.)','s(8241.,8274.)').replace('frame>8263.','frame>8241.').replace('1.+8.*sq(dive)','1.+3.7*sq(dive)').replace('vec2(.1272,.0478)*dive','vec2(.044,.004)*dive')
    return spring.typesource()+plate+read('lacquer.frag')+'\nvoid main()'+code.split('void main()')[1].replace('if(frame>8135.)c=breathe(c,p);','if(frame>8135.)c=breathe(c,p); if(frame>=8073. && kind==0){vec4 typeInk=texture(typography,uv);c=c*(1.-typeInk.a)+typeInk.rgb;}')
def metal():
    data=read('../铭刻/mirror.frag')
    core=data.split('vec4 kana(')[0]
    core=core.replace('8083.,8090.,8094.,8105.', '8082.,8090.,8095.,8106.')
    flip=data.split('vec4 title(')[1].split('void main()')[0]
    return core+read('lintel.frag')+'\nvec4 title('+flip+read('hollow.frag')

class Reflection(spring.Opening):
    def __init__(self,w):
        Plate.__init__(self,w)
        c=self.c
        self.src=script()
        for k in ['sun','ocean']:self.upload(k,rgb(old/'Art'/(k+'.png')))
        self.upload('palm',next(decode(prev,7945,8005,8006))[1])
        self.upload('clouds',rgba(old/'Art/clouds.png'))
        self.upload('basin',rgb(art/'AtlasQuay.png'))
        self.upload('portrait',key_nacre())
        self.upload('types',spring.characters())
        self.hinge=metal()
        for k,img in zip(('leftPage','rightPage','roman'),punch.masters()):self.upload(k,img)
        self.plumes=c.program(vertex_shader=read('locks.vert'),fragment_shader=read('locks.frag'))
        self.sweep=c.vertex_array(self.plumes,[])
        self.silk=c.texture((w,self.h),4)
        self.tex['mane']=self.silk
        self.braid=c.framebuffer([self.silk])
        for k in ('typography','low'):
            t=c.texture((w,self.h),4)
            t.repeat_x=t.repeat_y=False
            self.tex[k]=t
        self.jacket=c.framebuffer([self.tex['typography']])
        self.face=c.framebuffer([self.tex['low']],c.depth_renderbuffer((w,self.h)))
        self.person=p=c.program(vertex_shader=read('profile.vert'),fragment_shader=read('profile.frag'))
        self.sculpt=face_mesh(c,p)
        p['portrait']=0
    def type(self,f):
        return self.read(4)
    def draw(self,f):
        c=self.c
        self.jacket.use();self.jacket.clear()
        if 8072<=f<8193:self.run('letters',self.hinge,F=float(f),full=(float(self.w),float(self.h)))
        self.face.use();self.face.clear()
        if 8170<=f<=8274:
            self.person['t']=float(f)
            self.tex['portrait'].use(0)
            c.enable(gl.DEPTH_TEST)
            self.sculpt.render()
            c.disable(gl.DEPTH_TEST)
        self.braid.use();self.braid.clear()
        if 8140<=f<=8279:
            self.plumes['t']=float(f)
            c.enable(gl.BLEND)
            c.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
            self.sweep.render(vertices=136*6,instances=62)
            c.disable(gl.BLEND)
        self.target.use()
    def shot(self,f,kind):
        self.run('nadir',self.src,frame=float(f),kind=kind)
        return self.read(4 if kind==2 else 3)
    def render(self,f,text=True):
        self.draw(f)
        if f<8064:return super().render(f,text)
        if f<8073:
            acc=sum(self.shot(f+df,1).astype('uint16') for df in np.linspace(-.218,.218,6))
            a=((acc+3)//6).astype('uint8')
            return layer(a,self.shot(f,2)) if text else a
        return self.shot(f,0 if text else 1)
if __name__=='__main__':test07(Reflection)
