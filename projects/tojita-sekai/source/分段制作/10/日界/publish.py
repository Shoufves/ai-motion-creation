"""Single-pass stage export, no input from review proxies. Choir and the five petals remain separate."""
from project import *
import hashlib,json,shutil
A,B,T=11046,11071,12570
def sha(path):
    with path.open('rb') as src:
        return hashlib.file_digest(src,'sha256').hexdigest() if hasattr(hashlib,'file_digest') else hashlib.sha256(src.read()).hexdigest()
def master(name):
    folder=C/'Frames'/name
    if shutil.disk_usage(C).free<9_000_000_000:raise OSError('Need 9 GB free for editable frames')
    folder.mkdir(exist_ok=False)
    for q in ('Ink','Fig','Scope'): (folder/q).mkdir()
    marks=[]
    def put(track,f,image):
        bgr=cv2.cvtColor(image,cv2.COLOR_RGB2BGR if image.shape[2]==3 else cv2.COLOR_RGBA2BGRA)
        assert cv2.imwrite(str(folder/track/(str(f)+'.png')),bgr,[cv2.IMWRITE_PNG_COMPRESSION,1])
    for f,im in enumerate(previous(A,B,1920),A):
        put('Ink',f,im)
        yield im
    s=Stage(1920)
    ch=s.ch
    h=s.h
    s.ch.impress=lambda im,f:im
    for f in range(B,T):
        raw=s.picture(f)
        if f<11655:
            bg=raw
            im=Choir.impress(ch,raw.copy(),f)
            if 11093<=f:
                fig=np.zeros((h,1920,4),np.uint8)
                if ch.mask(f) is not None:
                    y=h-ch.dh-round(.021*s.w)
                    tick=max(t for t in ch.clear if t<=f)
                    alpha=255-ch.clear[tick]
                    shade=bg[y:y+ch.dh,:,0].astype('f')
                    shade[shade<=2]=0
                    pixel=ch.mask(f).astype('f')*(255-shade)/np.maximum(1.,alpha)
                    fig[y:y+ch.dh,:,:3]=np.clip(np.rint(pixel),0,255).astype('B')[:,:,None]
                    fig[y:y+ch.dh,:,3]=alpha
                put('Fig',f,fig)
        else:
            bg=im=raw
            if 12034<=f<12478:
                prog=s.progs['dawn'][0]
                prog['withoutBloom']=1
                bg=s.picture(f)
                prog['withoutBloom']=0
                # Store the exact visible intersection including edge lighting and flower occlusion.
                mask=np.max(cv2.absdiff(bg,im),axis=2)>0
                layer=np.zeros((h,1920,4),np.uint8)
                layer[mask,:3]=im[mask]
                layer[:,:,3]=mask*255
                put('Fig',f,layer)
        put('Ink',f,bg)
        if f%60==0 or f in (11071,11093,11160,11234,11374,11472,11515,11654,11655,11673,11725,11795,11749,11764,11765,11774,11847,11908,11916,11935,11936,12055,12057,12058,12061,12070,12145,12217,12267,12323,12463,12569):
            put('Scope',f,im)
            marks.append(f)
        if (f-B)%100==0: print(f,flush=True)
        yield im
    (folder/'stops.json').write_text(json.dumps(marks),encoding='utf8')
def separate(name):
    lead=O/'Review'/('TS10_'+name+'_Lead.mp4')
    film=O/'Film'/('TS10_'+name+'.mp4')
    if film.exists():raise FileExistsError(film)
    tmp=C/'Tmp'/film.name
    args=[get_ffmpeg_exe(),'-v','error','-y','-ss',f'{(B-A)/30:.9f}','-i',str(lead),'-i',str(WAV),'-map','0:v:0','-map','1:a:0','-c:v','copy','-video_track_timescale','90000','-af',f'atrim=start_sample={B*1470}:end_sample={T*1470},asetpts=PTS-STARTPTS','-c:a','aac','-b:a','320k','-ar','44100','-ac','2','-movflags','+faststart',str(tmp)]
    subprocess.run(args,check=True)
    def frames(path):
        with av.open(str(path)) as c:
            s=c.streams.video[0]
            return sorted([(round(float(s.time_base*p.pts)*30),p.is_keyframe,hashlib.sha256(bytes(p)).hexdigest()) for p in c.demux(s) if p.pts is not None])
    aa=frames(lead);bb=frames(tmp)
    assert len(aa)==T-A and len(bb)==T-B,(len(aa),len(bb))
    assert bb[0][:2]==(0,True) and all(((j,aa[j+B-A][1],aa[j+B-A][2])==p) for j,p in enumerate(bb))
    shutil.move(tmp,film)
    print(film,sha(film),flush=True)
    print(lead,sha(lead),flush=True)
if __name__=='__main__':
    name=sys.argv[1]
    if '--split' not in sys.argv:output(A,T,1920,'TS10_'+name+'_Lead',master(name))
    separate(name)
