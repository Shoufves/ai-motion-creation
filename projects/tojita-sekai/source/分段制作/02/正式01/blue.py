"""02: The blue margin. All shader and performance cues are absolute song frames."""
import sys, os, tempfile
from pathlib import Path
from contextlib import ExitStack
import json, csv, shutil, subprocess, time
SRC=Path(__file__).resolve().parent
ROOT=SRC.parents[2]
D=Path("production/02/Final01")
ART,WORK,REVIEW,FILM=[D/x for x in ("Art","Work","Review","Film")]
WAV=ROOT/"分段制作/02.wav"
MIX=ROOT/"PV/edit/Tojita_Sekai.wav"
PREV=D.parents[1]/"01/Final04_3/Film/TS01_Sunprint_v04_3_F1019.png"
FIRST=ROOT/"分段制作/01"
assert D.parts[-3:]==("TojitaSekai_Production","02","Final01")
for k in ('TMP','TEMP','TMPDIR'):os.environ[k]=str(WORK)
tempfile.tempdir=str(WORK)
sys.path[:0]=[str(ROOT/'PV/runtime'),str(FIRST/'正式04_3')]
import cv2 as cv, numpy as np
from PIL import Image,ImageDraw,ImageFont
import imageio_ffmpeg as ff
cv.setNumThreads(3)
def init():
    for p in ART,WORK,REVIEW,FILM:p.mkdir(exist_ok=True,parents=True)
def first():
    import lookout
    lookout.OUT=D
    lookout.beam.MOTION=WORK
    lookout.beam.FILM=REVIEW
    lookout.assemble()
    # The established wind field and the ink are evaluated at the actual song frame.
    cache=WORK/'sunprint.glsl'
    frag=cache.read_text(encoding='utf8')
    seam=SRC/'slip.glsl'
    if seam.exists():
        frag=frag.replace('vec3 projectedSky(',seam.read_text(encoding='utf8')+'\nvec3 projectedSky(')
        frag=frag.replace('normal=mix(normal,restored,clear);','normal=mix(normal,restored,clear); if(f>1048.)normal=slip(p,normal);')
    frag=frag.replace('rgb=mix(rgb,dark,ink);\n }\n return rgb;\n}\n\nvoid main()', 'rgb=mix(rgb,dark,ink*(1.-e(1025.,1055.)));\n }\n return rgb;\n}\n\nvoid main()')
    assert '1025.,1055.' in frag
    cache.write_text(frag,encoding='utf8')
    cam=lookout.Camera(True)
    cam.art=lookout.figure.Cel('A')
    return cam

def match():
    cam=first()
    out=[]
    for i in [1019,1020,1021,1040,1058,1110,1143]:
        a=np.frombuffer(cam.draw(i),'u1').reshape(1080,1920,4)[:,:,:3].copy()
        Image.fromarray(a).save(REVIEW/f'Source_{i}.png',compress_level=2)
        out.append(a)
    ref=np.asarray(Image.open(PREV).convert('RGB'))
    cmp=lambda a,b:float(cv.absdiff(a,b).mean())
    print('1019 vs locked decode / step 1 / step 2',cmp(ref,out[0]),cmp(*out[:2]),cmp(*out[1:3]),flush=True)
    Image.fromarray(np.vstack([np.hstack([a[702:964,550:1060] for a in [ref,*out[:2]]]),np.hstack([a[124:386,499:1009] for a in [ref,*out[:2]]])])).save(REVIEW/'Stitch.png')
    assert cmp(ref,out[0])<4
def run(args):
    init()
    if args[0]=='match':return match()
    import studio
    studio.run(args)
if __name__=='__main__':run(sys.argv[1:])
