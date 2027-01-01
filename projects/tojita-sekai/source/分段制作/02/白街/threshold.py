"""Continue the preceding blue silhouette before bringing in the seat."""
from functools import lru_cache
from pathlib import Path

import av
import cv2 as cv
import numpy as np

BASE = Path("production/02")
LO, HI = 1530, 1539


@lru_cache(maxsize=2)
def lead(path, origin):
    frames = []
    with av.open(str(path)) as movie:
        stream = movie.streams.video[0]
        movie.seek(round((LO-origin)/30/stream.time_base), stream=stream)
        for frame in movie.decode(stream):
            f = round(frame.time * 30) + origin
            if f < LO:
                continue
            if f == HI:
                break
            assert f == LO + len(frames)
            frames.append(frame.to_rgb(src_colorspace=1).to_ndarray())
    assert len(frames) == HI-LO
    return frames


def entry(f, batch):
    # Both cuts use exactly the same silhouettes and camera. Blend matching
    # times, never a held frame; maintain the two independent letter passes.
    if not LO <= f < HI:
        return batch
    t = (f-LO)/(HI-LO)
    t = t*t*(3-2*t)
    versions = [(BASE/"Final05/Film/Opening.mp4", 0),
                (BASE/"Final04_3/Film/TS02_Headwind_v04_3_clean.mp4", 1020)]
    result = []
    for (path, origin), rgb in zip(versions, batch, strict=True):
        prev = lead(path, origin)[f-LO]
        current = np.frombuffer(rgb, dtype=np.uint8).reshape(prev.shape)
        result.append(cv.addWeighted(prev, 1-t, current, t, 0).tobytes())
    return tuple(result)
