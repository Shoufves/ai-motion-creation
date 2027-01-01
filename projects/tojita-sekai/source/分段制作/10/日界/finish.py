"""Regenerate the end-credit GOPs; retain the approved cut and both soundtracks."""
import project
from colophon import *

def digest(packet):
    return packet.pts,packet.dts,packet.duration,hashlib.sha256(bytes(packet)).hexdigest()

def signature(path):
    rows={'audio':[],'video':[]}
    with av.open(str(path)) as c:
        for p in c.demux():
            if p.pts is not None:
                rows[p.stream.type].append(digest(p))
    return rows

def replace(src,part,dest,origin):
    temp=C/'Tmp'/dest.name
    if dest.exists():raise FileExistsError(dest)
    cut=(FIRST-origin)*3000
    with av.open(str(src)) as old,av.open(str(part)) as partclip,av.open(
            str(temp),'w',options={'video_track_timescale':'90000','movflags':'+faststart'}) as target:
        v=old.streams.video[0]
        a=old.streams.audio[0]
        t=partclip.streams.video[0]
        assert v.time_base==t.time_base and v.time_base*90000==1
        assert v.codec_context.extradata==t.codec_context.extradata
        outv=target.add_stream_from_template(v)
        outa=target.add_stream_from_template(a)
        new=iter(p for p in partclip.demux(t) if p.pts is not None)
        i=0
        for p in old.demux(v,a):
            if p.pts is None:continue
            if p.stream==a:
                p.stream=outa
            else:
                if p.pts>=cut:
                    if i==0:assert p.is_keyframe and p.pts==cut
                    q=next(new)
                    if i==0:assert q.is_keyframe and q.pts==0
                    q.pts+=cut
                    q.dts+=cut
                    assert p.dts==q.dts
                    p=q
                    i+=1
                p.stream=outv
            target.mux(p)
        assert i==T-FIRST and next(new,None) is None
    before,after=signature(src),signature(temp)
    assert before['audio']==after['audio']
    assert before['video'][:FIRST-origin]==after['video'][:FIRST-origin]
    assert sorted(p[0] for p in after['video'])==list(range(0,(T-origin)*3000,3000))
    assert sum(p[0]>=cut for p in after['video'])==T-FIRST
    return dict(source=str(src),picture_packets_copied=FIRST-origin,changed=T-FIRST,
                audio_packets_copied=len(after['audio']),audio_equal=True,original=sha(src),sha=sha(temp))

def black_check(path,origin):
    with av.open(str(path)) as c:
        stream=c.streams.video[0]
        cutoff=STYLE['black_from']
        c.seek((cutoff-origin)*3000,stream=stream)
        n=0
        for fr in c.decode(stream):
            assert round(fr.time*30)+origin==cutoff+n
            yuv=fr.to_ndarray(format='yuv420p')
            # PyAV packs Y (H rows), then U/V quarter planes into one array.
            assert int(yuv[:H].min())>=14 and int(yuv[:H].max())<=20
            assert np.all(yuv[H:]==128)
            n+=1
        assert n==T-cutoff
        return n

def main():
    name=sys.argv[1] if len(sys.argv)>1 else VERSION
    assert name.isascii() and name.isidentifier() and name!='Vesper_B'
    folder=C/'Frames'/name
    patch=C/'Tmp'/'Review'/(name+'_214.mp4')
    if '--remux' not in sys.argv:
        folder.mkdir(exist_ok=False)
        for k in ('title','credit','Scope'):
            (folder/k).mkdir()
        patch.parent.mkdir(exist_ok=True)
        project.O=C/'Tmp'
        output(FIRST,T,W,patch.stem,tail(FIRST,T,folder),black_from=STYLE['black_from'])
        marks=[int(x.stem) for x in (folder/'Scope').glob('*.png')]
        marks+=[x for x in json.loads((VESP/'stops.json').read_text()) if x<FIRST]
        (folder/'stops.json').write_text(json.dumps(sorted(marks)),'utf8')
    print('Black frames:',black_check(patch,FIRST))
    pair={}
    evidence={}
    for location,addon,origin in [('Film','',B),('Review','_Lead',A)]:
        dest=O/location/('TS10_'+name+addon+'.mp4')
        src=O/location/('TS10_Vesper_B'+addon+'.mp4')
        evidence[location]=replace(src,patch,dest,origin)
        evidence[location]['black_frames']=black_check(C/'Tmp'/dest.name,origin)
        pair[location]=dest
    check=lambda p:signature(C/'Tmp'/p.name)['video']
    assert [z[3] for z in check(pair['Film'])]==[z[3] for z in check(pair['Review'])[B-A:]]
    (C/'Proof'/name/'conform.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2),'utf8')
    for location,dest in pair.items():
        shutil.move(C/'Tmp'/dest.name,dest)
        assert sha(dest)==evidence[location]['sha']
        print(dest,evidence[location],flush=True)
if __name__=='__main__':main()
