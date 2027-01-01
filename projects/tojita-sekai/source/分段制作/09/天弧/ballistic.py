"""B2 / vertical fall. The independent onsets are in 30p units of the full WAV.
No texture clocks or playback speeds participate in the camera distance.
"""
from frame import *
from apex import basis3
from scipy.interpolate import CubicSpline

onsets=np.array([10531.42,10540.24,10549.,10557.8,10566.51,10575.39,
    10584.1,10592.97,10601.62,10610.46,10619.19,10628.01,
    10636.81,10645.68,10654.4,10663.2,10672.0,10680.76,
    10689.5,10698.29,10707.02,10715.89,10724.53,10733.4,10742.12,
    10750.98,10759.7,10768.5,10777.3,10786.1])
backs=np.array([10535.6,10544.6,10553.4,10562.2,10570.9,10579.7,10588.5,10597.3,
    10606.,10614.9,10623.6,10632.4,10641.2,10650.,10658.7,10667.6,10676.3,
    10685.1,10693.9,10702.6,10711.4,10720.1,10729.1,10737.8,10746.5,
    10755.3,10764.1,10772.9,10781.7,10790.5])
weight=np.array([1.06,.84,1.02,.93,1.12,.94,1.18,.85,1.29,.95,1.03,.89,
      1.19,1.,1.07,1.01,1.19,1.,1.17,1.05,.92,1.21,1.14,.96,1.,1.08,1.11,.98,1.18,1.19])
kick=weight*(3.82+.0223*(onsets-10530.))
dur=np.array([4.97,4.2,4.96,4.41,3.9,3.82,4.5,4.22,4.25,4.09,4.22,4.33,3.63,3.97,
              4.2,3.9,4.85,4.98,4.21,4.83,4.29,3.97,4.3,4.66,4.4,4.2,4.18,4.2,4.14,4.33])

def advance(f):
    t=np.asarray(f,dtype='d')-10530.
    # Saturated optical thrust: finite acceleration, crest in first 1.4 frames, long residual velocity.
    a=np.clip((t[...,None]-(onsets-10530.)+1.211)/dur,0.,1.)
    burst=1.-(1.-a)**4*(1.+4.*a)
    return .44*t+.00217*t*t+burst@kick

def impulse(f):
    x=np.clip((f-onsets+1.211)/dur,0,1)
    y=np.clip((f-backs+.744)/3.84,0,1)
    return float(np.sum(9.48*x*(1.-x)**3)),float(np.sum(9.48*y*(1.-y)**3))

# World coordinates at cross-sections. Forward is +z. Tangential cuts are not parented to the lens.
def smooth_table(rows):
    a=np.array(rows)
    return CubicSpline(advance(a[:,0]),a[:,1:],axis=0,bc_type='natural')

track=smooth_table([[10530,0.,0.],[10537,.126,2.23],[10548,.13,3.04],
    [10566,-.72,2.62],[10584,-3.63,.63],[10601,-2.08,-1.73],
    [10619,2.84,-1.86],[10636,4.99,.84],[10655,2.72,4.47],[10674,-1.53,5.27],
    [10689,-3.61,3.09],[10708,-3.27,-1.84],[10724,-.36,-4.85],
    [10740,3.96,-3.76],[10759,4.02,1.43],[10777,.67,2.26],
    [10795,0.,1.],[10812,0.,1.]])
attitude=smooth_table([[10530,0.,0.,0.],[10536,.59,4.3,-2.1],[10550,-1.3,3.85,-9.1],
    [10567,-5.,-.7,-18.3],[10584,.52,-4.17,-20.6],[10601,6.1,-3.3,-7.],
    [10620,5.27,3.64,10.],[10637,1.3,6.04,12.1],[10658,-4.1,4.72,4.],
    [10674,-6.84,-.46,-12.9],[10690,-2.77,-5.48,-24.1],[10705,3.23,-4.7,-32.],
    [10724,5.83,-.67,-28.],[10742,3.23,4.24,-15.],[10759,-3.71,2.39,2.2],
    [10777,-1.31,-1.41,3.17],[10794,0.,0.,0.],[10812,0.,0.,0.]])
def aim(f):
    z=advance(f)
    eye=np.r_[track(z),z]
    basis=basis3(*np.deg2rad(attitude(z)))
    return eye,basis
def sight(f):
    z=advance(f)
    return np.r_[track(z),z]

far_z=advance(10794)+20.8
goal=np.array([0.,1.,far_z])
focal=.91
