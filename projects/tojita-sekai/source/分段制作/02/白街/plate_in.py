"""Read a single, numbered Blender take without retiming or touching the inputs."""
from pathlib import Path
from fractions import Fraction
import re
import av
import cv2 as cv
import numpy as np

IN = 1650
END = 1846
STILLS = {'.png','.tif','.tiff','.bmp'}


def rgb(im, frame):
    if im is None or im.ndim != 3 or im.shape[2] not in (3,4):
        raise ValueError(f'F{frame} needs a complete RGB plate')
    if im.dtype not in (np.uint8,np.uint16):
        raise ValueError(f'F{frame}: supply display-referred 8/16-bit RGB')
    if im.shape[2]==4 and im[...,3].min()!=np.iinfo(im.dtype).max:
        raise ValueError(f'F{frame}: non-opaque plate, please composite the sky first')
    return cv.cvtColor(im,cv.COLOR_BGRA2RGB if im.shape[2]==4 else cv.COLOR_BGR2RGB)


class StreetTake:
    def __init__(self,path,end=END,origin=None):
        self.path=Path(path).resolve(strict=True)
        if end!=END:
            raise ValueError('The locked camera is F[1650,1846); no tail extension')
        self.end=end
        self.origin=origin
        self.files={}
        self.shape=None
        if self.path.is_dir():
            for p in self.path.iterdir():
                if not p.is_file() or p.suffix.lower() not in STILLS:continue
                numeral=re.search(r'(\d+)$',p.stem)
                if numeral is None:continue
                k=int(numeral.group())
                if k in self.files:raise ValueError(f'Ambiguous serial {k} in {path}')
                self.files[k]=p
            if origin is None:
                self.origin=IN if IN in self.files else min(self.files,default=-1)
                if self.origin not in (IN,0,1):
                    raise ValueError('Specify --origin for the file number of F1650')
            missing=set(range(self.origin,self.origin+end-IN))-self.files.keys()
            if missing:raise ValueError(f'Missing {len(missing)} images, first: {min(missing)}')
        elif origin is not None and origin!=0:
            raise ValueError('Videos must start at F1650, --origin is only for numbered files')

    def _load(self):
        if self.files:
            for f in range(IN,self.end):
                p=self.files[self.origin+f-IN]
                im=cv.imdecode(np.fromfile(p,np.uint8),cv.IMREAD_UNCHANGED)
                yield f,rgb(im,f)
            return
        with av.open(str(self.path)) as movie:
            if len(movie.streams.video)!=1:raise ValueError('Expected one video stream')
            stream=movie.streams.video[0]
            stream.thread_type='AUTO'
            if stream.average_rate and stream.average_rate!=30:
                raise ValueError('Expected constant 30 fps')
            frames=movie.decode(stream)
            for f in range(IN,self.end):
                frame=next(frames,None)
                if frame is None:raise ValueError(f'Missing frame F{f}')
                if frame.pts is None:raise ValueError('Missing video timestamps')
                if f==IN:first=frame.pts
                error=(frame.pts-first)*frame.time_base-Fraction(f-IN,30)
                if abs(error)>max(frame.time_base/2,Fraction(1,10000)):
                    raise ValueError(f'F{f} has irregular presentation time {float(error):+.6f}s')
                if frame.format.is_rgb:
                    if frame.format.name.startswith(('rgba','bgra','argb','abgr','gbrap')):
                        yield f,rgb(frame.to_ndarray(format='bgra'),f)
                    else:yield f,frame.to_ndarray(format='rgb24')
                else:
                    yield f,frame.to_rgb(src_colorspace=1).to_ndarray()
            if next(frames,None) is not None:
                raise ValueError(f'Video extends past F{self.end-1}; check --out')

    def __iter__(self):
        for f,im in self._load():
            h,w=im.shape[:2]
            if f==IN:self.shape=(w,h)
            if (w,h)!=self.shape or 9*w!=16*h:
                raise ValueError(f'F{f}: expected a consistent 16:9 frame, got {w}x{h}')
            if w!=1920:
                im=cv.resize(im,(1920,1080),interpolation=cv.INTER_AREA if w>1920 else cv.INTER_LANCZOS4)
            if im.dtype==np.uint16:
                im=cv.convertScaleAbs(im,alpha=1/257)
            yield f,im.tobytes()
