"""Score and separate exposure clocks. Stops include their first frame, not their release."""
from upwell05 import cast
from press import at

PAGES={
    5790:(5825,(5794,5799,5803,5807,5810,5814,5821)),
    5860:(5895,(5865,5869,5873,5882,5884,5886,5889,5892)),
    5930:(5966,(5932,5937,5941,5944,5952,5961,5963)),
    6352:(6387,(6356,6365,6369,6376,6383)),
    6422:(6457,(6427,6431,6435,6440,6446,6448,6451)),
    6492:(6527,(6499,6503,6506,6510,6514,6517,6523,6525)),
    6633:(6668,(6637,6642,6646,6650,6656,6662)),
    6703:(6735,(6707,6716,6719,6721,6726,6729,6732)),
}
def pressed(s,f,scene):
    for stop,(resume,notes) in PAGES.items():
        if stop<=f<resume:
            # Only the pressed seed leaves still have independent moving hinges.
            hold=f if stop==5790 else stop
            s.frame=hold
            try:
                scene(s,hold)
            finally:
                s.frame=f
            if not getattr(s,'stock_only',False):
                strike(s,stop,notes,f)
            return
    scene(s,f)

def carrier(s,f,scene):
    """Take an actual sheet off the press, independent of render and seek order."""
    key='variation_edge_%d'%f
    if key not in s.texture:
        old=s.frame
        try:
            s.frame=f
            pressed(s,f,scene)
            plate=s.c.texture(s.dims,4)
            plate.repeat_x=plate.repeat_y=False
            target=s.c.framebuffer([plate])
            s.c.copy_framebuffer(target,s.fbo)
            target.release()
            plate.build_mipmaps()
            plate.anisotropy=8
            s.texture[key]=plate
        finally:
            s.frame=old
            s.fbo.use()
    return key

def expose(s,f,scene):
    cuts={5825:(6,3),5895:(6,3),5966:(6,2),6387:(6,3),
          6457:(6,4),6527:(7,3),6668:(6,3),6735:(4,2)}
    if 5854<=f<5860:
        moon=carrier(s,5860,scene)
        scene(s,f)
        cast(s,'lune',{},moon=moon)
        return
    for cue,(duration,pieces) in cuts.items():
        if cue<=f<cue+duration:
            last=carrier(s,cue-1,scene)
            scene(s,f)
            s.clear_relief()
            for part in range(pieces):
                cast(s,'lift',dict(relay=(float(cue),float(part),float(f-cue),float(duration))),
                     140,88,impression=last)
            s.sheet()
            return
    pressed(s,f,scene)

def strike(s,stop,notes,f):
    if f<notes[0]:return
    c=s.c
    c.enable(at.gl.BLEND)
    c.blend_func=at.gl.ONE,at.gl.ONE_MINUS_SRC_ALPHA
    try:
        for i,n in enumerate(notes):
            if f<n:break
            cast(s,'intaglio',dict(proofTime=(float(f-n),float(i),float(stop),float(n))),
                 plate='^Copper%d'%n)
    finally:
        c.disable(at.gl.BLEND)
        c.blend_func=at.gl.SRC_ALPHA,at.gl.ONE_MINUS_SRC_ALPHA
