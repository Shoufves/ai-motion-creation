"""Render the transparent title alone. The lake is a proofing plate, never a source layer."""
import argparse
from pathlib import Path
import subprocess
from fractions import Fraction

from punch import ROOT, OUT, masters, cv, np
import moderngl as gl
import imageio_ffmpeg
import av

START, END = 8064,8196
PLATE = ROOT/'generated_images/image-2026-12-28_17-12-31.png'
MIX = ROOT/'PV/edit/Tojita_Sekai.wav'
FF = imageio_ffmpeg.get_ffmpeg_exe()
TIME = 1470
VERT = """#version 330 core
void main() {
    vec2 p=vec2(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.);
    gl_Position=vec4(p,0.,1.);
}
"""

class Mirror:
    def __init__(self):
        self.c=gl.create_standalone_context(require=330)
        self.p=self.c.program(vertex_shader=VERT,fragment_shader=Path(__file__).with_name('mirror.frag').read_text('utf-8'))
        self.target=self.c.simple_framebuffer((2880,1080),components=4)
        self.quad=self.c.vertex_array(self.p,[])
        self.maps=[]
        for i,(name,mat) in enumerate(zip(('leftPage','rightPage','roman'),masters())):
            tex=self.c.texture((mat.shape[1],mat.shape[0]),4,mat.tobytes())
            tex.build_mipmaps()
            tex.repeat_x=tex.repeat_y=False
            tex.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
            tex.use(i)
            self.p[name]=i
            self.maps.append(tex)
        self.p['full'].value=self.target.size
        self.target.use()
        self.c.disable(gl.BLEND|gl.DEPTH_TEST)
        print('Renderer:',self.c.info['GL_RENDERER'],flush=True)

    def render(self,f):
        if not START<=f<END: raise ValueError(f)
        out=np.zeros((1080,1920,4),np.uint8)
        if 8073<=f<8187:
            self.p['F'].value=float(f)
            self.quad.render(gl.TRIANGLES,vertices=3)
            raw=self.target.read(components=4,alignment=1)
            # texels in row zero correspond to the top of the picture throughout.
            small=cv.resize(np.frombuffer(raw,np.uint8).reshape(1080,2880,4),(1440,540),interpolation=cv.INTER_AREA)
            a=small[...,3]
            active=a>0
            part=small[...,:3]
            part[active]=np.clip(np.rint(part[active]*255./a[active,None]),0,255).astype(np.uint8)
            part[~active]=0
            out[270:810,240:1680]=small
        return out

def mockup(f,fg):
    # Director's flat still, gently turned and re-centred for readability checks only.
    global plate
    if plate is None:
        a=cv.imdecode(np.frombuffer(PLATE.read_bytes(),np.uint8),cv.IMREAD_COLOR)[...,::-1].astype(np.float32)
        v,u=np.mgrid[:a.shape[0],:a.shape[1]]
        r=((u-800)/537.)**2+((v-433)/241.)**2
        a*=1.-.20*np.clip((1.05-r)*6.,0,1)[:,:,None]
        plate=np.uint8(a)
    angle=(f-8130)*.079
    m=cv.getRotationMatrix2D((800,433),angle,1.31)
    m[:,2]+=(160,107)
    frame=cv.warpAffine(plate,m,(1920,1080),flags=cv.INTER_CUBIC,borderMode=cv.BORDER_REFLECT_101)
    if fg is not None:
        ys,xs=np.where(fg[:,:,3]!=0)
        a=fg[ys,xs,3:4].astype(np.float32)/255.
        frame[ys,xs]=np.rint(fg[ys,xs,:3]*a+frame[ys,xs]*(1.-a)).astype(np.uint8)
    return frame

plate=None

def board(name,frames,sz,cols,crop):
    pen=Mirror()
    pics=[]
    for f in frames:
        fg=pen.render(f)
        frame=mockup(f,fg)
        if crop:frame=frame[330:750,320:1600]
        h=round(sz*frame.shape[0]/frame.shape[1])
        x=cv.resize(frame,(sz,h),interpolation=cv.INTER_AREA)
        cv.putText(x,str(f),(10,22),cv.FONT_HERSHEY_SIMPLEX,.55,(111,242,237),1,cv.LINE_AA)
        pics.append(x)
    while len(pics)%cols:pics.append(np.zeros_like(pics[0]))
    page=np.vstack([np.hstack(pics[i:i+cols]) for i in range(0,len(pics),cols)])
    cv.imwrite(str(OUT/(name+'.jpg')),page[:,:,::-1],[1,96])

def encode(path):
    pen=Mirror()
    cmd=[FF,'-v','error','-n','-f','rawvideo','-pix_fmt','rgba','-s','1920x1080','-framerate','30','-i','pipe:0',
         '-an','-c:v','png','-pred','mixed','-compression_level','4','-threads','5','-pix_fmt','rgba',
         '-video_track_timescale','90000','-movflags','+faststart',str(path)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for f in range(START,END):
            proc.stdin.write(pen.render(f).tobytes())
        proc.stdin.close()
        if proc.wait():raise RuntimeError('PNG mux failed')

def proof(path,name):
    start=8010
    stop=8202
    src=av.open(str(path))
    stream=src.streams.video[0]
    data=src.decode(stream)
    cmd=[FF,'-v','error','-n','-f','rawvideo','-pix_fmt','rgb24','-s','1152x648','-framerate','30','-i','pipe:0',
         '-i',str(MIX),'-map','0:v','-map','1:a',
         '-af',f'atrim=start_sample={start*TIME}:end_sample={stop*TIME},asetpts=PTS-STARTPTS',
         '-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','fast','-crf','13',
         '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart',
         '-video_track_timescale','90000',str(OUT/(name+'.mp4'))]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for f in range(start,stop):
            fg=None
            if START<=f<END:
                pkt=next(data)
                assert pkt.pts*pkt.time_base==Fraction(f-START,30)
                fg=pkt.to_ndarray(format='rgba')
            frame=mockup(f,fg)
            proc.stdin.write(cv.resize(frame,(1152,648),interpolation=cv.INTER_AREA).tobytes())
        proc.stdin.close()
        if proc.wait():raise RuntimeError('Review mux failed')
    src.close()

if __name__=='__main__':
    OUT.mkdir(parents=True,exist_ok=True)
    parser=argparse.ArgumentParser()
    parser.add_argument('mode',choices=['board','encode','proof'])
    parser.add_argument('name')
    parser.add_argument('frames',type=int,nargs='*')
    parser.add_argument('--size',type=int,default=570)
    parser.add_argument('--cols',type=int,default=3)
    parser.add_argument('--crop',action='store_true')
    parser.add_argument('--source',default='Title')
    arg=parser.parse_args()
    if not Path(arg.name).name==arg.name: raise ValueError(arg.name)
    if arg.mode=='board':board(arg.name,arg.frames,arg.size,arg.cols,arg.crop)
    if arg.mode=='encode':encode(OUT/(arg.name+'.mov'))
    if arg.mode=='proof':proof(OUT/(arg.source+'.mov'),arg.name)
