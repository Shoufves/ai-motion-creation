"""The two accepted paintings: cleaned glass, a new articulated thumb, and leaf shadow stencil."""
from site07 import *
from memento import cannon,last_watch

def save_file(name,img):
    p=ART/(name+'.png')
    if p.exists():
        assert np.array_equal(np.array(Image.open(p)),img)
        return
    Image.fromarray(img).save(p)

if __name__=='__main__':
    base,water=cannon()
    save_file('Ice_Rim',base)
    save_file('Watch_House',last_watch())
    shadow=np.zeros((941,1672),np.uint8)
    gen=np.random.default_rng(9498)
    for a,b in [(810,74),(1057,126),(432,112),(1302,414),(1292,583),(320,241),(129,494)]:
        for i in range(5):
            c,d=np.round(gen.normal(0,67,(2,))+[a,b]).astype('i')
            for j in range(8):
                x,y=np.round(gen.normal(0,26,(2,))+[c,d]).astype('i')
                cv.ellipse(shadow,(x,y),(gen.integers(7,18),gen.integers(18,39)),
                           gen.normal(42,30),0,360,gen.uniform(127,254),-1,cv.LINE_AA)
    save_file('Wind_Stencil',cv.GaussianBlur(shadow,(0,0),7.3))
