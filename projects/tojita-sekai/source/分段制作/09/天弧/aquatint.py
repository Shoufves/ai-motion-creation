"""09 / copper-plate variations. Leave the sightline and B1 shutter untouched."""
from buoyancy import *

lift2={
 2.09:points([[10389,2.21,.0,.0,.0],[10408,2.046,0.,0.,-.07],[10416,2.09,.05,-.06,-.01],
                 [10423,2.67,.18,-.16,.17],[10429,3.3,.32,-.19,.22],[10448,3.56,.43,-.26,.38]]),
 5.32:points([[10414,5.24,-.21,.17,.13],[10427,4.85,-.27,.03,.03],
              [10440,4.27,-.17,-.12,-.11],[10458,4.45,.22,-.41,-.21]]),
 6.676:points([[10415,6.96,.01,-.1,.04],[10440,6.58,-.07,.22,.05],[10451,7.21,-.33,.23,.17],
               [10462,7.74,-.49,.12,.29],[10476,7.88,-.79,.2,.38],[10504,7.83,-.85,.28,.82]]),
 9.32:points([[10450,10.,-.07,.12,.25],[10462,9.34,0.,.05,-.15],[10475,8.87,.27,-.17,-.25],
              [10496,9.11,.66,-.41,-.41]]),
 11.52:points([[10460,11.5,.01,.18,.11],[10482,11.41,.07,.12,.23],[10491,12.81,.13,-.06,.26],
             [10498,13.01,.27,-.19,.31],[10516,13.2,.42,-.39,.48]]),
 14.72:points([[10485,14.72,-.21,.35,-.37],[10496,14.28,-.39,.11,-.25],
             [10510,14.19,-.04,-.07,-.17],[10529,14.15,.19,-.11,-.04]]),
 16.31:points([[10496,16.31,-.1,-.01,.1],[10510,15.61,.09,-.07,-.04],[10521,17.,.27,-.19,-.26],
               [10532,17.8,.41,.03,-.42]])}
