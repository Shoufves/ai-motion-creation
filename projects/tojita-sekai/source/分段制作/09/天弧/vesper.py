"""The same star that has passed between the two eyelids becomes the clapper."""
from belfry import *
from bays import glazing

# screen x/y of the base of the bell, projected height, axis tilt, yaw, opening angle, tongue deflection
hitch=spline([
 [10794,-.08609,-.15097,6.0606,0,0,0,0],
 [10795,-.0856,-.15052,6.031,0,0,0,0],
 [10798,-.059,-.087,4.07,.005,.02,.18,-.005],
 [10803,-.026,.102,2.514,-.024,.033,.27,.011],
 [10809,-.186,.163,1.665,-.127,.086,.13,.077],
 [10812,-.20,.18,1.60,-.183,.099,.01,.133],
 [10818,-.244,.236,1.103,-.285,.109,-.12,.193],
 [10827,-.322,.302,.819,-.364,.177,-.16,.207],
 [10834,-.269,.314,.846,-.273,.131,-.15,.185],
 [10845,.017,.376,1.04,.063,-.195,-.025,-.107],
 [10851,.295,.302,1.27,.33,-.223,.22,-.24],
 [10859,.408,.237,1.385,.443,-.27,.41,-.263],
 [10865,.401,.265,1.346,.396,-.238,.38,-.213],
 [10878,-.046,.341,1.073,-.028,.136,.24,.05],
 [10885,-.394,.314,1.19,-.36,.24,.12,.21],
 [10894,-.53,.244,1.263,-.48,.29,.036,.252],
 [10902,-.46,.267,1.315,-.37,.18,.021,.177],
 [10912,-.043,.404,1.75,.03,-.16,.06,-.105],
 [10921,.25,.447,2.18,.186,-.11,-.11,-.177],
 [10927,.148,.492,2.82,.106,-.08,-.172,-.131],
 [10932,.062,.592,3.52,.037,-.02,-.037,-.055],
 [10935,.026,.851,5.18,0,0,0,0],
 [10938,.053,1.564,9.91,0,0,0,0],
 [10941,.103,3.208,20.34,0,0,0,0],
 [10944,.187,5.735,36.42,0,0,0,0],
 [10947,.312,9.622,61.,0,0,0,0],
 [11099,.312,9.622,61.,0,0,0,0]])
class Vesper(Belfry):
    def setup(self):
        if self.prepared:return
        super().setup()
        self.upload('Hollows',glazing())
        self.overture=self.common+read('intaglio.glsl')+read('bell.frag')
        self.tongue=False
    def entrance(self):
        if self.tongue:return
        self.upload('Gem',Belfry.render(self,10794))
        self.tongue=True
    def chime(self,f):
        self.surface.use()
        v=hitch(f)
        self.run('church',self.overture,f=float(f),W=float(self.w),rest=vec(v[:4]),sweep=vec(v[4:]))
    def still(self,f):
        self.chime(f)
        return np.frombuffer(self.surface.read(components=4,alignment=1),np.uint8).reshape(self.h,self.w,4)
    def struck(self,f):
        self.setup()
        self.entrance()
        if self.w<=720:
            self.chime(f)
            return
        velocity=hitch.derivative()(float(f))
        n=9 if np.linalg.norm(velocity)>.062 else 5
        k=np.zeros((self.h,self.w,4),np.float32)
        for dt in np.linspace(-.127,.127,n):k+=self.still(f+dt)
        self.texture.write(np.rint(k/n).astype(np.uint8).tobytes())
    def render(self,f):
        if f<10795:return super().render(f)
        self.struck(f)
        return np.frombuffer(self.surface.read(components=3,alignment=1),np.uint8).reshape(self.h,self.w,3)

if __name__=='__main__':run(Vesper)
