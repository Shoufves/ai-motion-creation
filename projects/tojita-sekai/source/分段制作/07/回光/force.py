"""Afterimage: folded plates in world space, not an edit of Parallax's movie.
Coordinates are absolute frames. All published camera keys remain addressable.
"""
from local07 import *
import register,reprise,memory
from relief import relief
from cadence import sweep
from section import sections
from relic import casts
from reprise import Mason,step,score,frame,space,gc,polar,unit
from math import sin,cos,pi,tau,radians
from scipy.interpolate import CubicSpline,PchipInterpolator
from functools import lru_cache

# Camera shoulder. Rotations occur between phrases. Accents happen in the scenery.
# F, lateral/elevation offsets (world), yaw, pitch, bank, field of view factor.
SWAY=np.array([
 (8283,0,0,0,0,0,1),(8286,.4,0,0,1,.1,.925),(8294,1.9,1.,1.,2.4,-3,.91),
 (8305,-2.,4.,-.9,3.,-5,.854),(8317,-3.,2.,-2.,-4.,1.,.97),
 (8331,2.7,-4.,2.2,-6.,6.,.87),(8345,5.,-5.,5.,1.5,9.,.895),
 (8362,-1.,5.,-.3,5.,.4,.95),(8374,-9.,6.,-3.2,2.,-6.6,.849),
 (8394,-38.,9.,-2.,-.8,-2.,.93),(8405,-23.,-3.,.1,-1.3,1.,1.02),
 (8424,2.,-9.,1.,-5.,6.,.83),(8439,9.,-3.,2.,3.5,2.,.9),
 (8460,-3.,7.,-6.,7.,-4.,.865),(8479,-9.,-1.,-3.,1.,-9.,.993),
 (8493,.3,-12.,3.,-5.,-1.,.81),(8516,7.,-3.,.8,0.,4.,.86),
 (8543,-9.,9.,-1.,2.,1.,.941),(8564,-7.,-3.,-4.,-2.,-5.,.85),
 (8584,6.,-9.,1.,-4.,-2.,.9),(8610,9.,4.,3.6,3.,8.,.83),
 (8629,-11.,8.,-5.,5.,4.,.91),(8650,2.,-2.,1.,2.,-4.,.89),
 (8675,5.,-4.,3.,-4.,-7.,.84),(8695,-6.,-7.,-2.,-4.5,0.,.93),
 (8715,-8.,4.,-3.,2.,5.,.806),(8745,8.,8.,3.,4.,2.,.90),
 (8775,4.,-9.,.7,-3.,-6.,.825),(8801,-7.,-1.,-2.,-2.,.2,.92),
 (8821,6.,11.,3.8,3.,6.,.79),(8837,2.,1.6,-.1,1.,2.,.88),
 (8845,0.,0.,0.,0.,0.,1),(8850,0,0,0,0,0,1),(8862,0,0,0,0,0,1),
 (8868,-1.8,-5.,-1.,-3.,-5.,.854),(8877,-13.,-4.,-3.,-4.,-9.,.803),
 (8893,0,8,.5,4.,2.,.915),(8912,18.,16.,6.,5.,10.,.85),
 (8936,8.,-3.,3.1,-1.,2.,.906),(8950,-7.,-12.,-1.7,-5.,-6.,.84),
 (8968,-13.,-1.,-3.,2.,-4.,.89),(8976,-10.,4.,-2.,3.,-3.,.94),
 (8988,1.,6.,1.,5.,.5,.83),(9012,16.,-7.,4.,-.3,5.,.79),
 (9031,4.,-8.,-1.,-4.,0.,.85),(9056,-11.,2.,-2.6,-2.,-6.,.886),
 (9079,3.,12.,2.2,3.,3.,.809),(9102,1.,-4.,.0,-1.,2.,.904),
 (9118,0.,0.,0.,0.,0.,.986),(9135,0.,0.,0.,0.,0.,1.),
 (9157,0.,0.,0.,0.,0.,.984),(9186,6.,9.,1.,2.,3.,.872),
 (9207,6.,-8.,2.,-3.,1.,.795),(9231,-5.,-8.,-3.,-4.,-4.,.87),
 (9255,-12.,7.,-4.,3.,-6.,.835),(9278,2.,2.,.4,0.,0.,.961),
 (9294,0.,0.,0.,0.,0.,.928),(9312,2.,3.,2.,.6,2.,.783),
 (9334,1.,1.,.4,.4,.6,.86),(9338,0,0,0,0,0,1),(9340,0,0,0,0,0,1)])
