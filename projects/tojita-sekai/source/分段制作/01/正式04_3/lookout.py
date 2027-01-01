"""0104.3: compare the distant figures in the actual shot and render from source."""
import argparse
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.with_name('正式04_1')))
import beam
from beam import sunlight
from PIL import Image, ImageDraw, ImageFont
import figure

OUT = beam.OUT.with_name('Final04_3')
beam.MOTION, beam.FILM = OUT / 'Motion', OUT / 'Film'


def assemble():
    beam.assemble()
    shader = beam.MOTION / 'sunprint.glsl'
    source = shader.read_text(encoding='utf8')
    start, end = ' vec2 v=(p-vec2(641.,760.))', ' if(f>=802. && f<954.)'
    assert source.count(start) == source.count(end) == 1
    layer = (HERE / 'observer.glsl').read_text(encoding='utf8')
    shader.write_text(source[:source.index(start)] + layer + '\n' + source[source.index(end):],
                      encoding='utf8')
    sunlight.wind = lambda: Image.new('RGBA', figure.SIZE)


class Camera(sunlight.Camera):
    def __init__(self, subtitles):
        super().__init__(1920, subtitles, True)
        self.cel = self.textures[self.p['girlPic'].value]

    def draw(self, f):
        if f >= 797:
            self.cel.write(self.art.draw(f))
            self.cel.build_mipmaps()
        return super().draw(f)


def compare(camera, tag):
    picks = (797, 829, 899, 916, 956, 1019)
    wide = Image.new('RGB', (2 * 672, len(picks) * 378))
    life = Image.new('RGB', (3 * 512, 4 * 288))
    for k, variant in enumerate(('A', 'B')):
        camera.art = figure.Cel(variant)
        for i, f in enumerate(picks):
            frame = Image.frombytes('RGBA', camera.wh, camera.draw(f)).convert('RGB')
            frame.save(beam.MOTION / f'{tag}_{variant}_{f:04d}.png', compress_level=1)
            wide.paste(frame.resize((672, 378), Image.Resampling.LANCZOS), (672*k, 378*i))
            # The character remains the same size as in a 1080p projection.
            life.paste(frame.crop((512, 692, 1024, 980)), (512*(i%3), 288*(2*(i//3)+k)))
    wide.save(beam.MOTION / f'{tag}_wide.jpg', quality=95, subsampling=0)
    life.save(beam.MOTION / f'{tag}_scale.png')


def review(tag):
    """Use decoded films for the comparison only, never as rendering inputs."""
    import av
    picks = (829, 893, 923, 1019)
    prior = OUT.with_name('Final04_2') / 'Film' / 'TS01_Sunprint_v04_2.mp4'
    board = Image.new('RGB', (4 * 360, 2 * 272), '#11192c')
    face = ImageFont.truetype('fonts/consola.ttf', 17)
    for row, path in enumerate((prior, beam.FILM / (tag + '.mp4'))):
        with av.open(str(path)) as movie:
            stream = movie.streams.video[0]
            stream.thread_type = 'AUTO'
            movie.seek(int(26 / stream.time_base), stream=stream)
            found = []
            for frame in movie.decode(stream):
                f = round(frame.time * 30)
                if f not in picks:
                    continue
                image = frame.to_image()
                assert image.size == (1920, 1080)
                if row and f in (829, 1019):
                    image.save(beam.FILM / f'{tag}_F{f}.png')
                x, y = picks.index(f)*360, row*272
                board.paste(image.crop((589, 715, 949, 955)), (x, y))
                ImageDraw.Draw(board).text((x+12, y+246), f'0104.{2+row}     {f/30:.2f} s',
                                           font=face, fill='#e4ecff')
                found.append(f)
            assert tuple(found) == picks
    board.save(beam.FILM / f'{tag}_compare.png')


def release(camera, tag):
    # The original proof module reads shots.csv from the source, not the shader cache.
    sys.path.insert(0, str(beam.SOURCE))
    import proof
    proof.HERE, proof.DELIVERY = beam.SOURCE, beam.FILM
    clean = tag + '_clean'
    for label in (tag, clean):
        if (beam.FILM / (label + '.mp4')).exists():
            raise FileExistsError(label)
    sunlight.encode(camera, beam.FILM / (tag + '.mp4'), 0, 1020)
    camera.ink = None
    camera.p['subtitles'].value = False
    sunlight.encode(camera, beam.FILM / (clean + '.mp4'), 0, 1020)
    for label in (tag, clean):
        proof.verify(label, master=True, overview=True)
    review(tag)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=['compare', 'tail', 'film', 'clean', 'verify', 'review', 'release'])
    parser.add_argument('tag')
    parser.add_argument('variant', nargs='?', choices=['A', 'B'])
    args = parser.parse_args()
    if not args.tag.isidentifier():
        parser.error('Use a new identifier for the output name.')
    if args.mode == 'verify':
        return beam.main()
    if args.mode == 'review':
        return review(args.tag)
    if args.mode != 'compare' and not args.variant:
        parser.error('Choose a figure: A or B.')
    assemble()
    camera = Camera(args.mode != 'clean')
    if args.mode == 'compare':
        return compare(camera, args.tag)
    camera.art = figure.Cel(args.variant)
    beam.FILM.mkdir(exist_ok=True)
    if args.mode == 'release':
        return release(camera, args.tag)
    start = 765 if args.mode == 'tail' else 0
    sunlight.encode(camera, beam.FILM / (args.tag + '.mp4'), start, 1020)


if __name__ == '__main__':
    main()
