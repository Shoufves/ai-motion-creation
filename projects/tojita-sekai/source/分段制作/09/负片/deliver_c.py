"""Conform the locked 43-frame exposure to the B master. No shared picture writes."""
import json,hashlib,shutil
import deliver as base
from undertow_c import UndertowC,BEGIN,END as STOP
from deliver import START,FIRST,END,review,film,work,output,decode,lead,rgb,cv,av,KEYS,packets,sys

NAME='TS09_Undertow_C'
MAIN=film/(NAME+'.mp4')
LEAD=review/(NAME+'_Lead.mp4')
B=base.ORIGINALS
C=work/'UndertowC_patch'
PREVIEW=review/'UndertowC09.mp4'
LOCK='e9b39a8c9f3bd95d43eaae6927eb3aa3e798b3b98b43edd6c26b0626d5d2cad4'

def picture(f):
    return (C if BEGIN<=f<STOP else B)/f'{f}.png'

def conform():
    assert hashlib.sha256(PREVIEW.read_bytes()).hexdigest()==LOCK
    assert not MAIN.exists() and not LEAD.exists() and not (work/(LEAD.stem+'.encoding.mp4')).exists()
    assert shutil.disk_usage(work).free>1_300_000_000
    C.mkdir(exist_ok=False)
    press=UndertowC(1920)
    try:
        for f in range(BEGIN,STOP):
            arr=press.render(f)
            ok,buf=cv.imencode('.png',cv.cvtColor(arr,cv.COLOR_RGB2BGR),[cv.IMWRITE_PNG_COMPRESSION,1])
            assert ok
            buf.tofile(str(picture(f)))
            if f%10==0:print(f,flush=True)
    finally:press.c.release()
    encode()

def encode():
    assert not MAIN.exists() and not LEAD.exists() and not (work/(LEAD.stem+'.encoding.mp4')).exists()
    assert all(picture(f).exists() for f in range(FIRST,END))
    def sequence():
        yield from decode(lead,9420,START,FIRST)
        for f in range(FIRST,END):
            yield f,rgb(picture(f))
    output(LEAD,1920,START,END,sequence(),12,sorted((*KEYS,BEGIN)))
    print(LEAD,flush=True)

def cut():
    base.MASTER,base.PICTURE,base.NAME=LEAD,MAIN,NAME
    base.cut()

def headers(path,start):
    with av.open(str(path)) as mov:
        s=mov.streams.video[0]
        blob=s.codec_context.extradata
        assert blob[0]==1
        unit=(blob[4]&3)+1
        off=6
        parts=[]
        for typ in (7,8):
            count=blob[5]&31
            if typ==8:
                count=blob[off]
                off+=1
            for _ in range(count):
                L=int.from_bytes(blob[off:off+2],'big')
                raw=blob[off+2:off+2+L]
                assert raw[0]&31==typ
                parts.append(raw.hex())
                off+=L+2
        keys=[]
        for pk in mov.demux(s):
            if pk.pts is None or not pk.is_keyframe:continue
            data=bytes(pk)
            head=0
            types=[]
            while head+unit<=len(data):
                size=int.from_bytes(data[head:head+unit],'big')
                types.append(data[head+unit]&31)
                head+=unit+size
            assert 5 in types
            keys.append(start+int(round(pk.pts*s.time_base*30)))
        return dict(avcc_sha256=hashlib.sha256(blob).hexdigest(),sets=parts,codec=s.name,profile=s.profile,
                    time_base=str(s.time_base),bframes=bool(s.has_b_frames),idr=keys)

def check():
    import check09
    import numpy as np
    check09.review,check09.work=review,work
    x,y=headers(MAIN,FIRST),headers(LEAD,START)
    b=headers(base.PICTURE,FIRST) if base.PICTURE!=MAIN else headers(film/'TS09_Undertow_B.mp4',FIRST)
    print(x,y,'identical headers B',x['sets']==b['sets'],flush=True)
    m=check09.verify(LEAD,START,END)
    n=check09.verify(MAIN,FIRST,END,[(LEAD.stem,START,END)])
    assert x['sets']==y['sets'] and m['dimensions']==n['dimensions']==[1920,1080]
    assert n['reference'][LEAD.stem]['exact']==END-FIRST
    pk=packets(LEAD,START)
    assert packets(MAIN,FIRST)=={f:d for f,d in pk.items() if f>=FIRST}
    assert len(list(C.glob('*.png')))==STOP-BEGIN
    hashes={f:check09.digest(picture(f)) for f in range(FIRST,END)}
    assert all((picture(f).parent==B)==(not BEGIN<=f<STOP) for f in hashes)
    cutout=[]
    losses=[]
    for f,arr in decode(MAIN,FIRST,FIRST,END,1920):
        source=rgb(picture(f))
        losses.append((f,round(float(cv.absdiff(cv.cvtColor(source,cv.COLOR_RGB2GRAY),cv.cvtColor(arr,cv.COLOR_RGB2GRAY)).mean()),5)))
        if f>=11049:
            p=arr[390:690,876:1044]
            cutout.append((f,int(p.max()),int((p[:,:,1]>80).sum())))
    assert max(r[2] for r in cutout[:-1])==0 and cutout[-1][2]>3000
    stats=dict(standalone=x,context=y,sets_equal_B=x['sets']==b['sets'],matched_packets=END-FIRST,
        matched_yuv=END-FIRST,retained_b_source=END-FIRST-(STOP-BEGIN),patch=[BEGIN,STOP],
        centre_876_1044_390_690_max_and_green_gt80=cutout,decoded_luma_errors=losses,
        max_mean_error=max(losses,key=lambda q:q[1]),png_hashes=hashes)
    (work/'UndertowC_match.json').write_text(json.dumps(stats,indent=2),encoding='utf8')
    print(stats['max_mean_error'],cutout[-2:],flush=True)

if __name__=='__main__':
    for op in sys.argv[1:]:
        {'render':conform,'encode':encode,'cut':cut,'check':check}[op]()
