"""Four separate ink plates. The surface, dry strokes, lace and abrasion tile in world coordinates."""
from press import *
def printplate(n=2048):
    rng=np.random.default_rng(48722)
    def field(w,h):
        a=rng.normal(size=(h,w)).astype('f')
        # Bipolar B-spline field with wrapped gutters.
        return cv.resize(np.tile(a,(3,3)),(n*3,n*3),interpolation=cv.INTER_CUBIC)[n:2*n,n:2*n].copy()
    y,x=np.indices((n,n),np.float32)
    dx=field(8,7)*62+field(22,19)*14+field(61,44)*5
    dy=field(8,5)*37+field(20,20)*15+field(41,41)*6+field(102,130)*2.3
    grain=field(680,615)*.35+field(330,251)*.32+field(130,150)*.3+field(741,960)*.1
    def warp(a,k):
        return cv.remap(a,x+k*dx,y+k*dy,cv.INTER_LINEAR,borderMode=cv.BORDER_WRAP)
    blue=field(13,18)*.8+field(38,46)*.56+field(73,103)*.32+field(144,252)*.18+grain*.4
    blue=warp(blue,.8)
    lace=warp(field(17,20)+field(37,48)*.48+field(85,84)*.25+grain*.38,1.45)
    salt=np.exp(-np.abs(lace)*3.8)*.48+.47*np.clip(lace*1.9,0,1)+.2*blue+.35
    # taper the sides of each carved fleck, incl. broken combs of white
    a=np.zeros((n,n),np.float32)
    for i in range(4600):
        u,v=rng.random(2)*n
        r=rng.uniform(5,142) if i<900 else rng.uniform(4,48)
        t=r*rng.uniform(.016,.123)
        j=rng.uniform(-1,1)*t
        x0=np.array([-1,-.26,.52,1,.12,-.31,-.81])*r+u
        y0=np.array([0,-.37,-.27,0,.19,.62,.29])*t+v+((x0-u)/r)**2*j
        val=rng.uniform(.31,1.06)
        for di in ([0,n] if x0.min()<0 else ([0,-n] if x0.max()>n else [0])):
            for dj in ([0,n] if y0.min()<0 else ([0,-n] if y0.max()>n else [0])):
                cv.fillPoly(a,[np.array([x0+di,y0+dj]).T.astype('i')],float(val))
    a=warp(a,.14)
    h=warp(field(7,53)*.74+field(17,106)*.37+field(73,282)*.23+grain*.27,.33)
    l=warp(field(4,155)*.33+field(12,284)*.23+field(34,710)*.13+field(108,876)*.09,.23)
    dry=.41+l*.5+blue*.15+a*.3
    water=.42+h*.2+a*.51+blue*.07
    relief=.49+grain*.24+blue*.12+l*.16
    at.put(ART/'Foil.png',np.uint8(np.clip(np.stack([water,dry,salt,relief],-1)*255,0,255)))
if __name__=='__main__':printplate()
