"""0104 design press. Running this module alone does not write files."""
from pathlib import Path
from functools import lru_cache
from math import sin, cos, pi
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter, ImageChops

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OLD = Path("production/01/Final03/Film")
PROD = OLD.parents[1] / "Final04"
ART = PROD / "art"
BOARDS = PROD / "Boards"
sys.path[:0] = [str(ROOT / "PV/runtime"), str(HERE.with_name("正式03"))]
import cv2
import moderngl as gl
import rail

W, H = 1600, 900
SIZE = (W, H)
PAPER = "#f7f6f2"
INK = "#10204b"
BLUE = "#143eda"
PINK = "#f56a82"
NEAR = Image.Resampling.LANCZOS

def blank(c=PAPER):
    return Image.new("RGB", SIZE, c)

def mask(c=0):
    return Image.new("L", SIZE, c)

def load(k):
    p = ART / f"{k}.png"
    return Image.open(p if p.exists() else OLD / 'art' / p.name)

def source(k, wh=SIZE):
    return ImageOps.fit(load(k).convert("RGB"), wh, method=NEAR)

def ink(im, a=INK, b=PAPER, lo=0, hi=255):
    p = im.convert("L")
    return ImageOps.colorize(p, a, b, blackpoint=lo, whitepoint=hi)

def grain(im, strength=3.5):
    rng = np.random.default_rng(409)
    h, w = im.height, im.width
    dust = rng.normal(0., strength, (h,w,1))
    return Image.fromarray(np.clip(np.asarray(im)+dust,0,255).astype('uint8'))

def pasted(im, elem, pt, wh=None):
    if wh is not None:
        elem = elem.resize(wh, NEAR)
    im.paste(elem, pt, elem if elem.mode in ("RGBA","L") else None)
    return im

def solid(im, color, a):
    im.paste(color, (0,0,*SIZE), a)
    return im

def stencil(pts):
    buf = mask()
    ImageDraw.Draw(buf).polygon(pts, fill=255)
    return buf

@lru_cache(maxsize=100)
def block(ch,w,h,weight="Regular"):
    font = ImageFont.truetype(str(OLD / "fonts" / f"NotoSerifJP-{weight}.otf"),512)
    p = Image.new("L",(640,800))
    ImageDraw.Draw(p).text((320,315),ch,fill=255,font=font,anchor="mm")
    return p.crop(p.getbbox()).resize((w,h),NEAR)

def glyph(im, ch, x, y, w, h, color=INK, weight=None):
    pat = block(ch,w,h,weight or ("Bold" if min(w,h)<55 else "Regular"))
    im.paste(color, (x,y,x+w,y+h), pat)

def line(im, words, x, y, em, step=0, color=INK, vertical=False, weight=None):
    for i,ch in enumerate(words):
        shift = i * (em + step)
        glyph(im,ch,x+shift*(not vertical),y+shift*vertical,em,em,color,weight)

def tonal(im, a, b, strength, lo=0, hi=255):
    return Image.blend(im,ink(im,a,b,lo,hi),strength)

def lift(cel, hs, x, y, scale):
    # Scale around a material landmark, not the transparent border of the cel.
    w=max(1,round(cel.width*scale))
    h=max(1,round(cel.height*scale))
    im=Image.new("RGBA",SIZE)
    elem=cel.resize((w,h),NEAR)
    im.paste(elem,(round(x-hs[0]*scale),round(y-hs[1]*scale)))
    return im

@lru_cache(maxsize=1)
def wind():
    rgb=np.float32(load("Wind").convert("RGB"))
    key=np.median(rgb[0:50,0:100],axis=(0,1))
    delta=rgb[:,:,1]-(rgb[:,:,0]*.32+rgb[:,:,2]*.68)
    a=np.clip(1.-(delta-7.)/(key[1]-.32*key[0]-.68*key[2]-13.),0.,1.)
    rgb=np.clip((rgb-key*(1.-a[:,:,None]))/np.maximum(.05,a[:,:,None]),0,255)
    rgb[:,:,1]=np.minimum(rgb[:,:,1],(rgb[:,:,0]+rgb[:,:,2])*.5+4.)
    m=Image.fromarray(np.uint8(np.dstack((rgb,a*255))),'RGBA')
    # Rebuild the left shoe with just a hint of the sole, viewed from behind.
    region=m.crop((1058,892,1144,938))
    region=region.resize((53,46),NEAR)
    m.paste((0,0,0,0),(1058,892,1144,938))
    m.paste(region,(1089,892))
    return m

