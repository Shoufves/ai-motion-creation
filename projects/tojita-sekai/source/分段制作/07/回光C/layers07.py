"""Uncompressed layer checks, including the portion before the Caress excerpt."""
from site07 import *
import json
from hashlib import sha256
from ripple import Lines
from refraction import Hand

def verify_linework():
    camera=Lines(1920)
    outside=(np.arange(1920)[None,:]-959.5)**2+(np.arange(1080)[:,None]-539.5)**2>=386**2
    stats=[]
    for f in range(8170,8262):
        camera.draw(f)
        tracer=camera.shot(f,4)
        assert (tracer==tracer[...,0:1]).all()
        coverage=tracer[:,:,0]
        assert not coverage[outside].any(),f
        bg=camera.shot(f,3)
        clean=camera.shot(f,1)
        assert not np.any(cv.absdiff(clean,bg)[outside]),f
        proof=bg.astype(np.uint16)+((255-bg.astype(np.uint16))*coverage[:,:,None]+127)//255
        error=np.abs(proof.astype('int16')-clean).max()
        assert error<=1,f
        stats.append((f,int(np.count_nonzero(coverage)),int(error),int(np.count_nonzero(coverage[486:525,1017:1056]))))
    camera.c.release()
    return stats

def held():
    cam=Hand(1920,None)
    ref=cam.compose(9396,None,1)
    assert np.sum(ref)>0
    for f in range(9397,9538):
        assert np.array_equal(ref,cam.compose(f,None,1)),f
    alpha=ref[:,:,0].astype('uint16')
    before=cam.compose(9398,None,2)[:,:,0]
    rest=[np.count_nonzero((cam.compose(k,None,2)[:,:,0]>128)&(alpha>128)) for k in range(9503,9538)]
    assert not ((before>128)&(alpha>128)).any() and min(rest)>0
    cam.c.release()
    return {'F':[9396,9538], 'silhouette_frames_identical':142,
            'matte_sha256':sha256(ref.tobytes()).hexdigest(),
            'petal_overlap_before':0,'petal_overlap_9503':int(rest[0]),
            'petal_overlap_min':int(min(rest)),'petal_overlap_max':int(max(rest))}

if __name__=='__main__':
    lines=verify_linework()
    glove=held()
    print('white stroke : frame / nonzero px / maximum delta / px over glint')
    print(lines[:3],lines[24:27],lines[-5:])
    print('hand',glove)
    (TEMP/'TS07_Afterimage_C_layers.json').write_text(json.dumps(dict(lines=lines,glove=glove),indent=2),encoding='utf8')
