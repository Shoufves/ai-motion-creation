"""End of the falling path, the earthen bell, lettering on its inner face. Stops before the breach."""
from steeple import *
sys.path.insert(0,str(here.parents[1]/'07/铭刻'))
import punch

def northward(p):
    # へ: extend the upward stroke into a twin contour of the world's limb.
    p('M942 143C952 153 959 153 966 146L1004 110Q1025 91 1044 107C1083 140 1115 154 1154 167Q1179 176 1174 191Q1170 202 1144 192C1101 174 1069 146 1036 118Q1024 108 1015 118L979 169Q960 193 942 146Z',.34)
    p('M954 153C969 155 985 127 1017 105L996 125L977 152Q964 162 954 153Z',.41,punch.DEW)
    p('M1061 129Q1128 173 1206 179Q1144 179 1107 163Z',1.75,punch.LIGHT)
    p('M1097 165Q1127 181 1174 191Q1167 204 1124 183Z',1.6,punch.ROSE)
    p('M1016 116L1031 103L1004 141Z',.81,punch.COLD)
    p.cut(punch.star(1148,177,8,12))

def typeset():
    mats=[]
    for i,draw in enumerate((punch.gate,punch.vowel,punch.syllable,punch.world,punch.border,northward)):
        pen=punch.Type(punch.CENTRES[i])
        draw(pen)
        mats.append(cv.resize(pen.mat,(1248,1152),interpolation=cv.INTER_AREA))
    a=punch.Type()
    punch.latin(a)
    return np.vstack((np.hstack(mats[:3]),np.hstack(mats[3:]))),a.mat

class Cadenza(Steeple):
    def inscription(self):
        if hasattr(self,'coda'):return
        self.plunge_init()
        jp,en=typeset()
        self.upload('Names',jp)
        self.upload('English',en)
        self.upload('Vault',rgb(art/'Vault.png'))
        self.coda=read('field.glsl')+read('intaglio.glsl')+read('boundary.frag')
    def proof(self,f):
        self.target.use()
        self.run('inscription',self.coda,f=float(f),W=float(self.w))
        return self.read()
    def render(self,f):
        if f<10929:return super().render(f)
        self.inscription()
        if f<=10947:
            self.struck(f)
            self.texture.build_mipmaps(max_level=6)
        n=1
        if self.w>=960:
            n=5 if f<10956 or 11007<=f<=11062 or f>=11093 else 3
        if n==1:return self.proof(f)
        workset=[self.proof(f+dt) for dt in np.linspace(-.083,.083,n)]
        return np.rint(np.mean(workset,axis=0,dtype='f4')).astype('uint8')

if __name__=='__main__':run(Cadenza)
