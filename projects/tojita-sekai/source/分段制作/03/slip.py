"""Continuation of the locked frame. Reuse only constant and geometry source;
never import a previous delivery's entry point or write into its tree."""
from pathlib import Path
import numpy as np
from PIL import Image,ImageFont,ImageDraw
import moderngl as gl
from flight import e
SRC=Path(__file__).resolve().parent
OLD=SRC.parent/'02'
D=Path('production')
def existing(ver,name):
    return (OLD/('正式'+ver)/(name+'.glsl')).read_text('utf8')
def mask():
    im=Image.new('L',(1600,900))
    for ch,x,y,h,weight in [('日',325,301,148,'Regular'),('ま',504,371,64,'Bold'),('で',594,371,64,'Bold')]:
        font=ImageFont.truetype(str(D/'01/Final03/Film/fonts'/f'NotoSerifJP-{weight}.otf'),512)
        letter=Image.new('L',(640,800))
        ImageDraw.Draw(letter).text((320,315),ch,fill=255,font=font,anchor='mm')
        im.paste(letter.crop(letter.getbbox()).resize((h,h),Image.Resampling.LANCZOS),(x,y))
    return im

def registered(name):
    raw=np.array(Image.open(D/'02'/('Final04' if name=='Spine' else 'Final01')/'Art'/(name+'.png')).convert('RGBA'))
    raw[:,:,3]=np.uint8(np.clip((raw[:,:,3].astype(float)-21.)*1.11,0,255))
    return Image.fromarray(raw).convert('RGBa')

def harbor():
    base=existing('01','margin').split('vec3 stone(')[0]
    berth=existing('04','dock')
    sea=existing('04_3','ocean').split('float aperture;')[0]
    extra=(SRC/'load.frag').read_text('utf8')
    parts=extra.split('// --')
    assert len(parts)==4
    berth=berth.replace('void cradle(){',parts[0]+'\nvoid cradle(){')
    at=berth.index('\n}\nvec3 portScene')
    berth=berth[:at]+parts[1]+berth[at:]
    berth=berth.replace(' vec2 q=p-ctr;',parts[2]+'\n vec2 q=p-ctr;')
    berth=berth.replace('hd=z+x*q.x/lens','ho+=shift;\n hd=z+x*q.x/lens')
    return base+'\nuniform sampler2D spineMap,hullMap,bay,reach,hand,lamp,clouds;\n'+sea+berth+parts[3]

class Dock:
    def __init__(self,c,size):
        self.size=size
        self.slots=[]
        vs='#version 330\nout vec2 uv; void main(){ uv=vec2(gl_VertexID==1?2.:0.,gl_VertexID==2?2.:0.); gl_Position=vec4(uv*2.-1.,0.,1.);}'
        p=self.prog=c.program(vertex_shader=vs,fragment_shader=harbor())
        self.va=c.vertex_array(p,[])
        self.fb=c.framebuffer([c.texture(size,4)])
        def add(name,img,mip=True):
            if name not in p:return
            tx=c.texture(img.size,len(img.getbands()),img.tobytes())
            tx.repeat_x=tx.repeat_y=False
            if mip:
                tx.build_mipmaps()
                tx.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
            p[name].value=len(self.slots)
            self.slots.append(tx)
        for n,fp in [('bay','02/Final02/Art/Bay'),('cliff','02/Final01/Art/breach'),
                     ('hullMap','02/Final04/Art/Hull'),('lamp','01/Final04/Art/Lens'),
                     ('clouds','01/Final04/Art/Press')]:
            add(n,Image.open(D/(fp+'.png')).convert('RGB'))
        for k,t in [('spineMap','Spine'),('reach','windD_quiet'),]:add(k,registered(t))
        add('typeMap',mask(),False)
    def render(self,f,clean=False):
        self.prog['f'].value=float(f)
        self.prog['noInk'].value=clean
        for j,t in enumerate(self.slots):t.use(j)
        self.fb.use()
        self.va.render(gl.TRIANGLES,vertices=3)
        return self.fb.read(components=3,alignment=1)

def previous(f,size):
    import av,cv2
    film=D/'02/Final05/Film/Opening.mp4'
    with av.open(str(film)) as c:
        v=c.streams.video[0]
        c.seek(int(f/30/v.time_base),stream=v)
        for frame in c.decode(video=0):
            key=round(frame.pts*frame.time_base*30)
            if key<f:continue
            assert key==f
            a=frame.to_ndarray(format='rgb24')
            yield cv2.resize(a,size,interpolation=cv2.INTER_AREA).tobytes()
            f+=1
            if f==3450:return
