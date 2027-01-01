"""Two passes over the same sky. The emitter and its reflected light use metres, not screen UVs."""
from radiant import *
import trill, mantle, force
from scipy.interpolate import PchipInterpolator
for k in ('TEMP','TMP','TMPDIR'):os.environ[k]=str(OUT/'tmp')

def stations(table):
    q=np.array(table,dtype=float)
    return PchipInterpolator(q[:,0],q[:,1:],axis=0)

# Local axes of the luminous track. The same displacement is applied to the head,
# the places it has already passed, and the source used to light the ridges.
track=stations([(19,0,0),(24,0,0),(27,14,19),(30,-29,26),(32,31,4),
    (34,58,-27),(36,-48,7),(39,11,14),(40,0,3),(42,-7,6),(44,-54,17),
    (46,40,32),(49,27,-27),(52,-38,-12),(54,-18,22),(57,32,18),(60,-20,-8),
    (62,7,0),(64,0,0),(66,0,0),(68,23,35),(70,-42,32),(73,-65,-16),
    (76,49,22),(79,54,-16),(82,-23,-38),(85,-62,15),(88,47,34),
    (91,18,-18),(94,0,0),(97,0,0),(101,0,0),(140,0,0)])
leadshift=stations([(20,0),(24,0),(27,36),(29.8,-24),(31,29),(32.7,5),(34,30),
    (36,-33),(38,0),(42,0),(44,45),(46,-36),(49,21),(53,-28),(55,29),(59,-18),
    (63,0),(66,0),(69,-36),(72,37),(75,-28),(79,46),(83,-32),(86,41),(90,-20),
    (92,0),(110,0)])
def advance(b):
    return mantle.ahead(b)+float(leadshift(np.clip(b,20,110))[0])
def path(s):
    p,x,y,z=mantle.locus(s)
    b=mantle.onset(s)
    a=track(np.clip(b,19,140))
    return p+x*a[...,0:1]+y*a[...,1:2]

def route(after):
    data=force.rebuild(after)
    k=data[:,5]
    lit=(k>=201)&(k<=203) if after else (k==75)|(k==76)
    assert lit.any(),np.unique(k)
    s,ix=np.unique(data[lit,3],return_inverse=True)
    data[lit,:3]=path(s.astype(float))[ix]
    Lantern.last=len(ix)
    return np.concatenate((data[~lit],data[lit]))

class Translucent:
    def __init__(self,ctx,vao,count):
        self.ctx,self.vao,self.count=ctx,vao,count
    def render(self):
        import moderngl as gl
        n=self.vao.vertices-self.count
        self.vao.render(vertices=n)
        self.ctx.enable(gl.BLEND)
        self.ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
        self.vao.render(vertices=self.count,first=n)
        self.ctx.disable(gl.BLEND)

def fieldcode(text,begin,end,replace):
    a=text.index(begin)
    b=text.index(end,a+len(begin))
    return text[:a]+replace+text[b:]

class Lantern:
    def __init__(self,w):
        super().__init__(w)
        self.body=Translucent(self.c,self.body,Lantern.last)
    def sources(self):
        v,g,a,h=super().sources()
        v=swap(v,' if(kind==75.||kind==76.)gl_Position.z-=.002;','')
        g=swap(g,'if(gap<.15+.026*sin(v*11.+u*.017)&&length(pos-org)<length(toLight))discard;','')
        g=fieldcode(g,'// Reversing the polarity','col=vec4(c,1.);',(S/'wake_light.glsl').read_text('utf8'))
        g=swap(g,'uniform vec3 org, flare;', 'uniform vec3 org, flare, retreat, wakeEnd;')
        g=swap(g,'void main(){','float translucence=1.;\nvoid main(){')
        assert 'col=vec4(c,1.);' in g and 'depth,mode);' in g
        g=g.replace('col=vec4(c,1.);','col=vec4(c,translucence);')
        g=g.replace('depth,mode);','depth,translucence<.999?translucence:mode);')
        v=swap(v,'a+=axis*(center+st.y*width)+vAxis*(side*11.*w+34.*w*lift)+liftAxis*(t*(12.+32.*lift));',
          '''float shear=.53+.16*sin(.015*st.x+.33*b);
          a+=axis*(center*shear+st.y*width*.77)+vAxis*(side*8.*w+17.*w*lift)+liftAxis*t*(6.+17.*lift);''')
        # At first the two points have one root. After the arrest the underside opens.
        g=fieldcode(g,'    vec3 p=texture(marble,vec2(t,v*.33))','}else if(mode==78.',
          '    float flank=side;\n'+(S/'wake_ink.glsl').read_text('utf8'))
        if self.after:
            v=swap(v,'a+=color*(bow+v*width)+other*(shear+arm*(12.+h*6.));',
               'a+=color*(bow*(.72+.17*pass)+v*width*.86)+other*(shear*.75+arm*(9.+h*6.));')
            g=fieldcode(g,'    vec3 gl=texture(etch,vec2(.45*t','}else if(mode>=211.',
             '    float flank=sign(mode-201.5);\n'+(S/'wake_ink.glsl').read_text('utf8'))
        else:
            h=swap(h,breath.source('corona.glsl'),(S/'radiance.glsl').read_text('utf8'))
        assert 'if(impact<' not in g and 'if(gap<.15+' not in g
        return v,g,a,h
    def stage(self,f):
        b=mantle.score(f)
        s=advance(b)
        for name,pt in zip(('flare','retreat','wakeEnd'),path(np.array([s,s-68.,s-154.]))):
            self.geo[name]=tuple(pt)
        for suffix,t in (('',b),('1',b-.03986)):
            for k,val in (('metres',mantle.space(t)),('lead',advance(t))):
                if k+suffix in self.geo:self.geo[k+suffix]=float(val)
        return mantle.Day.stage(self,f)
class High(Lantern,breath.Spark):
    after=False
    make=staticmethod(lambda:route(False))
class Low(Lantern,trill.Plates):
    after=True
    make=staticmethod(lambda:route(True))

def render(which,test):
    name,lo,hi,cls,selected=[
        ('Windlight07',8283,8864,High,[8283,8286,8489,8515,8532,8545,8564,8582,8611,8636,8654,8672,8696,8722,8750,8800,8827,8844]),
        ('Refrain07',8864,9338,Low,[8864,8878,8895,8912,8940,8976,8999,9022,9059,9090,9119,9127,9134,9138,9146,9166,9220,9336])][which]
    stage=cls(960 if test else 1920)
    if test:tile([(f,stage.render(f)) for f in selected],name+'T',416,3)
    else:
        encode(name,lo,hi,(stage.render(f) for f in range(lo,hi)),keys=tuple(i for i in (8490,8565,8845,8968,9126,9198,9325) if lo<i<hi))
        check(name,lo,hi,selected)
    stage.c.release()
if __name__=='__main__':
    for n in sys.argv[2:]:render(int(n),sys.argv[1]=='test')
