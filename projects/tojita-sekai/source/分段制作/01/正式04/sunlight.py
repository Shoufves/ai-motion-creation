"""B / The sky that takes a shadow. Local animation and full-length render."""
import argparse
import subprocess
import time
import json
from botanical import *
import imageio_ffmpeg

FILM = PROD / 'Motion'
DELIVERY = PROD / 'Film'
AUDIO = ROOT / '分段制作' / '01.wav'
ease = rail.ease


def view(f):
    # The train follows its own clock. The dolly loses the rearward race, then goes vertical.
    rise = ease(378, 477, f)
    back = ease(234, 303, f)
    turn = ease(330, 467, f)
    head = -.30 - .06*back + .58*turn
    pitch = -.107 + .297*back + .07*ease(298, 406, f) + (pi/2-.26)*rise
    roll = .089 - .164*back + .245*ease(381, 457, f)
    lens = 1.10 + .13*ease(196, 308, f) - .13*rise
    span = (10.4 - .84*ease(179, 241, f) + 69.7*back + 26*ease(370, 472, f)
            - 6.2*ease(473, 568, f))
    retreat = -1.2 - .14*(f-178)
    u = (retreat*(1-back) - 24.*back)*(1-rise) - 5.0*rise
    z = (1.09+8.91*back)*(1-rise)
    center = rail.point(rail.run(f)+u, 0, z)
    right = rail.axis(head)
    forward = rail.axis(head + pi/2)*cos(pitch)-np.array([0,0,sin(pitch)])
    up = np.cross(right,forward)
    basis = np.array([right*cos(roll)+up*sin(roll), up*cos(roll)-right*sin(roll), forward])
    center+=basis[0]*(9.-16.4*ease(287,375,f))*back*(1.-rise)
    return center-forward*span*lens, basis, lens


def project(f, point):
    origin, basis, lens = view(f)
    x,y,z = basis@(point-origin)
    return np.array([800 + W*lens*x/z, 450 - W*lens*y/z])


def refer(point):
    # Orthophoto ground scale and orientation follow the overhead stop.
    origin, basis, lens = view(510)
    x,y = point
    ray = basis.T@np.array([(x-800)/(lens*W), (450-y)/(lens*W), 1])
    return origin + ray*((-64.-origin[2])/ray[2])


VERT = """#version 330
out vec2 uv;
void main(){
 uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);
 gl_Position=vec4(uv*2.-1.,0.,1.);
}"""

GEO = """#version 330
in vec3 pos, paint;
uniform vec3 origin, eye;
uniform mat3 basis, model;
uniform float focal;
out vec3 light;
out float height;
void main(){
 vec3 q=model*pos+origin;
 vec3 p=basis*(q-eye);
 gl_Position=vec4(2.*focal*p.x,-3.55555556*focal*p.y,.99999*p.z-.12,p.z);
 height=q.z;
 light=paint;
}"""

CEL = """#version 330
in vec3 light;
in float height;
out vec4 color;
uniform float air;
void main(){
 color=vec4(mix(light,vec3(.83,.86,.90),air*(1.-smoothstep(-62.,-6.,height))),1.);
}"""