phase=PchipInterpolator(SWAY[:,0],SWAY[:,1:],axis=0)
def base(f):
    return (register.Chase if f<8864 else reprise.Finish).eye(float(f))
@lru_cache(maxsize=12000)
def eye(f):
    pos,r,h,d,l=base(f)
    if f<8283 or f>=9338 or 9119<=f<=9150 or 8845<=f<=8862:return pos,r,h,d,l
    x,y,a,b,c,k=phase(f)
    pos=pos+r*x+h*y
    a,b,c=np.deg2rad((a,b,c))
    r,d=r*cos(a)-d*sin(a),r*sin(a)+d*cos(a)
    h,d=h*cos(b)-d*sin(b),h*sin(b)+d*cos(b)
    return pos,r*cos(c)+h*sin(c),h*cos(c)-r*sin(c),d,l*k

def keyblue(path):
    a=rgb(DECOR/(path+'.png'))
    inv=255-a[:,:,0]
    ink=(inv>67).astype('uint8')
    mask=cv.morphologyEx(ink,cv.MORPH_CLOSE,np.ones((5,5),'uint8'))
    cv.floodFill(mask,None,(0,0),2)
    edge=(mask!=2).astype('uint8')
    hull=cv.GaussianBlur(edge*255,(3,3),.63)
    dist=cv.distanceTransform(edge,cv.DIST_L2,5)
    return np.dstack((inv,hull,np.clip(dist*4.,0,255).astype('uint8')))
def uv(nx,ny=None):
    v,u=np.mgrid[0:1:(ny or nx)*1j,0:1:nx*1j]
    return u,v
def hinge(o):
    # At F8854 the six petals share the same lithographic projection. The
    # leaves, anthers and split star physically peel off at different depths.
    pos,r,h,d,fl=base(8854)
    u,v=uv(81,44)
    for j in range(6):
        a=.382+(u+j)*tau/6
        rad=v*1.48
        x=rad*np.cos(a);z=rad*np.sin(a)
        o.mesh(pos+r*x[...,None]+h*z[...,None],260,(j,0.,0.),gc(x,z))
    for j in range(1,5):
        x=2.*u-1.;z=1.-2.*v
        o.mesh(pos+r*x[...,None]+h*z[...,None],261,(j,0.,0.),gc(x,z))

def prepare(o,after):
    hinge(o)
    relief(o,eye,after)
    sweep(o,eye,after)
    sections(o,after)
    if after:casts(o,eye)
    def active(block):
        mode,t,side,group=block[0,5:9]
        if mode in (264,265) and 8550<t<8820:
            return t in (8573,8633,8675,8733,8751,8774,8794,8809)
        if mode in (262,263) and 8561<t<8833:return False
        if mode in (262,263,264,265) and 8892<t<9119:
            return mode==264 and t not in (8925,8944,8960,8996,9011,9026,9050,9067,9082)
        return True
    o.blocks=[block for block in o.blocks if active(block)]

def rebuild(after):
    o=Mason()
    prepare(o,after)
    new=o.get()
    prev=(reprise.Finish if after else register.Chase).make()
    faces=prev.reshape(-1,3,9)
    k,t=faces[:,0,5],faces[:,0,6]
    if not after:
        cut=np.isin(k,[84,85,86])|(k==87)&(t<56.5)|((k==78)|(k==79))&(t>31.)|(k==81)&(t<60.)
        cut|=(k<1062)&(k>=1032)|(k==87)&(t>60.8)&(t<62.6)
    else:
        cut=(k==225)&(t>69.)&(t<94.)|(k==224)&(t<94.)&(t>69.)
        cut|=(k==212)&(t>69.)&(t<93.)
        cut|=(k>=242)&(k<=248)&((k>=244)|(t>=score(9210.)))
        cut|=(k==234.)
    prev=faces[~cut].reshape(-1,9)
    return np.concatenate((new,prev))
