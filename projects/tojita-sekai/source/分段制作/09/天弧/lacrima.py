"""B2: a single volume unfolds into the world. Angles and impacts are absolute."""
from vesper import *
# Time, centre, volume radius, roll, squeeze, neck length. All units are viewport heights.
mass=spline([
 [10530,-.079,.106,.001,0.,1.,.003],[10531,-.079,.119,.037,.012,1.04,.054],
 [10533,-.115,.194,.168,.084,1.04,.25],[10536,-.144,.237,.349,.222,1.06,.58],
 [10540,-.217,.221,.482,.326,1.05,.865],[10548,-.153,.148,.574,.381,1.04,.914],
 [10557,.032,.053,.624,.207,.993,1.04],[10564,.126,.068,.49,-.062,.885,.95],
 [10567,.227,.083,.312,-.243,.72,.77],[10570,.244,.021,.211,-.42,.64,.535],
 [10574,.124,-.07,.166,-.718,.77,.297],[10577,.004,-.136,.141,-.966,1.,.156],
 [10581,-.287,-.136,.243,-1.053,1.031,.195],[10584,-.428,-.083,.541,-1.149,1.092,.229],
 [10588,-.471,.022,.681,-1.232,1.105,.246],[10595,-.311,.129,.641,-1.621,.913,.335],
 [10599,-.046,.067,.247,-2.47,.59,.47],[10601.7,.489,.112,.584,-3.926,1.32,.232],
 [10605,.492,.096,.69,-4.11,1.231,.281],[10610,.369,.087,.596,-4.24,1.104,.353],
 [10618,.153,.064,.481,-5.356,.933,.513],[10623,-.037,.002,.413,-5.83,.51,.643],
 [10628,-.09,-.013,.201,-5.932,.53,1.34],[10631,-.113,.003,.117,-5.948,.328,1.46],
 [10635,-.124,.011,.055,-5.982,.213,1.57],[10637,-.119,.009,.026,-6.008,.193,1.66]])
# Drive every impact from the nearest measured onset. Never derive a new beat from the last rounded one.
timecode=np.array([10531.42,10540.24,10549.,10557.8,10566.51,10575.39,10584.1,10592.97,
                   10601.62,10610.46,10619.19,10628.01,10636.81,10645.68,10654.4,10663.2,
                   10672.0,10680.76,10689.5,10698.29,10707.02,10715.89,10724.53,
                   10733.4,10742.12,10750.98,10759.7,10768.5,10777.3,10786.1,10794.91])
upbeats=np.array([10535.6,10544.6,10553.4,10562.2,10570.9,10579.7,10588.5,10597.3,
                  10606.,10614.9,10623.6,10632.4,10641.2,10650.,10658.7,10667.6,10676.3,
                  10685.1,10693.9,10702.6,10711.4,10720.1,10729.1,10737.8,10746.5,
                  10755.3,10764.1,10772.9,10781.7,10790.5])
def contour(f,points):
    # Each pulse has precontact, rise, ring and decay. The projected travel keeps its base speed.
    dt=f-points
    drive=np.clip((dt+.84)/3.64,0,1)
    force=np.exp(-np.maximum(0,dt-.19)*.539)*np.clip((dt+.77)/.96,0,1)
    return float(np.sum(1.-(1.-drive)**3)),float(np.sum(force))

class Lacrima(Vesper):
    def setup(self):
        if self.prepared:return
        super().setup()
        for name in ('Vitreum','Watershed','Pliocene','Typhoon','Nocturne'):
            self.upload(name,knock(art/(name+'.png')) if name=='Typhoon' else rgb(art/(name+'.png')))
        self.well=self.common+read('intaglio.glsl')+read('silver.glsl')
        self.stage1=self.well+read('meniscus.frag')
    def paint(self,f,v):
        k=mass(min(10637.,f))
        self.run('meniscus',self.stage1,bulb=vec(k[:4]),strand=vec(k[4:]),**v)
    def raw(self,f):
        self.surface.use()
        v=dict(f=float(f),W=float(self.w),hit=(*contour(f,timecode),*contour(f,upbeats)))
        self.paint(f,v)
        return np.frombuffer(self.surface.read(components=4,alignment=1),np.uint8).reshape(self.h,self.w,4)
    def sampled(self,f):
        n=4 if self.w<950 else 8
        fast=any(a<=f<=b for a,b in [(10531,10535),(10580,10586),(10598,10604),(10626,10640),(10722,10731),(10777,10790)])
        if not fast:n=max(2,n//2)
        amount=.186 if fast else .144
        if self.w<740:n=2
        acc=np.zeros((self.h,self.w,4),'f4')
        for dt in np.linspace(-.5*amount,.5*amount,n):acc+=self.raw(f+dt)
        return np.rint(acc/n).astype('uint8')[:,:,:3]
    def render(self,f):
        if f<10531 or f>10794:return super().render(f)
        self.setup()
        return self.sampled(f)

if __name__=='__main__':run(Lacrima)
