"""09 / the paper moon is the cross section of a second sky. B2: absolute frames."""
from nacre import *

# Orbit: seconds never accumulate. Keys are relative to F10531.
rail=spline([[0,.49,-.15,-.19,.24],[13,.77,-.19,-.13,.06],[28,.97,-.19,-.03,-.17],
 [45,1.34,-.11,.09,-.48],[64,1.4,.09,-.09,-.21],[84,1.64,.32,-.225,.491],
 [105,1.95,.34,-.087,.91],[130,2.07,-.037,.23,1.18],[144,2.08,-.19,.24,1.04],
 [161,2.22,-.36,-.038,.599],[191,2.44,-.12,-.258,-.251],
 [212,2.72,.237,-.28,-.54],[242,3.25,.328,.086,.19],[258,3.46,.17,.206,.61],
 [264,3.31,.09,.26,.7],[282,1.83,.026,.315,.51],[315,.68,-.011,.26,.08],[349,.31,-.06,.02,0.]])
# Horizon, altitude and the location of the sun move independently of the local cloud-print layers.
air=spline([[0,-2.67,.118,.18,.11],[12,-2.65,.029,.15,.088],[36,-3.13,.14,.18,.056],
 [54,-3.49,.28,.264,.019],[77,-4.12,.14,.29,.011],[98,-4.68,.028,.26,.065],
 [126,-5.08,-.116,.25,.28],[149,-5.24,-.214,.16,.39],[178,-5.81,.126,.34,.18],
 [191,-6.33,.292,.5,.135],[212,-6.77,.071,.71,.19],[234,-6.46,-.125,.83,.24],
 [254,-6.123,-.31,.927,.27],[264,-5.96,-.37,.948,.29],[282,-5.86,-.314,.963,.306],
 [318,-6.16,-.307,.966,.34],[350,-6.28,-.264,.974,.32]])
def build():
    t=np.arange(-12.,354.,.125)
    v=rail(t.clip(0,349))
    s,a,p,r=v.T
    unit=np.stack([np.cos(p)*np.sin(a),np.sin(p),np.cos(p)*np.cos(a)],-1)
    vel=unit*s[:,None]
    loc=np.cumsum(vel,axis=0)*.125
    loc-=loc[np.searchsorted(t,0)].copy()
    return CubicSpline(t,loc)
whereB=build()
def camera(t):
    pos=whereB(t)
    line=rail(np.clip(t+2.67,0.,349.))
    basis=basis3(*line[1:])
    return pos,basis

# Each shell has a real width and depth, a swept edge, back face, and twist.
# t, material, register, local x y, width, angle, h/w, camber, twist, rake, depth, rise.
web=[
 (12,3,0,4.8,-.27,19.,-.59,.39,-.23,.53,-.16,.26,.24),
 (16,11,0,1.81,-2.46,27.,.19,.4,.33,.33,.41,.36,-.16),
 (18,2,0,-4.51,-.65,22.,.27,.392,-.27,-.6,-.54,.19,.47),
 (27,5,0,6.79,-3.34,14.,-.18,.49,.43,.36,.24,.42,.28),
 (37,8,0,-7.42,4.64,32.,.21,.493,.34,.62,-.5,.04,-.4),
 (41,12,1,5.85,-4.8,27.,.31,.36,.026,1.6,-.7,-.11,.72),
 (51,4,0,9.1,5.12,49.,-.195,.428,-.87,.76,.278,-.43,-.56),
 (56,2,1,5.6,4.02,53.,-.159,.34,.45,1.2,-.83,.54,.33),
 (69,10,3,-5.3,-7.48,40.,-.17,.61,.42,-.75,-.53,.39,.6),
 (74,3,0,-10.,-2.35,51.,-.8,.38,-.52,-1.13,.78,-.38,.7),
 (80,7,0,-8.76,8.6,42.,-.97,.53,.38,1.27,-.43,.57,.06),
 (87,12,0,9.49,1.52,62.,-1.32,.426,.47,-1.33,.62,.27,.17),
 (95,4,4,-12.7,-17.,66.,1.46,.55,.071,-1.1,.37,.15,.5),
 (104,8,1,-8.91,-7.8,52.,1.86,.46,-.77,.86,.7,-.37,.17),
 (109,3,1,8.9,3.75,51.,1.21,.45,.32,.58,-.36,.17,.2),
 (121,6,1,9.42,-4.7,35.,1.8,.55,.41,-2.,-.34,.6,.17),
 (129,2,0,-8.75,2.86,65.,-1.32,.38,.33,-.63,.75,.72,.86),
 (141,10,1,11.4,-5.8,44.,.88,.504,-.31,.87,.35,-.08,.81),
 (148,11,1,-11.9,-3.86,68.,1.72,.371,-.21,.19,.78,.18,.53),
 (157,4,1,-3.66,11.5,91.,.66,.419,-.39,.92,.21,-.48,.19),
 (165,8,1,6.34,-6.62,68.,-.21,.78,.32,1.1,-.73,.23,.12),
 (169,6,0,-14.28,1.91,45.,-.81,.53,.3,-1.72,.41,.24,-.7),
 (181,10,0,-4.7,13.65,84.,-.16,.371,.4,-.41,.34,.76,.13),
 (191,2,0,6.7,13.6,94.,.32,.358,.68,.56,.47,-.1,.71),
 (210,5,1,-18.16,9.84,68.,.19,.46,.47,.52,-.2,.28,-.77),
 (219,11,0,19.8,-14.55,102.,.36,.493,.61,-.76,.48,-.37,.31),
 (227,3,1,13.,14.5,89.,-.04,.424,-.68,1.29,-.67,.02,.32),
 (239,12,0,-11.,-23.23,98.,.13,.5,-.47,-.26,.62,.28,.23),
 (250,2,1,-11.,-9.55,147.,.22,.48,-.61,-1.26,-.5,.16,.47),
 (257,4,0,42.,21.4,161.,-.32,.534,-.82,-.41,-.39,.27,.19),
]
def rig(row):
    t,kind,n,x,y,w,angle,h,curve,tw,rake,depth,rise=row
    o,b=camera(t)
    host=o+x*b[0]+y*b[1]
    ux,uy=spin(angle)@b[:2]
    return (t,host,w,dict(mode=kind,n=n,origin=vec(host),u=vec(ux*w),v=vec(uy*w*h),
                           curve=float(curve),twist=(float(tw),float(w*rake),float(w*depth),float(rise))))

