"""Make the absolute-frame edit assets from the locked review sources on D:."""
import csv, json, shutil
from pathlib import Path
from deliver import *
from undertow import np

HERE=Path(__file__).resolve().parent
OLD=HERE.parent/'折锋'

def rows(file):
    with (OLD/file).open(encoding='utf-8-sig',newline='') as stream:
        return list(csv.reader(stream))

def write(file,items):
    with (HERE/file).open('w',encoding='utf-8-sig',newline='') as stream:
        csv.writer(stream).writerows(items)

def tables():
    shots=rows('shots.csv')
    shots=[shots[0]]+[s for s in shots[1:] if int(s[1])<10917]
    for title,a,b,part,action,source in [
        ('Build | Parallax',10917,10942,'临界','纸背揭过；右侧纤维留下第一束直光','origin.frag / dogear.glsl'),
        ('Ingress | Tear',10942,10965,'撕口','沿裂痕撞开第一块白面；黑色楔形伸入','fault.glsl:leaf09'),
        ('Ingress | Cutaway',10965,10992,'双岸','五组中的前三组；近岸斜向互切，余像仅保留印纹','slipstream.glsl:passage09'),
        ('Ingress | Slit',10992,11008,'光缝','后两组错时掠出；反相山岸向上下揭开，直光托出水平字口','slipstream.glsl / fault.glsl:coast09'),
        ('Name | Roman',11008,11019,'平排','Tojita Sekai 中轴平入；F11018 已过半幅','roman.py / transit.glsl'),
        ('Name | Lift',11019,11042,'外展','外端向上下撑开；内缘不横摆','fault.glsl:reach / transit.glsl'),
        ('Name | Register',11042,11048,'换印','两端先换为日文；中间延后；同一投影持续逼近','transit.glsl:letter'),
        ('Name | Sekai',11048,11070,'留中口','閉じた　世界继续向外；外两字逐渐出画','transit.glsl:exposeType'),
        ('Name | He',11070,END,'最后一格','へ居中入位，当格即止；下帧由10接手','transit.glsl:lastMark')]:
        shots.append([title,a,b,f'{a/30:.6f}',f'{b/30:.6f}',b-a,part,action,source])
    assert all(int(a[2])==int(b[1]) for a,b in zip(shots[1:],shots[2:]))
    assert sum(int(r[5]) for r in shots[1:])==END-START
    write('shots.csv',shots)
    text=rows('lyrics.csv')
    text=[text[0]]+[r for r in text[1:] if int(r[0])<11008]
    for a,b,read_at,name,style,note in [
        (11008,11048,11016,'Tojita Sekai','平排转透视','英文先平，F11019起外展；F11042起从外向内换印'),
        (11042,END,11048,'閉じた　世界','日文换印','字组沿同一投影连续逼近；F11057左右裁边；不等于整体停住'),
        (11070,END,11070,'へ','独立入字','听辨估计F11068–71；视觉首露锁F11070；当格结束，不延长')]:
        text.append([a,f'{a/30:.6f}',a-FIRST,name,style,'transit.glsl',note,read_at,b])
    write('lyrics.csv',text)
    hits=rows('strikes.csv')
    assert len(hits)==31
    hits[0][6]='连审帧0基'
    for row in hits[1:]:
        assert int(row[6])==int(row[5])-START and int(row[-1])==int(row[5])-FIRST
    write('strikes.csv',hits)

def save(folder,f,data):
    dst=work/folder/f'{f}.png'
    dst.parent.mkdir(exist_ok=True)
    if dst.exists():
        assert np.array_equal(rgb(dst),data),dst
        return
    ok,code=cv.imencode('.png',cv.cvtColor(data,cv.COLOR_RGB2BGR),[cv.IMWRITE_PNG_COMPRESSION,1])
    assert ok
    code.tofile(str(dst))

def separate():
    layout=work/'UndertowLayout.npz'
    if not layout.exists():shutil.copyfile(LOCKED.parent/'ShearLayout.npz',layout)
    for f,img in decode(lead,9420,START,FIRST):
        save('Context08',f,img)
    s=UndertowB(1920)
    s.setup()
    type_only=s.printed.replace('vec3 c=voidfield(p,vec3(p,1.));','vec3 c=vec3(0.);')
    type_only=type_only.replace('vec4 kana=lastMark(p);','vec4 kana=vec4(0.);')
    key_only=s.printed.replace('vec3 c=voidfield(p,vec3(p,1.));','vec3 c=vec3(0.);')
    key_only=key_only.replace('vec4 mark=exposeType(p);','vec4 mark=vec4(0.);')
    levels=[]
    try:
        for f in range(11008,END):
            master=rgb(ORIGINALS/f'{f}.png')
            s.target.use()
            s.run('letters',type_only,f=float(f),W=1920.)
            letters=s.read()
            kana=np.zeros_like(letters)
            if f==11070:
                s.run('kana',key_only,f=float(f),W=1920.)
                kana=s.read()
                save('Into',f,kana)
            text=cv.add(letters,kana)
            assert np.count_nonzero((letters[...,1]>20)&(kana[...,1]>20))==0
            s.run('banks',s.tbase+s.surface,f=float(f),W=1920.)
            banks=s.read()
            touch=int(((banks[...,1]>48)&(text[...,1]>48)).sum())
            if touch: print('bank and letter overlap pixels',f,touch)
            # Preserve source plates exactly; the additive residual can be regraded
            # independently from the ink, without a second gamma conversion.
            remainder=cv.subtract(master,text)
            save('Relief',f,remainder)
            save('Print',f,letters)
            err=cv.absdiff(master,cv.add(text,remainder))
            levels.append((f,touch,int(err.max()),float(err.mean())))
    finally:
        s.c.release()
    (work/'Separations.json').write_text(json.dumps(levels,indent=2),encoding='utf8')
    print('plate frames',len(levels),'max error',max(t[2] for t in levels),'max mean',max(t[3] for t in levels))

if __name__=='__main__':
    if 'tables' in sys.argv:tables()
    if 'plates' in sys.argv:separate()
