"""New reed-house engraving. No external images, no characters imported."""
from sea_plates import *
from inks import rgb

def die():
    r=np.random.default_rng(1831)
    for src,name,lo,hi in [('02/Final03/Art/Orchard','vapor',.42,.94),('02/Final01/Art/caldera','gallery',.80,.961),('02/Final01/Art/breach','plinth',.72,.929),('02/Final01/Art/windD_beyond','ether',.32,.89),('02/Final03/Art/Aquifer','flume',.23,.85)]:
        a=read(R/(src+'.png'))
        L=lum(a)
        low=cv.GaussianBlur(L,(0,0),3)
        y,x=np.indices(L.shape,np.float32)
        l=np.clip((L-lo)/(hi-lo)+1.21*(L-low),0,1)
        k=stipple(l,x,y,5.88,.77)
        stow(name,np.dstack((255*(.67*l+.33*k),255*l,255*k,a[:,:,3])))
    g=Paper(1560,880,558,2)
    g.plate[:]=(6,6,6,255)
    u=g.rng.uniform
    for i in range(300):
        x=u(0,1460);z=u(350,910)
        g.arc([x,900,x+3,820,x-9,610,x,z],u(34,119),u(.25,12),.51)
    for i in range(28):
        x=47*i
        y=306+109*sin(i*.26)
        g.arc([x-178,y+182,x+138,y-249,x+331,y-203,x+452,y+148],u(44,102),u(1,8),2)
    for i in range(46):
        x=25*i-50;d=u(100,370)
        g.arc([x-30,880,x-12,380,x+9,329,x+60,0],u(60,144),u(2,38),1.)
    for i in range(9):
        x=115+i*165
        p=bez([x-118,770,x-106,353,x-88,230,x,86,x+96,210,x+114,445,x+118,766])
        g.paint(p,186,3)
        g.paint(p+.5,229,1)
        g.paint(p*.998+[.35,18],173,2)
        g.paint(p*.998+[2,23],232,.9)
        for j in range(46):
            y=u(793,870)
            g.arc([x-62,y,x-46,y-u(40,237),x+2,y-u(370,588),x-11,119],u(68,211),u(1,8),.52)
    g.finish('fluting')

def cliff():
    # Asymmetric hanging glass organ with dense, broken, cuttable outer silhouette.
    g=Paper(2400,1080,9404,2)
    u=g.rng.uniform
    def box(x,y,w,h,v,stroke=0):
        g.paint(np.array([[x,y],[x+w,y],[x+w,y+h],[x,y+h]]),v,stroke)
    def pipe(x,y,width,h,brightness):
        w=width
        d=y-h
        cap=bez([x-w,y,x-w,y-.36*h,x-w*.34,d+.26*h,x,d,x+w*.87,d+.32*h,x+w,d+.59*h,x+w,y])
        g.paint(cap,brightness*.67)
        g.paint(cap,9,2)
        g.paint(cap+[1,1],234,.82)
        box(x-w,d+.34*h,w*2,.667*h,brightness)
        box(x-.87*w,d+.34*h,.36*w,.66*h,.32*brightness)
        box(x-.39*w,d+.34*h,.07*w,.63*h,.19*brightness)
        box(x+.41*w,d+.34*h,.31*w,.66*h,.48*brightness)
        box(x+.44*w,d+.34*h,.047*w,.66*h,248)
        for i in range(int(w*.11)+1):
            a=u(-.93,.86)
            box(x+a*w,d+.36*h,.92,.64*h,u(13,245))
        for q in [.35,.369,.45,.82,.94]:
            box(x-w*1.16,d+h*q,w*2.32,.014*h,19)
            box(x-w*1.19,d+h*q+1,w*2.38,.005*h,232)
        for i in range(int(h/55)):
            v=.52*h+21*i
            if v>.97*h:break
            box(x+w*.04,d+v,.24*w,min(.27*w,12),u(1,25))
            box(x+w*.065,d+v+.3,.176*w,min(.08*w,6),u(177,251))
        g.paint(np.array([[x,d-14],[x,d+42]]),27,1)
    for k in range(2):
        for i in range(70):
            x=u(-80,2500)
            y=980-105*sin(x*.0046)-k*65
            w=u(12,61)
            h=u(76,450)*(1+.15*sin(x*.02))
            pipe(x,y,w,h,u(45,227))
    for x,w,h in [(312,80,833),(458,48,921),(583,70,762),(1430,60,730),(2047,97,903)]:
        pipe(x,1018,w,h,207)
    def aqueduct(x,y,n,w,h,k):
        for i in range(n):
            a=x+i*w
            gap=w*.39
            v=h+u(-2,2)
            arch=bez([a+gap*2,y+v,a+gap*2,y+v*.29,a+gap*1.75,y+h*.21,a+gap,y+h*.21,a+gap*.22,y+h*.21,a,y+.33*h,a,y+v])
            g.paint(np.vstack([arch,[[a,y],[a+w,y],[a+w,y+v]]]),k)
            g.paint(arch,8,9)
            g.paint(arch+[0,-3],202,2)
            box(a,y,w,8,237)
            box(a,y+9,w,7,9)
            box(a+gap*2.11,y+24,w*.06,h*.81,17)
            box(a+gap*2.02,y+25,w*.04,h*.74,231)
            box(a+gap*2.24,y-24,w*.056,25,k)
            box(a,y-26,w,3,20)
    aqueduct(-30,715,12,208,371,153)
    for i in range(82):
        x=u(-30,2450);y=u(1090,1250)
        pipe(x,y,u(8,55),u(61,406),u(21,151))
    aqueduct(-70,923,29,87,211,66)
    for x,y in [(90,1110),(1753,1138),(2345,1110)]:
        pipe(x,y,83,593,164)
    g.finish('pipes')

def drop():
    g=Paper(950,1340,508)
    out=bez([417,27,531,369,859,489,871,833,892,1057,751,1287,470,1292,216,1296,61,1088,68,842,77,546,422,367,417,27],170)
    g.paint(out,23)
    g.paint(out,222,12)
    g.paint(out+[2,1],8,3)
    g.arc([397,223,305,628,-32,780,197,1126],244,28,8)
    g.arc([468,229,592,604,987,676,702,1161],160,108,21)
    g.arc([437,127,571,605,998,754,639,1191],234,23,6)
    g.arc([174,984,209,1269,660,1374,749,1042],192,26,7)
    g.arc([377,241,366,633,184,532,166,902],221,6,54)
    for i in range(73):
        q=rand=g.rng.uniform(.1,1.)
        v=g.rng.uniform(22,146)
        g.arc([141,750,212,759+378*q,303,842+514*q,765,972+97*q],v,2,.5)
    g.finish('globule')
    # Breaking the surface with ink: the long axis comes to a rounded point.
    g=Paper(1990,780,503)
    for i in range(9):
        j=i%3
        x=230*i
        q=bez([x+150,10,x-265,160,x-48,393,x+46,437,x+284,570,x+329,672,x+310,804])
        g.trace(q,48,49,g.rng.uniform(69,243))
        for k in range(39):
            g.trace(q+np.array([g.rng.uniform(-43,43),g.rng.uniform(-190,190)]),g.rng.uniform(1,4),1,g.rng.uniform(49,220))
    g.finish('spill')

if __name__=='__main__':
    die()
    cliff()
    drop()
