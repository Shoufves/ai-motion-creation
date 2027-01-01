from bench import *
insert('精修08/天幕','05/变奏','05')
import veil,orbit_c,orbit_b,zenith05
from variation import Variation,route

def bind(s,orbit):
    if orbit:orbit_c.install(s)
    ink=veil.read(veil.FIVE/'zen_ink.glsl')
    load=lambda p:veil.read(p).replace('//ink',ink)
    flat=load(veil.FIVE/'zen_plane.vert')
    for key in ('zen_flare','compass') if orbit else ('zen_flare',):
        veil.register(s,'zen_compass' if key=='compass' else key,load(S/'Orbit05C'/(key+'.frag')),flat)

def scene(frames):
    mode=None
    for f in frames:
        if mode!=(f>=6159):
            mode=f>=6159
            if mode:
                veil.orbit=lambda s:bind(s,True)
                render=orbit_b.oversampled('Orbit05',1920,False)
            else:
                stage=Variation(1920)
                bind(stage,False)
                def render(t):
                    stage.frame=t
                    route(stage,t)
                    return stage.finish()
        yield render(f)

if __name__=='__main__':
    ids=[6106,6129,6141,6158,6159,6176,6206,6211,6247,6271,6281,6315]
    if 'test' in sys.argv:
        tile(zip(ids,scene(ids)),'axes',540,3)
    else:
        encode('Meridian05',6106,6317,scene(range(6106,6317)),'bt601',[6159,6176,6211,6247,6281])
        check('Meridian05',6106,6317,ids)
