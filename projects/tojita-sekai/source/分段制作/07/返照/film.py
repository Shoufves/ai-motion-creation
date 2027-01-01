"""07. Join H.264 picture only. The voice crossing F8010 belongs to a single WAV."""
import sys, subprocess
from mirror import HERE, HOME, WORK, FILM, REV, MASTER, BACK, START, PUNCH, STOP, FF, av

sys.path.insert(0,str(HERE.parents[1]/'完整版'))
from assemble import inspect, pictures

CUT=8845
LEAD=7945
NAME='TS07_Prism'
LEADER=WORK/'Palm.mp4'
JOINT=REV/'06_to_07_Prism.mp4'
MAIN=FILM/(NAME+'.mp4')
CLEAN=FILM/(NAME+'_clean.mp4')
RISE=HOME/'Rise/RiseFinal.mp4'
END=HOME/'Break/BreakSeal.mp4'

def leader():
    if not LEADER.exists():
        subprocess.run([*FF,'-ss',f'{(LEAD-6870)/30:.9f}','-i',BACK,'-map','0:v:0','-c:v','copy',
                        '-video_track_timescale','90000','-movie_timescale','90000',LEADER],check=True)
    inspect(LEADER,START-LEAD)
    if pictures(LEADER)!=pictures(BACK)[LEAD-6870:]:
        raise RuntimeError('Tail of 06 has changed')

def shots(intro='Bell',rise=RISE,end=END):
    return [(START,PUNCH,WORK/(intro+'.mp4')),(PUNCH,CUT,rise),(CUT,STOP,end)]

def mux(layers,out):
    first=f=layers[0][0]
    manifest=['ffconcat version 1.0']
    for a,b,path in layers:
        inspect(path,b-a)
        with av.open(str(path)) as c:
            s=c.streams.video[0]
            assert a==f and s.time_base*90000==1 and len(c.streams)==1,(f,path)
        manifest.extend([f"file 'file:{path.as_posix()}'",f'duration {(b-a)/30:.9f}'])
        f=b
    subprocess.run([*FF,'-protocol_whitelist','pipe,file','-f','concat','-safe','0','-i','pipe:0',
        '-i',MASTER,'-map','0:v:0','-map','1:a:0','-c:v','copy','-video_track_timescale','90000',
        '-af',f'atrim=start_sample={1470*first}:end_sample={1470*f},asetpts=PTS-STARTPTS',
        '-c:a','aac','-b:a','448k','-aac_ms','0','-movie_timescale','44100','-movflags','+faststart',out],
        input=('\n'.join(manifest)+'\n').encode('utf8'),check=True)
    inspect(out,f-first)
    print(out,flush=True)

if __name__=='__main__':
    mode,*args=sys.argv[1:]
    if mode=='preview':
        leader()
        mux([(LEAD,START,LEADER)]+shots(*args[1:]),REV/(args[0]+'.mp4'))
    elif mode=='publish':
        leader()
        mux(shots(),MAIN)
        mux(shots('BellBare'),CLEAN)
        mux([(LEAD,START,LEADER)]+shots(),JOINT)
    else: raise ValueError(mode)
