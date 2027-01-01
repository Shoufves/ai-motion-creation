"""Freefall: calibrated Mneme -> single forward ride -> actual centre window of the bell."""
from headlong import *
from vesper import hitch
from bays import glazing

recoil=spline([
 [10794.,0.,0.,20.70,.0,0.,0.,0.],
 [10795.,.0,-.002,19.48,.0,0.,0.,0.],
 [10797.,.002,-.014,12.06,-.002,0.,0.,0.],
 [10800.,-.008,-.041,5.18,-.01,.021,.031,.006],
 [10803.,-.049,-.058,2.94,-.031,.043,.088,.021],
 [10806.,-.119,-.079,2.12,-.075,.068,.14,.048],
 [10809.,-.18,-.095,1.665,-.127,.086,.13,.077],
 [10812.,-.20,-.072,1.6,-.183,.099,.01,.133],
 [10817.,-.24,.049,1.183,-.27,.10,-.11,.18]])

def reveal(f):
    if f>=10809:return hitch(f)
    v=recoil(f)
    cx,cy,m,angle,yaw=v[:5]
    # Project the registered arch spring into exactly the same landmark as on the forward path.
    spring=-.1583
    dx=1.777778*(.481-.486)+.022*smooth(-.066,-.81,spring)-yaw*.246
    point=m*np.array([dx*cos(angle)-spring*sin(angle),dx*sin(angle)+spring*cos(angle)])
    v[:2]-=point
    return v*(1.-smooth(10803.,10809.,f))+hitch(f)*smooth(10803.,10809.,f)

class Steeple(FallPass,Trace):
    def words(self):
        if hasattr(self,'voices'):return
        strokes=read('cantus.frag')
        strokes=strokes.replace('float w=min(size*.027,.004);','float w=min(size*.032,.0042);')
        strokes=strokes.replace('c=mix(c,bg,edge*show*.93);', '''if(id>=13&&id<=17||id==4){
        float wet=ss(.34,.71,lum(textureLod(View,uv,3.).rgb));
        float rim=glyph(q-vec2(.002,.0011),id,vec2(0.),size);
        c=mix(c,shadow,rim*wet*show);
        c=mix(c,shadow,edge*show*(.91+.09*wet));
    }else c=mix(c,bg,edge*show*.93);''')
        self.voices=self.shore+strokes
    def belltower(self):
        if hasattr(self,'overture'):return
        self.plunge_init()
        self.upload('Pendulum',knock(art/'Angelus.png'))
        self.upload('Hollows',glazing())
        self.tex['Flame']=self.tex['Gentian']
        if 'Underside' not in self.tex:self.upload('Underside',knock(art/'Underside.png'))
        self.upload('Gem',rgb(art/'Angelus.png')[750:906,692:970])
        # Reuse the actual endpoint shader at identical scale. At distance it is simply the glazing.
        shader=read('bell.frag')
        frame=read('meridian.frag').split('void main(){')[0]
        frame=frame.replace('uniform vec3 loc,bx,by,bz,last;','')
        shader=shader.replace('    return mix(c,sky,ss(10794.,10809.,f));','    return sky;')
        shader=shader.replace('vec2(.023,-.054)+h/(m*.165)','vec2(.0,-.02)+h/(m*.166)')
        shader=shader.replace('length(gem-vec2(.023,-.054))','length(gem-vec2(.0,-.02))')
        shader=shader.replace('    if(f>10880.){',read('tabernacle.glsl')+'\n    if(f>10880.){')
        shader=shader.replace('if(f<10799.){','if(false){')
        shader=shader.replace('    cup=mix(face,cup,ss(10795.,10801.,f));','    cup=mix(blueink,face,ss(.358,.293,inner));')
        self.overture=self.shore+frame+shader
    def chime(self,f):
        self.surface.use()
        v=reveal(f)
        self.run('church',self.overture,f=float(f),W=float(self.w),rest=vec(v[:4]),sweep=vec(v[4:]),load=(0.,0.))
    def struck(self,f):
        self.belltower()
        if self.w<736:
            self.chime(f)
            return
        n=9 if f<10811 or 10930<f<10948 else 4
        k=np.zeros((self.h,self.w,4),np.float32)
        for dt in np.linspace(-.109,.109,n):
            self.chime(f+dt)
            k+=np.frombuffer(self.surface.read(components=4,alignment=1),np.uint8).reshape(k.shape)
        self.texture.write(np.rint(k/n).astype('u1').tobytes())
    def render(self,f):
        if f<10531:return super().render(f)
        if f<10795:
            a=self.ride(f)
            if f<10714:return a
            self.texture.write(np.dstack((a,np.full(a.shape[:2],255,'u1'))).tobytes())
        else:self.struck(f)
        self.words()
        self.texture.build_mipmaps(max_level=6)
        self.target.use()
        self.run('sounding',self.voices,f=float(f),W=float(self.w))
        return self.read()

if __name__=='__main__':run(Steeple)
