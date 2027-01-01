"""Re-engrave two initials; keep editable paths for the echo in 07."""
from pathlib import Path
import sys
from math import sin, cos, pi

import numpy as np
from PIL import Image, ImageDraw
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

BASE=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(BASE/'PV/runtime'))
import cv2 as cv

PROD=Path('production')
OUT=PROD/'06/Fold/Art'
FONT=PROD/'01/Final03/Film/fonts/NotoSerifJP-Bold.otf'
LINES=('星を越えて','海を裂いて')
NAMES=dict(zip('星を越えて海裂い','hoshi wo koe e te umi sa i'.split()))

# 1000-unit em. Two cuts through the same celestial horizon.
HOSHI=[
'M207 34 L351 79 H661 L721 15 L835 98 L787 126 V380 L679 408 V367 H318 V389 L208 418 Z',
'M318 105 H679 V207 H318 Z','M318 229 H679 V340 H318 Z',
'M233 433 L377 466 Q356 482 345 485 L298 548 H439 V392 L586 413 L558 440 V548 H714 L793 463 L904 569 H558 V698 H680 L751 619 L861 722 H558 V883 H786 L874 779 L989 906 Q626 892 389 903 Q139 912 14 970 L74 891 L439 883 V722 H197 L166 695 L439 698 V569 H278 Q180 658 41 718 Q170 574 233 433 Z',
'M742 27 Q866 30 943 1 Q893 71 891 118 Q849 38 742 27 Z']
UMI=[
'M69 57 Q187 66 265 134 L223 238 Q181 178 69 57 Z',
'M13 304 Q138 311 217 369 L162 464 Q126 391 13 304 Z',
'M24 684 Q115 704 135 653 L266 317 L185 689 Q182 712 217 832 Q252 982 105 955 Q146 732 24 684 Z',
'M415 10 L562 51 L526 74 L468 168 H769 L856 73 L978 194 H449 Q384 273 279 333 Q382 185 415 10 Z',
'M367 281 L463 316 H752 L808 254 L922 332 L878 366 L867 526 H883 L933 463 L995 552 H865 L845 770 L905 693 L981 795 H842 Q827 987 650 975 Q633 904 545 881 Q704 913 723 865 L744 795 H395 L376 873 L269 890 L343 552 H247 L231 525 H348 Z',
'M455 343 L438 526 H552 L568 343 Z','M668 343 L653 526 H764 L775 343 Z',
'M435 552 L397 769 H525 L550 552 Z','M648 552 L625 769 H747 L762 552 Z']
# Open spaces on the first two paths and the main body use even-odd fill.
def letter(ch,gs,cmap):
    if ch=='星':return HOSHI
    if ch=='海':return UMI
    g=gs[cmap[ord(ch)]]
    dst=SVGPathPen(gs)
    g.draw(TransformPen(dst,(.992,0,.071,-.997,-23,879)))
    return [dst.getCommands()]

def engrave():
    from fontTools.svgLib.path import parse_path
    from fontTools.pens.basePen import BasePen
    font=TTFont(str(FONT))
    gs=font.getGlyphSet()
    class Outline(BasePen):
        def __init__(self):
            super().__init__(None)
            self.parts=[]
        def _moveTo(self,p):
            self.p=[np.asarray(p)]
        def _lineTo(self,p):
            self.p.append(np.asarray(p))
        def _curveToOne(self,a,b,c):
            p=self.p[-1]
            for t in np.linspace(.04,1,25):
                u=1.-t
                self.p.append(p*u**3+3*u*u*t*np.array(a)+3*u*t*t*np.array(b)+t**3*np.array(c))
        def _closePath(self):
            self.parts.append(np.rint((np.array(self.p)+12)*2).astype('i'))
        _endPath=_closePath
    for ch,name in NAMES.items():
        paths=letter(ch,gs,font.getBestCmap())
        svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="-12 -12 1024 1024"><title>'+ch+'</title>'
        p=Outline()
        for path in paths:
            parse_path(path,p)
        svg+='<path fill="currentColor" fill-rule="evenodd" d="'+' '.join(paths)+'"/></svg>'
        (OUT/(name+'.svg')).write_text(svg,encoding='utf8')
        m=np.zeros((2048,2048),'uint8')
        cv.fillPoly(m,p.parts,255,lineType=cv.LINE_AA)
        ink=cv.erode(m,np.ones((8,8),'uint8'))
        edge=cv.dilate(m,np.ones((12,12),'uint8'))
        rgba=np.dstack([m,ink,edge,edge])
        Image.fromarray(rgba).save(OUT/(name+'.png'),compress_level=2)
        Image.fromarray(np.dstack([np.full((2048,2048,3),255,np.uint8),m])).save(OUT/(name+'_mask.png'),compress_level=2)

