"""Bridge registration and sea-skimming vapour, in the original two shot rigs."""
import argparse
import os
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[2]
ROOT = Path("production")
OUT = ROOT / "Refine08/Structure"
WORK = OUT / "Work"
WORK.mkdir(exist_ok=True, parents=True)
sys.path.insert(0, str(PROJ / "PV/runtime"))

import cv2 as cv
import numpy as np

def local_temp():
    for key in ("TEMP", "TMP", "TMPDIR"):
        os.environ[key] = str(WORK)
    tempfile.tempdir = str(WORK)
    cv.setNumThreads(2)

local_temp()

class Stay:
    def __init__(self):
        sys.path.insert(0, str(PROJ / "分段制作/精修"))
        import canyon
        local_temp()
        base = canyon.source
        def registered(kind):
            text = base(kind)
            # The polish pass moved the deck switch but left the compression
            # strut origin in its earlier deck's coordinate frame until 2929.
            branch = "f>2928.?vec3(-.814,.154,float(i)*.251-.041):vec3(-.684,.39,float(i)*.674-.337)"
            assert text.count(branch) == 1
            return text.replace(branch, "vec3(-.814,.154,float(i)*.251-.041)")
        canyon.source = registered
        self.scene = canyon.Canyon(1920)

    def pair(self, f):
        path = ROOT / f"Polish/Rift/{f}.png"
        original = cv.imread(str(path))[:, :, ::-1]
        return original, self.scene.rgb(f)

def ramp(t):
    u = np.clip(t, 0., 1.)
    return u*u*(3.-2.*u)

def blur(a, sx, sy):
    return cv.GaussianBlur(a, (0, 0), sx, sigmaY=sy)

def sample(a, x, y):
    return cv.remap(a, x.astype("f"), y.astype("f"), cv.INTER_LINEAR,
                    borderMode=cv.BORDER_REFLECT_101)

