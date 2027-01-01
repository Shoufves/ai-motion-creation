"""Render just the new wind cel against the approved 0104.1 compositor."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.with_name('正式04_1')))
import beam
from beam import sunlight
from PIL import Image, ImageDraw
import figure

OUT = beam.OUT.with_name('Final04_2')
beam.MOTION, beam.FILM = OUT/'Motion', OUT/'Film'


class Camera(sunlight.Camera):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.art = figure.Cel()
        self.cel = self.textures[self.p['girlPic'].value]

    def draw(self, f):
        if f >= 797:
            self.cel.write(self.art.draw(f))
            self.cel.build_mipmaps()
        return super().draw(f)


def assemble():
    # Regenerate the 04.1 shader in the new scratch folder only.
    beam.assemble()
    shader = beam.MOTION/'sunprint.glsl'
    src = shader.read_text(encoding='utf8')
    start = ' vec2 v=(p-vec2(641.,760.))'
    end = ' if(f>=802. && f<954.)'
    assert src.count(start) == src.count(end) == 1
    patch = (HERE/'observer.glsl').read_text(encoding='utf8')
    shader.write_text(src[:src.index(start)]+patch+'\n'+src[src.index(end):], encoding='utf8')
    sunlight.wind = lambda: Image.new('RGBA', figure.SIZE)
    sunlight.Camera = Camera


def show(tag):
    assert tag.isidentifier()
    picks = (797,829,899,956,1019)
    camera = Camera(1920, True, True)
    assert len(camera.art.paths) > 18
    cel = Image.frombytes('RGBa', figure.SIZE, camera.art.draw(829)).convert('RGBA')
    cel.save(beam.MOTION/f'{tag}_art.png')
    paper = Image.new('RGB',figure.SIZE,'#92a1c6')
    paper.paste(cel,(0,0),cel)
    paper.save(beam.MOTION/f'{tag}_art_plate.png')
    local = Image.new('RGB',(326*5,440),'#16203a')
    overview = Image.new('RGB',(1280,1080),'#16203a')
    for i,f in enumerate(picks):
        frame=Image.frombytes('RGBA',camera.wh,camera.draw(f)).convert('RGB')
        frame.save(beam.MOTION/f'{tag}_{f:04d}.png',compress_level=1)
        crop=frame.crop((664,744,824,948)).resize((320,408),Image.Resampling.LANCZOS)
        local.paste(crop,(326*i,0))
        ImageDraw.Draw(local).text((326*i+5,413),f'F{f}',fill='white')
        overview.paste(frame.resize((640,360),Image.Resampling.LANCZOS),((i%2)*640,(i//2)*360))
    local.save(beam.MOTION/f'{tag}_detail.png')
    overview.save(beam.MOTION/f'{tag}.jpg',quality=94)
    previous = 'PoseB' if tag.startswith('PoseC') else 'PoseA'
    if tag != previous and (beam.MOTION/f'{previous}_detail.png').exists():
        pair = Image.new('RGB', (local.width, local.height*2))
        pair.paste(Image.open(beam.MOTION/f'{previous}_detail.png'),(0,0))
        pair.paste(local,(0,local.height))
        pair.save(beam.MOTION/f'{previous}_{tag}.png')


if __name__=='__main__':
    if sys.argv[1] == 'verify':
        beam.main()
    else:
        assemble()
        if sys.argv[1] == 'show':
            show(sys.argv[2])
        else:
            if '--release' in sys.argv:
                sys.argv.remove('--release')
            if '--master' not in sys.argv:
                sys.argv.append('--master')
            sunlight.main()
