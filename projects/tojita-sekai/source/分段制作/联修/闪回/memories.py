"""One gesture, four lighting passes. Re-use the locked scene cameras and letters."""
import sys,os,subprocess
from pathlib import Path
from functools import lru_cache
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
C7=ROOT/'分段制作/07/回光C'
C8=ROOT/'分段制作/08/覆羽'
PROD=Path('production')
OUT=PROD/'Refine08/Memories'
WORK=OUT/'Work'
CWORK=PROD/'07/Afterimage/C/Work'
FULL=PROD/'完整版/Tojita_Sekai.mp4'
for folder in (WORK,OUT/'Review',OUT/'Film'):
    folder.mkdir(parents=True,exist_ok=True)
sys.path[:0]=[str(ROOT/'PV/runtime'),str(C7),str(C8)]
import numpy as np
import cv2 as cv
from PIL import Image
import site07,studio,refraction,trill,echo08
from gesture import gesture
for name in ('TMP','TEMP','TMPDIR'):
    os.environ[name]=str(WORK)
studio.work=WORK
studio.review=OUT/'Review'
cv.setNumThreads(3)

@lru_cache
def glove():
    return gesture()

def passage(src,start,end,replacement):
    lo=src.index(start)
    hi=src.index(end,lo)
    return src[:lo]+replacement+src[hi:]

def melt(f):
    a=studio.rgb(CWORK/'Rime'/f'{f}.png')
    shot=studio.rgb(OUT/'Rain'/f'{f}.png')
    assert shot.shape==(374,192,3),shot.shape
    y,x=np.mgrid[:374,:192].astype('f')
    d=np.clip((y-11.)/21.,0,1)
    width=55.+42.*np.exp(-.5*((y-75.)/56.)**2)
    mask=np.clip((width-abs(x-(93.+.05*y)))/21.,0.,1.)*d*np.clip((373.-y)/31.,0.,1.)
    mask=mask*mask*(3.-2.*mask)
    # Render region shares the original camera and world coordinates.
    # Keep the rolling contact highlight and impart a short shutter to the drop.
    # Only the highlights exposed by refraction bloom. At full size the
    # moving sparkle must read over the dark bracket without a drawn rim.
    t=f-9399
    d=max(0,f-9419)
    pulse=np.exp(-.5*((y-(66.+77.*min(t/17.,1.)))/10.)**2-.5*((x-92.)/6.)**2)
    bloom=np.maximum(shot[:,:,1].astype('f')-192.,0.)
    # Move the bead slightly inward toward the first-person palm/thenar.
    spot=np.exp(-.5*((x-(112.+.141*d*d+.97*d))/11.)**2-
                .5*((y-(151.+min(t,20)*1.22+.41*d*d+1.17*d))/13.)**2)
    sparkle=spot*(1.0*cv.GaussianBlur(bloom,(0,0),2.1)+.48*bloom)
    ct=np.clip((f-9426.)/6.,0.,1.);ct=ct*ct*(3.-2.*ct)
    contact=.62*np.exp(-.5*((x-124.)/17.)**2-.5*((y-183.)/13.)**2)*ct
    shine=spot*(4.+max(0,t-18)*.61)+pulse*26.+contact*19.
    run=np.stack((sparkle+shine*.72,sparkle+shine*.9,sparkle+shine),-1)
    shot=np.clip(shot+run,0,255).astype('uint8')
    if f>=9421:
        weight=np.exp(-((y-(176.+.41*d*d+1.17*d))/28.)**2-((x-110.)/32.)**2)
        speed=np.array((.28*d+1.,.82*d+1.17),'f')
        plate=np.mean([cv.remap(shot,x+t*speed[0],y+t*speed[1],cv.INTER_LINEAR,
                                borderMode=cv.BORDER_REPLICATE) for t in np.linspace(-.15,.15,7,dtype='f')],0)
        shot=np.rint(shot+(plate-shot)*weight[:,:,None]).astype('uint8')
    roi=a[376:750,248:440]
    roi[:]=np.rint(roi+(shot.astype('f')-roi)*mask[...,None]).astype('uint8')
    return a

