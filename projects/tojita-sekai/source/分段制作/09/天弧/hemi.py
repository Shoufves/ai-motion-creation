"""The same gallery exposed from the front, the inside and finally in profile at the bell rim."""
from transit import *

def gallery(c,p,kind,nodes):
    # Each knot is a station along the main carriage. The architecture is fixed, not camera-parented.
    n,m=290,28
    nodes=np.array(nodes)
    key=CubicSpline(nodes[:,0],nodes[:,1:],bc_type='natural')
    t=np.linspace(nodes[0,0],nodes[-1,0],n+1)
    h=np.linspace(0,1,m+1)
    rows=[]
    for i,u in enumerate(t):
        x,y,theta,size,bend,lighting=key(u)
        o,b=camera(u)
        g=h-.5
        tilt=np.deg2rad(theta)
        a=np.stack([x+size*(np.cos(tilt)*bend*g*g+np.sin(tilt)*g),
                    y+size*(-np.sin(tilt)*bend*g*g+np.cos(tilt)*g)],axis=1)
        xyz=o+a@b[:2]
        rows.append(np.column_stack([np.full_like(h,i/n),h,xyz,np.full_like(h,lighting)]))
    g=(np.arange(n)[:,None]*(m+1)+np.arange(m)[None,:]).ravel()[:,None]
    vbo=c.buffer(np.array(rows,'f4').tobytes())
    ibo=c.buffer((g+np.array([0,m+1,m+2,0,m+2,1])).astype('u4').tobytes())
    vao=c.vertex_array(p,[(vbo,'2f 3f 1f','corner','world','tooth')],ibo)
    return vao,kind,nodes[0,0],nodes[-1,0]
tables=[
 (0,[[-7,6.,-1.9,11,13,.12,.38],[12,1.54,-1.5,19,8,.02,.87],[25,1.35,-1.7,28,9,.3,.55],
    [34,2.79,-2.23,44,11,.69,.21],[48,5.03,-2.57,28,17,.57,.76],[74,10,-11,12,25,.39,.37]]),
 (1,[[33,-3.,6.,-21,7,.28,.17],[48,-3.1,3.21,-7,8,.04,.81],[63,-1.31,1.44,13,6,.0,.54],
    [79,-2.65,2.41,20,9,-.3,.62],[97,-9.3,2.2,-5,23,.18,.41]]),
 (0,[[55,-17,-4,11,29,-.4,.09],[78,-5.6,-.2,19,14,-.36,.23],[101,-3.8,2.2,9,17,.18,.86],
    [117,-4.1,3.5,17,15,.12,.7],[133,-3.,.9,28,13,.01,.39],[149,-4.94,-3.3,35,16,.04,.87],[168,-19,-5.42,55,27,.32,.62]]),
 (3,[[83,25,2.9,-15,28,.12,.35],[105,6.06,4.38,-36,17,.08,.95],[120,3.03,.08,-19,17,.48,.7],
    [128,3.22,-1.35,29,14,.6,.32],[137,5.24,-5.44,69,14,.57,.29],[148,19.9,-18.14,81,25,.19,.83]]),
 
 (0,[[172,11.,6.,-14,27,.82,.84],[190,4.63,5.,-4,27,.39,.34],[208,4.7,5.2,2,25,.67,.21],
    [217,4.3,4.65,12,29,.38,.85],[232,6.9,-.43,19,37,.6,.4],[245,18.,-7.93,52,57,.2,.72]]),
]
class Dome(Transit):
    def setup(self):
        if self.prepared:return
        super().setup()
        self.upload('Soffit',knock(art/'Soffit.png'))
        self.upload('Pendulum',knock(art/'Angelus.png'))
        self.lantern=self.c.program(vertex_shader=read('vault.vert'),fragment_shader=self.common+read('intaglio.glsl')+read('vault.frag'))
        self.bays=[gallery(self.c,self.lantern,k,table) for k,table in tables]
        self.elements=[rig(row) for row in web if row[0] not in [37,74,104,129,148,157,210,219,227,239]]
        self.elements.extend([rig(r) for r in [
            (100,5,0,-7.82,-12.2,49.,1.59,.51,-.11,.67,.29,-.21,.13),
            (134,11,1,17.,6.,82.,-.49,.49,-.8,1.33,-.37,.25,.04),
            (154,7,1,-13.3,16.5,60.,.21,.59,-.5,.69,.1,.07,.2),
            (208,6,1,-16.25,5.58,46.,-.55,.55,.38,-.84,.13,.2,.39),
            (218,8,0,-3.76,11.37,88.,-.43,.62,-.46,.92,.32,.54,.04),
            (241,10,1,16.58,-9.86,79.,.26,.37,.056,-.52,-.27,-.21,.5)]])
        self.elements.sort(key=lambda x:x[0])
    def near(self,t,pos,b,axes):
        super().near(t,pos,b,axes)
        self.c.enable(gl.BLEND)
        p=self.lantern
        for k,v in axes.items():p[k].value=v
        for i,name in enumerate(('Soffit','Choir','Corona','Pendulum')):
            self.tex[name].use(i)
            p[name].value=i
        for vao,kind,a,z in reversed(self.bays):
            if a-t>102 or t>z+12:continue
            p['kind'].value=kind
            p['period'].value=(t-a+9.)/(z-a)
            vao.render()
        self.c.disable(gl.BLEND)
if __name__=='__main__':run(Dome)
