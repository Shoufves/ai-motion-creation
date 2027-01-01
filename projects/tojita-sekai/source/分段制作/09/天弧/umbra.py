"""Second suspension. The previous lunar relief continues to drift over the inverted atmosphere."""
from assonance import *

track=CubicSpline([-6.,0.,1.1,3.4,5.3,7.2,9.2,11.65,14.8,17.72,21.,26.],
                 [[0,0],[0,0],[0,0],[-.84,-.67],[-1.9,-.62],[-2.02,.03],
                  [-1.36,.69],[.06,.91],[1.07,-.15],[.45,-.62],[-.83,-.26],[-2.,.71]])
cant=CubicSpline([0,1.1,3.31,5.24,7.78,9.71,12.6,15.78,18.73,20.67,22.8],
                    [0,4,19,2,-56,-97,-128,-163,-166,-154,-134],bc_type='clamped')
def where(t):
    return np.array([*(track(t) if t>0 else (0.,0.)),-t])
def travel2(t):
    point=where(t)
    z=unit(where(t-1.86)-point)
    r=unit(np.cross([0.,1.,0.],z))
    d=np.cross(z,r)
    a=np.deg2rad(cant(t)) if t>0 else .0
    return point,np.array([r*cos(a)-d*sin(a),r*sin(a)+d*cos(a),z])
def path2(t):
    point,v=travel2(t)
    return dict(camera=vec(point),right=vec(v[0]),down=vec(v[1]),gaze=vec(v[2]),s=float(t))
def distance2(f):
    t=f-281.
    return motion(t)*1.027
class Inversion(Mirror):
    def __init__(self,w):
        super().__init__(w)
        for k in ('Lunaria','Underside'):
            self.upload(k,knock(art/(k+'.png')))
        self.turn=self.common+read('fall.glsl')+read('airspace.frag').split('void main()')[0]+read('negative.frag').split('void main()')[0].replace('uniform sampler2D Gorge,Fjords;','uniform sampler2D Gorge;')+read('umbra.frag')
        self.ink=self.common+read('after.frag')
        v=read('pages.vert').replace('    vec3 world=',read('inertia.vert')+'\n    vec3 world=')
        frag=read('pages.frag').replace('float lineAt(',read('fossil.glsl')+'\nfloat lineAt(')
        frag=frag.replace('    pixel=outInk*ss','    if(mode>=24)outInk=fossil();\n    pixel=outInk*ss')
        self.axes=self.c.program(vertex_shader=v,fragment_shader=self.common+frag)
        a,b=grid(self.c)
        self.sheet2=self.c.vertex_array(self.axes,[(a,'2f','xy')],b)
        self.second=False
    def station(self,z):
        return travel2(z) if self.second else super().station(z)
    def frontispiece(self,mesh,t,f):
        if self.second:self.frame_now=f
        else:super().frontispiece(mesh,t,f)
    def reliefs(self,mesh,t):
        if not self.second:return super().reliefs(mesh,t)
        f=self.frame_now
        def rock(k,z,x,y,w,angle=0,asp=.5625,d=.0,p=.0,n=0):
            age=.066*(f-10390.-6.9*z)
            slip=smooth(-.11,2.1,t-z)*(.83 if k in (24,27) else .18)
            roll=.073*age if k==11 else .169*sin(age*.73+z)
            x+=.132*sin(age*.87+z*.4)
            y+=.149*cos(age*.52+.73*z)
            mesh(k,z+slip,x,y,w,angle+roll,asp,d,p,n)
        rock(26,1.28,-.58,-.82,4.14,.18,.37,.18,-.5)
        rock(24,2.09,.06,.055,3.28,-.17,.505,.14,-.43)
        rock(5,3.41,.84,.36,4.52,.52,.32,.32,.65,1)
        rock(28,4.21,-.99,.439,4.81,-1.09,.26,-.36,.29)
        rock(27,5.32,1.38,.12,4.61,.71,.33,.27,-.69)
        rock(25,6.676,.51,-1.23,5.42,-.064,.36,.23,.42)
        rock(26,7.58,-.22,.91,4.84,-.29,.37,-.46,.13,1)
        rock(5,8.62,1.,-.51,3.8,.71,.32,-.24,.81)
        rock(29,9.32,-1.18,-.21,4.43,-.86,.51,.26,.22)
        rock(28,10.38,1.38,.13,4.84,.98,.42,-.38,-.67,1)
        rock(30,11.52,.69,-.63,4.06,.43,.57,.25,-.37)
        rock(27,13.,-.71,.91,4.59,-.26,.44,-.46,.35,1)
        rock(24,14.72,-.53,-.94,4.55,2.83,.52,.22,-.67,1)
        rock(25,16.31,.36,1.06,6.64,.47,.36,-.26,-.58,1)
        rock(26,17.79,-.28,-.89,6.7,-.26,.38,.16,-.79,2)
        rock(28,19.07,1.1,.31,5.73,-1.13,.32,.67,.65)
        for i,(z,x,y,w) in enumerate([(1.44,-.48,.41,.14),(1.97,.39,.38,.21),(3.84,-.21,-.32,.21),
                (4.26,-.58,-.19,.25),(6.12,-.35,.4,.16),(7.07,.49,-.32,.31),(9.13,.24,-.23,.16),
                (10.34,-.43,.15,.21),(12.2,-.42,-.08,.19),(12.82,-.44,-.12,.13),(14.87,.28,.17,.26),
                (15.41,.48,.13,.16),(16.63,-.5,-.38,.12),(17.13,.53,.27,.32),(18.23,.72,-.31,.22)]):
            rock(11,z,x,y,w,1.2*i,1.,n=i)
    def shot2(self,f):
        self.surface.use()
        z=distance2(f)
        pos=path2(z)
        self.run('liminal',self.turn,f=float(f),W=float(self.w),**pos)
        old=self.p,self.vao
        self.p,self.vao=self.axes,self.sheet2
        self.second=True
        self.draw(f,z,pos)
        self.second=False
        self.p,self.vao=old
    def render(self,f):
        if f<10391:return super().render(f)
        speed=abs(distance2(f+.5)-distance2(f-.5))
        count=8 if speed>.085 else 4 if speed>.018 else 1
        if self.w<912:count=min(3,count)
        if count==1:self.shot2(f)
        else:
            acc=np.zeros((self.h,self.w,4),'f4')
            for x in np.linspace(-.119,.119,count):
                self.shot2(f+x)
                acc+=np.frombuffer(self.surface.read(components=4,alignment=1),np.uint8).reshape(acc.shape)
            self.texture.write(np.rint(acc/count).astype('uint8').tobytes())
        self.texture.build_mipmaps(max_level=6)
        self.target.use()
        self.run('ink2',self.ink,f=float(f),W=float(self.w))
        return self.read()
if __name__=='__main__':run(Inversion)