class Electric:
    def __init__(self,ctx,dimensions):
        self.ctx=ctx
        self.g=ctx.program(vertex_shader=GEO,fragment_shader=CEL)
        self.surface=ctx.texture(dimensions,4)
        self.fb=ctx.framebuffer([self.surface],ctx.depth_renderbuffer(dimensions))
        self.aa=ctx.framebuffer([ctx.renderbuffer(dimensions,4,samples=4)],ctx.depth_renderbuffer(dimensions,samples=4))
        self.vaos={}
        palette=np.float32([list(bytes.fromhex(c)) for c in RAILB])/255
        for mesh in [rail.sleeper(), *rail.train()]:
            colors=np.repeat(palette[mesh.ink],4,axis=0)
            data=np.column_stack((mesh.v,colors)).astype('f4')
            indices=np.asarray(mesh.faces)[:,(0,1,2,2,3,0)].astype('i4')
            vertices=ctx.buffer(data.tobytes())
            self.vaos[mesh.name]=ctx.vertex_array(self.g,[(vertices,'3f 3f','pos','paint')],ctx.buffer(indices.tobytes()))

    def draw(self,f):
        g=self.g
        self.aa.use()
        self.aa.clear(0,0,0,0,depth=1)
        self.ctx.enable(gl.DEPTH_TEST)
        eye,basis,lens=view(f)
        g['basis'].write(basis.T.astype('f4').tobytes())
        g['eye'].value=tuple(eye)
        g['focal'].value=lens
        g['air'].value=.58*(1-ease(402,462,f))
        poses,_=rail.poses(f)
        for name,vao in self.vaos.items():
            p,a=poses.get(name,((0,0,0),0))
            g['origin'].value=tuple(p)
            g['model'].write(rail.rot(a).T.astype('f4').tobytes())
            vao.render()
        self.ctx.disable(gl.DEPTH_TEST)
        self.ctx.copy_framebuffer(self.fb,self.aa)


def lens():
    # Remove the placeholder car from the painted lens, leaving the coping of the bridge intact.
    p=source('Lens')
    a=stencil([(1297,451),(1381,430),(1413,421),(1449,426),(1456,459),(1297,498)])
    a=a.filter(ImageFilter.GaussianBlur(1.8))
    tile=p.crop((1297,381,1457,405))
    p.paste(tile.resize((160,98),NEAR),(1297,401),a.crop((1297,401,1457,499)))
    return p


def distant():
    # The same car mesh, photographed in long focus at the distant (straight) part of the line.
    t=railway(73,rail.angle(rail.run(73)),.012,45,rail.point(rail.run(73)-15,0,1.7),lens=2.5,palette=RAILB,cars_only=True)
    t=t.crop(t.getbbox())
    col=ink(t,'#91a4c8','#f1f0f3')
    col.putalpha(t.getchannel('A'))
    return col


def urban():
    p=city()
    y,x=np.mgrid[:H,:W]
    m=Image.fromarray(np.uint8(255*np.clip((y-506)/64,0,1)*np.clip((x-859)/146,0,1)))
    p.paste(ImageOps.mirror(p),(0,0),m)
    fog=Image.fromarray(np.uint8(np.clip((y-499)/260,0,1)*222))
    p.paste(SILVER,(0,0,W,H),fog)
    return p


def bridge_shadow():
    # Project the deck and piers down to the same ground plane that carries the map.
    buf=np.zeros((1600,1600),np.uint8)
    def pixel(p):
        return np.int32(np.rint((p[:2]-[44,29])*6+[800,800]))
    def curve(ps,w,d):
        cv2.polylines(buf,[np.int32([pixel(a) for a in ps])],False,d,round(w*6),cv2.LINE_AA)
    shift=np.array([12.3,-22.,0])
    curve([rail.point(s)+shift for s in np.arange(-110,rail.STOP,.24)],4.4,196)
    for s in np.arange(rail.STOP,-109,-15.5):
        a=rail.point(s-.72)
        curve([a,a+shift],1.52,181)
        cv2.rectangle(buf,pixel(a)-15,pixel(a)+15,145,-1)
    # Store the terrace matte in the spare channel; its lip stays in front of the negative.
    platform=stencil([(0,0),(49,0),(156,735),(193,745),(247,748),(283,753),
                      (406,758),(548,755),(632,759),(690,757),(732,761),
                      (728,775),(717,782),(703,782),(687,799),(653,800),(650,805),
                      (630,805),(628,799),(578,799),(553,808),(519,809),(505,825),
                      (453,825),(438,834),(424,834),(415,850),(399,850),(391,860),
                      (379,860),(378,849),(362,852),(350,876),(335,883),(331,866),
                      (318,874),(307,899),(0,899)])
    return Image.merge('LA',(Image.fromarray(buf),platform.resize((1600,1600),NEAR)))