def star():
    # Deeply tapered points; an engraving with independently exposable foil and a rim.
    n=2400
    img=Image.new('RGBA',(n,n))
    dr=ImageDraw.Draw(img)
    rng=np.random.default_rng(3761)
    def ptr(t,r):
        return (n/2+n*.5*r*cos(t),n/2+n*.5*r*sin(t))
    def ring(r,v,w):
        dr.ellipse([n*.5*(1-r)]*2+[n*.5*(1+r)]*2,outline=(v,v,v,255),width=w)
    for r,w in [(.605,4),(.611,2),(.623,1),(.48,2),(.76,2),(.763,4),(.84,2)]:
        ring(r,220,w)
    for i in range(252):
        a=i*2*pi/252
        t=.48+.26*rng.random()+.095*cos(12*a)
        dr.line([ptr(a,.42),ptr(a,t)],(140,210,210,255),1+i%3)
        if i%3==0:
            x,y=ptr(a,.84)
            r=3 if i%7 else 13
            dr.ellipse((x-r,y-r,x+r,y+r),fill=(245,245,245,255))
    for i in range(12):
        a=pi*i/6.
        r=.747 if i%3 else .993
        for j in [-1,1]:
            pts=[ptr(a,r),ptr(a,.08)]
            for t in np.linspace(.1,1,72):
                pts.append(ptr(a+j*.2618*t,.28+(r-.28)*(1-t**.59)**2))
            dr.polygon(pts,(26,80,205,255) if j==-1 else (220,255,190,255))
            for k in range(1,28):
                t=k/28
                v=int(rng.uniform(30,130))
                dr.line([ptr(a+j*.004,r-.01),ptr(a+j*.259*t,.28)],(v,v,v,255),2)
            dr.line(pts[2:],(255,255,255,255),3)
    for i in range(7):
        ring(.23-i*.012,(50,245,96,200)[i%4],9-i)
    dr.ellipse((1014,1014,1386,1386),fill=(15,20,20,255))
    img.save(OUT/'dawn.png')
    for nm,power in [('spark',3.0),('glint',1.87)]:
        pic=Image.new('RGBA',(1024,1024))
        pen=ImageDraw.Draw(pic)
        def pw(x):return (abs(x)**power)*(1 if x>0 else -1)
        pen.polygon([(512+509*pw(cos(t)),512+509*pw(sin(t))) for t in np.linspace(0,2*pi,400)],(255,255,255,255))
        pic.save(OUT/(nm+'.png'))

def check():
    im=Image.new('RGB',(1500,600),'#001747')
    for j,line in enumerate(LINES):
        for i,char in enumerate(line):
            a=Image.open(OUT/(NAMES[char]+'_mask.png')).resize((294,294),Image.Resampling.LANCZOS)
            im.paste(a,(300*i,300*j),a)
    im.save(OUT/'proof.jpg',quality=92)

if __name__=='__main__':
    OUT.mkdir(exist_ok=True,parents=True)
    engrave()
    star()
    check()
