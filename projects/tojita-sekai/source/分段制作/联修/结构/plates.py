"""Replace just the affected pixels of the approved 30 fps timeline."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
from scipy.io import wavfile
from stay import cv, np, PROJ, ROOT, OUT, WORK
import av
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
MIX = PROJ / "PV/edit/Tojita_Sekai.wav"
BASE = ROOT / "完整版/Tojita_Sekai.mp4"
SHOTS = {"Stay": (2853,2865,2929,2943,1), "Slip": (4272,4283,4320,4332,5)}

def frames(path, lo, hi):
    with av.open(str(path)) as c:
        v = c.streams.video[0]
        v.thread_count = 3
        c.seek(int(lo/(v.time_base*30)), stream=v)
        for im in c.decode(v):
            f = round(im.pts * v.time_base * 30)
            if f < lo:
                continue
            if f >= hi:
                break
            assert im.pts * v.time_base * 30 == f
            assert im.format.name == "yuv420p" and im.colorspace == 1
            yield f, im.to_ndarray()

def writer(dest, bounds=None):
    cmd = [FF,"-v","error","-nostdin","-y","-f","rawvideo","-pix_fmt","yuv420p",
           "-s","1920x1080","-framerate","30","-color_range","tv","-colorspace","bt709",
           "-color_primaries","bt709","-color_trc","bt709","-i","pipe:0"]
    if bounds:
        first,last = bounds
        cmd.extend(["-i",str(MIX),"-filter:a",f"atrim=start_sample={1470*first}:end_sample={1470*last},asetpts=PTS-STARTPTS",
                    "-c:a","aac","-b:a","320k","-preset","veryfast","-crf","10"])
    else:
        cmd.extend(["-an","-preset","ultrafast","-qp","0"])
    cmd.extend(["-c:v","libx264","-threads","3","-color_range","tv","-colorspace","bt709",
                "-color_primaries","bt709","-color_trc","bt709","-video_track_timescale","90000",
                "-movflags","+faststart",str(dest)])
    return subprocess.Popen(cmd,stdin=subprocess.PIPE)

def patch(old, new, base, matrix):
    # Unmodified image zones remain *the same decoded YUV samples*.  Writes
    # taper only outside the actual change, to leave no compression contour.
    norm = np.max(cv.absdiff(old,new), axis=2)
    m = cv.dilate(np.minimum(norm.astype("f")*.34,1.), np.ones((9,9),"u1"))
    m = cv.GaussianBlur(m,(9,9),1.65)
    changed = cv.boundingRect((m>0).astype("u1"))
    chroma = cv.resize(m,(960,540),interpolation=cv.INTER_AREA).reshape(270,1920)
    weight = np.vstack((m,chroma,chroma))
    yuv = av.VideoFrame.from_ndarray(new,format="bgr24").reformat(
        format="yuv420p",dst_colorspace=matrix).to_ndarray()
    pixels = np.rint(base + (yuv.astype("f")-base)*weight).astype("u1")
    assert np.array_equal(pixels[weight==0],base[weight==0])
    return pixels, changed

def digest(a):
    return hashlib.sha256(a).hexdigest()

def verify_audio(path, a, b):
    rate, samples = wavfile.read(MIX, mmap=True)
    assert rate==44100 and samples.shape[1]==2 and samples.dtype==np.float32
    ref = samples[1470*a:1470*b]
    buf = subprocess.check_output([FF,"-v","error","-i",str(path),"-vn","-f","f32le","pipe:1"])
    got = np.frombuffer(buf,"<f4").reshape(-1,2)
    assert len(ref)<=len(got)<len(ref)+1024
    coefficients = []
    for t in range(1536,len(ref)-6656,4096):
        for channel in range(2):
            x = got[t:t+4096,channel]
            y = ref[t-768:t+4096+768,channel]
            z = cv.matchTemplate(y.copy().reshape(1,-1),x.copy().reshape(1,-1),cv.TM_CCORR_NORMED)
            assert np.argmax(z)==768
            coefficients.append(float(np.max(z)))
    return dict(stereo_windows=len(coefficients),max_shift=0,min_corr=min(coefficients))

def assemble(name, dest, base_file, bounds, render):
    first,lo,hi,last,matrix = bounds
    dest.mkdir(exist_ok=True,parents=True)
    patch_file = dest / f"{name}_F{lo}-{hi-1}.mp4"
    preview = dest / f"{name}_Review.mp4"
    manifest = dict(range=[lo,hi],review=[first,last],source=str(base_file),
                    patch=str(patch_file),preview=str(preview),matte_bounds={})
    hashes = []
    with writer(patch_file) as film, writer(preview,(first,last)) as short:
        for idx,(f,pixels) in enumerate(frames(base_file,first,last)):
            assert f==first+idx
            if lo<=f<hi:
                old,new = render(f)
                pixels, bb = patch(old,new,pixels,matrix)
                manifest["matte_bounds"][f] = bb
                hashes.append(digest(pixels))
                film.stdin.write(pixels.tobytes())
            short.stdin.write(pixels.tobytes())
        assert idx+1==last-first and len(hashes)==hi-lo
        short.stdin.close()
        film.stdin.close()
        assert film.wait()==0 and short.wait()==0
    assert hashes==[digest(p) for _,p in frames(patch_file,0,hi-lo+1)]
    assert sum(1 for _ in frames(preview,0,last-first+1)) == last-first
    manifest["verified_frames"] = len(hashes)
    manifest["audio"] = verify_audio(preview, first, last)
    manifest["sha256"] = hashlib.sha256(patch_file.read_bytes()).hexdigest()
    (dest/f"{name}.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2), encoding="utf8")
    print(patch_file,manifest["verified_frames"],manifest["audio"],flush=True)

def pair(name, f):
    before = ROOT/f"Polish/Rift/{f}.png" if name=="Stay" else WORK/name/f"Was{f}.png"
    return cv.imread(str(before)),cv.imread(str(WORK/name/f"Now{f}.png"))

if __name__=="__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("names",nargs="+",choices=SHOTS)
    ap.add_argument("--base",type=Path,default=BASE)
    args = ap.parse_args()
    for name in args.names:
        assemble(name,OUT,args.base,SHOTS[name],lambda f:pair(name,f))
