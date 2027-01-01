"""04 / following current. Uses project-absolute frames throughout."""
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from press import *
from bend04 import SwellPress,field
from curvesea import route as published
from silvers import sight
from aeolian04 import organ, HALL
from resonance import banner
import helm04

DEST=HOME/'Current'
LOOK=DEST/'Review'
WORK=DEST/'Work'
for d in (LOOK,WORK):d.mkdir(exist_ok=True,parents=True)

class CurrentPress(SwellPress):
    def own(self,name,shared='shale.glsl'):
        if name in self.passes:return
        header=(ROOT/shared).read_text(encoding='utf8') if shared else ''
        def get(ext):
            src=HERE/(name+'.'+ext)
            if not src.exists():src=ROOT/src.name
            return src.read_text(encoding='utf8').replace('//common',header)
        self.passes[name]=self.c.program(vertex_shader=get('vert'),fragment_shader=get('frag'))

    def custom(self,program,nx=1,ny=1,uniforms=None,strips=False,**images):
        f=self.frame
        if program=='plume' and 5030<=f<5123:return
        if program=='shutter' and (4912<=f<5193 or 5259<=f<5474):
            return
        if program=='undertow04' and 5334<=f<5417:
            uniforms=dict(uniforms,**helm04.rig(f))
        if program=='shale' and 5123<=f<5153:
            uniforms=dict(uniforms,action=(0.,0.,800.,0.))
        if 5030<=f<5123 and program=='loom':
            # Use the very same elevated shoreline during approach and release.
            program='loom_on_tide'
            self.armature(program)
            uniforms=dict(uniforms,**field(f))
        super().custom(program,nx,ny,uniforms,strips,**images)
        if program=='shale' and 5030<=f<5123:
            if f<5053:self.banks(uniforms,images)
            self.own('chord')
            self.sheet(True)
            for side in (1.,-1.):
                for slab,nu,nv,j in [(0,192,38,False),(1,69,132,True),(2,188,160,(16,)),(3,62,138,True)]:
                    if slab>=2 and f>=5076:continue
                    self.custom('chord',nu,nv,dict(uniforms,slab=slab,hand=side),j,**images)
            self.custom('chord',128,54,dict(uniforms,slab=4,hand=1.),**images)
            self.sheet()

SAILS=list(HALL)
SAILS[1]=(-3.,9.2,17.,21.,1.03,1.)
SAILS[5]=(-28.,41.,29.,101.,.74,1.)
SAILS[12]=(-78.,-9.6,24.,25.,1.1,-1.)

def silver(s,f):
    # A single orbit around the cutting edge; the wave rises on the second low hit.
    t=cut(f,4912,4960)
    a=out(f,4911.7,4919,2.2)
    b=out(f,4920.6,4926,2)
    c=out(f,4929.55,4935,2.5)
    d=out(f,4938.4,4945,2)
    e=out(f,4947.4,4952,2)
    lift=roll(f,4951,4960,2)
    k=-t*47.-1.8*d-2.3*e
    cam=(k-1.+2.*a+2.33*b+2.7*c+2.5*d+1.8*e,
         1.16+1.33*a+.46*b+1.17*c-.89*d-.56*e+1.13*lift,
         -3.14-2.35*a-.62*b-1.93*c+3.14*d+3.22*e+2.77*lift)
    phase=1 if 4930<=f<4938 else 3 if 4947<=f<4951 else 0
    banner(s,f,cam,(k+.33+2.01*a+1.39*d,1.12+.46*b+.94*d,0.),1.62,
           14.-19.*a+4.*b-8.*c-9.*d+7.*lift,(.18,-.06+.09*b),k,
           .32+.47*a-.31*b+.42*c+.24*d,phase=phase)

def passage(s,f):
    t=f-5052
    dip=soft(f,5029,5052)
    lower=out(f,5029.6,5038,2)
    open0=out(f,5052.5,5062,2.2)
    forward=soft(f,5056,5098)
    pass0=soft(f,5096,5123)
    kick=sum(out(f,a,a+6,2.45) for a in (5052.9,5070.,5079.,5087.5,5101.,5116.))
    keel=-.566*t-.15*max(0,t)-2.73*kick-.4-.92*out(f,5052.9,5059,3)
    track=keel+.78+5.87*dip+2.41*open0+4.14*forward+.74*pass0
    z=-5.68+.94*lower+2.32*dip+1.73*open0+.99*forward-1.35*pass0
    y=1.11-.33*lower+.89*dip+1.08*open0+.29*forward+3.36*pass0
    loc=(track,y,z)
    pivot=(keel-.31,.22+.21*forward,.0)
    tilt=9.-14.*dip-4.*open0+8.*forward-7.*pass0
    cam=sight(loc,pivot,1.83-.21*dip-.12*open0+.13*forward,tilt)
    anch=(.89-1.13*lower-.13*dip+.22*open0+.23*forward-.46*pass0,
          -.07-.19*lower-.05*dip-.14*open0+.11*forward-.09*pass0)
    phase=1 if f<5034 or 5070<=f<5078 else 2 if 5101<=f<5105 else 0
    organ(s,f,cam,anch,loc,phase,keel,SAILS)

