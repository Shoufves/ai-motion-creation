"""Chase a single petal, over the lip of the false sky and look back."""
from turnback import *
travel=spline([
(9537,0,0,0,0.,0.,0.,.91),(9545,0,0,0,0.,0.,0.,.91),
(9548,-.14,.13,1.46,-.018,-.022,.008,.84),
(9554,-1.3,-.61,12.,-.107,-.062,.078,.72),
(9566,2.41,-3.,28.,-.215,.053,.142,.78),
(9583,7.64,.16,53.,.021,-.026,-.084,.82),
(9599,3.18,-5.,78.,.14,-.26,-.205,.87),
(9611,-1.,-12.,98.,-.086,-.014,-.15,.83),
(9623,6.,-23.,120.,-.022,.39,.121,.82),
(9636,21.,-38.,137.,.262,.94,.311,.77),
(9655,33.,-67.,165.,.39,1.4,.203,.81),
(9669,38.,-97.,196.,.251,1.71,-.014,.77),
(9689,34.,-137.,229.,.104,1.854,-.115,.82)])
wing=spline([
(9537,319,771,166,149,2.165,1.5),
(9545,319,771,166,149,2.165,1.5),
(9547,345,744,172,137,2.21,1.74),
(9550,629,606,158,104,2.70,2.4),
(9556,896,395,116,56,3.39,5.9),
(9562,994,346,89,79,4.46,8.2),
(9575,1096,521,132,58,6.32,5.75),
(9584,971,619,170,126,6.99,4.),
(9593,749,550,115,76,7.49,6.9),
(9602,705,396,89,45,8.9,8.9),
(9614,934,332,135,108,10.3,5.1),
(9621,1123,414,149,62,10.89,4.3),
(9638,1271,545,118,73,13.11,6.5),
(9651,1108,615,108,94,14.82,6.9),
(9659,874,605,134,56,15.5,5.3),
(9672,653,471,194,118,16.1,3.87),
(9687,743,644,149,81,17.80,4.8),
(9689,735,659,147,88,17.85,4.9)])
def pose(f):
    x,y,z,az,el,r,l=travel(f)
    a,b,c,d=cos(az),sin(az),cos(el),sin(el)
    axes=np.array([(a,b*d,b*c),(0.,c,-d),(-b,a*d,a*c)])
    basis=np.array([(cos(r),-sin(r),0),(sin(r),cos(r),0),(0,0,1)])@axes
    return np.array([x,y,z]),basis,l
def over(o):
    # Fold on the far side of the water: shoreline and skirts are in the XZ plane.
    globe=Mesh()
    ring(globe)
    world=np.concatenate(globe.blocks[:3])
    x,y,z=world[:,:3].T.copy()
    world[:,:3]=np.stack((x*3.65,35.+3.65*z,175.+3.65*y),1)
    o.blocks.append(world)
    u,v=grid(121,63)
    q=(u-.5)*1536.
    w=(v-.5)*864.
    o.grid((q,48.+.00036*(q*q+w*w),175.+w),(u,v),11,0)
    for j,(x0,y0,z0,r,theta) in enumerate([(62.,-13.,167.,83.,.44),(-69.,-11.,182.,132.,-.31),(6.,-19.,238.,134.,-.53),(-8.,-47.,112.,117.,.4)]):
        a=(u-.5)*r
        b=(v-.5)*r*.57
        o.grid((x0+a*cos(theta)-b*sin(theta),y0-.0012*a*a+.07*b,z0+a*sin(theta)+b*cos(theta)),(u,v),8,j+30)
    u,v=grid(221,24)
    for i,(f,angle,r,h,length,skew,bend,ref) in enumerate([
        (9553,-32,1.38,4.,21.,-.14,1.,3),
        (9559,147,3.2,7.,26.,.63,-2.,2),
        (9568,19,2.08,6.,24.,.32,4.,0),
        (9577,205,2.78,8.5,26.,-.15,-2.4,3),
        (9585,-39,2.09,6.2,33.,-.47,4.5,1),
        (9589,-34,3.74,6.6,34.,-.45,3.5,2),
        (9598,119,4.1,7.2,35.,-.22,-3.8,3),
        (9609,161,2.62,8.7,38.,.27,7.1,0),
        (9618,11,2.8,11.,36.,-.11,4.,2),
        (9626,-56,3.8,12.,36.,-.72,-5.4,1),
        (9636,-13,6.5,10.2,34.,-.68,3.2,3),
        (9646,218,6.45,8.,36.,.37,8.,3),
        (9652,-38,3.2,6.9,38.,-.53,9.,0),
        (9669,41,4.91,7.5,34.,-.71,10.4,2),
        (9681,146,3.2,8.4,32.,.2,4.1,3)]):
        ctr,rot,l=pose(f)
        A,B=cos(angle*D),sin(angle*D)
        # During the look back the effective airspeed is in the picture plane.
        if f>9626:rot=pose(9615)[1]
        x=8.*length*(u-.5)
        y=r+(x/length)**2*bend/np.sqrt(1.+.15*(x/length)**2)+(.08+.11*cos(i))*np.sin(x*.43)
        z=x*skew+.003*x*x
        def place(p,q):
            ax=A*x-B*(y+p)
            ay=B*x+A*(y+p)
            return tuple(ctr[j]+rot[0,j]*ax+rot[1,j]*ay+rot[2,j]*(z+q) for j in range(3))
        if ref==3:
            for j,L in enumerate([-.34,.71]):
                local=(u-.5)*(2.12+.55*j)
                cloudx=L+local+(-.79 if i==10 else 0.)
                cloudheight=v-.23+j*.36
                rx=h*cloudx*(1.08 if i in (6,3,11) else 2.15)
                ry=r+h*(cloudheight+.32*cloudx*cloudx)
                ax=A*rx-B*ry
                ay=B*rx+A*ry
                az=h*(.28*cloudx-.26*np.sin(3*v)+.35*j)
                loc=tuple(ctr[k]+rot[0,k]*ax+rot[1,k]*ay+rot[2,k]*az for k in range(3))
                o.grid(loc,(u if j==0 else 1.-u,v),8,i+j*.25)
            continue
        w=h*(.18 if ref==2 else .32)
        if ref==1:
            o.grid(place(-v*h*.40,.06*h*v*v),(u,v),9,i)
        if ref==0:
            o.grid(place((.269-v)*h*.55,.05*h*(v-.269)),(u,v),5,i)
        o.grid(place(v*w,-v*w*.33),(u,v),6,i)
        o.grid(place(0.,-v*h*(.15 if ref==2 else .29)),(u,v),7,i)
        o.grid(place(v*w,-h*(.15 if ref==2 else .29)-v*w*.05),(u,v),10,i)
    from airspeed import windbank
    windbank(o,pose)
    return o.finish()
