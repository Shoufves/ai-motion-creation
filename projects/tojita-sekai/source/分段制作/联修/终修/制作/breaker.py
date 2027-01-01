from bench import *
import tempfile
insert('精修')
import surface
surface.WORK=OUT/'tmp'
tempfile.tempdir=str(surface.WORK)
for k in ('TEMP','TMP','TMPDIR'):os.environ[k]=tempfile.tempdir
import resonance04 as old

class Breaker(old.Resonance):
    def prepare(self):
        if 'sounding' in self.passes:return
        super().prepare()
        shared=(old.ROOT/'shale.glsl').read_text('utf8')
        v=(old.ROOT/'shoal.vert').read_text('utf8').replace('//common',shared)
        v=swap(v,'out vec3 W,normal;', '''out vec3 W,normal;
uniform float octaves[36],unfold;
out vec4 crest;
float pitch(float k){
  float x=abs(mod(k+96.,192.)-95.5);
  int n=int(mod(floor(x),70.));
  return octaves[min(n,70-n)];
}''')
        v=swap(v,'float angle=(st.x-.5)*6.283185307;', '''
    float angle=(st.x-.5)*6.283185307;
    float x=(st.x-.5)*192.-.5;
    float n=floor(x),u=fract(x);
    float A=pitch(n),B=pitch(n+1.);
    // Stay on every original crest centre and soften the in-between slope only.
    float wave=mix(A,B,u*u*(3.-2.*u));
    float rise=unfold*(.20+.8*ramp(.0,11.,abs(x+.5)))*(.035+.965*pow(wave,1.35));
    float lip=ramp(.76,1.,st.y);
    float s=min(1.,st.y/.925);
    ''')
        v=swap(v,'float v=slab==1?a:.811+.066*ledge;', 'float v=(.684+.05*ledge)*(.16+.84*s);')
        v=v[:v.index('    if(slab==2)')]+'''
    float crestNoise=textureLod(foil,vec2(sweep*3.4-f*.0031,s*.18+f*.011),1.6).g-.48;
    float roll=max(0.,st.y-.76)/.24;
    float head=3.56*roll;
    float pressureB=s*s*rise;
    float thickness=(.46+2.06*rise+.82*ledge);
    height+=k*(-.37+s*1.30+21.60*pressureB+lip*crestNoise*2.12+thickness*(sin(head)-.52*lip));
    reach-=k*(.53+pressureB*5.2+1.47*s+thickness*(1.-cos(head)));
    crest=vec4(s,roll,wave,clamp((B-A)*sin(3.14159*u),-1.,1.));
''' +v[v.index('    vec2 xy=ray'):]
        frag=(S/'breaker.frag').read_text('utf8').replace('//common',shared)
        self.passes['sounding']=self.c.program(vertex_shader=v,fragment_shader=frag)
    def custom(self,program,nx=1,ny=1,uniforms=None,strips=False,**images):
        if program=='sounding':nx,ny,strips=2304,62,False
        super().custom(program,nx,ny,uniforms,strips,**images)

if __name__=='__main__':
    w=Breaker(1920)
    frames=[4517,4522,4545,4555,4588,4606]
    if 'test' in sys.argv:tile([(f,w.rgb(f)) for f in frames],'breaker',640,2)
    else:
        encode('Breaker04',4517,4626,(w.rgb(f) for f in range(4517,4626)))
        check('Breaker04',4517,4626,frames)
