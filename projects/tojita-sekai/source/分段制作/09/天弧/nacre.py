"""Nacre: laminate prints pulled off the gentian and the lunar seed. Uses the Airborne world."""
from airborne import *

def borrow(x,centers,widths,gain):
    # Speed borrowed from both shoulders, with zero change in distance at each end.
    delta=np.zeros_like(x)
    for center,w in zip(centers,widths):
        a=((x-center)/w).clip(-1.,1.)
        delta+=w*a*(1.-a*a)**3
    return x+delta*gain

def sharper(rig,second):
    t=ts.copy()
    f0=rig.first
    vals=rig.view(borrow(t,[36,62,91,118] if not second else [42,64,99,124],
                         [12,15,12,16],.062)+f0)
    vals[:,2]=rig.view(borrow(t,[27,56.1,78,91,112.8,130],[8,3.3,3.2,4.4,3.4,4.],.066)+f0)[:,2]
    rig.view=CubicSpline(f0+t,vals)

def engrave(lines,second):
    out=[]
    for item in lines:
        k,w,a,d,p,n,path,depth,lag=item
        out.append(item)
        if (not second and k==31) or (second and k==24 and not n):
            copies=4 if second else 2
            for i in range(copies):
                out.append((k,w,a,d,p,3+i,path,depth,lag))
    return out

class Nacre(Drift):
    def __init__(self,w):
        super().__init__(w)
        self.upload('Choir',knock(art/'Choir.png'))
        self.choir=[engrave(q,i) for i,q in enumerate(self.choir)]
        for j,r in enumerate((self.rig1,self.rig2)):sharper(r,j)
        self.p,self.vao=self.setplate(False)
        self.axes,self.sheet2=self.setplate(True)
        # Contact colour is restricted to the visible type, including the fine two horizontals.
        self.ink=self.ink.replace('cut*carry*ss(.24,.84,l)*.67','cut*carry*ss(.24,.84,l)*min(1.,ink)*.68')
        self.ink=self.ink.replace('hit=max(hit,glyph(p-vec2(0.,.00135),glyphId,r,width))',
            'hit=max(hit,max(glyph(p-vec2(0.,.0018),glyphId,r,width),glyph(p+vec2(0.,.0016),glyphId,r,width)))')
    def setplate(self,second):
        ink=self.common+read('intaglio.glsl')
        orbit=read('inertia.vert')+'\n'+read('peel.vert')
        vert=read('pages.vert').replace('    vec3 world=',orbit+'\n    vec3 world=')
        vert=vert.replace('    vec3 off=world-camera;',read('unfold.glsl')+'\n    vec3 off=world-camera;')
        add=read('fossil.glsl') if second else read('inertia.glsl').replace('return vec4(base,1.)*reach*',
            read('river.glsl')+'\n        return vec4(base,1.)*pierce*reach*')
        layers=read('folio.glsl')+'\n'+add+'\n'+read('peel.frag')+'\n'
        fill='if(mode>=24)outInk=fossil();' if second else 'if(mode>=13)outInk=inert();'
        frag=read('pages.frag').replace('float lineAt(',layers+'float lineAt(')
        frag=frag.replace('    pixel=outInk*ss','    '+fill+'\n    pixel=laminate(tintplate(outInk))*ss')
        frag=frag.replace('texture(LastDe,uv)*ss(1.34,.66,s)','texture(LastDe,uv)*ss(10130.,10119.,f)')
        prog=self.c.program(vertex_shader=vert,fragment_shader=ink+frag)
        a,b=grid(self.c)
        return prog,self.c.vertex_array(prog,[(a,'2f','xy')],b)
if __name__=='__main__':run(Nacre)
