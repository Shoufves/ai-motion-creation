"""Two scales of buoyancy on the A track. The art has its own clock relative to the rig."""
from freefall import *
from lift import knock

class Float(Fall):
    def __init__(self,w):
        super().__init__(w)
        for k in ('Abutment','Headland','Counter','Whitecaps'):
            self.upload(k,np.asarray(Image.open(art/(k+'.png'))))
        self.upload('Vane',knock(art/'Vane.png'))
        vert=read('pages.vert').replace('    vec3 world=',read('inertia.vert')+'\n    vec3 world=')
        frag=read('pages.frag').replace('float lineAt(',read('inertia.glsl')+'\nfloat lineAt(')
        frag=frag.replace('    pixel=outInk*ss','    if(mode>=13)outInk=inert();\n    pixel=outInk*ss')
        self.p=self.c.program(vertex_shader=vert,fragment_shader=self.common+frag)
        a,b=grid(self.c)
        self.vao=self.c.vertex_array(self.p,[(a,'2f','xy')],b)
    def frontispiece(self,mesh,t,f):
        self.frame_now=f
        if t>=10.:return
        # registration: image-plane width is proportional to original object distance at F10109 only.
        for mode,side,z in [(13,0,3.84),(14,0,1.32),(14,1,1.08),(15,0,2.49),(15,1,1.84),
                            (16,0,.90),(16,1,.66),(17,0,2.76),(18,0,.645),(18,1,.401)]:
            mesh(mode,-z,0.,0.,3.555555556*z/.91,id=side)
        mesh(3,-1.76,0.,0.,1.77777778*1.76/.91)
    def reliefs(self,mesh,t):
        f=self.frame_now
        def loose(k,z,x,y,width,angle,aspect,depth,turn,id=0):
            # A slipstream carries the print with us for a moment, then leaves it hanging.
            start=10110+np.interp(z,[0,1.56,2.54,3.8,5.7,6.41,8.9,10.55,14.,15.9,18.84,20.46],
                                  [0,16,22,31,43,51,72,83,102,119,135,140])
            age=(f-start)*.062
            hinge=sin(k*3.14+z)
            k0=.12 if k in (5,11,21) else .053
            carry=(.35 if k in (19,20,23) else .18)*smooth(.12,2.4,t-z)
            slip=(.41 if k in (19,20,23) else .175)*smooth(-.23,1.51,age)
            x+=k0*sin(age+z*.85)
            y+=k0*.83*cos(.86*age+z*.61)
            angle+=hinge*(.16 if k==11 else .078)*age
            mesh(k,z+carry+slip,x,y,width,angle,aspect,depth,turn,id)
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
if __name__=='__main__':run(Float)