class Press:
    eye=staticmethod(eye)
    def maps(self):
        super().maps()
        self.upload('samara',keyblue('Cotyledon'))
        self.upload('floret',keyblue('Anther'))
    def sources(self):
        v,g,a,h=super().sources()
        prep='const vec3 Xr=vec3(.650702,-.729232,.211679),Xh=vec3(-.655999,-.399468,.640383),Xn=vec3(.382429,.55556,.73831);'
        axes=''.join('const vec3 '+key+'=vec3('+','.join('%.9f'%z for z in xyz)+');'
                     for key,xyz in zip(('Kx','Ky','Kz'),eye(9288.)[1:4]))
        v=v.replace('vec3 a=xyz;', 'vec3 a=xyz;if(kind==266.)return a;'+prep+axes+read('relic.vert')+read('pistil.vert')+read('airfoil.vert')+read('currents.vert'),1)
        g=g.replace('void main(){','uniform sampler2D samara,floret;\nvoid main(){',1)
        g=g.replace('if(mode==66.){', read('relic.frag')+'else '+read('section.frag')+'else '+read('currents.frag')+'else '+read('airfoil.frag')+'else '+read('pistil.frag')+'else if(mode==66.){',1)
        g=g.replace('float h=sin(u*6.28+.8*v);','''float bite=.048*(1.-u*u)*(1.+sin(8.8*u+.56)+.7*art.g+.25*pat);
            if(v<bite)discard;
            float h=sin(u*6.28+.8*v);''').replace('exp(-v*22.)','exp(-(v-bite)*22.)')
        g=g.replace('if(impact<(.033+.061*pat)*cut)discard;', 'if(impact<(.041+.068*pat)*cut)discard;')
        g=g.replace('if(mode==269.||mode==270.||mode==271.){','''if(mode>=71.&&mode<=74.&&f>8548.&&f<8834.){
    float thin=smoothstep(8548.,8572.,f)*(1.-smoothstep(8792.,8834.,f));
    float edge=(mode<73.)?v:0.;
    if(edge>1.-thin*(.64+.14*sin(u*.005)))discard;
}
if(mode==269.||mode==270.||mode==271.){''',1)
        g=g.replace('if(mode==266.){','''if(mode==266.){
    vec3 toLight=flare-org;
    float gap=length(normalize(pos-org)-normalize(toLight));
    if(gap<.15+.026*sin(v*11.+u*.017)&&length(pos-org)<length(toLight))discard;
''')
        g=g.replace('c=mix(body,petal,.74*flake);','''c=mix(body,petal,.74*flake);
    float lathe=smoothstep(8841.+5.*q,8844.+5.*q,f);
    if(f>8861.8 && q<.65*smoothstep(8861.8,8866.,f)+.22*smoothstep(8866.,8871.,f))discard;
    c=mix(c,mix(indigo,blue,.14+.27*cover.g+.11*net+.25*abs(sin(7.*a.y+3.*a.x))),lathe);
    flake*=1.-lathe;''')
        if 'mode==217.' in g:
            g=g.replace('}else if(mode==220.){',read('pursuit.glsl')+'}else if(mode==220.){',1)
            h=h.replace('uniform sampler2D pic,vel;', 'uniform sampler2D pic,vel,floret,samara;')
            h=h.replace('float g=noise(',read('dislocation.glsl')+'float g=noise(')
        return v,g,a,h

class Chase(Press,register.Chase):
    make=staticmethod(lambda:rebuild(False))
class Flight(Press,memory.Flight):
    make=staticmethod(lambda:rebuild(True))

if __name__=='__main__':
    from types import SimpleNamespace
    class Check:
        def __init__(self,w):
            self.w=w;self.kind=None
        def render(self,f):
            cls=Flight if f>=8864 else Chase
            if self.kind!=cls:
                if self.kind:self.cam.c.release()
                self.cam=cls(self.w);self.kind=cls
            return self.cam.render(f)
    test07(Check)
