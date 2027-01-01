"""Review actual H.264 output and compare stereo against the continuous master."""
from blue import *
import av
from fractions import Fraction
import weight
def sound(path,start,end):
    frames=[]
    with av.open(str(path)) as c:
        s=c.streams.audio[0]
        assert s.rate==44100
        if path==MIX:
            c.seek(start,stream=s)
        else:
            assert s.duration*s.time_base==Fraction(end-start,44100)
            start,end=0,end-start
        for i in c.decode(s):
            pos=round(i.pts*i.time_base*44100)
            a=i.to_ndarray()
            assert a.dtype==np.float32 and len(i.layout.channels)==2
            a=a.T if i.format.is_planar else a.reshape(-1,2)
            if pos>=end:break
            if pos+len(a)>start:frames.append(a[max(start-pos,0):end-pos])
        x=np.vstack(frames)
        assert x.shape==(end-start,2)
        return x
def examine(name,lo,hi,picks):
    path=REVIEW/(name+'.mp4')
    audio=sound(path,lo*1470,hi*1470)
    ref=sound(MIX,lo*1470,hi*1470)
    window=[]
    for pos in np.linspace(23000,len(audio)-23000,7,dtype=int):
        a=ref[pos-14000:pos+14000]
        b=audio[pos-18096:pos+18096]
        c=cv.matchTemplate(b,a,cv.TM_CCORR_NORMED).ravel()
        window.append([round(pos/44100,4),int(c.argmax())-4096,round(float(c.max()),6)])
    board=Image.new('RGB',(3*512,((len(picks)+2)//3)*310),'#161d3c')
    prev=None
    record=[]
    with av.open(str(path)) as f:
        v=f.streams.video[0];v.thread_type='AUTO'
        assert v.average_rate==30 and v.duration*v.time_base==Fraction(hi-lo,30)
        assert v.width==1920 and v.height==1080
        for i,frame in enumerate(f.decode(v)):
            assert frame.pts*v.time_base==Fraction(i,30)
            x=i+lo
            if x in picks:
                pic=frame.to_image()
                k=picks.index(x)
                pt=(512*(k%3),310*(k//3))
                board.paste(pic.resize((512,288),Image.Resampling.LANCZOS),pt)
                ImageDraw.Draw(board).text((pt[0]+5,pt[1]+289),f'F{x}   {x/30:06.3f}',font=ImageFont.truetype('fonts/consola.ttf',16),fill='white')
                if x in [1019,1020,1112,1215,1258,1329,1330,1356,1382,1414,1459,1492,1493,1540,1547,1589]:
                    pic.save(REVIEW/f'{name}_F{x}.png',compress_level=2)
            a=frame.to_ndarray(format='gray')
            d=round(float(cv.mean(cv.absdiff(a,prev))[0]),5) if prev is not None else -1.
            prev=a
            record.append([x,i,round(frame.time,6),d])
    assert len(record)==hi-lo
    board.save(REVIEW/(name+'_proof.jpg'),quality=96,subsampling=0)
    with (REVIEW/(name+'_frames.csv')).open('w',newline='') as h:
        w=csv.writer(h);w.writerow(['F','L','pts','luma_difference']);w.writerows(record)
    stats=dict(F=[lo,hi],count=len(record),sample_lag=window,repeat=[r[0] for r in record if r[3]==0],
        largest=sorted(record,key=lambda r:-r[-1])[:6])
    if lo==930:
        stats['seamDiff']=record[89:93]
        if not name.endswith('_clean'):
            a=np.asarray(Image.open(REVIEW/(name+'_F1019.png')).convert('RGB'))
            b=np.asarray(Image.open(PREV).convert('RGB'))
            stats['vsLocked1019_MAE']=float(cv.absdiff(a,b).mean())
    print(name,stats,flush=True)
    return audio,stats
def stance(tag):
    fields=['heel_ref','toe_y','roll_deg','toe_clear','heel_clear','tip_x','tip_y','heel_x','heel_y','hip_x','hip_y','knee_x','knee_y','ankle_x','ankle_y','hip_to_ankle','thigh','shin']
    rows=[]
    lengths=[]
    extension=[]
    flight=[]
    for f in range(1493,1590):
        x,base,h,bob,legs=weight.pose(f)
        row=[f,x,bob]
        points=[]
        for j,(hip,knee,ank,tip,angle) in enumerate(legs):
            sx,sy,a=weight.shoe(f,j)
            toe_x=sx+weight.TOE/700.
            heel_x=toe_x-56.*np.cos(a)/700.
            heel_y=sy-56.*np.sin(a)/700.
            heel=tip-h*(np.array([np.cos(a),np.sin(a)])*56./700.)
            # Check both ends and the deck nosing, even when only the toe is over the landing.
            for u in np.linspace(0.,1.,65):
                xx=heel_x+(toe_x-heel_x)*u
                yy=heel_y+(sy-heel_y)*u
                assert weight.support(xx)-yy>=-1e-6,(f,j,xx,yy)
            d,th,sh=(np.linalg.norm(z) for z in (hip-ank,hip-knee,knee-ank))
            lengths.extend((th,sh))
            extension.append(d)
            lift=weight.support(toe_x)-sy
            if abs(lift)<1e-6:points.append(('near' if not j else 'far')+('_toe' if angle>.01 else '_sole'))
            row.extend([sx,sy,np.degrees(a),lift,weight.support(heel_x)-heel_y,*tip,*heel,*hip,*knee,*ank,d,th,sh])
        if not points:flight.append(f)
        rows.append([f,'+'.join(points),*[round(float(i),6) for i in row[1:]]])
    with (REVIEW/(tag+'_stance.csv')).open('w',newline='') as h:
        wr=csv.writer(h)
        wr.writerow(['F','support','root','pelvis_dy']+[j+'_'+a for j in ('near','far') for a in fields])
        wr.writerows(rows)
    return dict(checked=len(rows),no_support=flight,min_bone=min(lengths),max_bone=max(lengths),longest_hip_ankle=max(extension))
def get(v,keep):
    picked={}
    with av.open(str(REVIEW/(v+'.mp4'))) as c:
        vid=c.streams.video[0];vid.thread_type='AUTO'
        for i,fr in enumerate(c.decode(vid),930):
            if i in keep:picked[i]=fr.to_image()
            if i>=max(keep):break
    return picked

def cards(tag):
    from PIL import ImageOps
    clean=[1112,1215,1258,1330,1382,1414,1435,1459,1492,1493,1504,1519,1536,1540,1544,1545,1546,1547,1548,1549,1550,1557,1561]
    x=get(tag+'_clean',clean)
    old=get('JointC_clean',[1112,1258,1382,1459])
    ink=get(tag,[1190,1329,1330,1356,1519,1540,1555])
    L=Image.Resampling.LANCZOS
    def label(t,x,y,n=22,ink='#19274b'):
        pen.text((x,y),t,font=ImageFont.truetype('fonts/msyh.ttc',n),fill=ink)
    def put(im,left,top,w,h):
        out.paste(im.resize((w,h),L),(left,top))
    def save(ext):
        out.save(REVIEW/(tag+'_'+ext+'.jpg'),quality=96,subsampling=0)
    out=Image.new('RGB',(1486,1852),'#eef1fa')
    pen=ImageDraw.Draw(out)
    label('02   /   同帧对照        C   退回样',28,13,28)
    label('D    风先越过了墙     /     无字成片取帧',748,13,28)
    for i,(fr,desc) in enumerate([(1112,'斜撑投影在接处错位'),(1258,'涂层之后的日光'),(1382,'长影、逆风与落差'),(1459,'她抬头看向来处')]):
        y=70+i*443
        put(old[fr],26,y,708,398);put(x[fr],750,y,708,398)
        label(f'F{fr}   /   {fr/30:.3f} s       '+desc,27,y+400)
    save('compare')
    out=Image.new('RGB',(1728,1520),'#eef1fa');pen=ImageDraw.Draw(out)
    label('02   /   D    抬颏转全身    ·    贴踝短靴与雪面接触     /     无字成片局部',30,19,30)
    ref=Image.open(ROOT/'local-input/cover.jpg').convert('RGB').rotate(-21,center=(896,984),resample=Image.Resampling.BICUBIC)
    put(ref.crop((737,784,1009,1192)),28,83,272,408)
    put(ref.crop((853,1063,951,1172)),310,83,366,408)
    put(x[1492].crop((445,64,1515,960)),686,83,488,408)
    def actor(fr,ratio=.72):
        _,b,h,bob,legs=weight.pose(fr)
        cx,y=1.2*b;high=1.2*h;cy=y+high*(bob/700.-.463)
        return x[fr].crop((cx-high*ratio*.616,cy-.616*high,cx+high*ratio*.616,cy+.616*high))
    put(actor(1493,.79),1185,83,322,408)
    put(actor(1493,.79),1517,185,184,233)
    label('封面校正 21°   /   人物与足部',28,497)
    label('F1492  /  中景',686,497)
    label('F1493  /  转全身',1185,497)
    for j,fr in enumerate([1504,1519,1536,1540,1544,1545,1546,1547,1548,1549,1550,1557]):
        left,y=28+(j%6)*280,557+(j//6)*450
        put(actor(fr,.696),left,y,271,390)
        label('F'+str(fr),left,y+395,23)
    label('前掌、鞋跟分开承重。F1540 下阶，F1546–1549 后鞋过角，F1557 落定。人物居中裁取，非固定机位。',28,1459,22)
    save('stance')
    out=Image.new('RGB',(1646,1428),'#eef1fa');pen=ImageDraw.Draw(out)
    for i,(fr,use) in enumerate([(1190,1),(1215,0),(1258,0),(1329,1),(1330,1),(1356,1),(1414,0),(1459,0),(1492,0),(1519,1),(1540,1),(1555,1)]):
        xx=18+(i%3)*540;y=20+(i//3)*351
        put((ink if use else x)[fr],xx,y,530,298)
        label(f'F{fr}    {fr/30:.3f} s   /   '+('带字' if use else '无字'),xx,y+302,21)
    save('ink')
    out=Image.new('RGB',(1546,1365),'#eef1fa');pen=ImageDraw.Draw(out)
    label('02    /    D      中审试格',25,12,27)
    label('送审实片     /     云海边界、实遮与发梢',785,12,27)
    for i,fr in enumerate([1215,1258,1459]):
        y=64+431*i
        before=Image.open(REVIEW/f'TintD1_clean_F{fr}.png')
        put(before,27,y,738,415);put(x[fr],780,y,738,415)
        pen.rectangle((27,y,107,y+34),fill='#172040')
        label('F'+str(fr),30,y+1,20,'white')
    save('edges')
def typecheck():
    import lettering
    data={}
    for a,b in [(1144,1259),(1278,1382),(1493,1565)]:
        values=[int(np.frombuffer(lettering.paint(f),'u1')[3::4].sum()) for f in range(a,b)]
        full=[f+a for f,t in enumerate(values) if t==max(values)]
        live=[f+a for f,t in enumerate(values) if t>0]
        data[str(a)]=dict(live=[min(live),max(live)],full=[min(full),max(full)],count=len(full))
    return data
def run(args):
    tag=args[0]
    assert tag.isidentifier()
    if args[1:]==['cards']:return cards(tag)
    checks={'stance':stance(tag),'text':typecheck()}
    print(checks,flush=True)
    picks=[1019,1020,1112,1144,1192,1215,1258,1289,1329,1330,1356,1382,1414,1459,1492,1493,1519,1540,1547,1557,1589]
    x,checks['type']=examine(tag,930,1590,picks)
    y,checks['clean']=examine(tag+'_clean',930,1590,picks)
    checks['same_decode']=bool(np.array_equal(x,y))
    print('Join stereo identical:',checks['same_decode'])
    (REVIEW/(tag+'_audit.json')).write_text(json.dumps(checks,indent=2),encoding='utf8')
    cards(tag)
