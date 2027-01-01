"""Shared frame writer. Song time, zero-based 30 fps, sRGB plates outside the workspace."""
from pathlib import Path
import os
import sys
import tempfile
import time
HERE=Path(__file__).resolve().parent
PROJ=HERE.parents[1]
ROOT=Path('production')
OUT=ROOT/'Polish'
WORK, REVIEW = OUT/'Work',OUT/'Review'
for d in (WORK,REVIEW): d.mkdir(exist_ok=True,parents=True)
for var in ('TMP','TEMP','TMPDIR'):os.environ[var]=str(WORK)
tempfile.tempdir=str(WORK)
sys.path.insert(0,str(PROJ/'PV/runtime'))
import cv2 as cv
import numpy as np
cv.setNumThreads(3)
WAVE=PROJ/'PV/edit/Tojita_Sekai.wav'

def write(camera):
    mode,tag,width,*args=sys.argv[1:]
    assert tag.isidentifier()
    w=int(width)
    api=camera(w)
    if mode=='board':
        images=[]
        for f in map(int,args):
            a=api.rgb(f)
            im=cv.resize(a,(440,248),interpolation=cv.INTER_AREA)
            im=cv.copyMakeBorder(im,0,17,0,0,cv.BORDER_CONSTANT,value=(14,15,23))
            cv.putText(im,'%d  %.3f'%(f,f/30),(6,261),cv.FONT_HERSHEY_SIMPLEX,.43,(255,252,247))
            if w>=1280:cv.imwrite(str(WORK/f'{tag}_{f}.png'),a[:,:,::-1])
            images.append(im)
        while len(images)%3:images.append(np.zeros_like(images[0]))
        board=np.vstack([np.hstack(images[i:i+3]) for i in range(0,len(images),3)])
        cv.imwrite(str(WORK/f'{tag}.jpg'),board[:,:,::-1],[cv.IMWRITE_JPEG_QUALITY,96])
    elif mode=='take':
        a,b=map(int,args)
        assert a<b and w==1920
        d=OUT/tag
        d.mkdir(exist_ok=True)
        start=time.monotonic()
        for f in range(a,b):
            im=api.rgb(f)
            assert im.shape==(1080,1920,3)
            assert cv.imwrite(str(d/f'{f}.png'),im[:,:,::-1],[cv.IMWRITE_PNG_COMPRESSION,1])
            if (f-a)%20==0 or f+1==b:print(tag,f,round(time.monotonic()-start,1),flush=True)
    else:raise ValueError(mode)
