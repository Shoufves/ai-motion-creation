from poise import *
class Waft(Poise):
    def __init__(self,w):
        super().__init__(w)
        # Preserve the underlying dolly; let the loose sheets overtake the braking camera.
        sprig=points([[53,0.,0.,0.,0.],[62,.063,-.028,-.043,-.019],
            [72,.193,-.10,-.096,-.058],[79,.326,-.134,-.261,-.092],
            [88,.469,-.257,-.391,-.12],[94,.58,-.369,-.496,-.142],
            [108,.42,-.49,-.68,-.198],[124,.14,-.55,-.71,-.22]])
        slip=points([[51,0.,0.,0.,0.],[63,-.12,.02,.08,.026],[73,-.20,.1,.23,.077],
            [83,-.41,.14,.38,.119],[99,-.45,.26,.61,.22],[115,-.34,.33,.74,.29]])
        sky=points([[89,.0,.0,.0,.0],[99,.16,.07,.08,.052],[105,.21,.104,.17,.091],
                    [110,.35,.17,.241,.135],[125,.24,.31,.387,.19]])
        for route in (self.a,self.b):
            for j,(kind,w,asp,d,p,n,curve) in enumerate(route):
                mod=sprig if kind==31 or (kind==25 and n==0) else slip if kind in (20,26) and n==1 else sky if kind in (19,30) else None
                if mod is None:continue
                def path(f,src=curve,add=mod,k=kind):
                    return src(f)+at4(add,f)*(.61 if k in (25,26) else 1.)
                path.x=curve.x
                route[j]=(kind,w,asp,d,p,n,path)
    def filament(self,mesh,t,f,second):
        def breeze(k,z,x,y,w,a,h,id):
            if id in (5,6,8,9):
                side=1 if id%2 else -1
                b=smooth(-14.,13.,f-{5:66,6:83,8:99,9:108}[id])
                y+=side*(b-.46)*.428
                x-=.28*(b-.23)
                z-=.24*b
                a+=.67*b
            mesh(k,z,x,y,w,a,h,id=id)
        super().filament(breeze,t,f,second)
if __name__=='__main__':run(Waft)
