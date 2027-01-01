"""Clock for the lens; independent conserved flight for sheets in the air."""
from poise import *

# Integrated lateral displacement, azimuth, pitch, roll; leave the vertical track itself unchanged.
timebank1=[[0,0,0,0,0,0],[14,-.02,.005,.41,.01,-2.1],[23,-.055,.006,2.15,1.1,-5.2],
 [34,.038,-.064,-5.6,5.74,-21.],[43,.27,-.16,-15.,7.9,-26.],[54,.53,-.14,-22.,3.,-1.],
 [66,.73,.14,-14.,-4.9,52.],[75,.64,.317,3.4,-8.,84.],
 [84,.41,.382,17.4,-5.1,94.],[94,.015,.26,24.,3.,111.],[100,-.22,.14,22.,9.,119.],
 [110,-.59,-.163,4.,16.1,94.],[121,-.41,-.19,-20.,5.,34.],[133,.15,.09,-23.,-6.,-15.],[141,.448,.14,-11.,-3.,-24.]]
timebank2=[[0,0,0,0,0,0],[15,.011,-.016,-.5,.61,3.4],[27,.101,-.12,-2.5,3.4,13.],
 [38,.029,-.242,7.,5.,18.],[51,-.382,-.296,20.,.65,-9.],[62,-.773,-.07,21.,-9.,-46.],
 [75,-.904,.203,2.,-11.,-80.],[83,-.682,.215,-11.,-5.,-94.],
 [94,-.392,.067,-22.,5.,-123.],[108,.41,-.256,-20.,11.5,-184.],
 [119,.721,-.202,4.,5.8,-207.],[132,.283,.254,22.,-8.3,-191.],[141,-.187,.42,17.,-7.,-157.]]
ts=np.arange(-18.,161.001,.125)
def drift(rows):
    r=np.array(rows)
    m=CubicSpline(r[:,0],r[:,1:],bc_type='clamped')(np.clip(ts,0,141))
    m[:,2:]=np.deg2rad(m[:,2:])
    m=gaussian_filter1d(m,15.,axis=0)
    return CubicSpline(ts,m)
def coast(second):
    curve=run2 if second else run1
    # Distance between turns, not the brake keys. The field mass continues through a lens hold.
    nodes=[0,6.,16.2,31.4,46.,61.,76.5,93.,109.,124.,141.]
    samples=curve(nodes)
    return PchipInterpolator(nodes,samples)
turns=[drift(timebank1),drift(timebank2)]
free=[coast(False),coast(True)]
def stabilize(curves,second):
    ensemble=[]
    for i,(k,w,a,d,p,n,path) in enumerate(curves):
        zeta=np.array([at4(path,t)[0] for t in ts])
        s=free[second](ts.clip(0.,141.))
        D=s-zeta
        vel=.28+.14*((3*i+1)%4)
        if k in (31,21,24,25):vel=.31
        D=gaussian_filter1d(np.maximum.accumulate(D-vel*s)+vel*s,20.)
        # Uniform easing across the stop for heavy petals, lighter ink retreats more quickly.
        slope=1. if k==12 else [.91,1.19,.91,1.04,1.21,.88,1.09][i%7]
        D+=.49*(slope-1.)*np.tanh(1.68*D)
        depth=PchipInterpolator(ts,D)
        inertia=[3.,-2.,13.,4.,9.,0.,9.,2.,6.,2.,1.,1.,.0]
        lag=inertia[i%len(inertia)] if not second else [7.,14.,-1.,2.,1.,13.,7.,0.,3.,8.,2.,10.,14.,5.,0.][i]
        ensemble.append((k,w,a,d,p,n,path,depth,lag))
    return ensemble
def spin(a):
    return np.array([[cos(a),sin(a)],[-sin(a),cos(a)]])
