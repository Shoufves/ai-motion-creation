from base import *
from fontTools.pens.basePen import BasePen
from fontTools.svgLib.path import parse_path
import xml.etree.ElementTree as ET

class Trace(BasePen):
    def __init__(self):
        super().__init__(None)
        self.paths=[]
    def _moveTo(self,p):
        self.paths.append([p])
    def _lineTo(self,p):
        self.paths[-1].append(p)
    def _curveToOne(self,b,c,d):
        a=self.paths[-1][-1]
        n=max(10,int(np.linalg.norm(np.subtract(d,a))*.25))
        t=np.arange(1,n+1)[:,None]/n
        self.paths[-1].extend(((1-t)**3*a+3*t*(1-t)**2*b+3*t*t*(1-t)*c+t**3*d).tolist())
    def _closePath(self):pass

def draw(name='cantabile',width=2048):
    root=ET.parse(S/(name+'.svg')).getroot()
    _,_,w,h=map(int,root.attrib['viewBox'].split())
    factor=3*width/w
    dst=np.zeros((round(h*factor),width*3),np.uint8)
    for elem in root.iter('{http://www.w3.org/2000/svg}path'):
        pen=Trace();parse_path(elem.get('d'),pen)
        for p in pen.paths:
            cv2.fillPoly(dst,[np.rint(np.array(p)*factor).astype(np.int32)],255 if elem.get('fill')!='black' else 0)
    return cv2.resize(dst,(width,round(width*h/w)),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    im=draw()
    save(C/'Art/Cantabile.png',im)
    save(C/'Proof/profile.png',cv2.resize(im,(960,540),interpolation=cv2.INTER_AREA))
