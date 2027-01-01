"""Non-destructive 01/02 refinements. Every timing is an absolute 30 fps frame."""
from pathlib import Path
import os, sys, tempfile, subprocess, argparse

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SOURCE = Path('production')
MASTER = SOURCE / '完整版/Tojita_Sekai.mp4'
AUDIO = ROOT / 'PV/edit/Tojita_Sekai.wav'
OUT = SOURCE / 'Refine08/Light'
WORK = OUT / 'Work'
WORK.mkdir(parents=True, exist_ok=True)
CACHE = SOURCE / '02/Final05/Work/sunprint.glsl'
PART = ROOT / '分段制作/02'
assert CACHE.is_file() and MASTER.is_file() and AUDIO.is_file()
assert all((SOURCE / ('02/' + ver) / sub).is_dir() for ver, subs in
           [('Final05', ['Work','Review','Art']),('Final04_3',['Work','Film','Art','Review'])]
           for sub in subs)
sys.dont_write_bytecode = True
sys.path[:0] = [str(ROOT/'PV/runtime'),str(PART/'正式05')]
import av, cv2 as cv, numpy as np, imageio_ffmpeg as ff
import breath as B
import headwind as H

assert Path(H.__file__).resolve() == PART/'正式04_3/headwind.py'
cv.setNumThreads(2)
for key in ('TEMP','TMP','TMPDIR'):
    os.environ[key] = str(WORK)
tempfile.tempdir = str(WORK)
L = B.lookout
L.sunlight.HERE = L.beam.MOTION = B.WORK = H.WORK = H.E.WORK = H.blue.WORK = H.studio.WORK = WORK
L.beam.FILM = H.REV = H.blue.REVIEW = OUT
L.sunlight.wind = lambda: B.Image.new('RGBA',L.figure.SIZE)
legacy = H.E.fragment
TIMES = {'Relay': (480, 630, 539, 574), 'Iris': (1020, 1360, 1049, 1330)}


def source(file):
    return (HERE/file).read_text(encoding='utf8')


def replace(s, left, right, value):
    a = s.index(left)
    b = s.index(right,a)
    return s[:a] + value + '\n' + s[b:]


def wide(control=False):
    s = CACHE.read_text(encoding='utf8')
    if not control:
        s = replace(s, 'vec3 slip(vec2 p,vec3 normal)', 'vec3 projectedSky(', source('wind.glsl'))
        s = s.replace(' vec2 root=vec2(360.4,587.5);',' vec2 root=vec2(360.4-80.*(1.-e(554.,565.)),587.5);')
        s = s.replace('base=mix(base,pigment,flower.a);','base=mix(base,pigment,flower.a*e(558.,565.));')
        s = s.replace('base=mix(base,leaf,sprig.a);','base=mix(base,leaf,sprig.a*e(558.,565.));')
        s = s.replace('*.085,wire);','*.085,wire*e(558.,565.));')
        s = s.replace(' float hot=e(563.,573.);','''
 float blurLine=exp(-pow(abs(pt.y-622.+.0927*d)/18.,2.))*cut(344.,392.,pt.x);
 base=mix(base,textureLod(nightPic,pt/plate,4.).rgb,blurLine*(1.-e(562.,570.))*.82);
 float hot=e(563.,573.);''')
        s = s.replace('void main(){',source('fresnel.glsl')+'\nvoid main(){')
        s = replace(s, ' if(f>=549. && f<690.)', ' if(f>=662. && f<797.)', '''
 if(f>=539. && f<574.)rgb=lightAngle(p,ink,rgb);
 if(f>=574. && f<690.)rgb=electricSun(p,ink);''')
    (WORK/'sunprint.glsl').write_text(s,encoding='utf8')
    c = L.Camera(True)
    c.art = B.Breeze()
    c.ink = B.typeset
    return c


