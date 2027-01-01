"""Illustration pass. Each view is read from the reopened Blender camera and meshes."""
from collections import defaultdict
from pathlib import Path
import time
import bpy
import cv2 as cv
import numpy as np
import moderngl as gl

VERT = """
#version 330
uniform mat4 viewProj;
uniform float frame;
uniform int kind;
in vec3 position;
in vec3 normal;
in vec3 pigment;
in vec2 tc;
out vec3 p, n, base;
out vec2 uv;
void main() {
    p=position; n=normal; base=pigment; uv=tc;
    if (kind==1 || kind==2 || kind==3) {
        float sway = (sin(frame*.089 + p.y*.52 + p.x*.87) + .6*sin(frame*.123+p.y*.85))*uv.y;
        p.x += (kind==2?.056:.027)*sway;
        p.z -= .012*sway;
    }
    gl_Position=viewProj*vec4(p,1);
}
"""
SHADOW = """
#version 330
uniform sampler2D diffuse;
uniform int kind;
in vec2 uv;
void main() {
    if (kind>0 && kind<4 && texture(diffuse,uv).a<.39) discard;
}
"""
FRAG = """
#version 330
in vec3 p,n,base;
in vec2 uv;
uniform sampler2D diffuse, chalk, contact;
uniform sampler2DShadow shade;
uniform mat4 sunProj;
uniform int kind;
uniform vec3 eye, sunlight;
out vec4 colour;
float lit(vec3 pw, float bias) {
    vec3 q=(sunProj*vec4(pw,1)).xyz*.5+.5;
    q.z-=bias;
    vec2 ds=1.05/vec2(textureSize(shade,0));
    if(max(abs(q.x-.5),abs(q.y-.5))>.499) return .89;
    return .25*(texture(shade,q+vec3(ds*vec2(.54,.21),0))+
                texture(shade,q+vec3(ds*vec2(-.21,.54),0))+
                texture(shade,q+vec3(ds*vec2(-.54,-.21),0))+
                texture(shade,q+vec3(ds*vec2(.21,-.54),0)));
}
void main() {
    vec3 ray=p-eye;
    float d=length(ray);
    ray/=d;
    if(kind==4){
        vec3 sky=texture(diffuse,uv).rgb;
        sky=mix(sky,vec3(.76,.84,1.),.29+.19*smoothstep(.42,.98,ray.z));
        sky=mix(sky,vec3(.526,.69,.972),smoothstep(.902,.999,ray.z));
        colour=vec4(sky,1);return;
    }
    vec4 tex=texture(diffuse,uv,-.38);
    bool green=kind==1||kind==2||kind==3;
    if(green && tex.a<.415)discard;
    vec3 ink=tex.rgb/max(tex.a,.003);
    vec3 tint=base;
    vec3 norm=normalize(n);
    if(dot(norm,ray)>0.)norm=-norm;
    float nd=max(0.,dot(norm,sunlight));
    float light=lit(p,green?.00057:.00013+.00035*(1.-nd));
    float fog=1.-exp(-.021*max(d-1.,0.));
    vec3 wash=mix(vec3(.78,.81,1.),vec3(1.,.905,.946),smoothstep(6.,75.,d));
    wash=mix(wash,vec3(.79,.846,.985),.54*smoothstep(.02,.45,ray.z));
    vec3 c;
    float grain = texture(chalk,vec2(p.x+p.y*.31,p.z+p.y*.53)*.263).r-.919;
    if(green) {
        float sun=.73+.27*light;
        vec3 leaf=mix(vec3(.73,.81,1.),vec3(1.113,1.065,.91),sun);
        c=ink*tint*leaf+vec3(.062,.033,.067);
        c=mix(c*vec3(.76,.81,.99)+vec3(.032,.036,.046),c,.14+.86*light);
        c=mix(c,vec3(.36,.41,.56),.36*(1.-smoothstep(-.01,.28,p.z)));
        if(kind==2)c=c*vec3(1.07,.994,.876)+vec3(.016,.0,.035);
        if(kind==3)c=mix(ink*tint,vec3(1.,.76,.82),.118)*(.91+.17*light);
        fog*=.87;
    } else {
        bool floor=abs(norm.z)>.97&&p.z<.021;
        float value=dot(base,vec3(.24,.57,.19));
        float dark=1.-smoothstep(.45,.93,value);
        float sun=light*smoothstep(.0,.63,nd);
        vec3 cold=mix(vec3(.589,.651,.857),vec3(.775,.79,.977),.59+.37*norm.z);
        vec3 litFace=mix(cold,vec3(1.089,1.05,.974),sun);
        if(floor)litFace=mix(vec3(.735,.741,.901),vec3(1.046,1.018,.982),light);
        vec3 painted=(ink-.922)*.69+vec3(.976+grain*.36);
        if(kind==5)painted=ink;
        c=painted*base*litFace;
        c+=dark*vec3(.036,.04,.067);
        if(floor) {
            float r=texture(chalk,p.xy*.057).b-.917;
            c+=vec3(.83,.57,.28)*(r*.51+.021);
            c+=vec3(.024,.015,.027)*pow(1.-abs(ray.z),6.);
            float dirt=texture(contact,(p.xy+vec2(10,8))/vec2(20,80)).r;
            c-=dirt*vec3(.32,.29,.196);
        }
        if(kind==5)c+=vec3(.013,.023,.076)*light;
        if(!floor)c*=.812+.188*smoothstep(.01,.73,p.z);
        if(kind==5)fog*=.3;
    }
    c=mix(c,wash,fog);
    c+=vec3(.075,.031,.007)*smoothstep(7.,45.,d)*max(0.,ray.x*.6+.45);
    colour=vec4(c,1.);
}
"""

