"""Journey turned inside out. Camera space is +Z, +Y towards paper bottom."""
from backlight import *
from scipy.interpolate import PchipInterpolator
from math import sin,cos,pi
from functools import lru_cache
D=pi/180
def ease(a,b,t):
    t=min(1.,max(0.,(t-a)/(b-a)))
    return t*t*(3.-2.*t)
def spline(frames):
    points=np.array(frames,float)
    return PchipInterpolator(points[:,0],points[:,1:],axis=0)
def typeplate():
    line='箱の中の世界でその瞳に永遠の欠片を映せるのならば目閉じる日まで'
    dest=Image.new('L',(2048,1024))
    pen=ImageDraw.Draw(dest)
    for i,ch in enumerate(line):
        font=ImageFont.truetype(str(base/'01/Final03/Film/fonts'/('NotoSerifJP-'+('Bold' if ord(ch)>0x3100 else 'Regular')+'.otf')),216)
        a,b,c,d=pen.textbbox((0,0),ch,font=font)
        pen.text((i%8*256+128-(a+c)/2,i//8*256+128-(b+d)/2),ch,255,font=font)
    return np.array(dest)
def clean(path='Transom'):
    pix=Image.open(art/(path+'.png'))
    if 'A' in pix.getbands():
        b=np.array(pix.convert('RGBA'))
        b[:,:,:3]=(b[:,:,:3].astype('f')*b[:,:,3:4]/255.).astype('uint8')
        return b
    a=np.array(pix.convert('RGB'))
    alpha=np.clip((a.max(axis=2).astype('f')-2)/(12 if path=='Suspended' else 24),0,1)
    return np.dstack([a,(255*alpha).astype('uint8')])
class Mesh:
    def __init__(self):self.blocks=[]
    def grid(self,xyz,uv,mode,aux=0):
        x,y,z,u,v,m,k=np.broadcast_arrays(*xyz,*uv,mode,aux)
        data=np.stack((x,y,z,u,v,m,k),axis=-1).astype('f')
        self.blocks.append(np.stack([data[:-1,:-1],data[:-1,1:],data[1:,1:],data[:-1,:-1],data[1:,1:],data[1:,:-1]],axis=2).reshape(-1,7))
    def finish(self):return np.concatenate(self.blocks)
def grid(m,n):
    return np.linspace(0.,1.,m)[:,None],np.linspace(0.,1.,n)[None,:]
def ring(o):
    u,v=grid(313,46)
    a=(u-.5)*2*pi
    inland=7.68+1.7*np.sin(3*a+.62)+.68*np.cos(8*a)+.37*np.cos(19*a)+.20*np.sin(29*a)
    r=inland*v
    o.grid((r*np.cos(a),r*np.sin(a),r*r*.038),(v,u),1)
    o.grid((inland*np.cos(a),inland*np.sin(a),.038*inland**2+v*(.5+2.*(1.+np.sin(3*a)))) ,(v,u),2,1)
    # Two terraces around the water and the broken perimeter of the original world.
    for j,(radius,dz) in enumerate([(2.44,.14)]):
        o.grid((radius*np.cos(a),radius*np.sin(a),.038*radius**2+dz*v-.12),(v,u),2,j)
class Scene(Plate):
    def __init__(self,w):
        super().__init__(w)
        self.upload('sky',rgb(art/'Ante.png'))
        self.upload('mitt',np.array(Image.open(art/'Palm.png')))
        self.upload('petal',rgba(base/'01/Final03/Film/art/petal0.png'))
        self.upload('lyric',np.array(Image.open(art/'Carry.png')))
        self.upload('cloud',rgb(art/'Undersky.png'))
        self.upload('city',rgb(base/'07/Parallax/Art/AtlasQuay.png'))
        self.upload('lattice',clean())
        self.upload('spires',clean('Spindles'))
        self.upload('tide',rgb(art/'Ascua.png'))
        self.upload('figure',clean('Solstice'))
        # Recover the original ink boundary once. Interior blues (iris and clip)
        # remain opaque; neither the matte nor the sampling grid changes per frame.
        foreground=rgb(art/'Return.png')
        diff=foreground.astype('f')-np.array([6,17,59],dtype='f')
        matte=np.clip((np.linalg.norm(diff,axis=-1)-9.)/62.,0.,1.)
        inside=np.array([(731,373),(982,211),(1151,238),(1125,521),(846,621),(730,531),(753,444)])
        cv.fillPoly(matte,[inside.astype(np.int32)],1.)
        cv.fillPoly(matte,[np.array([(884,800),(1258,803),(1435,936),(1412,940),(998,940)])],1.)
        self.upload('profile',np.dstack([foreground,np.round(255*matte).astype('uint8')]))
        self.upload('folio',typeplate())
        self.upload('bounce',cv.resize(rgb(art/'Ante.png'),(96,54),interpolation=cv.INTER_AREA))
        self.cull=self.c.depth_renderbuffer((self.w,self.h))