def heroine(im,x,y,ht):
    pose=lift(wind(),(1184,931),x,y,ht/911.)
    pasted(im,pose,(0,0))

def cloud():
    return tonal(source('morning'),"#042bc4","#fffef8",.76,62,237)

def train_rgb(f,head,pit,span,u,v,z,roll=0,colors=None):
    pos=rail.point(rail.run(f)+u,v,z)
    return railway(f,head,pit,span,pos,roll=roll,palette=colors)

def city():
    return tonal(source('pillars'),"#344665","#f1f2f3",.79,80,243)

def ground(im,points,pink=False):
    platform=ink(source("district"),"#08173e","#39527c",24,230)
    poly=stencil(points)
    im.paste(platform,(0,0),poly)
    draw=ImageDraw.Draw(im)
    draw.line(points[:-1],fill=PAPER,width=9,joint="curve")
    if pink:
        draw.line([(x,y+15) for x,y in points[:-1]],fill=PINK,width=3,joint="curve")

@lru_cache(maxsize=1)
def scene():
    ctx = gl.create_standalone_context()
    ctx.enable(gl.DEPTH_TEST)
    ctx.depth_func = "<="
    prog = ctx.program(vertex_shader="""#version 330
        in vec3 vertex;
        in vec3 ink;
        out vec3 color;
        uniform vec3 origin;
        uniform mat3 axes;
        uniform float lens;
        void main() {
            vec3 p = axes*(vertex-origin);
            gl_Position = vec4(2.*lens*p.x,2.*lens*(16./9.)*p.y,p.z*1.00025-.12,p.z);
            color = ink;
        }""",fragment_shader="""#version 330
        in vec3 color; out vec4 outColor;
        void main(){outColor=vec4(color,1.);}
    """)
    objects = [rail.sleeper(), *rail.train()]
    frame = ctx.simple_framebuffer((W*2,H*2),components=4)
    return ctx,prog,objects,frame

def railway(f, heading, pitch, span, center, lens=1.1, palette=None, roll=0, cars_only=False):
    ctx,prog,objects,frame = scene()
    frame.use()
    frame.clear(0,0,0,0)
    track = rail.poses(f)[0]
    right = rail.axis(heading)
    forward = rail.axis(heading+pi/2)*cos(pitch)-np.array([0,0,sin(pitch)])
    up = np.cross(right,forward)
    basis = np.array([right*cos(roll)+up*sin(roll),up*cos(roll)-right*sin(roll),forward])
    origin = np.array(center) - forward*span*lens
    prog["origin"].value = tuple(origin)
    prog["axes"].write(basis.T.astype('f4').tobytes())
    prog["lens"].value = lens
    palette = np.array([list(bytes.fromhex(c)) for c in (palette or rail.COLORS)],dtype="f4")/255
    for m in objects:
        if cars_only and m.name=="Viaduct":
            continue
        points = np.asarray(m.v)
        if m.name in track:
            p,a = track[m.name]
            points = points@rail.rot(a).T + p
        data = np.hstack((points,np.repeat(palette[m.ink],4,axis=0)))
        indices = np.asarray(m.faces)[:,(0,1,2,2,3,0)].astype("i4")
        vb,ib = ctx.buffer(data.astype("f4").tobytes()),ctx.buffer(indices.tobytes())
        vao = ctx.vertex_array(prog,[(vb,"3f 3f","vertex","ink")],ib)
        vao.render()
        vao.release()
        ib.release()
        vb.release()
    rgba = Image.frombytes("RGBA",frame.size,frame.read(components=4))
    return rgba.transpose(Image.Transpose.FLIP_TOP_BOTTOM).resize(SIZE,NEAR)

def sheet(name, shots):
    BOARDS.mkdir(parents=True,exist_ok=True)
    layout = Image.new("RGB",(3*640+48,3*398+12),"#161b2c")
    for i,(frame,im) in enumerate(shots):
        target=BOARDS/f"{name}_{frame:04d}.png"
        im=grain(im)
        im.save(target,compress_level=2)
        x,y=12+(i%3)*652,12+(i//3)*398
        layout.paste(im.resize((640,360),NEAR),(x,y))
        ImageDraw.Draw(layout).text((x+1,y+365),f"{name}  /  {i+1:02d}       F{frame:04d}      {frame/30:06.3f} s",
                                     font=ImageFont.truetype("fonts/consola.ttf",16),fill="#d9e2fc")
    layout.save(BOARDS/f"{name}_board.jpg",quality=94,subsampling=0)
