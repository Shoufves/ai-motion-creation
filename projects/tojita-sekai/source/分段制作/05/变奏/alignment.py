"""Keep the liked eclipse/fracture. Shift parallax only on foreground tracks."""
from pathlib import Path
from upwell05 import cut,out,soft,roll,cast,hits
import zenith05 as zen

HERE=Path(__file__).resolve().parent
def register(s):
    if 'zen_sky' in s.passes:return
    ink=(zen.HERE/'zen_ink.glsl').read_text()
    for key in ('sky','leaves','stars','stop','wind'):
        def src(ext):
            original=zen.HERE/('zen_'+key+'.'+ext)
            override=HERE/('day_'+key+'.'+ext)
            if override.exists():original=override
            if not original.exists():original=zen.HERE/'zen_plane.vert'
            return original.read_text(encoding='utf8').replace('//ink',ink)
        s.passes['zen_'+key]=s.c.program(vertex_shader=src('vert'),fragment_shader=src('frag'))

def alignment(s,f):
    register(s)
    if f<6071:
        t=cut(f,6036,6071)
        a=out(f,6035.85,6048,2.65)
        b=roll(f,6046,6071,1.65)
        z=11.5*a+14*t+11*b
        u=dict(clock=(z,t,0.,0.),aim=(-.04+.12*a+.13*t-.21*b,.24+.111*a-.229*t,-.155+.246*a+.08*t-.1*b,0.),mode=0)
        zen.heavens(s,u,487)
        # The alignment of the distant ring is unchanged. Physical distances of
        # nearby crescents put their closest approach a few frames apart.
        planets=[(0.,0.,46.,3.05,-.29),(-8.,7.,43.5,2.4,.28),(6.8,-4.8,40.,2.32,-.35),(-7.1,-4.,36.,5.72,.72),
           (4.5,3.9,32.6,2.25,-.03),(1.5,-1.9,30.,.93,-.72),(8.3,-3.3,26.2,5.87,-.33),(-2.7,1.6,22.9,1.9,.08),
           (-4.5,-4.,19.6,3.04,-.54),(2.3,.7,17.5,1.12,.46),(1.2,3.7,14.7,1.76,-.7),(-7.5,-3.4,11.9,6.38,.4),
           (3.7,-1.6,8.65,2.64,.63),(-2.6,2.55,6.7,1.5,.29)]
        for i,(x,y,d,r,tilt) in enumerate(planets):
            near=.0 if i==0 else .09+.22*(i%4)
            dist=d-z-near*min(12.,z)
            if dist<=.3:continue
            scale=1.58*r/dist
            if max(abs(x)*1.58/dist-1.9,abs(y)*1.58/dist-1.2)>scale*1.6:continue
            zen.paint(s,'disc',dict(u,globe=(x/r,y/r,scale,tilt),part=(float(i),0.,0.,0.)))
        zen.trail(s,u,108,1)
        if f<6044:
            w=.132+1.27*(1.-out(f,6036.,6044,2.82))
            zen.flare(s,u,w,w*1.55,-.21+.06*a,.765,.011)
    else:
        zen.route(s,f)
    for i,(at,span,angle) in enumerate([(6038,11,.95),(6047,13,-2.72),(6057,11,-.82),(6076,9,2.4),(6094,9,-1.27),
                                     (6106,8,1.24),(6118,8,-1.1),(6132,8,2.96),(6247,9,.88),(6273,11,-1.35),(6300,8,-2.45)]):
        if at<=f<at+span:
            k=cut(f,at,at+span)
            cast(s,'occult',dict(hit=(i,k,angle,span)),city='Chasm')