class Hand(refraction.Hand):
    def __init__(self,w,ctx):
        super().__init__(w,ctx)
        self.tex['mitt'].release()
        self.upload('mitt',glove())
        src=passage(self.frag,'uniform sampler2D gobo,bounce;','void main()',
                    '#define CUTS\n'+(HERE/'relay.glsl').read_text(encoding='utf8')+'\n'
                    +(HERE/'breeze.glsl').read_text(encoding='utf8')+'\n')
        self.frag=passage(src,'    vec2 q=turn(.067','    c=put(c,glove);',
            '''    float scale=(.404+.036*(1.-reach)-.09*(1.-l))/.404;
    vec2 rest=vec2(348.,763.)+turn(.51*(1.-w))*(px-palm)/scale;
    vec4 glove=gloved(px,rest,c);
    if(opts==1){pixel=vec4(vec3(glove.a),1.);return;}
''')
        self.frag=passage(self.frag,'        if(held){','        vec4 flower=',
            '''        if(held){
            c=flutter(c,px,glove.a,vec4(319.,771.,166.,149.),2.165);
            if(opts==0)c=poem(c,px);
            pixel=vec4(c,1.);
            return;
        }
''')
    def content(self,f):
        if f<9432:
            im=melt(f)
            self.light(im)
            return im
        return super().content(f)

class Return(trill.Plates):
    def __init__(self,w):
        super().__init__(w)
        self.mix=Hand(w,self.c)

class Departure(echo08.Chase):
    def __init__(self,w):
        super().__init__(w)
        self.tex['mitt'].release()
        self.upload('mitt',glove())
        src=self.end
        old=(C7/'suede.glsl').read_text(encoding='utf8')
        assert src.count(old)==1
        src=src.replace(old,'float soft(vec2 p,vec2 h){return exp(-dot(p/h,p/h));}\n'
                            +(HERE/'relay.glsl').read_text(encoding='utf8')+'\n'
                            +(HERE/'breeze.glsl').read_text(encoding='utf8'))
        self.end=passage(src,'    vec2 g=(vec2(709.','    vec2 st;',
            '''    vec4 glove=gloved(px,p+vec2(348.,763.),c);
    if(f<9556.)c=put(c,glove);
    if(f<9552.)return flutter(c,px,glove.a,wingPos,spinDepth.x);
''')

def movement(a,b):
    for start,end,scene in [(a,min(b,9538),Return),(max(a,9538),b,Departure)]:
        if end<=start:continue
        print(scene.__name__, start, end, flush=True)
        camera=scene(1920)
        try:
            for f in range(start,end):
                yield f,camera.render(f)
        finally:
            camera.c.release()
            del camera

def film(name,a,b):
    assert 9338<=a<b<=9558
    path=OUT/'Film'/f'{name}.mp4'
    keys=','.join(str((f-a)/30.) for f in (9358,9399,9420,9432,9469,9503,9538,9547) if a<f<b)
    args=[*studio.FF,'-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-framerate','30',
          '-i','pipe:0','-i',str(studio.wav),'-map','0:v','-map','1:a',
          '-af',f'atrim=start_sample={a*1470}:end_sample={b*1470},asetpts=PTS-STARTPTS',
          '-c:a','aac','-b:a','320k','-vf','scale=out_color_matrix=bt709:in_range=full:out_range=limited,format=yuv420p',
          '-c:v','libx264','-preset','veryfast','-threads','4','-qp','0','-g','45',
          '-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',
          '-video_track_timescale','90000','-movie_timescale','90000']
    if keys:args+=['-force_key_frames',keys]
    with subprocess.Popen([*args,str(path)],stdin=subprocess.PIPE) as p:
        for f,img in movement(a,b):
            p.stdin.write(img.tobytes())
            if f%30==0:print(f,flush=True)
    assert p.returncode==0
    print(path,flush=True)

def board(name,frames):
    a=Hand(1920,None)
    sky=studio.rgb(PROD/'08/Art/Ante.png')
    cells=[]
    for f in frames:
        new=a.compose(f,sky if f>=9503 else None)
        old=next(studio.decode(FULL,0,f,f+1))[1]
        cells.append(np.hstack((old[375:961,:827],new[375:961,:827])))
    a.c.release()
    Image.fromarray(np.vstack(cells)).save(OUT/'Review'/(name+'.jpg'),quality=95,subsampling=0)

if __name__=='__main__':
    mode,tag,*args=sys.argv[1:]
    assert tag.isidentifier()
    if mode=='board':
        board(tag,list(map(int,args)))
    elif mode=='film':
        film(tag,*map(int,args))
    else:
        raise ValueError(mode)

