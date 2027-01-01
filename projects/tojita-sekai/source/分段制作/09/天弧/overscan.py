"""Overscan the Resonant relief in memory, without modifying or writing into 08."""
from inherit08 import *

def overscan():
    scene=Chase(3840)
    original=scene.end
    assert original.count('vec3 cusp(vec2 px){')==1
    raw=original.replace('vec3 cusp(vec2 px){','vec3 cusp(vec2 px){px=2.*px-vec2(960.,540.);')
    raw=raw.replace('vec4 brush=sampleCut(eyelash','return c;vec4 brush=sampleCut(eyelash')
    def draw(code):
        scene.end=code
        scene.passes.pop('grade',None)
        return scene.shot(10109,0)
    def pull(code,key,name):
        i=code.rindex(key)
        def base(v):return draw(code[:i]+'c=vec3('+v+');'+code[i:])
        b=base('0.')
        w=base('1.')
        a=255-np.median(w.astype('i2')-b,axis=2).clip(0,255).astype('uint8')
        data=np.dstack((b,a))
        export(data,name)
        return code[:i]+'return c;'+code[i:]
    def export(data,name):
        before=np.asarray(Image.open(art/(name+'.png')))
        print(name,cv.absdiff(before,data[540:1620,960:2880]).mean())
        Image.fromarray(data).save(art/('Wide'+name+'.png'),compress_level=2)
    raw=pull(raw,'c=bloomprint(c,projectPage(px,1.82)','Bloom')
    raw=pull(raw,'c=woodcut(c,p,1.','Coves')
    export(draw(raw),'Loam')
    scene.c.release()
if __name__=='__main__':overscan()
