"""Retain the ink and the stationary axis. Move the water itself on attacks."""
from math import exp
import sys
from surface import HERE,write
sys.path.insert(0,str(HERE.parent/'04/潮汐'))
import tide04 as tide
from press import out,soft
original=tide.exposure
# Rounded independently from the original WAV, not an accumulated half-beat.
ROLL=(5318,5320,5322,5324,5327,5329)
CROWN=(5333,5344,5346,5351,5356,5360,5364,5373)
FOLD=(5378,5382,5386,5391,5395,5399,5404)
IRIS=(5417,5421,5426,5430,5435,5443)

def dynamics(f):
    data=original(f)
    if f<5317 or f>=5444:return data
    def hit(t,w=2.55):
        return 0. if f<t else exp(-(f-t)/w)
    def step(t,width=4.):return out(f,t-.93,t+width,2.94)
    x,y,radius,warp=data['aperture']
    l0,r0,drive0,seal0=data['crown']
    j0,facets0,burn,focus=data['optic']
    a,b,c,d=data['beat']
    ms=sum(hit(t,1.) for t in ROLL)
    ratchet=sum(step(t,1.98) for t in ROLL)/len(ROLL)
    d=step(5333,5.2)
    b=step(5322,3.)
    c=step(5327,3.)
    # Hold a slit between the tips for the breath, then close it on F5373.
    seal=soft(f,5372.,5373.)
    gate=.084+.125*ratchet+.136*d+.068*soft(f,5331,5366)
    gate+=.084*step(5344)+.037*step(5346)+.116*step(5351)+.060*step(5356)
    gate+=.124*step(5360)+.074*step(5364)-.018*soft(f,5367,5370)+.113*soft(f,5369.7,5373.2)
    lean=.045*(step(5333)-step(5344))+.052*(step(5351)-step(5356))-.034*(step(5360)-step(5364))
    l=(gate+lean)*(1.-seal)+seal
    r=(gate-lean)*(1.-seal)+seal
    # Distinct events: the seal, the inside-out exposure and the five iris petals.
    fall=sum(hit(t,1.85)*k for t,k in zip(CROWN,[.85,.62,.39,1.,.46,.93,.76,1.]))
    tick=sum(hit(t,1.7)*k for t,k in zip(FOLD,[.33,1.,.96,.48,.79,.30,1.]))
    clap=sum(hit(t,1.65) for t in IRIS[:-1])
    run=sum(step(t,3.)*k for t,k in zip(FOLD,[.28,.91,.85,.42,.64,.26,.64]))
    sweep=sum(step(t,2.45) for t in IRIS[:-1])
    speed=.0119*(f-5317)+.19*a+.28*ratchet+.08*ms+.24*d
    speed+=sum(step(t,3.85)*k for t,k in zip(CROWN,[.19,.11,.07,.24,.10,.24,.111,.26]))
    speed+=.19*run+.134*sweep
    radius+=-.042*fall+.015*ms-.063*tick-.042*clap
    radius+=.052*(step(5373,1.4)-step(5376))+.024*soft(f,5366,5372)*(1.-seal)
    warp=.23*seal+.076*step(5378)+.145*step(5382)+.213*step(5386)+.074*step(5391)
    warp+=.163*step(5395)+.099*step(5404)+.156*tick+.046*clap
    def unite(new,old,first,last):return new+(old-new)*soft(f,first,last)
    j=unite(run,j0,5406,5416)
    speed=unite(speed,drive0,5406,5442)
    return dict(aperture=(x,y,radius,unite(warp,data['aperture'][3],5436,5443)),
                crown=(l,r,speed,seal),optic=(j,sweep,burn,focus),beat=(a,b,c,d),
                attack=(ms,fall,tick,clap))

class Diaphragm(tide.TidePress):
    def __init__(self,w):
        super().__init__(w)
        tide.exposure=dynamics
        for name in ['bight','telescope']:
            frag=(tide.HERE/(name+'.frag')).read_text(encoding='utf8')
            vert=(tide.HERE/'water.vert').read_text(encoding='utf8')
            common=(tide.HERE/'water.glsl').read_text(encoding='utf8')
            common+='\nuniform vec4 attack;\n'
            if name=='bight':
                frag=frag.replace('float u=sp(5316.8,5326.8,f);','float u=sp(5316.8,5326.8,f); u+=.047*attack.x*u*(1.-u)*3.;')
                frag=frag.replace('float flow=alpha+motion','float flow=alpha+.078*attack.y*sp(.03,.52,d)+motion')
                frag=frag.replace('    world=mix(world,body,cov);','''    float curlHit=attack.y*(1.-sp(5367.,5373.,f));
    float chisel=trail-.18+.21*curlHit;
    body=mix(body,mix(accent,snow,.72),curlHit*sp(.11,.0,abs(chisel)));
    body=mix(body,snow,thread(chisel-.096,.009)*curlHit);
    world=mix(world,body,cov);''')
            else:
                frag=frag.replace('float shutter=sp(5372.,5375.,f);','float shutter=sp(5372.,5373.,f);')
                frag=frag.replace('float impact=sp(5372.6,5385.,f);','float impact=sp(5373.,5382.,f);')
                frag=frag.replace('float sheet=sp(5402.,5413.,f);','float sheet=.74*sp(5403.,5405.,f)+.26*sp(5405.,5415.,f);')
                frag=frag.replace('float hit=sp(5393.8,5398.,f);','float hit=attack.z;')
                frag=frag.replace('float slide=1.93*sp(5380.,5408.,f);','float slide=.4825*optic.x;')
                frag=frag.replace('float pupil=.23+','float pupil=.23-.059*attack.w+')
                frag=frag.replace('    color=vec4(col,1.);',(HERE/'refraction.glsl').read_text(encoding='utf8'))
            self.passes[name]=self.c.program(vertex_shader=vert.replace('//ink',common),
                                              fragment_shader=frag.replace('//ink',common))
    def rgb(self,f):
        self.frame=f
        tide.route(self,f)
        return self.finish()
if __name__=='__main__':write(Diaphragm)