class Drift(Poise):
    def __init__(self,w):
        super().__init__(w)
        self.choir=[]
        self.ink=self.ink.replace('float limit=.104','float limit=.066').replace('cut*carry*ss(.14,.71,l)','cut*carry*ss(.24,.84,l)*.67')
        self.ink=self.ink.replace('        aa+=key*glyph(p,glyphId,r,width);','''        float hit=glyph(p,glyphId,r,width);
        if (i==3) hit=max(hit,glyph(p-vec2(0.,.00135),glyphId,r,width));
        aa+=key*hit;''')
        for second,rig in enumerate([self.rig1,self.rig2]):
            t=ts.clip(0,141)+rig.first
            keep=rig.view(t)[:,2]
            v=turns[second](ts)
            rig.view=CubicSpline(ts+rig.first,np.column_stack([v[:,:2],keep,v[:,2:]]))
            self.choir.append(stabilize(self.b if second else self.a,second))
        self.echo=points([[22,0.,0.],[36,-.06,.03],[48,-.17,.08],[64,-.166,.084],
                          [79,-.29,.111],[95,-.24,-.04],[108,-.083,-.28],[135,.43,-.45]])
    def draw(self,f,t,eye):
        # The sky uses the pinched longitudinal travel. Foreground plates get a ballistic z track.
        second=int(self.second)
        sf=f-(10390 if second else 10109)
        u=free[second](sf)
        lateral=turns[second](sf)
        G=np.array([eye['right'],eye['down'],eye['gaze']])
        cam=np.array(eye['camera'])
        eye2=dict(eye,s=float(u))
        stage=np.r_[lateral[0:2],-u]
        pr=self.p
        slot=0
        for key,v in self.tex.items():
            if key in pr:v.use(slot);pr[key].value=slot;slot+=1
        for key,v in dict(eye2,f=float(f),W=float(self.w)).items():
            if key in pr:pr[key].value=v
        self.c.enable(gl.BLEND)
        self.c.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
        def sheet(k,z,x,y,w,angle=0.,aspect=.5625,depth=0.,turn=0.,id=0,flight=None,lag=0):
            dz=u-z if flight is None else float(flight(sf))
            if dz< -abs(depth)-abs(turn)-1.2 or dz>13.:return
            place,v=self.station(z)
            R=spin(angle)@v[:2]
            center=place+x*v[0]+y*v[1]-stage
            if lag:
                lead=turns[second](sf-lag)
                inertia=lead[4]-lateral[4]

                G1=basis3(lead[2],lead[3],lateral[4]+.81*inertia)
                V=G1@center
                orient=R@G1.T

                if k==31:
                    # The flower hangs in the top right before the horizon turns past it.
                    V[:2]+=at4(self.echo,sf)
                    V[1]-=.09*smooth(53.,75.,sf)
                if second and k==24 and id==0:
                    V[1]-=.161*smooth(26.,53.,sf)
                if second and k==26 and id==1:
                    V[1]+=1.12*(1.-smooth(82.,112.,sf))
                    V[0]+=.28+.19*smooth(70.,90.,sf)
                    w*=.81
                if second and k==32:
                    V[1]-=.195*(1.-smooth(94.,119.,sf))
                R=orient@G
            else:V=G@center
            if flight is not None:V[2]=dz
            elif k<13 or k>18:V[2]=dz
            if k in (13,14,15,16,17,18,3):
                # At the origin the paper spreads beyond the frame. Keep the actual perspective tilt.
                V=G@center
            if k==12:V[0]*=.52
            args=dict(mode=k,n=id,origin=vec(cam+V@G),gu=vec(R[0]*w),gv=vec(R[1]*w*aspect),
                      normal=vec(np.cross(R[0],R[1])),bend=vec([depth,turn,dz]))
            for key,val in args.items():
                if key in pr:pr[key].value=val
            self.vao.render()
        self.frontispiece(sheet,u,f)
        for k,w,aspect,d,p,n,keys,path,lag in self.choir[second]:
            if sf<keys.x[0]-9 or sf>keys.x[-1]+45:continue
            z,x,y,angle=at4(keys,sf)
            sheet(k,z,x,y,w,angle,aspect,d,p,n,path,lag)
        self.filament(sheet,u,sf,second)
        self.c.disable(gl.BLEND)
if __name__=='__main__':run(Drift)
