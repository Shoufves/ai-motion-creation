from frame import *
import orbit

# Absolute attack and release pairs; the second attacks include breaths and high-frequency cut-ins.
pairs=np.array([[10109.82,10114.21],[10127.45,10131.87],[10145.,10149.32],[10162.55,10166.96],
                [10180.18,10184.42],[10197.67,10202.02],[10215.24,10219.68],[10232.85,10237.25]])
def thrust(f):
    travel=pressure=release=0.
    for i,(a,b) in enumerate(pairs):
        if f<a-.55:break
        u=smooth(a-.55,a+.55,f)*(1.-smooth(b-.25,b+2.6,f))
        pressure+=u
        t=ramp(b-.47,b+12.,f)
        release+=(1.-smooth(b+.75,b+7.45,f))*smooth(b-.42,b+.75,f)
        travel+=(.92,1.26,.85,1.36,.85,1.,1.06,1.3)[i]*(.2*t+.8*(1-(1-t)**3))
    return travel,pressure,release

# time, bank, horizon height, sun position, limb axis and transverse drift
tumble=spline([[10110,-.22,.36,-.4,.0,.0],[10140,-.39,.17,-.49,.055,.0],
               [10163,-.17,.066,-.17,.1,.0],[10199,.61,-.092,.53,.18,.0],
               [10226,.86,.04,.67,.12,.0],[10250,.22,.11,-.21,.12,.0]])
lidmotion=spline([[10110,0,0,1,0,0],[10129,.04,-.09,.88,-.07,-.13],
                  [10148,.12,-.12,.74,-.11,-.4],[10164,.26,-.06,.65,-.01,-.55],
                  [10185,.265,.055,.565,.21,-.23],[10205,.058,.072,.51,.45,.13],
                  [10228,-.043,.056,.43,.37,.15],[10250,0,.015,.414,.04,.02]])
def knock(path):
    p=np.array(Image.open(path))
    if p.shape[2]==4:return rgba(path)
    k=p.max(axis=2)
    a=np.clip((k.astype(float)-5)*6,0,255).astype('uint8')
    return np.dstack([np.minimum(a[:,:,None],p),a])
def textmask():
    chars='まだ境界の上飛ぼう二対翼でさよなら鐘鳴して閉じた世へ'
    page=Image.new('L',(2048,2048))
    draw=ImageDraw.Draw(page)
    font=ImageFont.truetype(str(base/'01/Final03/Film/fonts/NotoSerifJP-Bold.otf'),219)
    for i,c in enumerate(chars):
        l,t,r,b=draw.textbbox((0,0),c,font)
        draw.text((128+i%8*256-(r+l)/2,128+i//8*256-(t+b)/2),c,255,font)
    return np.array(page)
class Limb(Plate):
    def __init__(self,w):
        super().__init__(w)
        for name in ['Lid','Loam','Coves','Bloom','LastDe','Stratum','Nebula','Flurry','Perigee','Fjords','Gorge']:
            self.upload(name,np.asarray(Image.open(art/(name+'.png'))))
        self.upload('Letters',textmask())
        for name in ('Banks','Needles','Wakes','Spindle','Lilt','Sail'):
            self.upload(name,knock(art/(name+'.png')))
        self.common=read('field.glsl')+read('flight.glsl')
        self.asc=self.common+read('ascend.frag')
        self.cant=self.common+read('cantilevers.frag')
        self.tension=self.common+read('backspin.frag')
    def shot(self,f):
        def vec(p):return tuple(map(float,p))
        self.target.use()
        if f>=10249.6:
            beat=np.array([10250.,10268.,10285.,10303.,10321.,10338.,10356.,10373.,10391.])
            i=min(7,max(0,beat.searchsorted(f,side='right')-1))
            phase=float((f-beat[i])/(beat[i+1]-beat[i]))
            self.run('cant',self.cant,f=float(f),phase=phase,beat=int(i),W=self.w)
            return self.read()
        return orbit.path(self,f)
        t,k,r=thrust(f)
        ft=10110+(f-10110)*.032+15.76*t
        a,b,e,g,h=tumble(ft)[:5]
        x,y,w,tilt,yaw=lidmotion(ft)
        self.run('asc',self.asc,f=f,cam=vec([a,b,e,g]),air=vec([t,k,r,ft-10110]),
                 pivot=vec([x,y,w,tilt]),yaw=float(yaw),W=self.w)
        return self.read()
    def render(self,f):
        if f==10110:return self.shot(f)
        count=11 if f in (10134,10151,10152,10153,10169,10170,10171,10172,10185,10186,10203,10204,10205,10221,10238) else 5
        if f<10250:count=orbit.shutter(f)
        else:count=12 if min(abs(f-g) for g in [10268,10285,10303,10321,10338,10356,10373,10391])<=5 else 6
        return np.rint(np.mean([self.shot(f+d) for d in np.linspace(-.143,.143,count)],axis=0,dtype='f4')).astype('uint8')
if __name__=='__main__':run(Limb)
