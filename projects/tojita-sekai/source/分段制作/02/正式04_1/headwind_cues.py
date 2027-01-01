"""Build the word ledger from the render calls. Do not infer per-kana audio times."""
import ast,csv,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
assert HERE.parts[-3:]==('分段制作','02','正式04_1')
LINES=HERE.parents[1]/'歌词时间轴'/'全曲逐行.csv'
# Absolute frame, approximate vocal cue. Each cue covers the WHOLE phrase.
cues={
 3:[(954,'31.8 呼吸后起句；接 01 只退墨')],
 4:[(1144,'38.1 ほころびから'),(1278,'42.6 空の；割れ目连唱'),(1341,'45 附近，目を相连'),(1358,'45.4 前后 見つけた'),(1398,'46.7–48 時长音')],
 5:[(1493,'49.8 歩起，出して相接')],
 6:[(1575,'52.2 どこへ，穿裙后落字'),(1637,'54.6 导音节至 のか'),(1741,'58 两个ぐちゃ递进'),(1772,'59.6–61.2 の道')],
 7:[(1844,'61.5 そっと'),(1878,'62.7 手，后有停顿'),(1913,'约64 引かれる'),(1955,'65.5 限り'),(2004,'67 附近 まだ'),(2036,'68–71 進もう，拖长音')],
 8:[(2156,'71.9 短くて'),(2213,'73.7 前后 長いような'),(2271,'75.6 前后 旅路が'),(2321,'77–79 終わる'),(2371,'79–81 時に')],
 9:[(2435,'81.1 その瞳に，非青'),(2504,'83.5 附近 迷路の'),(2542,'84.8 附近 外の'),(2594,'86.5 青，长母音'),(2611,'87 附近 を見せられる'),(2674,'89–90.6 のなら')],
 10:[(2739,'91 附近，壁をまとう，依滚行'),(2800,'93.4 前后 第一回 世界で'),(2865,'95.5 前后 崖の囲む'),(2940,'98 前后 第二回 世界で')],
 11:[(2990,'99.7 この身体が，跨崖边切镜'),(3062,'102–104.5 朽ちても'),(3142,'104.7 きっと'),(3200,'106.7 出口'),(3257,'108–111 を探すよ')],
 12:[(3346,'111.5 声尽きる，依滚行与上句换气'),(3394,'113.2–115 日まで，尾音入过门')],
}
# Masks in the locked opener, inherited E composition and shape atlas are not put() calls.
carried=[
 ('ずっと信じていた',954,1055,'01/04.3 印版，1025 起退'),
 ('ほころび',1144,1234,'D 云行'),('から',1159,1239,'D 云行'),
 ('空の',1278,1382,'D 跨镜'),('割',1315,1382,'D 跨镜'),('れ',1328,1382,'D 跨镜'),('目',1331,1382,'D 跨镜'),
 ('歩',1493,1557,'E 剪影'),('き',1500,1557,'E 剪影'),('出',1505,1557,'E 剪影'),('して',1514,1557,'E 剪影'),
 ('青',2594,2696,'soar.glsl'),('壁',2739,2822,'return.glsl'),('崖',2873,2945,'gulf.glsl'),
 ('出',3200,3280,'ocean.glsl'),('口',3208,3280,'ocean.glsl')]
def records():
    raw=ast.parse((HERE.with_name('正式04')/'headwind_type.py').read_text('utf-8'))
    words=carried.copy()
    for node in ast.walk(raw):
        if isinstance(node,ast.Call) and getattr(node.func,'id',None)=='put':
            t,a,b=map(ast.literal_eval,(node.args[0],node.args[4],node.args[6]))
            words.append((t,a,b,'headwind_type.py'))
    words.sort(key=lambda g:g[1])
    with LINES.open(encoding='utf-8-sig') as fh:
        rows={int(r['原文行']):r for r in csv.DictReader(fh)}
    groups=[]
    for n,phrases in cues.items():
        lo=phrases[0][0]
        hi=cues[n+1][0][0] if n<12 else 3450
        line=[g for g in words if lo<=g[1]<hi]
        song=rows[n]['原文'].rstrip('，。')
        assert ''.join(g[0] for g in line)==song,(line,song)
        for t,a,b,source in line:
            assert 930<=a<b<=3450
            cue=next(label for threshold,label in reversed(phrases) if threshold<=a)
            groups.append((n,t,a,b,round(a/30,4),round(b/30,4),round((a-930)/30,4),round((b-930)/30,4),rows[n]['滚动起点'],cue,source))
    assert len(groups)==len(words) and sum(len(g[1]) for g in groups)==138
    return groups
def main():
    groups=records()
    with (HERE/'lyrics.csv').open('w',newline='',encoding='utf-8-sig') as fh:
        w=csv.writer(fh)
        w.writerow(['原文行','字组','起帧F','尾后帧F','起秒','尾后秒','连看J起秒','连看J尾后秒','LRC行首','听点约秒_整组非逐字','排印来源'])
        w.writerows(groups)
    for i in range(3,13):print(i,''.join(g[1] for g in groups if g[0]==i))
    print(len(groups),'groups / 138 chars')
if __name__=='__main__':main()