def closeup(control=False):
    def fragment(scale):
        s = legacy(scale)
        if not control:
            s = s.replace('vec3 aperture(vec2 p){',source('lock.glsl')+'\nvec3 aperture(vec2 p){')
            s = replace(s,' float edge=q.x+',' float breadth=', '''
 float edge=q.x+(3.17*folded-1.93*frost)*e(1144.,1177.)*(1.-e(1177.,1198.));''')
            s = s.replace('breadth+=e(1185.,1200.)*','breadth+=e(1185.,1200.)*(1.-e(1197.,1223.))*')
            s = replace(s,' float thick=(41.', ' vec3 dry=',source('left_depth.glsl'))
            s = replace(s,' float u=clamp(.568+', ' c=mix(c,mix(vec3(.012,.027,.098)',source('left_rail.glsl'))
            s = replace(s,' float lip=15.', ' // Reflected skylight',source('right_rail.glsl'))
        (WORK/'latch.glsl').write_text(s,encoding='utf8')
        return s
    H.E.fragment = fragment
    return H.Opening(1920,1144)


def scenery(start, stop):
    with av.open(str(MASTER)) as m:
        s=m.streams.video[0]
        s.thread_count=2
        m.seek(int((start-1)/30/s.time_base),stream=s)
        for frame in m.decode(s):
            n=round(frame.time*30)
            if n>=stop:break
            if n>=start:
                yield n,frame.to_ndarray(format='rgba',src_colorspace='ITU709').tobytes()


def draw(numbers, control=False):
    camera=None
    unit=None
    try:
        for n in numbers:
            fn = wide if n<1144 else closeup
            if unit is not fn:
                if camera:
                    camera.ctx.release()
                    camera=None
                camera = fn(control)
                unit = fn
            raw = camera.draw(n) if n<1144 else camera.render(n)[0]
            if not control and 556 <= n <= 568:
                # Short shutter while the housing rounds the corner. No blur
                # is applied to the letters or the subsequent light beam.
                total = np.frombuffer(raw,np.uint8).astype(np.uint16)
                for d in (-3,-2,-1,1,2,3):
                    camera.p['f'].value=n+d*.032
                    camera.dest.use()
                    camera.vao.render(vertices=3)
                    sub = camera.dest.read(components=4,alignment=1)
                    total += np.frombuffer(sub,np.uint8)
                raw=((total+3)//7).astype(np.uint8).tobytes()
            assert len(raw)==1920*1080*4
            yield n,raw
    finally:
        if camera:
            camera.ctx.release()


def samples(numbers, control):
    for n,raw in draw(sorted(numbers),control):
        t=np.frombuffer(raw,np.uint8).reshape(1080,1920,4)
        path=WORK/(('source' if control else 'test')+str(n)+'.png')
        cv.imencode('.png',cv.cvtColor(t,cv.COLOR_RGBA2BGR),[cv.IMWRITE_PNG_COMPRESSION,1])[1].tofile(str(path))
        print(n,flush=True)


def export(tag):
    lo,hi,a,b = TIMES[tag]
    result=OUT/(tag+'.mp4')
    staging=WORK/(tag+'.partial.mp4')
    cmd=[ff.get_ffmpeg_exe(),'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','1920x1080',
         '-r','30','-i','pipe:0','-ss',str(lo/30),'-t',str((hi-lo)/30),'-i',str(AUDIO),
         '-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264',
         '-threads','4','-preset','fast','-crf','12','-video_track_timescale','90000',
         '-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-color_range','tv',
         '-c:a','aac','-b:a','320k','-movflags','+faststart',str(staging)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as pipe:
        n=lo
        try:
            for part in [scenery(lo,a), draw(range(a,b)), scenery(b,hi)]:
                for i,data in part:
                    assert i==n,(i,n)
                    pipe.stdin.write(data)
                    if n%30==0:print(n,flush=True)
                    n+=1
            assert n==hi
        finally:
            pipe.stdin.close()
        if pipe.wait()!=0:raise RuntimeError('encode failed')
    with av.open(str(staging)) as m:
        assert m.streams.video[0].frames==hi-lo
    staging.replace(result)
    print(result,flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--sample',type=int,nargs='+')
    p.add_argument('--control',action='store_true')
    p.add_argument('--movie',choices=TIMES.keys(),nargs='+')
    a=p.parse_args()
    if a.sample:samples(a.sample,a.control)
    for name in a.movie or []:
        # The archived rail generator caches buffers on its first GL context.
        if a.sample or len(a.movie)>1:
            subprocess.run([sys.executable,'-B','-X','utf8',str(Path(__file__).resolve()),
                            '--movie',name],check=True)
        else:
            export(name)