class Slip:
    def __init__(self):
        sys.path.insert(0, str(PROJ / "分段制作/03/重构"))
        import release
        from milkglass import Ice
        local_temp()
        self.scene = Ice(1920)
        self.scene.edition = True
        self.plates = release
        rng = np.random.default_rng(28392)
        self.field = rng.standard_normal((180, 470), dtype=np.float32)

    def air(self, plate, x0, y0, age):
        # Two counter-curling edges share a short white throat. Transport
        # paint along the wake, with fastest drift in the core.
        h, w = plate.shape[:2]
        y, x = np.mgrid[:h, :w].astype("f")
        d = np.maximum(0., x-x0)
        gust = 1.0 + 0.53*np.exp(-.18*age) + .046*np.sin(age*.37)
        travel = d-14.1*age
        length = d / (306*gust)
        spread = 1.95 + 17.5*length
        middle = y0-.012*d + ramp(d/161)*(
            2.3*np.sin(travel*.026)+1.0*np.sin(travel*.043+1.4))
        drift = y-middle
        edge = sample(self.field, .026*travel, drift*.16+11.)
        warp = sample(self.field, .014*(d-9*age)+26, drift*.083+29.)
        grains = sample(self.field, .056*(d-20*age), drift*.54+74.)
        v = drift/spread + (.16*warp+.11*edge)*ramp(d/61)
        life = ramp((x-x0+3)/6) * ramp((1.33-length+.056*warp)/1.21)
        col = plate.astype("f")

        def pigment(alpha, color):
            col[:] += np.clip(alpha, 0, 1)[:, :, None]*(np.array(color, "f")-col)

        mist = np.exp(-.82*v*v) * (.76+.22*warp+.15*edge+.075*grains)
        pigment(.68*life*mist, [122,205,255])
        pigment(.63*life*np.exp(-3.4*(v+.48)**2)*(.88+.20*edge), [220,250,255])
        pigment(.47*life*np.exp(-4.5*(v-.52)**2)*(.86+.25*warp), [69,164,228])
        filament = .25*edge+.08*grains
        for k, shift in enumerate((-.86, -.23, .15, .84)):
            offset = shift*ramp(d/62)+.12*np.sin(travel*.039+k)+.31*filament
            dye = np.exp(-((v-offset)/(.10+1.0/spread))**2)
            pigment(life*dye*(.43+.17*edge+.14*warp), [232,255,255])
        hot = np.exp(-((drift+.4*edge)/(.99+.018*d))**2)
        pigment(ramp((x-x0+3)/6)*ramp(1.16-d/(187*gust))*hot, [248,255,255])
        white = np.exp(-((x-x0-11)/40)**2-((y-y0)/7)**2)
        pigment(.37*white, [245,254,255])
        return col

    def water(self, body, bg, elapsed):
        # Sample the actual newly painted ship and wake in the water, keeping
        # the original bay's bright wave crests on top of the virtual image.
        y, x = np.mgrid[:body.shape[0], :body.shape[1]].astype("f")
        horizon = 484.0-320
        band = y-horizon
        move = x-2.1*elapsed
        swell = sample(self.field, .009*move+30, .158*band-.13*elapsed+43)
        ripples = sample(self.field, .025*move+137, .39*band+.079*elapsed)
        glint = sample(self.field, .046*(x-4.2*elapsed), .85*band+.14*elapsed)
        sx = x + 8.1*swell + 4.8*ripples + 1.8*glint
        sy = horizon - 1.14*band + 4.7*swell + 3.5*ripples + 2.1*glint
        original = bg.astype("f")
        mask = ramp((horizon-y)/5)[:, :, None]
        dye = (body-original)*mask
        refl = sample(blur(dye, 3.5, 1.06), sx, sy)
        grain = .55+.20*ripples+.19*swell+.1*glint
        crest = ramp((original[:, :, 0]-124.)/74.)
        power = ramp((band-2.)/8)*ramp((109-band)/37)*(1.-.78*crest)
        ink = blur(refl*np.clip(grain, .08, 1.)[:, :, None], 2., .47)
        wash = blur(refl, 8., 5.)
        body += power[:, :, None]*(.48*ink+.111*wash)
        return np.uint8(np.clip(body+.5, 0., 255.))

    def pair(self, f):
        s, p = self.scene, self.plates
        s.frame = f
        p.after(s, f)
        original = s.finish()
        t = p.cut(f, 4283, 4320)
        j = p.out(f, 4283, 4291)
        s.start("fffff5")
        s.flat("BayRaw", -.034*t, -.028, 4.63, "salt", height=2.604,
               mode=27, prop=(.21*t,))
        # Local coordinates carry the same projection as release.after().
        x, y = -.903-.052*j-.38*t, .187-.019*t
        w = .278-.05*j+.03*t
        roi = np.s_[320:620, :1230]
        bg = s.finish()[roi]
        p.porcelain(s, p.T(x,y) @ p.Z(1+3*t), w, .13, tail=0)
        result = s.finish()
        ship = result[roi]
        mask = np.max(cv.absdiff(bg, ship), axis=2)>2
        tip = int(np.max(np.nonzero(mask)[1]))
        jet = float(np.mean(np.nonzero(mask[:,tip-2:tip+1])[0]))
        air = self.air(bg, tip, jet, f-4283)
        air[mask] = ship[mask]
        result[roi] = self.water(air, bg, f-4283)
        return original, result

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("shot", choices=["Stay","Slip"])
    parser.add_argument("frames", type=int, nargs="*")
    args = parser.parse_args()
    lo, hi = (2865, 2929) if args.shot=="Stay" else (4283, 4320)
    scene = (Stay if args.shot=="Stay" else Slip)()
    base = WORK / args.shot
    base.mkdir(exist_ok=True)
    for f in args.frames or range(lo, hi):
        assert lo<=f<=hi if args.shot=="Stay" else lo<=f<hi
        old, new = scene.pair(f)
        for suffix, pic in [("Was",old), ("Now",new)]:
            if args.shot=="Stay" and suffix=="Was":
                continue
            assert cv.imwrite(str(base/f"{suffix}{f}.png"),pic[:,:,::-1],
                              [cv.IMWRITE_PNG_COMPRESSION,1])
        if f%10==0 or args.frames or f+1==hi:
            print(f, np.max(cv.absdiff(old,new)), flush=True)

if __name__=="__main__":
    main()