def fork(s,f):
    # The same loaded prow splits into two printing surfaces. The point stays on the trough.
    a=out(f,5122.81,5130,2.3)
    b=out(f,5135.75,5142,2.1)
    c=out(f,5139.62,5146,2.5)
    d=out(f,5148.66,5153,2)
    e=out(f,5152.75,5159,2.4)
    g=out(f,5164.68,5169,2.5)
    h=out(f,5170.47,5174,2.4)
    j=out(f,5175.13,5178,2.3)
    l=out(f,5177.86,5183,2)
    release=out(f,5187.72,5193,2.1)
    trace=cut(f,5140,5193)
    if f<5153:
        t=cut(f,5123,5153)
        loc=(7.3+8.*a-13.*b-7.*d,3.3+4.1*a+8.*t,-11.-18.*a+8.*b+6*d)
        point=(11.1+1.7*a+2.*b,14.5-1.82*a+.58*b,1.)
        angle=-26+14*a+13*b+6.*t
        # Match the ceramic point to the last wake before unfolding to full size.
        glide=soft(f,5123,5134)
        offset=(-.35-.08*b-.92*(1-glide),-.08-.26*b-.128*(1-glide))
        organ(s,f,sight(loc,point,1.76-.17*a+.14*b,angle),offset,loc,
              2 if f<5136 else 1 if f<5149 else 0,2.4-4.7*a-5.1*b-4.*t,[(0.,0.,32.,-9.,1.17,1.)])
    else:
        s.start('0a238b')
        s.bg('Azure','ultra',size=1.31,x=-.58+.94*trace,angle=-16+8.*trace)
    if f<5140:return
    x=.058-.224*c-.396*d-.26*e-.16*g-.28*trace+.39*l+.063*release
    y=.36-.049*c-.305*d-.21*e-.22*trace+.16*g+.12*release
    angle=3.+4.*c+5.*d-9.*e-8.*g-4.*h+7.*l
    catch=out(f,5181.21,5187,2)
    size=.045+.455*c+.22*d+.25*e+.17*g+.11*h+.06*l+.43*release
    height=.071+.14*c+.12*d+.44*e+.21*g+.42*h-.16*j+.53*l+.46*release
    turn=20.*d-28.*e-29.*g+9.*h+18.*l+14.*catch
    height-=.76*catch+.85*release
    press=1.22*trace+.24*e+.37*h+.36*j+.36*release
    for side in (-1.,1.):
        for slab in range(3 if f>=5155 else 2 if f>=5153 else 1):
            s.custom('surge',[195,88,9][slab],[39,112,308][slab],
                dict(sweep=(x,y,angle,size),stretch=(turn,height,0.,press),
                      kick=(side,.0,side+7.,0.),slab=slab,phase=0 if f<5165 else 1 if f<5178 else 2),
                strips=slab!=0,litho='morning',city='plinth',foil='@Foil')
    if f>=5178:
        # The two blades close on a white splinter at the head of the real wake.
        k=soft(f,5177,5187)
        axis=T(x+.15*k-.19*release,y+.027*k)@Z(-12.+10.*k)@S(.448*k-.26*release,.121*k-.048*release)
        s.draw('broadside',axis@S(1.04,1.21),'061341')
        s.draw('broadside',axis,'white',mode=50,prop=(.2,))
        s.draw('clasp',axis,'pollen')

def route(s,f):
    if 4446<=f<4473:helm04.paper(s,f)
    elif 4490<=f<4912 or 5193<=f<5259:
        from bearings04 import route as bearings
        bearings(s,f)
    elif 4912<=f<4960:silver(s,f)
    elif 5030<=f<5123:passage(s,f)
    elif 5123<=f<5193:fork(s,f)
    elif 5259<=f<5299:helm04.incise(s,f)
    elif 5299<=f<5334:helm04.leaf(s,f)
    elif 5417<=f<5443:helm04.surface(s,f)
    elif 5443<=f<5474:helm04.reveal(s,f)
    else:published(s,f)

if __name__=='__main__':
    at.LOOK=LOOK
    at.run(route,stage_type=CurrentPress)