nightplate=read('airspace.frag').replace('    return min(c,1.);',read('dialect.glsl'))
class Mazarine(Weightless):
    def __init__(self,w):
        super().__init__(w)
        self.upload('Gentian',knock(art/'Gentian.png'))
        ink=self.common+read('intaglio.glsl')
        self.airspace=ink+read('fall.glsl')+nightplate
        self.turn=ink+read('fall.glsl')+nightplate.split('void main()')[0]+read('negative.frag').split('void main()')[0].replace('uniform sampler2D Gorge,Fjords;','uniform sampler2D Gorge;')+read('umbra.frag')
        v=read('pages.vert').replace('    vec3 world=',read('inertia.vert')+'\n    vec3 world=')
        for i in range(2):
            add=read('fossil.glsl') if i else read('inertia.glsl').replace('return vec4(base,1.)*reach*',read('river.glsl')+'\n        return vec4(base,1.)*pierce*reach*')
            sub='if(mode>=24)outInk=fossil();' if i else 'if(mode>=13)outInk=inert();'
            frag=read('pages.frag').replace('float lineAt(',read('folio.glsl')+'\n'+add+'\nfloat lineAt(')
            frag=frag.replace('    pixel=outInk*ss','    '+sub+'\n    pixel=tintplate(outInk)*ss')
            prog=self.c.program(vertex_shader=v,fragment_shader=ink+frag)
            a,b=grid(self.c)
            vao=self.c.vertex_array(prog,[(a,'2f','xy')],b)
            if i:self.axes,self.sheet2=prog,vao
            else:self.p,self.vao=prog,vao
    def reliefs(self,mesh,t):
        if self.second:return self.rise(mesh,t,self.frame_now)
        f=self.frame_now
        def strata(k,z,x,y,w,angle=0,aspect=.5625,depth=0,turn=0,id=0):
            if k==4:
                mesh(32,z-.38,x-.6,y-.012,w*1.44,angle,.57,.35,-.53,0)
                mesh(4,z,x,y,w,angle,aspect,depth,turn,id)
            elif k==19:
                mesh(31,z-.23,x+.34,y-.028,w*.838,angle-.25,.621,-.25,.179,0)
            elif k==20:
                mesh(33,z-.23,x-.07,y+.173,w*1.35,angle+.043,.473,-.29,.51,1)
                mesh(20,z,x+.17,y+.066,w,angle,aspect,depth,turn,id)
            elif k==7:
                mesh(32,z,x+.334,y+.18,w,angle,.49,depth,turn,0)
            elif k==8:
                mesh(33,z,x+.36,y+.12,w*1.48,angle,.51,-.36,.42,0)
            elif k==6:
                mesh(32,z,x-.46,y+.29,w*1.44,angle,.52,depth,turn,2)
            elif k==22:mesh(19,z,x+.24,y+.25,w,angle,.531,depth,turn,id)
            elif k==9:mesh(33,z,x-.13,y+.09,w*1.51,angle+.35,.42,depth,turn,id)
            elif k==23:
                mesh(32,z-.61,x-.12,y+.09,w*1.66,angle-.02,.54,-.32,.46,0)
                mesh(23,z,x,y,w,angle,aspect,depth,turn,id)
            else:mesh(k,z,x,y,w,angle,aspect,depth,turn,id)
        super().reliefs(strata,t)
    def rise(self,mesh,t,f):
        def rock(k,z,x,y,w,angle=0,asp=.5625,d=.0,p=.0,n=0):
            if k!=11 and z in lift2:
                z,dx,dy,bank=at4(lift2[z],f)
                x+=dx;y+=dy;angle+=bank
            else:
                drift=(f-10390.-6.84*z)
                u=smooth(-14.,22.,drift)
                v=smooth(-7.,34.,drift)
                y+=.16*u-.32*v
                angle+=(u-.5)*(.46 if k!=11 else 2.67)*(-1 if n%2 else 1)
                x+=(-.13 if k!=11 else .34)*u
                z+=.17-.66*u if n%2 else .49*v
            if k==28 and n==1:k=32;asp=.57;x+=.38
            if k==30:k=31;w*=.89;asp=.63;y-=.21
            mesh(k,z,x,y,w,angle,asp,d,p,n)
        rock(26,1.28,-.58,-.82,4.14,.18,.37,.18,-.5)
        rock(24,2.09,.06,.055,3.28,-.17,.505,.14,-.43)
        rock(5,3.41,.84,.36,4.52,.52,.32,.32,.65,1)
        rock(28,4.21,-.99,.439,4.81,-1.09,.26,-.36,.29)
        rock(27,5.32,1.38,.12,4.61,.71,.33,.27,-.69)
        rock(25,6.676,.51,-1.23,5.42,-.064,.36,.23,.42)
        rock(26,7.58,-.22,.91,4.84,-.29,.37,-.46,.13,1)
        rock(5,8.62,1.,-.51,3.8,.71,.32,-.24,.81)
        rock(29,9.32,-1.18,-.21,4.43,-.86,.51,.26,.22)
        rock(28,10.38,1.38,.13,4.84,.98,.42,-.38,-.67,1)
        rock(30,11.52,.69,-.63,4.06,.43,.57,.25,-.37)
        rock(27,13.,-.71,.91,4.59,-.26,.44,-.46,.35,1)
        rock(24,14.72,-.53,-.94,4.55,2.83,.52,.22,-.67,1)
        rock(25,16.31,.36,1.06,6.64,.47,.36,-.26,-.58,1)
        rock(26,17.79,-.28,-.89,6.7,-.26,.38,.16,-.79,2)
        rock(28,19.07,1.1,.31,5.73,-1.13,.32,.67,.65)
        for i,(z,x,y,w) in enumerate([(1.44,-.48,.41,.14),(1.97,.39,.38,.21),(3.84,-.21,-.32,.21),
                (4.26,-.58,-.19,.25),(6.12,-.35,.4,.16),(7.07,.49,-.32,.31),(9.13,.24,-.23,.16),
                (10.34,-.43,.15,.21),(12.2,-.42,-.08,.19),(12.82,-.44,-.12,.13),(14.87,.28,.17,.26),
                (15.41,.48,.13,.16),(16.63,-.5,-.38,.12),(17.13,.53,.27,.32),(18.23,.72,-.31,.22)]):
            rock(11,z,x,y,w,1.2*i,1.,n=i)

if __name__=='__main__':run(Mazarine)
