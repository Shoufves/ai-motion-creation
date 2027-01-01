"""On re-gripping a hand camera. Geometry of the actual lid lives exclusively on the print pass."""
from hemi import *
from scipy.interpolate import CubicHermiteSpline

def trace():
    # Distances in thousandths of image height; body roll in degrees. Independent of the attack zoom.
    marks=np.array([[0,1.,1.,.15],[2.8,-9.,-6.,-.4],[5.,-19.,-1.3,-1.07],[7.7,-12.,6.,-.51],
      [11,3.,5.,.21],[16.8,12.,-6.,.45],[19.3,14.,4.,1.1],[22.,5.,10.,.3],[24.,-2.,2.,-.19],
      [29.,-12.,-12.,-1.3],[34.,-8.,-8.,-.47],[39.,8.,9.,.62],[41.3,16.,2.,1.03],
      [44.,8.,-5.,.75],[48.,4.,1.,.17],[53.,-9.,-3.,-.11],[55.6,-19.,-9.,-1.2],
      [58.8,-14.,1.,-.91],[61.7,4.,7.,.33],[65.,14.,-.81,.91],[70.,9.,-8.,.33],
      [73.,.6,2.,-.71],[75.,-9.,8.,-1.31],[78.,-12.,4.,-.16],[83.,7.,-9.,.69],
      [86.,14.,-3.,.91],[90.,12.,8.,.34],[93.,-3.,1.,-.31],[95.2,-11.,-12.,-.83],
      [98.,-18.,-5.,-.93],[103.,-2.,9.,.18],[106.,4.,3.,.85],[109.,12.,-7.,1.3],
      [112.,7.,-11.,.41],[115.,-4.,4.,-.57],[118.,-5.,5.,-.22],[122.,6.,4.,.48],
      [125.,13.,-7.,.56],[127.5,3.6,-10.,.12],[130.,-5.,-.9,-.71],[133.,-2.,3.,-.61],
      [137.,.1,3.4,.23],[142.,3.,2.,.15]])
    marks[:,1:3]*=.001
    marks[:,3]*=pi/180
    return CubicSpline(marks[:,0],marks[:,1:],bc_type='natural')
shake=trace()
class Trace(Dome):
    def __init__(self,w):
        super().__init__(w)
        self.upload('Seracs',knock(art/'Seracs.png'))
        recall=read('intaglio.glsl')+read('recall.glsl')+read('pressure.glsl')
        self.scene=self.common+recall+read('obscura.frag')
        self.screen=self.common+read('fall.glsl')+recall+read('wordmark.frag').replace(
            '    vec4 eye=texture(Lid,uv);',read('doublebank.glsl')+'\n    vec4 eye=texture(Lid,uv);')
    def vista(self,i,t,f):
        self.surface.use()
        self.run('vista',self.scene,station=i,t=float(t),f=float(f),W=float(self.w),grip=vec(shake(f-10250)))
if __name__=='__main__':run(Trace)
