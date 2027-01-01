"""Exact YUV420 changes from D, one logical bit per 2x2 luma cell."""
import sys,json
from memories import studio,OUT,cv,np
tag=sys.argv[1]
assert tag.isidentifier()
root=OUT/'Review'
def frames(name):
    yield from studio.decode(OUT/'Film'/(name+'.mp4'),9338,9338,9557,fmt='yuv420p')
rows=[]
masks=[]
for (a,old),(b,new) in zip(frames('Lucent_D'),frames(tag),strict=True):
    assert a==b==9338+len(rows)
    lum=cv.absdiff(old[:1080],new[:1080])
    co=cv.absdiff(old[1080:],new[1080:]).reshape(2,540,960)
    diff=np.maximum.reduce([lum[s::2,t::2] for s in range(2) for t in range(2)]+[co[0],co[1]])
    mask=(diff!=0).astype('uint8')
    x,y,w,h=cv.boundingRect(mask)
    rows.append([a,2*x,2*y,2*(x+w),2*(y+h),int(mask.sum()),int(diff.max())])
    masks.append(np.packbits(mask,axis=1))
assert len(masks)==219
m=np.array(masks)
u=np.unpackbits(np.bitwise_or.reduce(m,axis=0),axis=1)
x,y,w,h=cv.boundingRect(u)
summary={'first':next(r[0] for r in rows if r[5]),'last':next(r[0] for r in rows[::-1] if r[5]),
         'cover':[2*x,2*y,2*(x+w),2*(y+h)]}
print(summary,rows[20:26],rows[-11:],flush=True)
np.savez_compressed(root/f'{tag}_delta.npz',mask=m,start=9338)
(root/f'{tag}_coverage.json').write_text(json.dumps(dict(**summary,frames=rows)),encoding='utf8')