class Chase(Scene):
    def __init__(self,w):
        super().__init__(w)
        self.end=read('lance.frag').replace('// SOURCE',mix7()+'\n'+(seventh/'回光C/suede.glsl').read_text(encoding='utf8')).replace('// TITLES',read('scale.glsl'))
        self.end=self.end.replace('// GLASS',read('look.glsl')+'\n'+read('open.glsl')+'\n'+read('parabola.glsl')+'\n'+read('suspend.glsl'))
        self.upload('billow',clean('Billow'))
        self.upload('snow',rgb(art/'Taiga.png'))
        from eyelid import atlas
        self.upload('eyelash',atlas())
        self.upload('botany',rgba(base/'03/Recast/Art/bloom.png'))
        self.end+='\n'+read('cusp.glsl')
        self.col=self.c.texture((self.w,self.h),4,dtype='f2')
        self.tex['objects']=self.col
        self.col.repeat_x=self.col.repeat_y=False
        self.depth=self.c.framebuffer([self.col],self.cull)
        self.skyway=self.c.program(vertex_shader=read('rush.vert'),fragment_shader=read('rush.frag'))
        from fracture import shell
        self.shatter=self.c.program(vertex_shader=read('splinter.vert'),fragment_shader=read('splinter.frag'))
        self.crown=self.c.vertex_array(self.shatter,[(self.c.buffer(shell()),'3f 2f 4f 3f','position','uv','phase','basis')])
        from vanes import woodblock
        self.press=self.c.program(vertex_shader=read('furl.vert'),fragment_shader=read('furl.frag'))
        self.fan=self.c.vertex_array(self.press,[(self.c.buffer(woodblock()),'3f 2f 4f 4f','source','st','leaf','travel')])
        m=Mesh()
        self.va2=self.c.vertex_array(self.skyway,[(self.c.buffer(over(m)),'3f 2f 2f','position','sheet','tag')])
    def render(self,f):
        if 9830<=f<=9833:
            return self.shutter(f,19,.154)
        if 9547<=f<9688 or 9830<=f<=10024 and f!=9899 or (9689<=f<=9827 and f not in (9758,9759,9808)):
            total=np.zeros((self.h,self.w,3),np.uint16)
            for t in (-.14,-.07,0.,.07,.14):
                dt=t
                if 9830<=f<9899:
                    offset=min(abs(f-a) for a in (9831,9845,9857,9868,9880,9892))
                    dt*=.87 if offset<2 else .35
                total+=self.shot(f+dt)
            return ((total+2)//5).astype(np.uint8)
        return self.shot(f)
    def shutter(self,f,samples,span):
        total=np.zeros((self.h,self.w,3),np.uint16)
        for dt in np.linspace(-span*.5,span*.5,samples):
            total+=self.shot(float(f+dt))
        return ((total+samples//2)//samples).astype(np.uint8)
    def shot(self,f,opts=0):
        lead,axis,lens=pose(min(f,9689))
        if 9828.99<=f<10025.:
            self.depth.use()
            self.depth.clear(0,0,0,0,depth=1)
            self.c.enable(gl.DEPTH_TEST)
            s=self.shatter if f<9899. else self.press
            for i,(name,t) in enumerate(self.tex.items()):
                if name in s:
                    t.use(i)
                    s[name]=i
            s['f']=float(f)
            (self.crown if f<9899. else self.fan).render()
            self.c.disable(gl.DEPTH_TEST)
        elif f<9688:
            self.depth.use()
            self.depth.clear(0,0,0,0,depth=1)
            self.c.enable(gl.DEPTH_TEST)
            s=self.skyway
            for i,(name,t) in enumerate(self.tex.items()):
                if t!=self.col and name in s:
                    t.use(i)
                    s[name]=i
            s['eye']=tuple(lead)
            s['f']=float(f)
            s['lens']=lens
            s['axes'].write(axis.T.astype('f').tobytes())
            self.va2.render()
            self.c.disable(gl.DEPTH_TEST)
        self.target.use()
        x,y,rx,ry,a,z=wing(min(9689,f))
        self.run('grade',self.end,opts=opts,f=float(f),view=tuple(travel(min(f,9689))[3:]),wingPos=(x,y,rx,ry),spinDepth=(a,z))
        return self.read()
if __name__=='__main__':drive(Chase)