def array(collection,attr,n,dtype='f4'):
    a=np.empty((len(collection),n),dtype)
    collection.foreach_get(attr,a.ravel())
    return a

def buffers(scene,deps):
    buckets=defaultdict(list)
    plates={}
    for orig in scene.objects:
        if orig.type!='MESH' or orig.hide_render:continue
        obj=orig.evaluated_get(deps)
        me=obj.data
        mat=me.materials[0]
        key=mat['plate']
        if key not in plates:
            plates[key]=next(n.image for n in mat.node_tree.nodes if n.type=='TEX_IMAGE')
        v=array(me.vertices,'co',3)
        tr=np.array(obj.matrix_world,'f4')
        v=v@tr[:3,:3].T+tr[:3,3]
        tint=me.color_attributes['Pigment']
        rgb=np.power(np.maximum(array(tint.data,'color',4)[:,:3],0),1/2.2)
        tex=array(me.uv_layers.active.data,'uv',2)
        me.calc_loop_triangles()
        tri=array(me.loop_triangles,'vertices',3,'i4')
        loops=array(me.loop_triangles,'loops',3,'i4')
        a,b,c=v[tri].transpose(1,0,2)
        n=np.cross(b-a,c-a)
        n/=np.maximum(np.linalg.norm(n,axis=1)[:,None],.000001)
        col=rgb[tri.ravel() if tint.domain=='POINT' else loops.ravel()]
        buckets[key].append(np.hstack((v[tri.ravel()],np.repeat(n,3,axis=0),col,tex[loops.ravel()])))
    return {k:np.ascontiguousarray(np.vstack(v),'f4') for k,v in buckets.items()},plates

def texture(ctx,im):
    if im.packed_file:
        data=np.frombuffer(im.packed_file.data,'u1')
    else:
        data=np.fromfile(bpy.path.abspath(im.filepath),'u1')
    b=cv.imdecode(data,-1)
    if b.shape[2]==3:b=cv.cvtColor(b,cv.COLOR_BGR2BGRA)
    im=cv.cvtColor(b,cv.COLOR_BGRA2RGBA)
    im[:,:,:3]=np.rint(im[:,:,:3]*np.float32(im[:,:,3:]/255.)).astype('u1')
    h,w=im.shape[:2]
    tex=ctx.texture((w,h),4,im[::-1].tobytes())
    tex.build_mipmaps()
    tex.anisotropy=4.
    return tex

def contact_mask(ctx,vertices):
    mask=np.zeros((4096,1024),'u1')
    for key in (0,5,1,2,3):
        pos=vertices[key][:,:3].reshape(-1,3,3)
        z=pos[:,:,2]
        touching=(z.min(1)<.14)&(z.max(1)>.039)
        pts=np.rint((pos[touching,:,:2]+[10,8])*51.2).astype('i4')
        for t in pts:
            cv.fillConvexPoly(mask,t,255)
    feather=cv.GaussianBlur(mask,(0,0),3.1)
    wide=cv.resize(cv.GaussianBlur(cv.resize(mask,(256,1024),interpolation=cv.INTER_AREA),(0,0),4.1),(1024,4096))
    band=cv.addWeighted(feather,.67,wide,.57,0)
    tex=ctx.texture((1024,4096),1,band.tobytes())
    tex.build_mipmaps()
    tex.repeat_y=False
    tex.repeat_x=False
    return tex

def light_proj(sc):
    l=np.array(sc.objects['Sun'].matrix_world,'f4')[:3,2]
    u=np.cross([0,1,0],l)
    u/=np.linalg.norm(u)
    v=np.cross(l,u)
    matrix=np.eye(4)
    matrix[:3,:3]=np.array([u/22,v/45,-l/98])
    matrix[:3,3]=-matrix[:3,:3]@np.array([0,29,7.])
    return matrix,l

def upload(prog,name,matrix):
    prog[name].write(np.array(matrix,'f4').T.tobytes())

