"""Animate the existing twin tips and their painted reflection, F4283–4319."""
import argparse
import json
import sys
from pathlib import Path

from plates import assemble, frames
from stay import cv, np, OUT, PROJ, ROOT, local_temp, ramp, sample
sys.path.insert(0, str(PROJ/'分段制作/03/重构'))
import release
from milkglass import Ice

local_temp()
SOURCE = ROOT / 'Refine08/ConformEight/BeforeEight_F0000-10109.mp4'
OLDER = OUT / 'Slip_F4283-4319.mp4'
DEST = OUT / 'Capillary'
DEST.mkdir(exist_ok=True)
ROWS = np.s_[368:605, :1152]

class Prints(Ice):
    def __init__(self):
        super().__init__(1920)
        self.edition = True
        self.field = np.random.default_rng(5832).uniform(-1,1,(384,534)).astype('f')
        self.y, self.x = np.mgrid[368:605,:1152].astype('f')
        self.stats = {}

    def start(self, bg):
        super().start({'black':'000000','white':'ffffff','hull':'000000'}.get(self.pass_id,bg))

    def draw(self, name, *args, **kw):
        if self.pass_id == 'bay' and name != 'BayRaw':
            return
        if self.pass_id in ('black','white','hull') and name == 'BayRaw':
            return
        if self.pass_id == 'hull' and (name == 'brine' or kw.get('mode') == 22):
            return
        super().draw(name,*args,**kw)

    def render(self, pass_id):
        self.pass_id = pass_id
        release.after(self,self.frame)
        return self.finish()[:,:,::-1].copy()

    def move(self, tip, jet):
        x,y,t = self.x,self.y,self.frame-4283
        # A common pressure front travels out of the nozzle; the longer
        # white strand and the blue strand flex a little out of phase.
        d = x-tip
        h = y-jet + d*np.tan(np.radians(1+3*t/37))
        p = ramp((d-10)/143)
        w = ramp((h+5)/12)
        r = sample(self.field,117+.041*(d-8.3*t),30+.41*h)
        bow = np.sin(.029*d-.313*t+.75) + .36*np.sin(.061*d-.493*t+1.6)
        fan = np.sin(.020*d-.235*t+3.1)
        dy = p*(1.94*bow + (1.08-1.82*w)*fan + .29*r)
        dx = p*(8.2*np.sin(.011*d-.26*t+.37*h)+4.2*r+2.3*fan)
        shimmer = p*(.044*bow+.034*r+.032*fan)

        # Refraction runs along the crests, independently of the hull.
        b = y-522
        swell = np.sin(.012*x+.421*b-.199*t+.38*np.sin(.025*x-.12*t))
        wave = sample(self.field,24+.018*(x-3.5*t),110+.345*b+.099*t)
        fleck = sample(self.field,21+.034*(x-4.72*t),96+.81*b-.075*t)
        ray = ramp((d+20)/310)
        water = y>485
        dx = np.where(water, (1.+.63*ray)*(3.47*swell+3.64*wave+1.48*fleck), dx)
        dy = np.where(water, .91*swell+.76*wave+.39*fleck+.43*np.sin(.026*x-.22*t), dy)
        shimmer = np.where(water,.050*swell+.095*wave+.087*fleck,shimmer)
        return (x-dx).astype('f'),(y-dy-368).astype('f'),shimmer[:,:,None].astype('f')

    def pair(self,f):
        self.frame = f
        original = self.render('original')
        bay = self.render('bay')[ROWS].astype('f')
        hull = np.any(self.render('hull')[ROWS],axis=2)
        tip = np.nonzero(hull)[1].max()
        jet = np.nonzero(hull[:,tip-2:tip+1])[0].mean()+368
        # The black/white passes isolate the actual source ink. Do not
        # advect the towers, sky or bay with the moving brush marks.
        dark = self.render('black')[ROWS].astype('f')
        pale = self.render('white')[ROWS].astype('f')
        opacity = 1.-(pale-dark).mean(axis=2)/255.
        sx,sy,shimmer = self.move(tip,jet)
        def warped(layer):
            return cv.remap(layer,sx,sy,cv.INTER_CUBIC)
        moved = warped(dark)
        coverage = warped(opacity)[:,:,None]
        delta = moved - coverage*bay
        # Use only the *change* relative to the untweaked brush strokes.
        base = original[ROWS].astype('f')
        result = base + delta*(1.+shimmer) - (dark-opacity[:,:,None]*bay)
        lock = (self.y<=485)&(self.x<tip+10)
        result[lock] = base[lock]
        new = original.copy()
        new[ROWS] = np.clip(result+.5,0,255).astype('u1')
        assert np.array_equal(new[ROWS][lock],original[ROWS][lock])
        norms = {}
        for label,mask in [('air',(~lock)&(self.y<483)), ('hull',(self.y>485)&(self.x<tip)),
                           ('wake',(self.y>485)&(self.x>=tip))]:
            old = np.abs(base[mask]-bay[mask]).sum()
            now = np.abs(new[ROWS][mask]-bay[mask]).sum()
            norms[label] = round(float(now/old),4)
        self.stats[f] = dict(tip=int(tip),jet=round(jet,2),contrast=norms)
        return original,new

def compare(f, variant):
    def get(path,offset):
        _,a = next(frames(path, f-offset, f-offset+1))
        import av
        v = av.VideoFrame.from_ndarray(a,format='yuv420p')
        return v.to_ndarray(format='bgr24', src_colorspace=1)
    rows = [get(SOURCE,0),get(OLDER,4283),variant]
    left = max(0,round(264-5.8*(f-4283)))
    full = np.vstack([im[351:608,left:left+860] for im in rows])
    for i,lab in enumerate(['Original', 'Slip B', 'Capillary']):
        cv.putText(full,lab+'   /   F'+str(f),(16,28+i*257),cv.FONT_HERSHEY_SIMPLEX,.55,(104,49,17),1,cv.LINE_AA)
    assert cv.imwrite(str(DEST/f'Study{f}.png'),full)

if __name__=='__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('sample',nargs='*',type=int)
    args = ap.parse_args()
    scene = Prints()
    if args.sample:
        for f in args.sample:
            assert 4283<=f<4320
            compare(f, scene.pair(f)[1])
            print(scene.stats[f],flush=True)
    else:
        assemble('Capillary',DEST,SOURCE,(4272,4283,4320,4332,5),scene.pair)
        (DEST/'Scope.json').write_text(json.dumps(scene.stats,indent=2),encoding='utf8')
        for f,pixels in frames(DEST/'Capillary_F4283-4319.mp4',0,37):
            if f in (0,7,18,30,36):
                import av
                rgb = av.VideoFrame.from_ndarray(pixels,format='yuv420p').to_ndarray(
                    format='bgr24', src_colorspace=1)
                compare(f+4283,rgb)