class Transit(Nacre):
    def __init__(self,w):
        super().__init__(w)
        self.ink=self.ink.replace('hit=max(hit,max(glyph(p-vec2(0.,.0018),glyphId,r,width),glyph(p+vec2(0.,.0016),glyphId,r,width)))',
               'hit=max(hit,max(glyph(p-vec2(0.,.0026),glyphId,r,width),glyph(p+vec2(0.,.0024),glyphId,r,width)))')
        self.ink=self.ink.replace('p+.00375*rot','p+(i==3?.00665:.00375)*rot').replace('ink+=key*contour;', 'ink+=key*contour*(i==3?1.42:1.);')
        self.prepared=False
    def setup(self):
        if self.prepared:return

        self.background(10530.,True)
        self.upload('Lead',np.frombuffer(self.surface.read(components=4),np.uint8).reshape(self.h,self.w,4))
        self.upload('Corona',knock(art/'Corona.png'))
        self.tex['Flame']=self.tex['Gentian']
        self.atm=self.common+read('intaglio.glsl')+read('orbital.frag')
        self.views=self.common+read('intaglio.glsl')+read('transit.frag')
        self.vessel=self.c.program(vertex_shader=read('tangent.vert'),fragment_shader=self.common+read('intaglio.glsl')+read('tangent.frag'))
        a,b=grid(self.c)
        self.face=self.c.vertex_array(self.vessel,[(a,'2f','xy')],b)
        self.elements=[rig(q) for q in web]
        self.prepared=True
    def near(self,t,pos,b,axes):
        self.c.enable(gl.BLEND)
        self.c.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
        p=self.vessel
        n=0
        for key,value in self.tex.items():
            if key in p:value.use(n);p[key].value=n;n+=1
        for k,v in axes.items():
            if k in p:p[k].value=v
        for when,center,w,payload in reversed(self.elements):
            dz=float(np.dot(center-pos,b[2]))
            if dz>w*1.78 or dz< -w*.61 or t<when-72 or t>when+38:continue
            for k,v in payload.items():p[k].value=v
            p['era'].value=dz/(1.32*w)
            self.face.render()
        self.c.disable(gl.BLEND)
    def place(self,f):
        t=f-10531.
        pos,b=camera(t)
        axes=dict(pos=vec(pos),viewX=vec(b[0]),viewY=vec(b[1]),viewZ=vec(b[2]))
        self.surface.use()
        sun=(.07+.43*smooth(55,180,t),.17-.56*smooth(92.,164.,t),.2+.8*smooth(91,161,t))
        self.run('revolve',self.atm,**axes,axis=vec(air(t)),age=t,f=float(f),pin=sun,W=float(self.w))
        self.near(t,pos,b,axes)
        return np.frombuffer(self.surface.read(components=4,alignment=1),np.uint8).reshape(self.h,self.w,4)
    def exposeB(self,f):
        self.texture.build_mipmaps(max_level=6)
        self.target.use()
        self.run('transit',self.views,f=float(f),W=float(self.w))
        return self.read()
    def render(self,f):
        if f<10531:return super().render(f)
        self.setup()
        n=4 if self.w<900 else 10
        exposure=.28
        sm=np.zeros((self.h,self.w,4),np.float32)
        for dt in np.linspace(-exposure*.5,exposure*.5,n):
            sm+=self.place(f+dt)
        self.texture.write(np.rint(sm/n).astype('uint8').tobytes())
        return self.exposeB(f)

if __name__=='__main__':run(Transit)
