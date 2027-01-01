"""01+02 / 05. Local, absolute-frame review renders only."""
from pathlib import Path
import os,sys,tempfile,time
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
assert HERE.parts[-3:]==('分段制作','02','正式05')
OUT=Path('production/02/Final05')
assert OUT.resolve()==OUT
WORK,REV,ART=[OUT/t for t in ('Work','Review','Art')]
for path in (WORK,REV,ART):
    assert path.resolve().parent==OUT
    path.mkdir(parents=True,exist_ok=True)
sys.dont_write_bytecode=True
PART1,PART2=[ROOT/'分段制作'/k for k in ('01','02')]
PREV=WORK/'Base04_4.mp4'
SOURCE=OUT.parents[1]
CLEAN1=SOURCE/'01/Final04_3/Film/TS01_Sunprint_v04_3_clean.mp4'
CLEAN2=SOURCE/'02/Final04_3/Film/TS02_Headwind_v04_3_clean.mp4'
sys.path.insert(0,str(PART2/'验证E'))
import door as E
from door import gl,np,cv,Image,ImageDraw,ImageFont,studio,blue,lookout,ExitStack
for name in ('TMP','TMPDIR','TEMP'):os.environ[name]=str(WORK)
tempfile.tempdir=str(WORK)
assert Path(E.__file__).resolve()==PART2/'验证E/door.py'
assert Path(lookout.__file__).resolve()==PART1/'正式04_3/lookout.py'
assert Path(studio.__file__).resolve()==PART2/'正式01/studio.py'
blue.WORK=E.WORK=studio.WORK=WORK
blue.D=OUT
blue.REVIEW=REV
lookout.beam.MOTION=WORK
lookout.beam.FILM=REV
sys.path[:0]=[str(HERE),str(PART2/'正式04_3'),str(PART2/'正式04')]

def clip(tag,lo,hi,frames,width=1920,clean=False):
    assert tag.isidentifier() and ((lo,hi)==(264,1125) or 1450<=lo<hi<=1940)
    paths=[REV/(tag+'.mp4')]
    if clean:paths.append(REV/(tag+'_clean.mp4'))
    assert not any(x.exists() for x in paths)
    with ExitStack() as stack:
        pipes=[studio.pipe(stack,path,(width,width*9//16),lo,hi,14) for path in paths]
        start=time.monotonic()
        for f,buffers in zip(range(lo,hi),frames,strict=True):
            for i,pipe in enumerate(pipes):pipe.stdin.write(buffers[i])
            if (f-lo)%150==0:print(tag,f,round(time.monotonic()-start,1),flush=True)
        for pipe in pipes:pipe.stdin.close()
        for pipe in pipes:assert pipe.wait()==0
    print(paths,flush=True)
