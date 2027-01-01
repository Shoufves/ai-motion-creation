"""F10110 .. F10530 / fine brake adjustment. No change to musical time or B1."""
from silverleaf import *

def gates(times,start,end):
    a=((times-start)/.79).clip(0,1)
    b=((end-times)/.79).clip(0,1)
    u=np.minimum(a,b)
    return u*u*(3.-2.*u)
def breath(rig,second):
    t=np.arange(0.,141.011,.05)
    source=rig.view(t+rig.first)
    increments=np.diff(source,axis=0)
    for j,(a,b,force) in enumerate([(12.74,17.14,.54),(48.62,52.89,.54),(65.87,70.2,.56),
                           (71.91,75.14,.39),(82.57,86.32,.55),(104.88,108.92,.52),(123.49,126.32,.31)]):
        force*=([.84,1.06,.73,1.08,.8,1.09,.92] if second else [1.,.94,1.,.84,1.,.94,.97])[j]
        v=t[:-1]+.025
        lock=gates(v,a-.27,b+.31)*force
        shoulder=np.maximum(0.,np.sin((v-b)/4.45*np.pi))*((v>b)&(v<b+4.45))
        for k in range(6):
            original=increments[:,k]
            brake=original*lock*[.67,.69,1.,.26,.28,.43][k]
            original-=brake
            original+=brake.sum()*shoulder/shoulder.sum()
    rig.view=CubicSpline(t+rig.first,np.vstack([source[0],source[0]+np.cumsum(increments,axis=0)]))

def bolster(rows,second):
    result=[]
    for k,w,aspect,depth,turn,n,keys in rows:
        # Pause the recoil by entraining the flower and one urban engraving, not the entire print.
        keys=np.array(keys,dtype='f8')
        if k==31:
            keys[:,1]+=np.array([0.,0.,-.035,.135,.257,.184,-.02])
            keys[:,2]-=np.array([0.,.0,.025,.095,.072,.015,0.])
        if k==21:
            keys[:,1]+=np.array([0.,0.,-.025,.033,.289,.25,.023,0.])
            keys[:,3]+=.059
        if k==20:
            keys[:,1]-=np.array([0,.041,.187,.236,0])
        if k==24 and n==0:
            keys[:,1]+=np.array([0.,0.,-.057,.052,.256,.166,.001])
            keys[:,3]-=.107
        if k==25 and n==0:
            keys[:,1]+=np.array([0.,-.09,-.06,.128,.17,.038])
            keys[:,3]-=.04
        if k==29:
            keys[:,2]-=.46
            w*=.89
        if second and k==30:
            keys[:,1]-=.38
            keys[:,3]-=.213
            w*=.92
        result.append((k,w,aspect,depth,turn,n,keys))
    return compileflight(result)
class Poise(Seed):
    def __init__(self,w):
        super().__init__(w)
        self.a=bolster(g1,False)
        self.b=bolster(g2,True)
        breath(self.rig1,False)
        breath(self.rig2,True)
        self.screen=self.screen.replace('    vec4 eye=texture(Lid,uv);',read('aerie.glsl')+'\n    vec4 eye=texture(Lid,uv);')
        self.ink=self.ink.replace('    float danger=',read('breaktype.glsl')+'\n    float danger=')
    def filament(self,mesh,t,f,second):
        def loose(k,z,x,y,w,angle,scale,id):
            d=f-z*7.44-36.
            tip=1 if id%2 else -1
            swing=smooth(-14.,21.,d)
            if d> -30:
                x+=tip*(swing-.42)*.176
                y-=.08*swing
                angle+=tip*(swing-.46)*1.19
            mesh(k,z,x,y,w,angle,scale,id=id)
        super().filament(loose,t,f,second)
if __name__=='__main__':run(Poise)
