"""Export the two independent floating lines as straight-alpha QuickTime PNG."""
from film import WORK, HOME, read_stage, FF
from pathlib import Path
import numpy as np
import subprocess
import sys
import csv

from chant import DATES,layer
LAYERS=HOME/'Layers'/'Caesura'
def alpha_pass(folder,stage,name,a,b):
    w,h=stage.dims
    file=folder/(name+'_'+str(a)+'.mov')
    cmd=[*FF,'-f','rawvideo','-pix_fmt','rgba','-s',f'{w}x{h}','-r','30','-i','pipe:0',
         '-an','-c:v','png','-compression_level','4','-pred','mixed','-threads','5','-pix_fmt','rgba',file]
    rows=[]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as pipe:
        for f in range(a,b):
            fg=layer(stage,f)
            rows.append((f,int(np.count_nonzero(fg[:,:,3]))))
            pipe.stdin.write(fg.tobytes())
    if pipe.returncode:raise RuntimeError(file)
    with (folder/(name+'_pixels.csv')).open('w',newline='') as dest:
        csv.writer(dest).writerows([('F','pixels'),*rows])
    print(name, next(f for f,n in rows if n),max(f for f,n in rows if n),file.stat().st_size,flush=True)
    import av
    worst=0
    with av.open(str(file)) as cap:
        for f,pic in zip(range(a,b),cap.decode(video=0),strict=True):
            if abs(pic.time-(f-a)/30)>.0001:raise ValueError(f)
            fg=pic.to_ndarray(format='rgba')
            if not np.array_equal(fg,layer(stage,f)):raise ValueError(('lossless',f))
            if (f-a)%13 and f!=b-1:continue
            mix=stage.render(f,False).astype('uint16')
            alpha=fg[:,:,3:].astype('uint16')
            mix=(mix*(255-alpha)+fg[:,:,:3]*alpha+127)//255
            delta=abs(mix.astype('int16')-stage.render(f,True))
            worst=max(worst,int(delta.max()))
            if delta.max()>3:raise ValueError(('alpha',f,delta.max()))
    print('Verified RGBA',name,b-a,'max RGB delta at composition probes:',worst,flush=True)

if __name__=='__main__':
    dst=LAYERS/(sys.argv[1] if len(sys.argv)>1 else '')
    dst.mkdir(exist_ok=True,parents=True)
    s=read_stage('fold',1920)
    for p in DATES:alpha_pass(dst,s,*p)
