"""F3375..4319 director review. No passenger or travelling carriage in the preparation."""
from air import context
from berth import Berth
from milkglass import Ice
from refraction_b import second_print
from atelier import *

def aperture(s,f):
    press=out(f,3647,3652)
    key=soft(f,3650,3661)
    load=roll(f,3656,3665,3)
    t=cut(f,3647,3665)
    x=.012-.043*press-.031*load
    y=.089+.049*press+.074*load
    radius=.697+.227*press-.29*load
    s.start('eef8ff')
    s.bg('morning','light',angle=-4-3*press,y=.09)
    s.flat('citadel',.37,.982+.097*press,4.26,'bay',angle=177+1.24*t)
    s.flat('Bay',.02,-1.204+.122*key,4.08,'sea',height=1.28,mode=9,prop=(.407,))
    s.flat('bloom',-1.59,-.92+.213*press,2.36,'rose',angle=7-2*t)
    s.flat('bloom',1.73,1.28-.43*press,2.66,'jade',angle=178-4*t)
    s.flat('district',x+.022,y-.023,2.045*radius,'rose',angle=29-13*press-6*t,height=2.045*radius,mode=13)
    s.flat('morning',x,y,2.*radius,'jade',angle=29-13*press-6*t,height=2*radius,mode=13,prop=(.019,))
    s.flat('citadel',x+.36-.39*key,y-.076-.144*key,2.3*radius,'deep',
           angle=5-4*t,mode=18,prop=(x,y,.828*radius),second='Chasm',fx=(0,1,.057*key,-.041*key))
    arc=T(x,y)@Z(29-13*press-6*t)@S(radius)@T(.32,.2)
    s.draw('citadel',arc,'pollen',7,(2.067+.37*key,1.57,.654,.218),mode=99,prop=(key,))
    # The final streak of daylight remains bounded by the aperture.
    s.flat('Azure',x,y,.13+1.23*press-.19*load,'sea',angle=4+5*t,height=.038+.347*press-.349*key,mode=17)
    s.flat('morning',x,y,.07+.976*press-.16*load,'light',angle=4+5*t,height=.016+.22*press-.19*key,mode=17)

def windup(s,f):
    if not 3375<=f<4320:raise ValueError(f)
    s.edition=True
    if f<3450:context(s,f)
    elif 3647<=f<3665:aperture(s,f)
    elif f<3718:
        if 'wharf' not in s.cache:s.cache['wharf']=Berth(s,unmanned=True)
        s.cache['wharf'].show(s,f)
    else:second_print(s,f)

if __name__=='__main__':run(windup,review=True,stage_type=Ice)