def face_paper():
    p=source('B3_clear')
    p.paste(p.crop((1210,465,1310,531)),(1210,386),Image.new('L',(100,66),255).filter(ImageFilter.GaussianBlur(2)))
    return p


def night():
    # Extend the same blue paint underneath the baked beam. Preserve the projector and horizon.
    src=np.array(source('Beam'))
    poly=np.int32([(358,493),(1096,0),(1599,0),(1599,502),(345,618),(356,565)])
    matte=np.zeros((H,W),np.uint8)
    cv2.fillPoly(matte,[poly],255)
    matte=cv2.dilate(matte,np.ones((6,6),np.uint8))
    y,x=np.mgrid[:H,:W]
    hot=(src[:,:,0]>124)&(x>339)&(x<371)&(y>476)&(y<623)
    matte[hot]=255
    paint=src[:402,:410]
    a=paint[np.abs((y+117)%800-400),np.abs((x+93)%812-406)].astype('f')
    b=src[649:693,468:]
    low=b[np.abs((y+17)%84-42),np.abs((x+317)%2256-1128)].astype('f')
    k=np.clip((y-283.)/422.,0.,1.)[:,:,None]
    field=a*(1.-k)+low*k
    src[matte==255]=np.uint8(field[matte==255])
    return Image.fromarray(src)


def transmission():
    src=np.asarray(stem())
    coeff=src[:,:,3].astype('f')/255
    r,g,b=src[:,:,:3].astype('f').transpose(2,0,1)
    gold=np.clip((g-b-18)/63.,0,1)
    coeff*=np.clip(1.-.46*gold-.08*(g-120)/128,.0,1.)
    for j in range(22):
        th=j*2.399
        pt=(531+round((22+9*(j%3))*cos(th)),546+round((22+9*(j%3))*sin(th)))
        cv2.line(coeff,(531,546),pt,.59,2,cv2.LINE_AA)
        cv2.circle(coeff,pt,3,.52,-1)
    return Image.fromarray(np.uint8(255*cv2.GaussianBlur(coeff,(0,0),1.8)))


def prepared():
    # distant() uses its own context. Finish the one-time photograph before binding the film context.
    distance=distant()
    valley=source('Valley')
    valley.putalpha(valley_mask())
    return dict(lamp=lens(),farCar=distance,stemPic=stem(),petalPic=load('petal1'),
                cityPic=urban(),mapPic=source('district').convert('L'),printPic=transmission(),
                groundPic=bridge_shadow(),beamPic=source('Beam'),nightPic=night(),facePic=face_paper(),
                valleyPic=valley,skyPic=cloud(),girlPic=wind())


