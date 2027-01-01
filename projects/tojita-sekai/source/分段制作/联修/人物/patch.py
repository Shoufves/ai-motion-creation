"""Lossless YUV420 source patches and contextual sound review clips."""
from nacre import av, np, cv, sys, tmp, imageio_ffmpeg, OUT, WAV, keyframes, back, water, trail
import json
import hashlib
import subprocess
import gc
from pathlib import Path

ZONES = {
    'Back': (6864,7140, [(6879,7130,back)]),
    'Lake': (8154,8310, [(8170,8283,water),(8283,8289,trail)])
}
FF=[imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-nostdin','-loglevel','error','-xerror','-n']
BT=['-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv']
YUV=['-f','rawvideo','-video_size','1920x1080','-pix_fmt','yuv420p','-framerate','30',*BT,'-i','-']
P=OUT/'Patches'
P.mkdir(exist_ok=True)


def yuv(rgb, matrix):
    return av.VideoFrame.from_ndarray(rgb,format='rgb24').reformat(
        format='yuv420p',dst_colorspace=matrix).to_ndarray()


def render_patch(f, frame, camera):
    raw = frame.to_ndarray()
    # The two old masters used different RGB-to-YUV coefficients. Preserve
    # the decoded YUV outside the actual changed pixels including Frost06.
    matrix = 'ITU601' if f < 7160 else 'ITU709'
    new = camera(f, True)
    after = yuv(new,matrix)
    if f>=8283:
        # Drop transition was painted with the true Chase shutter. Only its
        # residual diffraction changes, computed on the same motion samples.
        old = camera(f,False)
    else:
        old = camera(f, False)
    before = yuv(old,matrix)
    delta = cv.absdiff(after, before)
    if not np.any(delta):
        return raw, (0,0,0,0,0,0.,0.)
    x,y,w,h = cv.boundingRect(delta[:1080])
    err = cv.absdiff(raw,before)
    # Difference the two uncompressed renderings, then expand one edge
    # sample so no trace of a displaced outline survives H264 filtering.
    mask = cv.dilate((delta[:1080]>0).astype('uint8'),np.ones((5,5),np.uint8))
    if f>=8260:
        mask = (delta[:1080]>0).astype('uint8')
    chroma = cv.resize(mask,(960,540),interpolation=cv.INTER_AREA)
    mask = np.vstack((mask,np.tile(chroma.reshape(270,1920),(2,1))))
    mask = (mask > 0) | (delta > 0)
    diff = np.abs(after.astype('i2')-raw)
    if f>=8260:
        # Radiometric change is smooth and mostly sub-code-value in the far
        # field; retain existing fine texture in unaffected optical fringes.
        weight=np.clip(delta.astype('f')*.14,0,1)
        raw[mask]=np.uint8(raw[mask]+(after[mask].astype('f')-raw[mask])*weight[mask]+.5)
    else:
        raw[mask] = after[mask]
    return raw, (x,y,w,h,int(mask.sum()),float(err.mean()),float(diff[mask].mean()))


def patch(label,zone):
    start,end,spans = ZONES[zone]
    bucket=OUT/(label+'_'+zone)
    path=P/(bucket.name+'.mkv')
    cmd=[*FF,*YUV,'-an','-c:v','ffv1','-level','3','-threads','4','-slices','8','-g','12',str(path)]
    report={}
    ctx=camera=last=None
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        try:
            for a,b,kind in spans:
                if last!=kind:
                    if ctx is not None:
                        ctx.release()
                        del ctx,camera
                        gc.collect()
                    ctx,camera=kind()
                    last=kind
                for f,base in keyframes(a,b):
                    patched,info=render_patch(f,base,camera)
                    report[f]=(*info,hashlib.sha256(patched).hexdigest())
                    if f%20==0 or f in {6879,6989,6990,7050,7130,8170,8260,8283,8288}:
                        print(f,info,flush=True)
                    if info[-2] > 5.5:
                        raise RuntimeError(('source no longer matches reference',f,info))
                    proc.stdin.write(patched.tobytes())
        finally:
            if ctx is not None:
                ctx.release()
    if proc.returncode:
        raise RuntimeError(proc.returncode)
    (P/(bucket.name+'.json')).write_text(json.dumps(report,indent=1),encoding='utf8')
    preview(label,zone)


def preview(label,zone):
    start,end,spans=ZONES[zone]
    bucket=OUT/(label+'_'+zone)
    path=P/(bucket.name+'.mkv')
    report=json.loads((P/(bucket.name+'.json')).read_text(encoding='utf8'))
    keys=','.join(str((k-start)/30) for a,b,_ in spans for k in (a,b))
    cmd=[*FF,*YUV,'-i',str(WAV),'-map','0:v:0','-map','1:a:0',
         '-af',f'atrim=start_sample={start*1470}:end_sample={end*1470},asetpts=PTS-STARTPTS',
         '-c:v','libx264','-threads','4','-preset','veryfast','-crf','10','-g','30',
         '-x264-params','open-gop=0','-forced-idr','1','-force_key_frames',keys,
         *BT,'-c:a','aac','-b:a','384k','-movflags','+faststart',
         '-movie_timescale','90000','-video_track_timescale','90000',str(bucket.with_suffix('.mp4'))]
    with av.open(str(path)) as source,subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        clip=source.decode(video=0)
        cnt=0
        for f,base in keyframes(start,end):
            if str(f) in report:
                fr=next(clip)
                assert abs(fr.time-cnt/30)<.0006
                frame=fr.to_ndarray()
                assert hashlib.sha256(frame).hexdigest()==report[str(f)][-1]
                cnt+=1
            else:
                frame=base.to_ndarray()
            proc.stdin.write(frame.tobytes())
        assert next(clip,None) is None
    assert proc.returncode==0 and cnt==len(report)
    affected=[int(k) for k,v in report.items() if v[4]]
    print(bucket, 'first/last change', min(affected),max(affected),cnt,'verified',flush=True)


if __name__=='__main__':
    tmp()
    label,zone,*flags=sys.argv[1:]
    assert label.isidentifier()
    (preview if flags else patch)(label,zone)