def render(sc,folder,args):
    tests=args[0]=='tests'
    w,h=(int(args[1]),int(args[1])*9//16)
    seq=[int(a) for a in args[2:]] if tests else list(range(int(args[2]),int(args[3])))
    dest=folder/('Tests' if tests else 'Sharp')
    dest.mkdir(parents=True,exist_ok=True)
    ctx=gl.create_standalone_context(require=330)
    print(ctx.info['GL_RENDERER'],flush=True)
    sc.frame_set(seq[0])
    deps=bpy.context.evaluated_depsgraph_get()
    vertices,images=buffers(sc,deps)
    prog=ctx.program(vertex_shader=VERT,fragment_shader=FRAG)
    sun=ctx.program(vertex_shader=VERT,fragment_shader=SHADOW)
    vao={};maps={}
    for k,b in vertices.items():
        vbo=ctx.buffer(b)
        vao[k]=(ctx.vertex_array(prog,[(vbo,'3f 3f 3f 2f','position','normal','pigment','tc')]),
                ctx.vertex_array(sun,[(vbo,'3f 24x 2f','position','tc')]))
        maps[k]=texture(ctx,images[k])
    maps[0].use(2)
    contact=contact_mask(ctx,vertices)
    contact.use(3)
    prog['contact']=3
    sunvp,light=light_proj(sc)
    prog['chalk']=2
    prog['sunlight']=tuple(light)
    prog['shade']=1
    upload(prog,'sunProj',sunvp)
    upload(sun,'viewProj',sunvp)
    shade=ctx.depth_texture((4096,4096))
    shade.repeat_x=shade.repeat_y=False
    shadow=ctx.framebuffer(depth_attachment=shade)
    fbo=ctx.simple_framebuffer((w,h),components=4)
    ctx.enable(gl.DEPTH_TEST)
    ctx.disable(gl.CULL_FACE)
    t0=time.time()
    def view(f):
        sc.frame_set(f)
        eye=sc.camera.evaluated_get(deps)
        proj=eye.calc_matrix_camera(deps,x=w,y=h)
        return np.array(proj@eye.matrix_world.inverted(),'f4'),np.array(eye.matrix_world.translation)
    views={f:view(f) for f in range(seq[0]-1,seq[-1]+2)}
    for i,f in enumerate(seq):
        camera,point=views[f]
        prog['eye']=tuple(point)
        velocity=.5*(views[f+1][0]-views[f-1][0])
        for pass_id,program,framebuf in [(1,sun,shadow),(0,prog,fbo)]:
            framebuf.use()
            program['frame']=f-1650.
            if not pass_id:shade.use(1)
            # Keep the flower and rail sharp at the match cut. Avoid step ghosts
            # when the nearest leaves cross several dozen pixels within a frame.
            exposure=np.interp(f,[1650,1664,1694,1716,1745,1755,1775,1790,1845],
                                 [.043,.117,.134,.127,.082,.099,.123,.153,.15])
            offsets=[0.] if pass_id or tests else (np.arange(12)-5.5)*(exposure/12)
            for j,dt in enumerate(offsets):
                framebuf.clear(.78,.86,1.,1.)
                if not pass_id:
                    vp=camera+velocity*dt
                    if not tests:
                        ax,ay=[(-.17,-.31),(.31,-.17),(-.31,.17),(.17,.31)][j%4]
                        vp[0]+=vp[3]*(ax*2./w)
                        vp[1]+=vp[3]*(ay*2./h)
                    upload(prog,'viewProj',vp)
                for k in [0,5,4,3,1,2]:
                    if k==4 and pass_id:continue
                    maps[k].use(0)
                    program['kind']=k
                    vao[k][pass_id].render()
                if not pass_id:
                    pixels=np.frombuffer(fbo.read(components=3,alignment=1),'u1').reshape((h,w,3))
                    sub=np.ascontiguousarray(pixels[::-1,:,::-1])
                    if not tests and w!=1920:sub=cv.resize(sub,(1920,1080),interpolation=cv.INTER_AREA)
                    if j==0:acc=sub.astype('uint16')
                    else:acc+=sub
        img=((acc+len(offsets)//2)//len(offsets)).astype('uint8')
        glaze=cv.resize(cv.GaussianBlur(cv.resize(img,(w//7,h//7),interpolation=cv.INTER_AREA),(0,0),2.8),img.shape[1::-1])
        img=cv.addWeighted(img,.947,glaze,.063,0.)
        name=('Draft_' if tests else '')+str(f)+'.png'
        if not cv.imwrite(str(dest/name),img,[cv.IMWRITE_PNG_COMPRESSION,2]):raise IOError(name)
        if i%10==0 or i+1==len(seq):print(f,'/',seq[-1],round(time.time()-t0,2),'sec',flush=True)