class Camera:
    def __init__(self,w,subtitles=True,master=False):
        from caption import typeset
        self.ink=typeset if subtitles else None
        self.master=master
        self.wh=(w,w*9//16)
        art=prepared()
        ctx=self.ctx=gl.create_standalone_context(require=330)
        print(ctx.info['GL_RENDERER'],self.wh,flush=True)
        code=(HERE/'sunprint.glsl').read_text(encoding='utf8')
        self.p=p=ctx.program(vertex_shader=VERT,fragment_shader=code)
        p['master'].value=master
        p['subtitles'].value=subtitles
        self.vao=ctx.vertex_array(p,[])
        self.textures=[]
        def bind(name,t,mip=False):
            slot=len(self.textures)
            t.repeat_x=t.repeat_y=False
            if mip:t.build_mipmaps()
            t.filter=(gl.LINEAR_MIPMAP_LINEAR if mip else gl.LINEAR,gl.LINEAR)
            t.use(slot)
            p[name].value=slot
            self.textures.append(t)
            return t
        for name,pic in art.items():
            if name not in p:continue
            if pic.mode=='RGBA' and name!='valleyPic':
                pic=pic.convert('RGBa')
            bind(name,ctx.texture(pic.size,len(pic.getbands()),pic.tobytes()),True)
        self.electric=Electric(ctx,self.wh)
        if 'railPic' in p:bind('railPic',self.electric.surface)
        self.type=bind('letterPic',ctx.texture(SIZE,1)) if 'letterPic' in p else None
        self.clean=bytes(W*H)
        self.dest=ctx.framebuffer([ctx.texture(self.wh,4)])
        m=refer([0,0])
        self.ground=np.linalg.inv(np.column_stack([(refer([1,0])-m)[:2],(refer([0,1])-m)[:2]]))
        if 'plane' in p:p['plane'].write(self.ground.T.astype('f4').tobytes())
        if 'datum' in p:p['datum'].value=tuple(m[:2])

    def draw(self,f):
        p=self.p
        p['f'].value=float(f)
        stop=0
        if 170<=f<=576:
            self.electric.draw(f)
            eye,basis,lens=view(f)
            stop=max(project(f,rail.point(rail.STOP,w,-.34))[0] for w in (-2.1,2.1))
            p['stopper'].value=tuple(project(f,rail.point(rail.STOP-.42,0,1.19)))
            ring=project(f,refer([265,219]))
            for name,val in [('eye',tuple(eye)),('focal',lens),('stopX',stop),('rotunda',tuple(ring))]:
                if name in p:p[name].value=val
            if 'ctw' in p:p['ctw'].write(basis.astype('f4').tobytes())
        if self.type:
            self.type.write(self.ink(f,stop,self.master) if self.ink and f>=293 else self.clean)
        self.dest.use()
        self.vao.render(vertices=3)
        return self.dest.read(components=4,alignment=1)


def encode(camera,path,start,end):
    assert not path.exists(),path
    cmd=[imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-n',
         '-f','rawvideo','-pix_fmt','rgba','-s','%dx%d'%camera.wh,'-r','30','-i','pipe:0',
         '-ss',str(start/30),'-t',str((end-start)/30),'-i',str(AUDIO),
         '-c:a','aac','-b:a','320k','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p',
         '-c:v','libx264','-threads','5','-preset','veryfast','-crf','15',
         '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',str(path)]
    t=time.monotonic()
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as pipe:
        for f in range(start,end):
            if f%90==0:print('Frame',f,'elapsed',round(time.monotonic()-t,1),flush=True)
            pipe.stdin.write(camera.draw(f))
        pipe.stdin.close()
        if pipe.wait():raise RuntimeError('ffmpeg')
    print(path,round(time.monotonic()-t,1),'s',flush=True)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('mode',choices=['board','still','film'])
    ap.add_argument('tag')
    ap.add_argument('width',type=int)
    ap.add_argument('frames',type=int,nargs='*')
    ap.add_argument('--clean',action='store_true')
    ap.add_argument('--master',action='store_true',help='Use the approved stop cue and write to Film/')
    args=ap.parse_args()
    assert args.tag.isidentifier() and args.width%32==0
    assert all(0<=f<=1020 for f in args.frames)
    target=DELIVERY if args.master else FILM
    target.mkdir(exist_ok=True)
    camera=Camera(args.width,not args.clean,args.master)
    if args.mode=='film':
        start,end=args.frames or [0,1020]
        return encode(camera,target/(args.tag+'.mp4'),start,end)
    shots=args.frames or list(range(0,1020,30))
    cols=min(4,len(shots))
    layout=Image.new('RGB',(cols*448,((len(shots)+cols-1)//cols)*252))
    for i,f in enumerate(shots):
        frame=Image.frombytes('RGBA',camera.wh,camera.draw(f)).convert('RGB')
        if args.mode=='still':
            frame.save(target/f'{args.tag}_{f:04d}.png',compress_level=2)
        tile=frame.resize((448,252),NEAR)
        d=ImageDraw.Draw(tile)
        d.rectangle((0,0,45,16),fill='#091437')
        d.text((3,0),str(f),font=ImageFont.truetype('fonts/consola.ttf',15),fill='white')
        layout.paste(tile,(i%cols*448,i//cols*252))
    layout.save(target/(args.tag+'.jpg'),quality=95,subsampling=0)


if __name__=='__main__':main()
