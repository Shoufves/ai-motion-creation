"""The mask is a page edge. The type itself hardly travels."""
from blue import *
from figure import s
from press import block
import typography

def paint(f):
    if not (1144<=f<1259 or 1278<=f<1382 or 1493<=f<1565):return typography.empty
    im=Image.new('RGBA',(1600,900))
    def e(a,b):return s(a,b,f)
    def stamp(word,x,y,h,space,col,vis=1.,gate=-500.,top=False,width=None):
        if vis<=0:return
        for i,ch in enumerate(word):
            w=width or h
            l=round(x+i*space)
            a=block(ch,w,h,'Bold' if h<=56 else 'Regular')
            if gate>-499.:
                xx=np.arange(w)+l
                yy=np.arange(h)[:,None]+y
                side=xx+.299*yy if not top else yy+.074*xx
                mat=np.clip(.5+(side-gate)/5.,0.,1.)
                a=Image.fromarray((np.asarray(a)*mat).astype('u1'))
            if vis<1.:a=a.point(lambda v:round(v*vis))
            im.paste(col,(l,round(y)),a)
    ink=(6,17,71);milk=(255,254,244)
    if f<1259:
        # A row travels with the cloud bank, leaves in two whole breaths.
        u=e(1144,1170)
        v=e(1206,1238)
        x=123-31*u-68*v
        y=359-42*u-43*v
        stamp('ほころび',x,y,76,97,ink,e(1143,1156)*(1-e(1220,1234)))
        stamp('から',x+244,y+111+21*(1-e(1159,1175)),53,66,ink,e(1159,1175)*(1-e(1225,1239)))
    elif f<1382:
        # Keep the same metal sorts on both sides of the match cut.
        x=102-15*e(1330,1379)
        c=milk if f<1330 else ink
        lift=23*(1-e(1277,1290))
        out=59+524*e(1366,1381)
        stamp('空の',x+13,172+lift,56,73,c,e(1277,1288),out,True)
        stamp('割',x,261,206,0,c,1.,max(out,502-253*e(1315,1331)),True,202)
        stamp('れ',x+218,379,78,0,c,e(1328,1337),out,True)
        stamp('目',x+319,289,166,0,c,e(1331,1341),out,True,122)
    else:
        # The long upper counter is part of the sky. The weight shifts on land.
        u=e(1493,1521)
        v=e(1541,1563)
        x=864+67*u+41*v
        y=125-22*u+52*v
        alpha=1.-e(1553,1564)
        stamp('歩',x,y+36*(1.-u),185,0,ink,alpha*e(1492,1504))
        stamp('き',x+195,y+107+29*(1-e(1499,1513)),60,0,ink,alpha*e(1499,1509))
        stamp('出',x+272,y+48-37*(1-e(1505,1519)),120,0,ink,alpha*e(1505,1516))
        stamp('して',x+399,y+114-19*(1-e(1511,1523)),53,66,ink,alpha*e(1511,1521))
    return im.tobytes()
