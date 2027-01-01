from score import *
# Onsets re-auditioned against the reduced percussion tracks and unmodified master.
LINE=[
 [11093.15,11106.2,11119.52,11132.55,11141.46,11145.94,11150.37,11154.68,11159.27],
 [11163.43,11176.65,11189.95,11202.88,11211.94,11216.32,11220.72,11225.24,11229.68],
 [11233.8,11246.85,11260.1,11273.21,11282.12,11286.5,11291.1,11295.44,11299.53],
 [11304.15,11317.48,11330.41,11343.4,11351.85,11360.9,11369.42],
 [11374.1,11387.3,11400.55,11413.67,11422.32,11426.9,11431.1,11435.65,11440.35],
 [11444.35,11457.68,11470.8,11483.53,11492.32,11497.1,11501.94,11506.87,11510.5],
 [11514.65,11527.6,11540.9,11554.04,11562.75,11567.35,11571.85,11576.19,11580.9],
 [11584.92,11597.8,11611.45,11624.6,11633.06,11642.24,11646.65]]
def revise():
    for i,(a,b) in enumerate(zip(STARTS,STARTS[1:])):
        TAKES[i][:]=sorted(q for group in LINE for q in group if a<=round(q)<b)
def table():
    with (S/'吟唱.csv').open('w',encoding='utf-8-sig',newline='') as fp:
        w=csv.writer(fp)
        w.writerow(['小节','清印F','起音估计F','秒','显示F','剪影左界x1920','证据及误差'])
        for i,s in enumerate(TAKES):
            for t,(f,x) in zip(s,singers(1920,i)):
                low=(f in [11159,11212,11230,11291,11300,11440,11510,11581] or 11351<=f<=11374 or f>=11621)
                reason='伴奏掩蔽，按邻句和谐波推定 ±2f' if low else ('长音换气、基频及倍频再起 ±1f' if t in LINE[i//2][:4] else '短句谐波换带 ±1f')
                w.writerow([316+i,STARTS[i],t,round(t/30,5),f,x,reason])
if __name__=='__main__':
    revise()
    table()
    ch=Choir(960)
    save(C/'Proof/Takes.png',np.vstack([ch.mask(s-1) for s in STARTS[1:5]]))
    rng=np.random.default_rng(1904)
    d=rng.normal(size=(256,256)).astype('f')
    d-=cv2.GaussianBlur(d,(7,7),.86)
    save(C/'Art/Mezzotint.png',np.uint8(d.ravel().argsort().argsort().reshape(d.shape)//256))
