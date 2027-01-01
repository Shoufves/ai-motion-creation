"""Run on the realtime_subtitle interpreter, using the project PV/runtime."""
from press import *
import argparse,subprocess,time
import imageio_ffmpeg as ff
import av

def board(fs,w,cols,path):
    r=Paper(w)
    tiles=[]
    for f in fs:
        tile=r.render(f)
        at.cv.putText(tile,str(f),(7,22),0,.54,(0,0,0),3,at.cv.LINE_AA)
        at.cv.putText(tile,str(f),(7,22),0,.54,(255,255,255),1,at.cv.LINE_AA)
        tiles.append(tile)
    while len(tiles)%cols:tiles.append(tiles[0]*0)
    at.put(path,np.vstack([np.hstack(tiles[i:i+cols]) for i in range(0,len(tiles),cols)]))
def movie(lo,hi,w,path,sound):
    r=Paper(w)
    if path.exists():raise FileExistsError(path)
    cmd=[ff.get_ffmpeg_exe(),'-nostdin','-loglevel','error','-xerror','-n',
        '-f','rawvideo','-pixel_format','rgb24','-video_size','%dx%d'%r.dims,'-framerate','30','-i','pipe:0']
    if sound:
        cmd+=['-i',MIX,'-af',f'atrim=start_sample={1470*lo}:end_sample={1470*hi},asetpts=PTS-STARTPTS','-c:a','aac','-b:a','392k','-movie_timescale','44100']
    else:cmd+=['-an','-movie_timescale','90000']
    cmd+=['-c:v','libx264','-preset','veryfast' if w<1920 else 'medium',
        '-crf','14' if w<1920 else '11','-pix_fmt','yuv420p','-g','60','-x264-params','open-gop=0',
        '-threads','8','-video_track_timescale','90000','-movflags','+faststart',path]
    start=time.monotonic()
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
        for f in range(lo,hi):
            p.stdin.write(r.render(f).tobytes())
            if (f-lo)%70==0:print(f,round(time.monotonic()-start,1),flush=True)
    if p.returncode:raise RuntimeError(p.returncode)
    print(path,time.monotonic()-start,flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('label')
    p.add_argument('-w',type=int,default=512)
    p.add_argument('-g',type=int,default=3)
    p.add_argument('-f',nargs='+',type=int)
    p.add_argument('-m',nargs=2,type=int,default=(F0,F1))
    p.add_argument('-a',action='store_true')
    o=p.parse_args()
    if o.f:board(o.f,o.w,o.g,DEST/(o.label+'.jpg'))
    else:movie(*o.m,o.w,DEST/(o.label+'.mp4'),o.a)
