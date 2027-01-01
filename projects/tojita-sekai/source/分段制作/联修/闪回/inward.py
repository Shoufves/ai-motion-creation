"""Lucent E: a nearer elbow, open palm and wrist-driven body motion."""
import sys
from functools import lru_cache
import cupped as C
from cupped import M, B, Image, OUT, np, cv, studio

@lru_cache
def hand():
    old=C.shapes['D']
    # Keep D's finger pads and thumb. Draw new wrist contours on either side.
    arm=[70,1150,152,1036,278,912,354,766,
         374,726,382,692,389,654,*old['arm'][14:-18],
         475,792,454,801,436,823,410,854,404,972,386,1150,
         306,1162,186,1166,70,1150]
    assert len(arm)==len(old['arm'])
    try:
        C.shapes['D']=dict(old,arm=arm,wrist=(374,855,-68))
        tex=C.paint.__wrapped__('D').astype('f')/255.
    finally:
        C.shapes['D']=old
    # Broad soft flexor plane, thumb edge light and the receding ulnar side.
    y,x=np.mgrid[400:1256,:896].astype('f')
    def wash(u,v,l,b,a):
        co,si=np.cos(np.deg2rad(a)),np.sin(np.deg2rad(a))
        s,t=x-u,y-v
        return np.exp(-((s*co+t*si)/l)**2-((s*si-t*co)/b)**2)
    glint=wash(370,826,106,16,-66)
    flex=.116*glint+.058*wash(356,879,134,33,-68)
    flex-=.075*wash(411,844,86,17,-68)
    flex+=.044*wash(380,795,45,6,21)-.051*wash(383,788,47,5,21)
    flex+=.058*wash(449,778,39,23,-30)
    flex-=.072*wash(324,842,182,23,-51)
    tex[:,:,:3]+=tex[:,:,3:]*np.stack((flex,1.24*flex,.035*glint),-1)
    return np.rint(np.clip(tex,0,1)*255.).astype('uint8')

rig="""
// Smooth irregular impulses on the original absolute timeline; no phase
// reset at scene boundaries. Angles are evaluated in local hand space.
float breathHash(float i) {
    float a=fract(i*.1031);
    a*=a+33.33;
    return 2.*fract(a*(a+a))-1.;
}
float impulse(float x) {
    float i=floor(x),u=fract(x);
    float s=1.-u;
    return (breathHash(i-1.)*s*s*s+breathHash(i)*(4.-6.*u*u+3.*u*u*u)
        +breathHash(i+1.)*(4.-6.*s*s+3.*s*s*s)+breathHash(i+2.)*u*u*u)/6.;
}
vec2 living(vec2 p) {
    float t=f-9352.;
    float weight=S(9366.,9389.)*(1.-S(9546.,9551.));
    float elbow=.015*impulse(t/15.+1.)+.006*impulse(t/5.7+84.);
    float hinge=.018*impulse((t-2.)/9.4+142.)+.009*impulse(t/3.5+216.);
    vec2 pivot=vec2(317.,991.),wrist=vec2(392.,794.);
    vec2 q=pivot+turn(-weight*elbow)*(p-pivot);
    float freedom=1.-smoothstep(770.,842.,q.y-.41*(q.x-wrist.x));
    return wrist+turn(-weight*freedom*hinge)*(q-wrist);
}
"""
def animate(src):
    old='    local += vec2(.42*sin(f*.055),.24*cos(f*.047));'
    before='    vec2 r=px-seat;\n    if(dot(r,r)>90000.)'
    assert src.count(old)==1 and src.count(before)==1
    return (src.replace('vec4 gloved(',rig+'\nvec4 gloved(')
               .replace(old,'    local=living(local);')
               .replace(before,before.replace('px-seat','living(px)-seat')))

class Inner(B.Receiver):
    def __init__(self,w,ctx):
        super().__init__(w,ctx)
        self.frag=animate(self.frag)

class Lift(B.Release):
    def __init__(self,w):
        super().__init__(w)
        self.end=animate(self.end)

def test(tag):
    a=M.Return(1920)
    rows=[]
    close=[]
    path=OUT/'Review'
    for f in (9398,9431,9449,9494,9506):
        im=a.render(f)
        Image.fromarray(im).save(path/f'{tag}_{f}.png')
        orig=np.asarray(Image.open(path/f'Lucent3_D_{f}.png'))
        if f in (9398,9431,9494):
            rows.append(np.hstack([cv.resize(p,(804,452),interpolation=cv.INTER_AREA) for p in (orig,im)]))
        if f in (9398,9431,9506):
            close.append(np.hstack([p[516:961,74:686] for p in (orig,im)]))
    a.c.release()
    Image.fromarray(np.vstack(rows)).save(path/f'{tag}_Full.jpg',quality=96,subsampling=0)
    Image.fromarray(np.vstack(close)).save(path/f'{tag}_Arm.png')

if __name__=='__main__':
    mode,tag=sys.argv[1:]
    assert tag.isidentifier()
    C.choose('D')
    M.glove=hand
    M.Hand=Inner
    M.Departure=Lift
    if mode=='test':
        test(tag)
    elif mode=='film':
        assert not (OUT/'Film'/f'{tag}.mp4').exists()
        check=Lift(1920)
        check.render(9547)
        check.c.release()
        del check
        M.film(tag,9338,9557)
    elif mode=='verify':
        import runpy
        M.FULL=M.PROD/'Refine08/ConformEight/BeforeEight_F0000-10109.mp4'
        sys.argv=['verify.py',tag]
        runpy.run_path(str(M.HERE/'verify.py'),run_name='__main__')
    else:
        raise ValueError(mode)

