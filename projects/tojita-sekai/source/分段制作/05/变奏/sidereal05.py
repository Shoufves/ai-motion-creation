"""05 / Star charts. Print the moving field only once at the snare, then cut into it."""
from variation import Variation, at, LOOK
from alignment import alignment
from upwell05 import cut, out, roll

# (first frame of locked plate, release, individual stamps, face of reverse print)
PLATES = (
    (6071, 6106, (6075, 6080, 6084, 6094, 6100, 6103), 6106),
    (6141, 6176, (6146, 6154, 6159, 6162, 6165, 6170, 6173), 6176),
    (6211, 6247, (6216, 6220, 6225, 6229, 6233, 6238, 6242, 6244), 6247),
)

def freeze(s, frame):
    """Resolve to a dedicated texture. The passes in alignment also reuse s.proof."""
    key = 'chart_' + str(frame)
    if key not in s.texture:
        original = s.frame
        try:
            s.frame = frame
            alignment(s, frame)
            capture = s.c.texture(s.dims, 4)
            capture.repeat_x = capture.repeat_y = False
            dest = s.c.framebuffer([capture])
            s.c.copy_framebuffer(dest, s.fbo)
            dest.release()
            capture.build_mipmaps()
            s.texture[key] = capture
        finally:
            s.frame = original
            s.fbo.use()
    return key

# The original projection stays on the distant stars. The near rim travels on
# an independent depth clock, accelerated by the individual attacks in the mix.
def ingress(s, f):
    if f < 6056:
        return alignment(s, f)
    if f < 6071:
        mode, stop = 0, 6071
        t = cut(f, 6036, 6071)
        eye = (.08+.13*t-.21*roll(f,6046,6071,1.65), .351-.229*t)
        def path(frame):
            return .171*(frame-6056)
    elif f < 6141:
        mode, stop = 1, 6141
        a, b = out(f,6105.82,6118,2.6), at.soft(f,6111,6142)
        eye = (-.275+.414*a+.067*b, .205+.201*a-.212*b)
        def path(frame):
            return .118*(frame-6106)+.4*out(frame,6106,6112,2.3)
    elif f < 6211:
        mode, stop = 2, 6211
        a, t = out(f,6175.7,6185,2.3), cut(f,6176,6211)
        eye = (-.04-.23*a+.16*t, .25+.15*a-.192*t)
        def path(frame):
            return .135*(frame-6176)+sum(.62*out(frame,n,n+5,2.05) for n in (6176,6189.4,6202.7))
    else:
        mode, stop = 3, 6317
        a = out(f,6246.59,6255,2.75)
        b, d = out(f,6281.55,6293,2.25), roll(f,6304,6317,2.4)
        eye = (.181+.16*a-.3*b-.05*d,-.086+.168*a+.136*b+.055*d)
        def path(frame):
            pumps = ((6246.6,.62),(6259.7,.87),(6272.9,.97),(6277.3,.54),(6281.7,.78),
                     (6294.9,.87),(6299.3,.71),(6308.,.92))
            return .147*(frame-6247)+sum(power*out(frame,n,n+5.4,2.27) for n,power in pumps)
    # Freeze first: the plate's internal reflection also uses the scratch buffer.
    plate = freeze(s, stop) if mode < 3 and stop-f <= 5 else 'proof'
    alignment(s, f)
    s.pull()
    speed = path(f+.5)-path(f-.5)
    s.custom('ingress', uniforms=dict(section=mode, view=(*eye, path(f), stop-f), speed=speed),
             live='proof', strike=plate, foil='@Foil', stone='gallery')

def expose(s, f):
    for page, (stop, release, notes, reverse) in enumerate(PLATES):
        if not stop <= f < release:
            continue
        face = freeze(s, stop)
        back = freeze(s, reverse)
        count = sum(at <= f for at in notes)
        age = f - (notes[count-1] if count else stop)
        s.start('fafaff')
        s.custom('sidereal', uniforms=dict(page=page, cue=(count, age, f-stop, release-f)),
                 face=face, back=back, litho='@Foil', petal='petal0', city='citadel',
                 feathers='iris', stone='gallery', tide='breakwater')
        return
    ingress(s, f)

if __name__ == '__main__':
    at.LOOK = LOOK
    at.run(expose, stage_type=Variation)
