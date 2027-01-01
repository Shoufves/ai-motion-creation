"""Windward | isolated 06 redraft. All frame numbers use the full song."""
from nacre import OUT, HERE, SEG, Image, cv, np, sys, tmp, keyframes
import patch

OPTIONS=('Cirrus','Aloft','Silk')

def setup():
    import veil
    import reverse06 as rev
    from pressure import Arc
    from vault import vault
    tmp()
    s = Arc(1920,1080)
    s.materials['!Nape']=OUT/'Nape.png'
    from underlock import cell
    s.materials['!LeewardInner']=cell()
    s.texture['!LeewardTorso']=s.tex('!Nape')
    for name in OPTIONS:
        s.materials['!'+name]=OUT/(name+'.png')
    layers = dict(s.passes)
    vault(s)
    sky = s.passes['rift']
    s.passes.update(layers)
    if 'rift' not in layers:
        del s.passes['rift']
    initial = None
    lib = (SEG/'05'/'sky05.glsl').read_text(encoding='utf8')
    def shader(ext):
        return (HERE/('windward.'+ext)).read_text(encoding='utf8').replace('//sky05',lib)
    s.passes['wisp'] = s.c.program(vertex_shader=shader('vert'),fragment_shader=shader('frag'))
    silkv=(HERE/'silk.vert').read_text(encoding='utf8').replace('//sky05',lib)
    silkf=(SEG/'06/失重/alba.frag').read_text(encoding='utf8').replace('//sky05',lib)
    s.passes['silk'] = s.c.program(vertex_shader=silkv,fragment_shader=silkf)
    def draw(stage,foot,zoom):
        stage.sheet()
        gl=rev.at.gl
        stage.c.enable(gl.BLEND)
        stage.c.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
        try:
            stand=(*foot,zoom,(stage.frame-6879)/30.)
            def strand(i,n):
                stage.custom('silk',162,108,dict(stand=stand,cel=i),
                             portrait='!Leeward'+n,paint='~Glaze',filament='~Filament')
            if mode=='Silk':
                strand(1,'Far')
            stage.custom('wisp',162,108,dict(stand=stand,kind=OPTIONS.index(mode)),
                         portrait='!Aloft' if mode=='Silk' else '!'+mode,paint='~Glaze',filament='~Filament')
            if mode=='Silk':
                for i,n in ((6,'Inner'),(2,'Cap'),(3,'Curl'),(4,'Near'),(5,'Rim')):
                    strand(i,n)
        finally:
            stage.c.disable(gl.BLEND)
            stage.c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA

    def render(f, choice):
        nonlocal initial,mode
        if 'rift' in s.passes and (s.passes['rift'] is sky)!=(f>=6990):
            for key in tuple(s.grids):
                if key[0]=='rift':
                    s.grids.pop(key).release()
        if f>=6990:
            s.passes['rift']=sky
        elif initial:
            s.passes['rift']=initial
        mode=choice
        original=rev.portrait
        if choice:
            rev.portrait=draw
        try:
            rgb=s.render(f)
        finally:
            rev.portrait=original
        if f<6990:
            initial=s.passes['rift']
        return rgb

    mode=None
    return s.c,render


def frames(label, selected):
    ctx,render=setup()
    try:
        for f in selected:
            base=next(keyframes(f,f+1))[1]
            panels=[base.to_ndarray(format='rgb24',src_colorspace='ITU709')]
            for mode in OPTIONS[1:]:
                cel=render(f,mode)
                raw=patch.yuv(cel,'ITU601')
                frame=patch.av.VideoFrame.from_ndarray(raw,format='yuv420p')
                panel=frame.to_ndarray(format='rgb24',src_colorspace='ITU709')
                Image.fromarray(panel).save(OUT/f'{label}_{mode}_{f}.png',compress_level=2)
                panels.append(panel)
            x,y,w=(480,559,960) if f<7050 else (0,228,1100)
            roll=np.vstack([p[y:1080,x:x+w] for p in panels])
            path=OUT/f'{label}_{f}.jpg'
            Image.fromarray(roll).save(path,quality=98,subsampling=0)
            if f<7050:
                page=Image.new('RGB',(1920,1880),'#ffffff')
                page.paste(Image.fromarray(panels[-1]),(0,0))
                crop=Image.open(SEG.parent/'local-input/cover.jpg').crop((758,789,1012,1176))
                page.paste(crop.resize((508,774),Image.Resampling.LANCZOS),(0,1093))
                page.paste(Image.fromarray(panels[-1][564:,555:1491]).resize((1404,774),Image.Resampling.LANCZOS),(516,1093))
                page.save(OUT/f'{label}_cover_{f}.jpg',quality=98,subsampling=0)
            print(path,flush=True)
    finally:
        ctx.release()


def camera():
    ctx, render=setup()
    return ctx,lambda f,replace:render(f,'Silk' if replace else None)


def movie(label,preview=False):
    patch.ZONES['Back']=(6864,7190,[(6879,7160,camera)])
    (patch.preview if preview else patch.patch)(label,'Back')


if __name__=='__main__':
    tmp()
    label,op,*rest=sys.argv[1:]
    if op in ('movie','preview'):
        movie(label,op=='preview')
    else:
        frames(label,list(map(int,[op,*rest])))
